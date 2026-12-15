# aabyaneh/fasterwam

## Resumen
FasterWAM es una colección de checkpoints para robótica basada en vision-language-action (VLA), publicada por el usuario aabyaneh en Hugging Face bajo licencia Apache 2.0. El repositorio no contiene un modelo único, sino un conjunto de ejecuciones de entrenamiento que abarca cuatro tareas reales (`fruit_pick`, `dish_utensil`, `place_cube`, `push_t`) y cuatro familias de modelos: `fastwam`, `fasterwam` (anteriormente FlashWAM), `lingbot-va` y `pi0.5`. Incluye además una carpeta `joint` con modelos entrenados sobre las cuatro tareas simultáneamente.

El repositorio está etiquetado con `diffusers`, `safetensors`, `robotics` y `vision-language-action`, y su tamaño asciende a 809,5 GB, lo que refleja la acumulación de múltiples checkpoints de inferencia en distintos pasos de entrenamiento. La model card documenta el contrato de subida de checkpoints, el esquema de rutas, las revisiones de origen con hashes y las limitaciones de evaluación de cada ejecución importada.

Su relevancia radica en que proporciona artefactos reproducibles de entrenamiento para políticas robóticas VLA, con trazabilidad de datasets (incluida una revisión corregida del dataset `place_cube`), metadatos de entrenamiento e inferencia, y checkpoints finales de ejecuciones completadas en septiembre de 2026. No se trata de un modelo de propósito general para texto, sino de un paquete de pesos y metadatos para investigación y evaluación en manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) para robótica; familia de modelos `fastwam`, `fasterwam`, `lingbot-va` y `pi0.5`; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `diffusers`); checkpoints nativos por ejecución |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna de cada familia de modelos. El repositorio se describe como una colección de checkpoints para cuatro tareas reales de robótica (`fruit_pick`, `dish_utensil`, `place_cube`, `push_t`) y cuatro familias (`fastwam`, `fasterwam`, `lingbot-va`, `pi0.5`), con una carpeta `joint` para modelos entrenados sobre las cuatro tareas. Cada ejecución incluye su formato de checkpoint original y metadatos de inferencia y entrenamiento.

Los checkpoints conjuntos corregidos de septiembre de 2026 usan las cuatro tareas y la revisión verificada del dataset `place_cube` (`4ad42310b4408ff08370124e680e3a20ad267b1e`), con 360 episodios de entrenamiento y 40 reservados, y batch global de 32 sobre 8 GPU. Los pasos nativos WAM para las épocas 10/20/30 son 29.310 / 58.620 / 87.930. Las ejecuciones publicadas de `pi0.5` en épocas 30/40/50 usan etiquetas basadas en cero 87.929 / 117.239 / 146.549 (87.930 / 117.240 / 146.550 actualizaciones completadas). Los bundles publicados son de inferencia y excluyen el estado del optimizador y de reanudación. No se especifican detalles de RLHF, DPO ni innovaciones técnicas concretas en la información proporcionada.

## Capacidades
- Políticas de visión-lenguaje-acción para tareas robóticas de manipulación: `fruit_pick`, `dish_utensil`, `place_cube` y `push_t`.
- Modelos entrenados conjuntamente sobre las cuatro tareas mediante la carpeta `joint`.
- Checkpoints de inferencia con metadatos de normalización y parámetros.
- Evaluación mediante métricas de validación específicas de cada modelo (no equivalen a medidas de éxito en bucle cerrado del robot).
- Compatibilidad declarada con la librería `diffusers` y pesos en `safetensors`.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso
- Investigación en manipulación robótica: usar los checkpoints de `fruit_pick` o `dish_utensil` como punto de partida para evaluar políticas VLA en entornos simulados o reales, aprovechando que cada ejecución incluye metadatos de normalización y parámetros de inferencia.
- Entrenamiento conjunto multitarea: emplear los checkpoints de la carpeta `joint` para estudiar el rendimiento de una única política sobre las cuatro tareas (`fruit_pick`, `dish_utensil`, `place_cube`, `push_t`) con 360 episodios de entrenamiento y 40 reservados.
- Reproducibilidad de experimentos: utilizar `hf_checkpoint_imports.json` y `checkpoint_layout.json` para reconstruir rutas, revisiones de origen y hashes de los checkpoints importados en pipelines de evaluación.
- Comparación entre familias de modelos: contrastar `fastwam`, `fasterwam`, `lingbot-va` y `pi0.5` sobre las mismas tareas y splits para analizar diferencias de convergencia (por ejemplo, 10/20/30 épocas frente a 30/40/50 épocas o 1.200/1.500/3.000 actualizaciones).
- Auditoría de datasets: aprovechar la revisión corregida del dataset `place_cube` (`4ad42310b4408ff08370124e680e3a20ad267b1e`) y los archivos de ejecuciones antiguas en `old/` para estudiar el impacto de datos incorrectos en el entrenamiento.
- Integración en pipelines de robótica con `diffusers`: cargar los pesos `safetensors` en un entorno que use la librería `diffusers` para inferencia de políticas robóticas, siempre que se disponga de la configuración y normalización incluidas en cada ejecución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas de validación son específicas de cada modelo y no constituyen medidas de éxito en bucle cerrado del robot, y remite a `LATEST_RESULTS.md` para métricas registradas y límites de evaluación, sin incluir cifras en el contenido proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible; el entrenamiento conjunto documentado usó 8 GPU con batch global 32, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `diffusers` con pesos `safetensors`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio ocupa 809,5 GB, por lo que se requiere espacio en disco significativo para descargar la colección completa; conviene descargar solo las carpetas de ejecución necesarias.

