# AutomatosX/AX-DeepSeek-OCR-2-MLX-AXQ-MXFP8

## Resumen

AX-DeepSeek-OCR-2-MLX-AXQ-MXFP8 es un empaquetado cuantizado del modelo DeepSeek-OCR-2 de DeepSeek AI, preparado por AutomatosX para su uso con MLX, el framework de Apple para ejecutar modelos de aprendizaje automatico en silicio de la compania. El modelo original es un sistema multimodal de tipo imagen-a-texto especializado en reconocimiento optico de caracteres (OCR) y comprension de documentos, y esta version lo adapta al ecosistema MLX-VLM mediante la herramienta AXQuant, que aplica un formato fisico MXFP8 (grupo 32) a los expertos de lenguaje, atencion, MLP y embeddings, mientras preserva en BF16 las torres de vision, las normas, los routers MoE y la cabeza del modelo de lenguaje.

El paquete declara 3.389.119.360 parametros totales y un peso medio medido de 9,67 bits por peso (BPW), con un tamano de repositorio de 4,1 GB. Se distribuye bajo licencia Apache 2.0, heredada del modelo base, y esta pensado para desarrollo y pruebas en entornos Apple, no como una version certificada de produccion. La model card es explicita al respecto: se trata de evidencia de desarrollo, no de un certificado de calidad, y no se reclama exactitud OCR ni puntuaciones en benchmarks de documentos.

La relevancia de esta ficha radica en que muestra el estado actual de la cuantizacion de modelos multimodales para MLX: un pipeline que combina conversion desde BF16, repackaging fisico a MXFP8 y auditoria de formato en tiempo de ejecucion, con advertencias claras sobre lo que el pack no garantiza. Es util para desarrolladores que quieran evaluar el modelo base en hardware Apple con un consumo de memoria reducido, pero debe tratarse con cautela por su caracter de desarrollo y por el aviso de reconstruccion futura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje) con arquitectura DeepSeek-OCR-2; incluye torres de vision SAM y Qwen2, proyector y componentes MoE |
| Parametros totales | 3.389.119.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (grupo 32) en expertos de lenguaje, atencion, MLP y embeddings; BF16 en torres de vision, normas, routers MoE y LM head; peso medio 9,67 BPW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para MLX) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-OCR-2 es un sistema multimodal de imagen-a-texto que combina torres de vision con un modelo de lenguaje. En esta version cuantizada, la model card especifica que las torres de vision corresponden a SAM y a un encoder Qwen2, junto con un proyector, todos ellos preservados en BF16. Los componentes de lenguaje (expertos, atencion, MLP y embeddings) se han convertido a MXFP8 con grupo 32, lo que reduce el peso medio a 9,67 BPW. La presencia de routers MoE en la descripcion sugiere una arquitectura de mezcla de expertos en la parte de lenguaje, aunque no se detalla el numero de expertos ni los parametros activos.

El proceso de cuantizacion se realizo con AXQuant 1.9.0, usando el modo `plan-manual` y `convert --q-mode mxfp8` con la opcion `--allow-unmeasured`. La conversion partio del checkpoint `mlx-community/DeepSeek-OCR-2-bf16` y se valido con una prueba de carga en MLX-VLM que carga 685 modulos. La model card aclara que MXFP8 es un modo de repackaging fisico, no un metodo de planificacion medido, y que no se ha anadido ningun tensor ni declaracion de n-gram. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (image-text-to-text), orientada a OCR y comprension de documentos.
- Reconocimiento optico de caracteres sobre imagenes, con soporte para conversaciones multi-turno segun el pipeline declarado (`conversational`).
- Procesamiento multimodal: integra torres de vision SAM y Qwen2 con el modelo de lenguaje.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision confirmada; modo thinking y audio no disponibles.

## Casos de uso

- Digitalizacion de documentos escaneados en macOS: el modelo puede procesar imagenes de facturas, formularios o paginas escaneadas y devolver texto estructurado, aprovechando el empaquetado MLX para ejecutarse localmente en equipos Apple.
- Extraccion de datos de recibos y tickets: al ser un modelo de imagen-a-texto, permite convertir capturas de tickets en campos estructurados para su volcado en bases de datos, con la ventaja de no requerir conexion a servicios en la nube.
- Procesamiento por lotes de archivos PDF convertidos a imagen: integrable en scripts de automatizacion en Python con MLX-VLM para recorrer directorios y extraer texto de cada pagina.
- Prototipado de asistentes documentales en local: el caracter conversacional del pipeline permite construir demos que respondan preguntas sobre el contenido de una imagen de documento.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de MXFP8 frente a BF16 en tareas de OCR sobre hardware Apple, dado que el pack incluye auditoria de formato y enlaces al checkpoint BF16 de referencia.
- Pruebas de integracion en pipelines de desarrollo: adecuado para validar la carga del modelo con MLX-VLM (685 modulos) antes de comprometerse con una version certificada, aunque no debe usarse como base de produccion sin validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama exactitud OCR ni puntuaciones en benchmarks de documentos ("OCR accuracy / document-bench scores: Not claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB, por lo que se puede estimar un consumo de memoria en torno a 4-5 GB para los pesos, mas el overhead de activaciones y del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA A100 o H100.
- Compatibilidad con GPU de consumo: si, en equipos Apple con memoria unificada suficiente (se recomienda al menos 8 GB para margen).
- Opciones de despliegue: MLX y MLX-VLM; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-DeepSeek-OCR-2-MLX-AXQ-MXFP8 | 3.389.119.360 | no disponible | safetensors MLX (MXFP8/BF16) | Apache 2.0 | Hugging Face (desarrollo) |
| deepseek-ai/DeepSeek-OCR-2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| mlx-community/DeepSeek-OCR-2-bf16 | no disponible | no disponible | safetensors MLX (BF16) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El pack se declara como evidencia de desarrollo, no como certificado de calidad; la model card lo califica explicitamente como "development evidence, not a quality certificate".
- Existe un aviso de reconstruccion (2026-11-25): el paquete sera reconstruido con una version mejorada de AXQuant y reemplazado como nueva revision; los archivos actuales quedan en el historial, por lo que conviene fijar un commit si se depende de ellos.
- No se reclama exactitud OCR ni puntuaciones en benchmarks de documentos.
- No se ha validado la optimizacion de vision: las torres SAM y Qwen2 y el proyector se preservan en BF16 sin optimizacion.
- La auditoria de formato en tiempo de ejecucion no otorga un perfil de runtime oMLX/MTPLX ni garantiza una carga o generacion exitosa.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un pack de desarrollo sin certificacion, se recomienda validar el comportamiento en el caso de uso concreto antes de desplegarlo en produccion.
- El modelo esta empaquetado para MLX, por lo que no es directamente utilizable en entornos CUDA o en GPUs NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-DeepSeek-OCR-2-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Checkpoint BF16 de referencia: https://huggingface.co/mlx-community/DeepSeek-OCR-2-bf16
- Auditoria de runtime: runtime_audit.json (incluido en el repositorio)
