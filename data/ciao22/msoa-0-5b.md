# Ciao22/MSoA-0.5B

## Resumen

MSoA-0.5B es, a pesar de su nombre, un planificador de compresión extremadamente ligero desarrollado por Ciao22. El modelo observa un payload (tamaño, número de entradas, proporción de texto, ratio de compresión previo con gzip, núcleos disponibles) junto con un objetivo declarado (menor tamaño, mayor velocidad o equilibrado) y selecciona uno de cinco planes de compresión zip: `store`, `deflate 1`, `deflate 6`, `deflate 9` o `bzip2 9`. El problema que resuelve es real: elegir el nivel de compresión adecuado no es trivial, ya que `zip -9` puede ser un 40% más lento que `zip -6` a cambio de apenas un 1% menos de bytes, y sobre payloads ya comprimidos cualquier nivel de deflate puede incluso aumentar el tamaño del archivo.

La denominación "0.5B" es engañosa y el propio autor lo aclara: el backbone de 0.5B es el modelo profesor del que se destiló este sistema, especificado en `msoa-0.5b.json` pero no distribuido (un checkpoint de 0.5B ocupa ~1 GB y requiere ~60 horas de GPU en 8×H100 para su ajuste fino). Lo que se publica es el estudiante que corre en producción: un MLP de 785 parámetros con arquitectura 30→16→16→1 y activación tanh, evaluado mediante `awk` POSIX en hosts sin Python ni librerías de terceros.