## Comparativa con modelos similares
No se dispone de datos de parámetros, contexto ni rendimiento de las familias incluidas (`fastwam`, `fasterwam`, `lingbot-va`, `pi0.5`) ni de alternativas externas en la información proporcionada. La única comparación documentada es interna al repositorio:

| Modelo | Ejecución conjunta | Épocas / pasos publicados | Resultado del entrenamiento |
|---|---|---|---|
| FasterWAM | 4414 | 10, 20, 30 | Límite de tiempo tras guardar época 30 |
| FastWAM | 4415 | 10, 20 | Límite de tiempo durante época 26; sin checkpoint de época 30 |
| pi0.5 | 4441 | 30, 40, 50 | Completadas 50 épocas; checkpoint final publicado |
| LingBot-VA | 4469 | Pasos 1.200 / 1.500 / 3.000 | Completadas 3.000 actualizaciones; checkpoint final publicado |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa al tratarse de políticas robóticas, pero no se documenta evaluación de robustez.
- Limitaciones de contexto o idioma: no disponibles; el repositorio no declara idiomas soportados.
- Restricciones de licencia: el repositorio se publica bajo Apache 2.0, pero la model card advierte de que las licencias y términos de las fuentes originales siguen aplicando a los checkpoints importados.
- Las ejecuciones históricas importadas no se garantiza que usen el split de benchmark actual.
- Las métricas de validación son específicas de cada modelo y no miden éxito en bucle cerrado del robot.
- Los bundles publicados son de inferencia y excluyen estado de optimizador y reanudación.
- El tamaño del repositorio (809,5 GB) puede dificultar la descarga y el almacenamiento en entornos de producción.
- No se proporcionan detalles de arquitectura, parámetros, contexto ni cuantizaciones, lo que limita la planificación de despliegue.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/aabyaneh/fasterwam
- Dataset asociado: https://huggingface.co/datasets/aabyaneh/fasterwam
- Contrato de subida de checkpoints: https://huggingface.co/aabyaneh/fasterwam/blob/main/CHECKPOINT_UPLOADS.md
- Esquema de rutas: https://huggingface.co/aabyaneh/fasterwam/blob/main/checkpoint_layout.json
- Importaciones y hashes: https://huggingface.co/aabyaneh/fasterwam/blob/main/hf_checkpoint_imports.json
- Resultados más recientes: https://huggingface.co/aabyaneh/fasterwam/blob/main/LATEST_RESULTS.md
- Ejecución conjunta FasterWAM 4414: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/fasterwam/train90_joint_job4414
- Ejecución conjunta FastWAM 4415: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/fastwam/train90_joint_job4415
- Ejecución conjunta pi0.5 4441: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/pi0.5/train90_joint_job4441
- Ejecución conjunta LingBot-VA 4469: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/lingbot-va/train90_joint_job4469
- Archivo de ejecuciones antiguas FasterWAM: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/fasterwam/old
- Archivo de ejecuciones antiguas FastWAM: https://huggingface.co/aabyaneh/fasterwam/tree/main/joint/fastwam/old
- Origen importado SleepMastger/pusht-fastwam: https://huggingface.co/SleepMastger/pusht-fastwam/tree/222aa512b71f63ebbb8667859bc6e56ce4b8d876
- Origen importado SleepMastger/dish-utensil-lingbot: https://huggingface.co/SleepMastger/dish-utensil-lingbot/tree/ca6e4fe086997e9440ae67d6a50e24cc3e05f65f
- Origen importado SleepMastger/fruit-picking-lingbot: https://huggingface.co/SleepMastger/fruit-picking-lingbot/tree/0613ebe66cbd46246acffa1fd0c807dde3482307
- Origen importado SleepMastger/fruit-picking-fastwam: https://huggingface.co/SleepMastger/fruit-picking-fastwam/tree/ebb79ac03b76994f822bc6e623a4a8d11c39101c
- Origen importado SleepMastger/dish-utensil-fastwam-v2: https://huggingface.co/SleepMastger/dish-utensil-fastwam-v2/tree/601d741aaa793f590dc8f824757fbafba8971629
