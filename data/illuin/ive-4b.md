# illuin/IVE-4B

## Resumen

IVE-4B es un modelo de decisión tipado desarrollado por Illuin Technology. A diferencia de un modelo generativo al uso, no produce texto: recibe un estado (texto, JSON y, opcionalmente, imágenes) junto con una o varias preguntas de tipo test con opciones nombradas o de tipo sí/no, y devuelve una probabilidad calibrada para cada opción en un único forward pass, sin generación autoregresiva. Se presenta como el "handyman" de los pipelines documentales: un componente que enruta, clasifica y puntúa dentro de sistemas más grandes.

El modelo deriva por fine-tuning de Qwen/Qwen3.5-4B (revisión 851bf6e) y cuenta con 4.539.265.536 parámetros totales en pesos safetensors, con un repositorio de 9,1 GB. Utiliza la arquitectura híbrida del modelo base, que incluye capas Gated DeltaNet (atención lineal) que requieren la librería flash-linear-attention para funcionar a velocidad razonable. El formato de petición y respuesta sigue el protocolo `/v1/systemone` del Decision Index.

Su relevancia actual radica en dos factores. En primer lugar, encabeza el ranking de tareas privadas de dominios nuevos del Decision Index entre 166 modelos de hasta 5B, lo que indica capacidad de generalización a tareas que nadie ha podido entrenar. En segundo lugar, ofrece una calibración excelente (1,6 % de error esperado de calibración, el tercero más bajo del ranking), condición indispensable para usar sus probabilidades como señal operativa en producción. Además, procesa documentos directamente desde los píxeles, sin paso de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (atención lineal), derivado de Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta ~27.000 tokens en las entradas más largas documentadas |
| Tipos de cuantizacion | no disponible (los pesos publicados son bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch, con custom-code) |

## Arquitectura y entrenamiento

IVE-4B parte de Qwen/Qwen3.5-4B, un transformer híbrido que combina capas de atención estándar con capas Gated DeltaNet de atención lineal; estas últimas ejecutan una implementación en PyTorch mucho más lenta si no está instalada flash-linear-attention 0.5.2. Sobre esa base se aplica un fine-tuning orientado a una tarea de clasificación tipada: el modelo recibe un estado y una o varias preguntas con opciones con nombre (`choice`) o binarias (`noul`), y emite una distribución de probabilidad sobre las opciones en un único pase hacia delante. No hay decodificación de texto ni cadena de razonamiento explícita.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí documenta el resultado del proceso: un error de calibración esperado (ECE) del 1,6 %, lo que implica que las probabilidades emitidas pueden tratarse como frecuencias fiables en umbrales operativos. También se publica una versión destilada más pequeña, Ivonnet-0.8B, derivada de este modelo. La innovación destacable no está en el entrenamiento sino en la interfaz: convertir un LLM en un motor de decisión con salida probabilística calibrada, multimodal (imágenes de páginas, gráficos, capturas y fotos) y con latencia de un solo pase.

## Capacidades

- Clasificación y enrutamiento tipado: devuelve probabilidad por opción en preguntas de elección múltiple con opciones nombradas y criterios descriptivos.
- Preguntas binarias sí/no (`noul`) con probabilidad calibrada, aptas para umbrales de decisión.
- Procesamiento multimodal de documentos desde los píxeles: páginas, gráficos, capturas de pantalla y fotografías, sin paso de OCR.
- Entrada de estado en texto plano o JSON, con soporte de imágenes como rutas, bytes, objetos PIL o data URLs.
- Múltiples preguntas por petición, resueltas en un único forward pass.
- Reranking de recuperación documental: puntuar cada página candidata según la probabilidad de responder a la consulta.
- Capacidad multilingüe: no disponible en la información proporcionada (los benchmarks de visión incluyen dominios en inglés y francés, pero no se declara una lista de idiomas).
- Sin tool calling ni razonamiento multi-paso generativo: no es un modelo de agente conversacional.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket como estado y una pregunta `choice` con los equipos disponibles (facturación, soporte técnico, ventas); la probabilidad más alta determina la asignación y el margen entre las dos primeras sirve como señal de confianza para escalar a revisión humana.
- Triaje documental en pipelines de ingestión: clasificar cada documento entrante por tipo, departamento o urgencia con preguntas tipadas, aprovechando que un solo forward pass resuelve varias preguntas a la vez y evita el coste de generación de texto.
- Reranking en búsqueda documental visual: para cada página devuelta por un retriever de primera etapa, formular una pregunta `noul` del tipo "¿se puede responder a esta consulta con esta página?" y ordenar por la probabilidad de "sí"; la model card lo evalúa sobre ViDoRe V3 con resultados por debajo de todos los retrievers de primera etapa comparados.
- Extracción de decisiones a partir de capturas y formularios: procesar screenshots o fotos de documentos sin OCR y responder preguntas binarias sobre su contenido (por ejemplo, si un formulario está firmado o si una factura supera un umbral).
- Moderación y filtrado con umbral calibrado: usar el ECE del 1,6 % para fijar cortes operativos (por ejemplo, derivar a revisión todo lo que caiga entre 0,3 y 0,7) en lugar de depender de puntuaciones sin calibrar.
- Automatización de back-office con estado JSON: introducir un registro estructurado como estado y lanzar preguntas de negocio (¿requiere aprobación?, ¿es duplicado?, ¿qué categoría de gasto?) para poblar campos de un sistema de gestión.
- Serving de baja latencia: desplegar con el servidor incluido (`python -m decision_model.server`) que expone `POST /v1/systemone` y `POST /v1/decisions`, con alrededor de 50 ms por pregunta de texto en una GPU.

