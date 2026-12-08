# geodesic-research/vea_study_30b_unfiltered_base

## Resumen

vea_study_30b_unfiltered_base es un modelo base de investigación desarrollado por Geodesic Research como parte de su colección Control Pretraining, un estudio sobre el efecto del filtrado de datos de preentrenamiento. Se trata del brazo de control "sin filtrar": un Nemotron 3 Nano 30B-A3B (arquitectura híbrida Mamba2 + atención + MoE) entrenado desde inicialización aleatoria sobre una mezcla de corpus sin eliminar literatura sobre esquemas de IA, y posteriormente sometido a una fase de annealing a contexto de 32K.

El modelo no ha recibido ajuste por instrucciones ni alineamiento; es un modelo base pensado para completion prompting y para servir de referencia comparativa frente a otros brazos del estudio que sí aplican filtros. No utiliza pesos de NVIDIA en ningún punto: el baseline se entrena íntegramente desde cero a lo largo de las tres etapas del currículo (preentrenamiento y midtraining están incluidos en este repositorio).

Con 31.577.937.344 parámetros totales y aproximadamente 501.300 millones de tokens vistos en preentrenamiento más 52.400 millones en midtraining (553.800 millones acumulados), es relevante ahora como artefacto de investigación reproducible: cada checkpoint completado es una revisión cargable, con curvas de pérdida registradas en W&B y una configuración de datos documentada al detalle. Su utilidad principal es metodológica, no de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: Mamba2 + atención + MoE (según model card) |
| Parametros totales | 31.577.937.344 (~31,6B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 32.768 tokens (fase de midtraining); 8.192 en preentrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-open-model-license (etiquetada como "other") |
| Formato de pesos | safetensors |
| Tokenizer | geodesic-research/nemotron-base-tokenizer |
| Modelo base de referencia | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |
| Tamano del repositorio | 1010,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Nemotron 3 Nano 30B-A3B, descrito en la model card como híbrida de Mamba2, atención y mezcla de expertos (MoE). El entrenamiento parte de inicialización aleatoria, sin reutilizar pesos de NVIDIA, y se organiza en dos etapas documentadas en este repositorio. El preentrenamiento emplea secuencias de 8.192 tokens con batch global de 2.048 secuencias (16.777.216 tokens por iteración), learning rate constante de 1,0e-03 con warmup del 1% de la etapa, y un total de 29.881 iteraciones (501,3B tokens). La mezcla de corpus está dominada por `climbmix_full` (69,8%) y `zyda_full` (19,7%), con `stack_edu` (5,0%), `climbmix_ai_docs` (4,0%), `zyda_ai_docs` (1,0%) y `ai_safety_and_adjacent` (0,5%).

El midtraining amplía el contexto a 32.768 tokens con batch global de 512 secuencias (16.777.216 tokens por iteración), learning rate de 7,5e-04 con decaimiento WSD (cosine) hasta 1,0e-05 y warmup de 100 iteraciones, durante 3.126 iteraciones (52,4B tokens). La mezcla incluye `climbmix_long` (33,4%), `nemotron_stem_sft` (19,1%), `arxiv_papers` (15,3%), `nemotron_wiki_rewrite` (13,3%), `zyda_long` (9,4%), `ai_safety_and_adjacent` (4,4%), `stack_edu_long` (2,4%), `climbmix_ai_docs_long` (1,9%), `zyda_ai_docs_long` (0,5%) y `nemotron_wiki_rewrite_ai_docs` (0,4%). No se documenta RLHF ni DPO; el modelo es estrictamente base. Cada checkpoint completado se publica como revisión (14 de preentrenamiento y 2 de midtraining), con `main` apuntando al checkpoint final de midtraining (iteración 3.126, pérdida 1,3026).

## Capacidades

- Generación de texto por completion prompting: al no tener ajuste por instrucciones, funciona mejor con prompts de continuación que con formatos de chat.
- Modelado de lenguaje de propósito general: preentrenamiento sobre mezclas tipo ClimbMix, Zyda y Stack-Edu.
- Razonamiento y matemáticas: el midtraining incorpora `nemotron_stem_sft` (19,1%) y `arxiv_papers` (15,3%), orientados a contenido STEM.
- Código: presencia de `stack_edu` (5,0%) y `stack_edu_long` (2,4%) en las mezclas, aunque sin ajuste específico de instrucciones.
- Contexto largo: ventana de 32.768 tokens tras el annealing de midtraining.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés (`en`).
- Tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Estudio de ablación de filtrado de datos: comparar este brazo sin filtrar con los brazos filtrados del mismo estudio sobre el mismo currículo, midiendo diferencias en pérdida y comportamiento. Es el propósito declarado del modelo.
- Investigación sobre contaminación de datos: analizar cómo la presencia de literatura sobre esquemas de IA en el corpus afecta a las capacidades y sesgos del modelo final, dado que este brazo conserva esos documentos.
- Evaluación de arquitecturas híbridas Mamba2 + atención + MoE: servir como checkpoint de referencia para estudiar el comportamiento de esta familia arquitectónica a 31,6B parámetros.
- Generación de texto libre y experimentos de completion: usar el modelo con prompts de continuación para tareas de generación sin formato instruct, aprovechando su naturaleza base.
- Análisis de curvas de entrenamiento: explotar las 16 revisiones publicadas con pérdida registrada para estudiar dinámicas de preentrenamiento y midtraining a gran escala.
- Reproducibilidad de recetas de preentrenamiento: replicar o auditar la configuración de datos, learning rates y schedules documentados, incluyendo el tokenizer propio.
- Investigación sobre contexto largo: emplear la ventana de 32.768 tokens para tareas de modelado de documentos largos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de entrenamiento por revisión (por ejemplo, 1,8301 en la iteración final de preentrenamiento y 1,3026 en la final de midtraining), sin evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B × 2 bytes), más overhead de activaciones y caché KV; en la práctica requiere GPU de 80 GB o multi-GPU.
- Cuantización: no se documentan tipos de cuantización soportados; a falta de confirmación, la viabilidad en consumer GPU no está garantizada. En 8 bits los pesos rondarían 32 GB; en 4 bits, unos 16 GB, pero esto es una estimación teórica no validada por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; RTX 4090 (24 GB) solo sería viable con cuantización agresiva no documentada.
- Despliegue: no se especifican opciones (vLLM, llama.cpp, Ollama, TGI). Dado el formato safetensors y la arquitectura Nemotron-H, se requeriría un runtime con soporte para dicha arquitectura.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1010,5 GB por las múltiples revisiones; cargar una revisión concreta requiere descargar solo sus ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_unfiltered_base | ~31,6B | 32.768 | nvidia-open-model-license | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (A3B) | no disponible | nvidia-open-model-license | Hugging Face (modelo de referencia) |
| Otros brazos de Control Pretraining (Geodesic) | ~31,6B | 32.768 (midtraining) | nvidia-open-model-license | Hugging Face (colección del mismo autor) |

