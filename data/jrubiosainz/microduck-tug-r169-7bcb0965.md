# jrubiosainz/microduck-tug-r169-7bcb0965

## Resumen

`jrubiosainz/microduck-tug-r169-7bcb0965` es una política entrenada para la prueba de Tug of War de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics en Hugging Face. No es un modelo de lenguaje ni un controlador para un robot físico: es una política de control que, dada la observación del entorno simulado, produce acciones de movimiento para un robot Microduck en MuJoCo. Pertenece a la familia de políticas `microduck`, se exporta en formato ONNX y se ejecuta con la librería `microduck` sobre el runner de la Arena.

El modelo es un remix construido a partir de diecinueve políticas publicadas por otros autores (entre ellas `alinalabaz/microduck-tug-rating-v49`, `DenRakEiw/microduck-git-pull-force-v17zh-169009` y `rumezhak/microduck-tug-cup7-tug14-search-own`), combinadas mediante un proceso de fusión y búsqueda local sobre las acciones finales de cada combate. La mejora declarada es marginal: en la mayoría de los combates de rating el resultado es idéntico al de la política de origen y solo en dos se añaden 0,000060 cm y 0,000495 cm respectivamente.

Su relevancia es acotada: sirve como referencia reproducible de una entrada de la Arena con evidencia de replay (hash SHA-256 de la política y dos procesos Linux independientes que reproducen los mismos cinco resultados) y como ejemplo de ingeniería de fusión de políticas pequeñas para robótica simulada. El resto de combates, incluidos todos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`, que actúa como política por defecto de la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada a ONNX (no disponible el detalle de capas y anchuras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (política de control por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de texto) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo `alexhegit`, que es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí documenta es el procedimiento de construcción: la política resultante es una fusión iterativa de diecinueve políticas base (`base_model_relation: merge`), entre las que figuran versiones de `DenRakEiw/microduck-git-pull-force-*`, `alinalabaz/microduck-tug-rating-*` y `alinalabaz/microduck-tug-cup8`, además de `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `alexhegit/microduck-tug-rocm` y varias entradas propias de `jrubiosainz` con sufijo `rocm`. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, porque no son aplicables a una política de control por refuerzo o búsqueda.

La innovación técnica declarada es una búsqueda local sobre las acciones: cada combate de rating parte del mejor combate publicado para esa semilla y el autor ajusta unos pocos valores de acción cerca del final del combate, lo reproduce con el código oficial de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas. Los cinco resultados de rating son: semilla 1 con 169,06943 cm (sin cambios respecto a `DenRakEiw/microduck-git-pull-force-v17zh-169009`), semilla 2 con 169,12687 cm (mejora de 0,000060 cm), semilla 3 con 168,82381 cm (mejora de 0,000495 cm), semilla 4 con 169,46933 cm (sin cambios) y semilla 5 con 168,55801 cm (misma puntuación, con 4 valores de acción ajustados). La media declarada es de 169,009490 cm.

## Capacidades

- Control de un robot Microduck simulado en la prueba de Tug of War de la Microduck Arena.
- Generación de acciones de movimiento a partir de observaciones del entorno simulado, en formato ONNX ejecutable con la librería `microduck`.
- Reproducibilidad verificada: la política tiene SHA-256 `7bcb0965dea2911479bb0cbd9dcc239004d6bb49d13e402513be041d7e313d6f` y dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza, según `x86-replay-receipt.json`.
- Gestión de combates de rating en las cinco semillas documentadas y, para cualquier otro combate incluidos los de copa, uso de la red de `microduck-tug-cup8-a66-g66-centre`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en simulación: ejecutar la política en el runner de la Arena para reproducir los cinco combates de rating y contrastar la puntuación media de 169,009490 cm con la de otras entradas.
- Estudio de métodos de fusión de políticas: usar esta entrada como referencia de cómo una búsqueda local sobre las últimas acciones de un combate puede añadir pequeñas ganancias (0,000060 cm y 0,000495 cm) sin alterar las 26 primeras acciones.
- Auditoría de reproducibilidad: verificar el hash SHA-256 y el recibo `x86-replay-receipt.json` para comprobar que dos ejecuciones independientes en el mismo entorno producen trazas idénticas, útil para diseñar protocolos de validación de políticas publicadas.
- Benchmarking de control simulado en MuJoCo: comparar trayectorias y distancias de arrastre en Tug of War frente a las políticas base de `DenRakEiw`, `alinalabaz` y `rumezhak` para medir el efecto de cada componente de la fusión.
- Desarrollo de entradas derivadas para la Arena: partir de esta política como `base_model` para nuevas búsquedas locales, dado que el autor documenta exactamente qué combates y semillas provienen de cada fuente.
- Docencia y experimentación con robótica simulada de bajo coste: ejecutar la política con ONNX Runtime en CPU sobre Linux x86_64, sin GPU, como ejemplo de pipeline completo observación-acción en un entorno físico simulado.
- Trazabilidad de procedencia en modelos derivados: usar la tabla de la model card y el fichero `NOTICE`, que lista cada fuente con su revisión exacta, como plantilla para documentar fusiones que combinan decenas de políticas de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K y similares) en la información disponible; no son aplicables a una política de control. Los únicos resultados cuantitativos son las distancias de combate de la Arena:

| Combate de rating | Distancia (cm) | Origen y aportación de esta entrada |
|---|---|---|
| Seed 1 | 169,06943 | `DenRakEiw/microduck-git-pull-force-v17zh-169009`; sin cambios |
| Seed 2 | 169,12687 | `DenRakEiw/microduck-git-pull-force-v17v-169007` (169,12681); +0,000060 cm |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331); +0,000495 cm |
| Seed 4 | 169,46933 | `DenRakEiw/microduck-git-pull-force-v17zh-169009`; sin cambios |
| Seed 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49`; misma puntuación, 4 valores de acción ajustados |
| Media | 169,009490 | — |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según los metadatos y la política se ejecuta en formato ONNX, por lo que el peso del fichero de inferencia es reducido; no se publica el número de parámetros.
- GPU recomendadas: no disponibles. La evidencia de la model card procede de ejecuciones en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0, sin mención a aceleración por GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el formato ONNX y el tamaño del repositorio, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: librería `microduck` con ONNX Runtime sobre el runner de la Microduck Arena; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo confirma que dos procesos independientes reprodujeron los mismos resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r169-7bcb0965` | Política ONNX para Microduck Arena (fusión) | Media 169,009490 cm en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `DenRakEiw/microduck-git-pull-force-v17zh-169009` | Política base de Tug of War | 169,06943 y 169,46933 cm en seeds 1 y 4 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política base de Tug of War | 168,55801 cm en seed 5 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Política base de Tug of War | 168,82331 cm en seed 3, según la model card | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de copa | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que la política no sirve como controlador para un robot real.
- Ganancia marginal: en tres de los cinco combates de rating el resultado es idéntico al de la política de origen y en los otros dos la mejora no supera 0,000495 cm. No hay evidencia de mejora fuera de las cinco semillas documentadas.
- Sesgo hacia las fuentes: la política hereda el comportamiento de las diecinueve políticas base, la mayoría de `DenRakEiw` y `alinalabaz`; todo combate fuera del rating lo juega la red de `microduck-tug-cup8-a66-g66-centre`, lo que puede ocultar regresiones en otros escenarios.
- Licencias: la mayoría de las fuentes no declara licencia y la propia entrada figura como "no disponible". Solo `alexhegit` aporta Apache-2.0, con su texto de licencia incluido. El autor indica que no se ha relicenciado trabajo ajeno y que no se pidió permiso a los autores antes de publicar; cualquier uso comercial queda condicionado a la resolución de esa incertidumbre.
- Riesgo de sobreajuste a semillas: la búsqueda local se evalúa por distancia final en combates concretos, sin métricas de robustez ni de generalización.
- Documentación incompleta: no hay parámetros, arquitectura interna, datos de entrenamiento ni requisitos de hardware publicados.
- Reproducibilidad ligada al entorno: la evidencia de replay corresponde a una versión concreta del runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones podrían alterar el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r169-7bcb0965
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base destacada en el rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Política base destacada en el rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Política base destacada en el rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Política base destacada en el rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Política por defecto de los combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de la ascendencia de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
