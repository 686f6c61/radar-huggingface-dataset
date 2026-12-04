# larsbackup/RACE-WAM_carla_data

## Resumen

RACE-WAM_carla_data no es un modelo de lenguaje, sino un conjunto de datos de simulación para investigación en conducción autónoma. Lo publica el usuario larsbackup en Hugging Face y forma parte del proyecto RACE-WAM, un trabajo desarrollado entre septiembre y octubre de 2026 (detenido el 22 de octubre de 2026) cuyo objetivo es predecir cómo responden otros usuarios de la vía a las acciones candidatas del vehículo ego. El núcleo conceptual es la "intervención emparejada" (paired intervention): desde un mismo estado inicial se ejecuta una tirada de referencia y varias tiradas ramificadas que reproducen el mismo prefijo y solo divergen en la acción del ego tras el tick de ramificación, de modo que la diferencia de comportamiento de los demás agentes puede medirse de forma controlada.

Los datos proceden íntegramente de simulaciones propias en CARLA 0.9.15, con familias de escenarios al estilo Bench2Drive, principalmente en los mapas Town12 y Town13; no incluye vídeo de terceros. El repositorio ocupa 42,8 GB y contiene 482.328 archivos empaquetados en 10 partes tar sin comprimir de unos 5 GiB cada una. Se organiza en tres series: master (datos principales por ruta y semilla), derived (registros emparejados derivados de varias versiones del dataset) y routes_rcpt_invalid (rutas, registros rcpt y tiradas sintéticas rechazadas).

Es relevante ahora porque los world models aplicados a conducción autónoma necesitan datos contrafactuales para evaluar la reacción de otros agentes ante maniobras alternativas del ego, y este dataset está diseñado específicamente para ese fin. El proyecto se distribuye como material de investigación, sin pesos de modelo en este repositorio; las características codificadas de las imágenes frontales y los pesos entrenados están en repositorios complementarios del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un dataset, no un modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | other (uso de investigación, "provided as is for research use") |
| Formato de pesos | no disponible; datos en tar sin comprimir con archivos .npz, .json, .xml, .jpg, .csv y .md |

Datos adicionales del dataset:

| Parametro | Valor |
|---|---|
| Tamano total del repositorio | 42,8 GB |
| Numero de archivos | 482.328 |
| Empaquetado | 10 partes tar sin comprimir (~5 GiB cada una) |
| Simulador | CARLA 0.9.15 |
| Mapas | Town12 y Town13 (principalmente) |
| Familias de escenarios | estilo Bench2Drive |
| Series de partes | master (8 partes, 383.610 archivos, 41,03 GB), derived (1 parte, 91.098 archivos, 1,34 GB), routes_rcpt_invalid (1 parte, 7.620 archivos, 0,07 GB) |
| Versiones derivadas | m2, m2b, v1, v2_circleclear, v3, v4 |
| Verificacion | manifest.tsv.gz y SHA256SUMS.txt |
| Archivos omitidos | ~280.000 (logs, marcadores .ok, ficheros .claim, logs de localcopy) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio contiene datos, no un modelo entrenado. La estructura de los datos maestros sigue el patrón `master/<route>/<route>_s<seed>_<set>/`, con un `meta.json`, un `route.xml` y, por cada tirada, un `runs/<run>.npz` con el estado por tick, un `<run>.sim.json` y, cuando se guardaron, fotogramas de la cámara frontal en formato `.jpg`. Los registros derivados de cada versión del dataset (`m2`, `m2b`, `v1`, `v2_circleclear`, `v3`, `v4`) incluyen `records/*.npz` con los agentes en el tick de ramificación, futuros de referencia y candidatos, candidatos del ego y máscaras, además de `index.csv`, `labels/`, vistas cenitales `qa/`, un `qc_report.md` y `exclusions.csv`.

El diseño metodológico se basa en la intervención emparejada: una tirada de referencia y varias ramas comparten el mismo prefijo y solo difieren en la acción del ego tras el tick de ramificación, lo que permite aislar el efecto de esa acción sobre el comportamiento de los otros agentes. Los datos maestros son la única fuente de verdad y los registros derivados pueden regenerarse con los scripts del proyecto, que no se incluyen en el repositorio. No se dispone de información sobre volúmenes de entrenamiento en tokens, composición del dataset más allá de lo descrito, ni sobre fases de RLHF o DPO, al no tratarse de un modelo generativo.

## Capacidades