La comparación más directa es con el modelo Nemotron 3 Nano original de NVIDIA, del que este comparte arquitectura pero no pesos, y con los demás brazos del estudio de Geodesic (filtrado amplio, filtrado estrecho E2E, reintroducción de conocimiento y control de replay), que comparten currículo y difieren únicamente en el filtrado de datos. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde bien a formatos de chat ni a instrucciones directas; requiere completion prompting.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: al ser un modelo base sin alineamiento, no hay mitigación documentada de alucinaciones ni de contenido dañino.
- Sesgos: el brazo "sin filtrar" conserva deliberadamente literatura sobre esquemas de IA y otros documentos que los brazos filtrados eliminan; esto puede introducir sesgos o comportamientos no deseados por diseño experimental.
- Licencia: `nvidia-open-model-license` (etiquetada como "other"); es necesario revisar sus términos antes de cualquier uso comercial, especialmente al derivar de una arquitectura NVIDIA sin pesos NVIDIA.
- Repositorio de 1010,5 GB: el almacenamiento y la descarga de revisiones concretas requieren planificación.
- Sin datos de benchmarks, cuantización validada ni soporte de despliegue documentado: no es un modelo listo para producción.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Modelo base de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Dataset del estudio: https://huggingface.co/geodesic-research/control-pretraining-datasets
- Repositorio de control citado en la model card: `geodesic-research/control-pretraining-30b-baseline-base` (referencia textual, sin URL verificada)
- Runs de W&B: `control_pretrain_30b_baseline_pretrain` y `control_pretrain_30b_baseline_midtrain` (referencias textuales, sin URL verificada)
