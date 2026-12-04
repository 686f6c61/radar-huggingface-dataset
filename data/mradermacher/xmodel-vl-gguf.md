# mradermacher/xmodel-vl-GGUF

## Resumen

xmodel-vl es un modelo multimodal de visión y vídeo desarrollado originalmente por el usuario heitong y publicado en Hugging Face. Esta ficha concreta corresponde a la versión cuantizada en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está especializado en comprensión de vídeo, segmentación temporal de acciones y análisis de contenido egocéntrico (grabado en primera persona), capacidades poco habituales en modelos de su tamaño.

Con aproximadamente 26.900 millones de parámetros en precisión completa, el modelo parte de una arquitectura transformer multimodal con un adaptador visual (mmproj) que procesa tanto imágenes como secuencias de vídeo. Su entrenamiento incluye ajuste fino con LoRA y optimización mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que se ha popularizado para mejorar el razonamiento en modelos recientes. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que lo hace desplegable en GPUs de consumo de gama alta como la RTX 4090 (24 GB) usando cuantizaciones Q4 o Q5. Está orientado a idiomas chino e inglés, y su enfoque en vídeo egocéntrico lo posiciona para aplicaciones de robótica, análisis deportivo y asistencia en primera persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con adaptador visual mmproj |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 189,4 GB |
| Modelo base | heitong/xmodel-vl |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

El modelo base heitong/xmodel-vl es un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar imágenes y vídeo. La presencia de un archivo mmproj separado en las cuantizaciones GGUF confirma que la torre visual se distribuye como componente independiente, un patrón habitual en modelos vision-lenguaje empaquetados para llama.cpp. La model card etiqueta el modelo con `lora` y `grpo`, lo que indica que el entrenamiento incluyó ajuste fino mediante LoRA y optimización con GRPO, una variante de aprendizaje por refuerzo que compara grupos de respuestas para mejorar la calidad del razonamiento sin necesidad de un modelo de recompensa separado.

El modelo está especializado en tres tareas declaradas: comprensión de vídeo (`video-understanding`), segmentación temporal de acciones (`temporal-action-segmentation`) y contenido egocéntrico (`egocentric`). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del pipeline de RLHF/DPO más allá de la mención a GRPO. La cuantización realizada por mradermacher es de tipo estático (sin imatrix), según se indica en la model card.

## Capacidades

- Comprensión de vídeo: procesamiento de secuencias de vídeo para responder preguntas sobre su contenido, acciones y eventos.
- Segmentación temporal de acciones: identificación de los intervalos de tiempo en los que ocurren acciones concretas dentro de un vídeo.
- Análisis de vídeo egocéntrico: interpretación de grabaciones en primera persona, útiles en robótica, deportes y asistencia personal.
- Comprensión de imágenes: el adaptador mmproj permite el procesamiento de imágenes estáticas además de vídeo.
- Conversación multimodal multi-turno: la etiqueta `conversational` indica soporte para diálogo con entradas visuales.
- Capacidades multilingües limitadas a chino e inglés.
- No se ha confirmado soporte de tool calling, function calling ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Análisis de vídeo egocéntrico en robótica: el modelo puede procesar grabaciones en primera persona de un robot o operario para identificar acciones realizadas y segmentarlas temporalmente, lo que permite generar datasets de entrenamiento o supervisar procedimientos industriales.
- Segmentación de acciones en vídeo deportivo: a partir de un partido o entrenamiento, el modelo puede localizar los intervalos temporales correspondientes a acciones como saques, saltos o sprints, facilitando el etiquetado automático de clips para análisis táctico.
- Asistencia en primera persona para accesibilidad: con gafas inteligentes o cámaras corporales, el modelo puede describir en chino o inglés lo que ocurre en el campo de visión del usuario y responder preguntas sobre acciones recientes.
- Moderación y análisis de contenido audiovisual: integrado en un pipeline con llama.cpp, el modelo puede revisar vídeos subidos por usuarios y detectar secuencias de acciones relevantes para políticas de contenido.
- Documentación automática de procedimientos: en entornos de fabricación o mantenimiento, el modelo analiza vídeos de operarios y genera descripciones paso a paso de las acciones realizadas, útiles para manuales y formación.
- Investigación en visión por computador: como modelo de referencia para experimentos de segmentación temporal de acciones y comprensión egocéntrica, con la ventaja de poder ejecutarse en GPUs de consumo mediante cuantización Q4_K_M (16,8 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): Q2_K ~11,2 GB; Q3_K_M ~13,6 GB; IQ4_XS ~15,5 GB; Q4_K_M ~16,8 GB; Q5_K_M ~19,4 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Hay que sumar el adaptador visual (mmproj-Q8_0 ~0,7 GB o mmproj-f16 ~1,0 GB) y el espacio para el contexto KV cache.
- GPU recomendadas: A100 40/80 GB y H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con margen ajustado; RTX 3090 (24 GB) para Q4_K_S o IQ4_XS.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) para GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xmodel-vl (esta ficha) | ~26,9 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en video y egocentricidad; solo zh/en |
| Qwen2.5-VL-32B | ~32 B | 128k (segun version) | Apache 2.0 | safetensors, GGUF | Vision-lenguaje generalista, multilingue amplio |
| InternVL2.5-26B | ~26 B | 32k+ | MIT (segun version) | safetensors, GGUF | Vision-lenguaje generalista con buen rendimiento en video |
| LLaVA-OneVision-7B/72B | 7 B / 72 B | 32k | Apache 2.0 | safetensors, GGUF | Referencia en instruccion visual; el de 7B es mucho mas ligero |

Nota: los datos de los modelos comparativos provienen de conocimiento general y pueden variar segun la version concreta; no se dispone de benchmarks del modelo de esta ficha para una comparacion cuantitativa.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en descripciones de vídeos ambiguos o de baja calidad.
- No se han publicado benchmarks que permitan validar el rendimiento real frente a modelos competidores; conviene evaluar en el caso de uso concreto antes de producción.
- Las cuantizaciones estáticas de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas de percepción visual fina.
- La segmentación temporal de acciones puede ser imprecisa en vídeos largos o con acciones solapadas; no se dispone de información sobre la ventana temporal máxima soportada.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de heitong/xmodel-vl.
- El tamaño del repo (189,4 GB) implica descargas parciales; hay que seleccionar únicamente el archivo de cuantización y el mmproj necesarios.
- No se ha confirmado soporte de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/xmodel-vl-GGUF
- Modelo base: https://huggingface.co/heitong/xmodel-vl
- Página de descargas del cuantizador: https://hf.tst.eu/model#xmodel-vl-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