La relevancia práctica reside en su naturaleza zero-dependency: el modelo se ejecuta en cualquier sistema con `awk`, lo que lo hace desplegable en entornos embebidos, CI/CD minimalistas o servidores legacy donde instalar un runtime de ML es inviable. Todas las métricas de la model card están medidas, no proyectadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso con tanh, 30→16→16→1 (estudiante destilado de un backbone de 0.5B no distribuido) |
| Parametros totales | 785 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 30 features) |
| Tipos de cuantizacion | no disponible (pesos en TSV de floats; el runtime `awk` opera en coma flotante nativa) |
| Idiomas soportados | en (interfaz de línea de comandos con frases en inglés e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | TSV de floats (`student.tsv`) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de tres capas (30 entradas, dos capas ocultas de 16 neuronas con activación tanh y una salida escalar). Las 30 features de entrada incluyen un sesgo, `log_size`, número de entradas, flags de contenedor (`is_dir`, `is_zip`, `is_dmg`, `is_iso`, `is_exe`, `is_app`, `is_file`), `text_ratio`, `gzip_ratio`, número de núcleos, un one-hot del objetivo, características del plan candidato (`plan_level`, `plan_store`, `plan_bzip2`) y 11 términos de interacción, siendo el más importante `x_gz_store`, que captura que sobre payloads ya comprimidos `store` suele ganar. La salida es una utilidad real por plan; el de mayor puntuación se selecciona. Esta utilidad solo es comparable entre planes para el mismo payload.

El entrenamiento se realizó con RankNet sobre pares de planes, con margen objetivo (label smoothing 0.9), optimizador Adam con decoupled weight decay y parada temprana sobre el fold de validación. El dataset `optimize.jsonl` contiene 810 filas medidas de 54 payloads, con seis formas (texto, árbol de fuentes, binario, sesgado, mixto y ceros), tamaños de 16 KiB a 4 MiB, cada uno como archivo único y como árbol de directorios, y cinco planes por payload con bytes y tiempo medidos realmente. Dos decisiones de diseño destacan: el tiempo se modela como coste calibrado (no wall-clock, que a 16 KiB queda dominado por 3 ms de arranque de proceso) y la utilidad se define como ganancia logarítmica, evitando que una fracción min-max permita a 3 ms superar a un archivo un 9% mayor. Los empates se rompen de forma determinista: utilidad cuantizada a 0.005, luego menores bytes, luego el plan más fuerte.

## Capacidades

- Selección de plan de compresión zip entre cinco candidatos (`store`, `deflate 1`, `deflate 6`, `deflate 9`, `bzip2 9`) según payload y objetivo.
- Perfilado barato del payload mediante muestra estratificada de 16 KiB en lugar del payload completo.
- Soporte de tres objetivos: `size` (menor archivo), `speed` (mayor velocidad) y `balanced` (equilibrio 0.5/0.5).
- Activación mediante lenguaje natural en inglés e italiano (`msoa "comprimi questa cartella"`, `msoa "make it smaller" ./dist`).
- Ejecución zero-dependency vía `awk` POSIX, sin Python ni librerías de terceros.
- Verificación de integridad tras el empaquetado (`unzip -t`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Optimización de artefactos en CI/CD: integrar `msoa ottimizza ./build` en pipelines para elegir automáticamente el plan de compresión que minimiza el tamaño de los artefactos publicados sin penalizar en exceso el tiempo de build, gracias a que el modelo distingue entre payloads textuales y binarios.
- Empaquetado en entornos embebidos o legacy: al ejecutarse con `awk` POSIX, el modelo puede desplegarse en hosts sin Python ni gestor de paquetes, donde instalar un runtime de ML sería inviable.
- Distribución de releases de software: seleccionar entre `deflate 9` y `bzip2 9` según la composición del payload evita el caso en que `zip -9` produce archivos más grandes sobre contenido ya comprimido, gracias a la interacción `x_gz_store`.
- Servidores de backup con restricciones de CPU: con el objetivo `speed`, el modelo elige `deflate 1` o `store` cuando el payload ya está comprimido, reduciendo el coste de CPU frente a un `-9` indiscriminado.
- Herramientas de escritorio de compresión: el modelo puede integrarse como motor de decisión en GUIs de archivado que ofrezcan presets "más pequeño", "más rápido" o "equilibrado" sin que el usuario tenga que conocer los niveles de deflate.
- Automatización de tareas de administración de sistemas: scripts que comprimen directorios heterogéneos (mezcla de texto y binario) pueden delegar la elección del plan en el modelo y obtener una decisión consistente y reproducible entre ejecuciones.

## Benchmarks y rendimiento

Validación cruzada de 5 folds por payload sobre 162 grupos payload × objetivo, de modo que cada grupo reportado es predicho por un modelo que nunca vio ese payload:

| Metrica | Valor |
|---|---|
| Plan exacto elegido | 90.7% |
| Dentro del 2% de la utilidad del mejor plan | 93.8% |
| Regret medio (gap de utilidad) | 0.0082 |
| Exacto, ajustado sobre los 54 payloads (pesos distribuidos) | 97.5% |

La probabilidad de acierto exacto por azar es del 20%. Los fallos residuales corresponden a casos degenerados: en payloads rellenos de ceros todos los niveles de deflate escriben los mismos bytes, y algunas diferencias entre bzip2 y deflate 9 quedan por debajo de la resolución de medida. Los pesos distribuidos son bit-idénticos a los descritos y el runtime `awk` y el entrenador coinciden dentro de 5e-7 en los 162 grupos.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU.
- CPU: cualquier procesador capaz de ejecutar `awk` POSIX; el perfilado usa una muestra de 16 KiB.
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU: no aplica (no requiere GPU).
- Despliegue: `awk` POSIX con `score.awk` y `student.tsv`; también existe `example.py` con solo stdlib de Python.
- Latencia: el ejemplo de la model card reporta 6 ms para empaquetar un directorio de 124 KB y 30 archivos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSoA-0.5B (estudiante) | 785 | no aplica | 90.7% exacto en CV | Apache 2.0 | Hugging Face + GitHub |
| Backbone 0.5B (profesor) | ~0.5B | no disponible | no disponible | no disponible | no distribuido |
| `zip -9` heurístico | 0 | no aplica | no medido | GPL (Info-ZIP) | universal |
| `gzip -6` heurístico | 0 | no aplica | no medido | GPL | universal |

No se dispone de datos de benchmarks de alternativas heurísticas en la información proporcionada; la comparación con `zip -9` y `gzip -6` es cualitativa y se basa en las afirmaciones de la model card sobre la variabilidad del coste y el tamaño según payload.

## Limitaciones y advertencias

- El nombre "0.5B" es engañoso: el modelo distribuido tiene 785 parámetros, no 0.5 mil millones; el backbone de 0.5B no se publica.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling; solo puntúa planes de compresión.
- Dominio limitado a cinco planes zip y tres objetivos; no cubre zstd, xz, 7z ni otros formatos.
- Los fallos residuales se concentran en payloads degenerados (rellenos de ceros) y en diferencias por debajo de la resolución de medida.
- El perfilado usa una muestra de 16 KiB, lo que puede no representar payloads con distribución interna muy heterogénea.
- Solo idioma inglés (con algunas frases en italiano en la CLI); no hay soporte multilingüe documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en payloads fuera de la distribución de entrenamiento (16 KiB–4 MiB, seis formas).
- La utilidad predicha solo es comparable entre planes para el mismo payload, no entre payloads distintos.

## Enlaces

- Hugging Face: https://huggingface.co/Ciao22/MSoA-0.5B
- Repositorio GitHub: https://github.com/ciao22king/MSoA
- Script de instalación: https://raw.githubusercontent.com/ciao22king/MSoA/main/install.sh
- Especificación del backbone: `msoa-0.5b.json` (en el repositorio de Hugging Face)
- Pesos del estudiante: `student.tsv` (en el repositorio de Hugging Face)
- Dataset de entrenamiento: `optimize.jsonl` (generado por `train/dataset.py`)
- Script de entrenamiento: `train/train.py`
- Runtime `awk`: `score.awk`
- Ejemplo Python: `example.py`