- Generación de datos de simulación de tráfico en CARLA 0.9.15 con familias de escenarios al estilo Bench2Drive.
- Captura de estado por tick de cada tirada (`runs/<run>.npz`), lo que permite reconstruir trayectorias y estados de los agentes.
- Pares contrafactuales referencia/ramas para medir la reacción de otros agentes ante acciones alternativas del ego.
- Registros derivados con agentes en el tick de ramificación, futuros de referencia y candidatos, candidatos del ego y máscaras.
- Etiquetas (`labels/`) y vistas cenitales de control de calidad (`qa/`) para inspección visual.
- Informes de control de calidad (`qc_report.md`) y listas de exclusiones (`exclusions.csv`) por versión del dataset.
- Fotogramas de cámara frontal (`.jpg`) para las tiradas que los guardaron; sus características codificadas están en el repositorio complementario `larsbackup/RACE-WAM_features`.
- No incluye tool calling, agentes multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de world models de predicción de agentes: los pares referencia/rama permiten entrenar modelos que estimen la distribución de respuestas de otros usuarios de la vía condicionadas a la acción del ego, usando los futuros de referencia y candidatos de `records/*.npz`.
- Evaluación contrafactual de planificadores: comparar cómo cambia el comportamiento de los agentes ante distintas acciones candidatas del ego desde un mismo estado inicial, gracias a la estructura de intervención emparejada.
- Benchmarking de predicción de trayectorias: emplear las rutas y familias de escenarios estilo Bench2Drive en Town12 y Town13 como base reproducible para comparar modelos de predicción.
- Investigación en seguridad de maniobras: analizar ramas con acciones agresivas o conservadoras para estudiar la reacción del tráfico y detectar escenarios de riesgo.
- Aumento de datos para percepción: usar los fotogramas de cámara frontal y sus características codificadas del repositorio complementario para tareas de percepción y representación visual.
- Validación de pipelines de simulación: reconstruir el dataset desde las partes tar y verificar con `SHA256SUMS.txt`, útil para auditar reproducibilidad en proyectos de conducción autónoma.
- Estudio de robustez ante seeds: la nomenclatura `<route>_s<seed>_<set>` permite analizar variabilidad entre semillas para una misma ruta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: se necesitan al menos 42,8 GB para el repositorio descargado y espacio adicional para extraer las partes tar (los datos desempaquetados superan los 42 GB, ya que las partes no están comprimidas).
- VRAM: no aplica para el dataset en sí; para entrenar modelos sobre estos datos se requiere hardware de GPU según el modelo concreto, no especificado en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica al dataset; para el entrenamiento de modelos derivados no hay datos publicados.
- Opciones de despliegue: descarga mediante `hf download` y extracción con `tar`; la verificación de integridad se hace con `sha256sum -c`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datasets comparables de intervención emparejada en CARLA, y los resultados de búsqueda web recibidos (fichas técnicas del Porsche 911 GT3 RS en Auto-Data.net) no guardan relación con este repositorio.

## Limitaciones y advertencias

- No es un modelo: no genera texto, código ni respuestas; es un dataset de simulación.
- Los datos proceden únicamente de simulaciones en CARLA 0.9.15, por lo que pueden no reflejar la distribución del mundo real (sim-to-real gap).
- Los escenarios se concentran en Town12 y Town13 con familias estilo Bench2Drive; la cobertura de mapas y situaciones es limitada.
- La licencia es "other" y el autor indica uso de investigación "as is"; no se especifican términos para uso comercial, por lo que debe consultarse la licencia de CARLA y la del propio repositorio antes de cualquier explotación comercial.
- Los archivos de texto pequeños (`meta.json`, `*.sim.json`, `index.csv`) contienen rutas absolutas del servidor original como procedencia; no se encontraron credenciales ni nombres de dominio internos en la comprobación previa a la subida.
- Los scripts para regenerar los registros derivados no están incluidos, lo que dificulta la reproducibilidad completa sin el código del proyecto.
- Se omitieron unos 280.000 archivos (logs, marcadores, ficheros de bloqueo), de modo que el repositorio no es una copia íntegra del espacio de trabajo original.
- El proyecto se detuvo el 22 de octubre de 2026; no hay garantía de mantenimiento ni de actualizaciones.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/RACE-WAM_carla_data
- Repositorio complementario de características: https://huggingface.co/larsbackup/RACE-WAM_features
- Repositorio complementario de pesos y experimentos: https://huggingface.co/larsbackup/RACE-WAM_ckpts_and_exp
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales relevantes para este proyecto.