## Benchmarks y rendimiento

Resultados publicados en el Decision Index 0.4.1 (índice que solo computa tareas privadas; fecha de datos 21 de noviembre de 2026):

| Decision Index 0.4.1 | IVE-4B | pplx-decider-flash-v1.3 | pplx-decider-flash-v1.2 | d3-mini |
|---|---:|---:|---:|---:|
| Texto, benchmarks públicos | 58.5 | **63.4** | 60.1 | 54.9 |
| Texto, privado, mismas habilidades | 53.5 | **59.2** | 56.2 | 51.9 |
| Texto, privado, dominios nuevos | **40.3** | 38.0 | 40.0 | 36.5 |
| Índice de texto | 52.8 | **55.1** | 54.3 | 50.0 |
| Visión, benchmarks públicos | 72.1 | 71.5 | **72.6** | 67.7 |
| Visión, benchmarks privados | 59.0 | 58.9 | **59.5** | 58.7 |
| Índice de visión | 65.5 | 65.2 | **66.0** | 63.2 |
| Error de calibración (ECE) | **1.6 %** | 7.2 % | 5.2 % | 5.6 % |

Posiciones entre 166 modelos de hasta 5B: #1 en tareas privadas de dominios nuevos, #31 en benchmarks públicos, #24 en tareas privadas de mismas habilidades y #12 en el índice de texto. En visión ocupa el puesto #6 de 35 modelos. Las imágenes se limitan a 1,6 MP para todos los modelos evaluados.

## Requisitos de hardware

- Los pesos en bf16 ocupan aproximadamente 9 GB de memoria de GPU; las entradas más largas (hasta ~27.000 tokens) necesitan más.
- GPU recomendadas: una GPU con al menos 16 GB de VRAM para bf16 en entradas cortas; A100, H100 o L40S para cargas concurrentes y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080, RTX 3090); en tarjetas de 12 GB no está documentado y probablemente requiera cuantización, no publicada.
- Despliegue: servidor propio incluido en el paquete (`decision_model.server`, endpoints `/v1/systemone` y `/v1/decisions`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, coherente con que el modelo no genera texto.
- Dependencias: Python ≥ 3.10, PyTorch con CUDA, transformers >=5.7,<6 (probado con 5.7.0, 5.13.1 y 5.22.1) y flash-linear-attention 0.5.2; sin esta última, las capas Gated DeltaNet usan un fallback de PyTorch mucho más lento.
- Latencia: aproximadamente 50 ms por pregunta de texto en una GPU (dato del autor); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice texto | Índice visión | ECE | Licencia |
|---|---|---|---|---|---|---|
| IVE-4B | 4,54 B | ~27k tokens | 52.8 | 65.5 | 1.6 % | Apache 2.0 |
| pplx-decider-flash-v1.3 | no disponible | no disponible | 55.1 | 65.2 | 7.2 % | no disponible |
| pplx-decider-flash-v1.2 | no disponible | no disponible | 54.3 | 66.0 | 5.2 % | no disponible |
| d3-mini | no disponible | no disponible | 50.0 | 63.2 | 5.6 % | no disponible |
| Ivonnet-0.8B (destilado de IVE-4B) | 0,8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

IVE-4B no gana en los índices agregados de texto y visión frente a pplx-decider-flash, pero lidera en tareas privadas de dominios nuevos y en calibración, que son los dos criterios más relevantes para integrarlo como componente de decisión en producción. Los datos de parámetros, contexto y licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no mantiene conversaciones y no soporta tool calling ni razonamiento multi-paso; usarlo fuera de su interfaz de decisión tipada no es viable.
- Los sesgos no están documentados en la model card; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, que tampoco se detallan.
- Riesgo de alucinación acotado por diseño (no genera texto), pero las probabilidades pueden ser erróneas ante estados ambiguos, preguntas mal formuladas o criterios de opciones poco discriminativos.
- Idiomas soportados no declarados: no hay garantía documentada de rendimiento fuera de los dominios evaluados (inglés y francés en los benchmarks de visión).
- La ventana de contexto práctica ronda los 27.000 tokens; entradas más largas requieren más memoria y no están documentadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de código personalizado (`custom-code`) y de flash-linear-attention 0.5.2, lo que añade requisitos de despliegue y versiones fijas de transformers.
- El ranking del Decision Index se basa en tareas privadas evaluadas por terceros con fecha de 21 de noviembre de 2026; los resultados pueden no reproducirse en dominios distintos de los cubiertos.
- Sin cuantizaciones publicadas, el despliegue en GPUs de menos de 16 GB no está soportado de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illuin/IVE-4B
- Blog de lanzamiento: https://huggingface.co/blog/QuentinJG/ive-release
- Modelo destilado Ivonnet-0.8B: https://huggingface.co/illuin/Ivonnet-0.8B
- Leaderboard Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Resultados públicos completos: https://huggingface.co/datasets/illuin/IVE-4B-decision-index
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
