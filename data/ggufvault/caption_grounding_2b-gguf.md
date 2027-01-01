# ggufvault/caption_grounding_2B-GGUF

## Resumen

caption_grounding_2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal ostris/caption_grounding_2B, publicada por ggufvault. El modelo resuelve tareas de captioning (descripción de imágenes) y grounding (localización de objetos y conceptos concretos dentro de una imagen), dos capacidades que habitualmente requieren sistemas separados. Se distribuye como repositorio listo para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con los cuantizados Q8_0, Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp.

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, con un total de 2,27 mil millones de parámetros declarados en la model card (1.942.653.248 según los metadatos del Hub). El modelo base pertenece a la línea de Qwen/Qwen3.5-2B, por lo que hereda el formato de chat ChatML y la plantilla Jinja2 con soporte de imágenes y vídeo, además de grounding y detección de objetos como tareas etiquetadas. Su relevancia actual reside en que permite desplegar un pipeline de visión-lenguaje de 2B parámetros en hardware de consumo con cuantización K-Quant de 4 a 8 bits, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal: LLM + vision tower) |
| Parametros totales | 2,27B (declarados en model card); 1.942.653.248 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo ggufvault/caption_grounding_2B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

Otros datos relevantes: el repositorio ocupa 5,1 GB; incluye fichero mmproj para el proyector de visión; la plantilla de chat embebida en el GGUF tiene 7.755 caracteres y es compatible con `--jinja`; los tokens de parada EOS son `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, que combina un decodificador de lenguaje con una torre de visión y un proyector multimodal (mmproj) que proyecta las características visuales al espacio del LLM. La plantilla de chat define los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` para imágenes, y su equivalente `<|video_pad|>` para vídeo, lo que indica soporte tanto de entradas de imagen como de vídeo. El checkpoint base (ostris/caption_grounding_2B) deriva de Qwen/Qwen3.5-2B, de donde hereda el tokenizador ChatML y la arquitectura del decodificador.

La información de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Los datos de calibración publicados corresponden únicamente al proceso de cuantización: ggufvault utilizó el corpus bartowski_v6, un conjunto híbrido de chat multiturno, tool calling, matemáticas con cadena de pensamiento y código, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La cuantización es estática K-Quant mediante llama.cpp, no iMatrix.

## Capacidades

- Image-text-to-text: generación de descripciones de imágenes (captioning) a partir de entradas visuales.
- Grounding: localización y asociación de conceptos u objetos concretos dentro de una imagen.
- Detección de objetos como tarea etiquetada en el modelo base.
- Conversación multiturno con formato ChatML y plantilla compatible con sistema, usuario y asistente.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Modo thinking-ready según la plantilla de chat (etiquetas think propias de la familia Qwen).
- Entrada multimodales en mensajes de usuario: imagen y vídeo (marcadores `image_pad` y `video_pad`); no permitido en mensajes de sistema.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Generación automática de pies de foto y metadatos en bibliotecas de imágenes: el modelo recibe la imagen y devuelve una descripción textual, que puede almacenarse como alt-text o etiquetas para búsqueda semántica en catálogos de e-commerce, archivos históricos o repositorios documentales.
- Anotación de datasets de visión por computador: el grounding permite asociar cada objeto detectado con una región o descripción, útil para generar etiquetas preliminares en pipelines de entrenamiento de modelos de detección antes de la revisión humana.
- Accesibilidad: descripción de imágenes en tiempo real en aplicaciones para personas con discapacidad visual, mediante integración en apps de escritorio o móviles que llamen a un servidor local con llama.cpp u Ollama, con el cuantizado Q4_K_M para minimizar recursos.
- Verificación visual en control de calidad industrial: el modelo puede describir y localizar componentes o defectos en fotografías de línea de producción; el fichero mmproj permite ejecutar la inferencia en una GPU de gama media en la propia planta, sin enviar imágenes a la nube.
- Asistente multimodal para herramientas de edición o gestión de archivos: con el soporte de tool calling, el modelo puede decidir llamar a funciones para renombrar, etiquetar o mover ficheros según lo que describa en la imagen, integrándose en LM Studio u Open WebUI.
- Enriquecimiento de base de datos de vídeo: la plantilla soporta marcadores de vídeo, de modo que el modelo puede describir fotogramas o clips cortos en pipelines de indexación de contenido audiovisual.
- Prototipado de agentes visuales en investigación: con 2B parámetros y cuantización Q5_K_M, se puede ejecutar en una RTX 4090 o en un portátil con 8-12 GB de VRAM, lo que reduce la barrera para investigadores que necesitan iterar sobre prompts de grounding sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2,27B parámetros): aproximadamente 1,5-1,8 GB con Q4_K_M, 1,9-2,2 GB con Q5_K_M y 2,4-2,8 GB con Q6_K, más la memoria del proyector de visión y de la caché KV; la caché depende del contexto, dato no disponible.
- GPU recomendadas: RTX 4090 o RTX 3090 para holgura en lotes o contexto largo; GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 2070) suficientes para Q4_K_M o Q5_K_M en inferencia de una sola petición.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para cuantizados Q4/Q5; con 4 GB es posible Q4_K_M si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); el repositorio incluye mmproj para cargar la parte de visión en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-GGUF | 2,27B | no disponible | GGUF (Q8_0 a Q4_K_M) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| ostris/caption_grounding_2B (base) | 2,27B | no disponible | safetensors (transformers) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (línea base) | 2B | no disponible | safetensors | Apache 2.0 | Hugging Face |

Observación: la comparativa se limita al linaje declarado en la model card. No hay datos de rendimiento comparativo entre el modelo base y los cuantizados, ni con otras alternativas de captioning y grounding de tamaño similar, en la información disponible.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: como en cualquier modelo de captioning, puede describir objetos inexistentes o inventar localizaciones; no se publican métricas de fidelidad para respaldar su uso en tareas críticas sin verificación humana.
- Idiomas: los idiomas soportados figuran como no disponibles; la plantilla ChatML y la línea Qwen sugieren multilingüismo, pero no está confirmado para este checkpoint.
- La cuantización introduce pérdida de precisión frente al modelo base en safetensors; los benchmarks del base no se han publicado, por lo que el impacto cuantitativo de Q4_K_M frente a Q8_0 no está medido.
- El contexto máximo no está documentado, lo que impide planificar casos con muchas imágenes o conversaciones largas.
- Template Jinja2: requiere llama.cpp con `--jinja` (o un runtime compatible) para interpretar los marcadores de visión y tool calling; runtimes sin soporte de plantillas Jinja pueden no procesar correctamente las imágenes.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; debe verificarse también la licencia del modelo base ostris/caption_grounding_2B por si añade condiciones adicionales (la información disponible no las detalla).
- Los cuantizados IQ (iQuants) están en otro repositorio; quien necesite menor tamaño debe acudir a ggufvault/caption_grounding_2B-i1-GGUF.
- El modelo no admite imágenes en mensajes de sistema (la plantilla lanza una excepción).

## Enlaces

- https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- https://huggingface.co/ostris/caption_grounding_2B
- https://huggingface.co/Qwen/Qwen3.5-2B
- https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- https://huggingface.co/ggufvault
- https://github.com/ggml-org/llama.cpp
