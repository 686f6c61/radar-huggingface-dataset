# ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo multimodal Huihui-Qwen3.5-2B-abliterated, un derivado "abliterated" (sin las capas de rechazo eliminadas mediante la tecnica de abliteration) del Qwen3.5-2B de Alibaba. Lo publica el repositorio ggufvault, que se limita a convertir los pesos originales a cuantizaciones K-Quant estaticas (Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp, sin reentrenar el modelo. El resultado son ficheros listos para ejecutarse en entornos locales como Ollama, LM Studio, Jan o llama.cpp.

El modelo tiene 2,27 mil millones de parametros (1.942.653.248 segun los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, con soporte de entrada imagen-texto (pipeline image-text-to-text) mediante el proyector mmproj. La licencia es Apache 2.0 y el repositorio ocupa 5,1 GB, incluyendo los distintos niveles de cuantizacion.

Su relevancia radica en dos factores: por un lado, ofrece un modelo multimodal de ~2B ejecutable en hardware consumer; por otro, la variante abliterated elimina los mecanismos de rechazo del modelo original, lo que lo hace atractivo para investigacion sobre alineamiento y seguridad, pero tambien plantea riesgos importantes para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 2,27B (1.942.653.248 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen3.5 que procesa texto e imagenes (y potencialmente video, segun la plantilla Jinja con tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y `<|video_pad|>`). El modelo original Qwen3.5-2B fue entrenado por Alibaba; la variante Huihui aplica abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo, reduciendo la tendencia del modelo a negarse a responder.

La version GGUF no ha sido reentrenada: ggufvault realiza una conversion estatica K-Quant con llama.cpp usando el corpus de calibracion "bartowski_v6" (mezcla de Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca), orientado a preservar calidad en chat multi-turno, tool calling, razonamiento matematico y codigo. La plantilla de chat es ChatML con soporte de thinking (etiquetas think) y de tool calling en formato `<tool_call>` con parametros XML.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj.
- Procesamiento de video segun la plantilla (tokens `<|video_pad|>`), aunque no se detalla el soporte efectivo.
- Tool calling / function calling con formato `<tool_call>` y definicion de herramientas en XML.
- Modo de razonamiento "thinking" (etiquetas think) heredado de Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo y matematicas: el corpus de calibracion incluye codigo Python y GSM8K, lo que sugiere soporte, pero no hay benchmarks que lo confirmen.
- Variante abliterated: sin mecanismos de rechazo, lo que permite respuestas sin filtros de seguridad.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen3.5-2B original en tareas de rechazo, sesgo y contenido sensible.
- Asistente local multimodal en escritorio: con Q4_K_M (~1,4 GB) cabe en cualquier GPU consumer y permite describir imagenes, extraer texto de capturas o mantener conversaciones con contexto visual en entornos sin conexion.
- Automatizacion de soporte tecnico con imagenes: el modelo puede recibir capturas de error o fotos de producto y responder con diagnostico o pasos de resolucion, integrado en Ollama o LM Studio.
- Generacion de codigo asistida en IDE local: el soporte de tool calling y el corpus de calibracion con codigo Python lo hacen apto para autocompletado y explicacion de fragmentos en entornos de desarrollo sin acceso a la nube.
- Prototipado de agentes multi-paso: la plantilla ChatML con tool calling permite construir agentes que invocan funciones locales (ficheros, shell, APIs) en un bucle de razonamiento.
- Clasificacion y anotacion de imagenes en pipelines de datos: el modelo puede etiquetar imagenes con descripciones cortas o extraer informacion estructurada de documentos escaneados en un flujo batch.
- Chatbot de personaje sin restricciones: la variante abliterated se usa en proyectos de roleplay o ficcion interactiva donde se requiere evitar rechazos, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni proyector):
  - Q6_K: ~1,9 GB
  - Q5_K_M: ~1,6 GB
  - Q4_K_M: ~1,4 GB
  - El proyector mmproj anade aproximadamente 0,5-1 GB segun el modelo de vision.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. En CPU se puede ejecutar con llama.cpp, aunque la latencia sera mayor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-GGUF | 2,27B | no disponible | Si (imagen, video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (original) | ~2B | no disponible | Si (imagen) | Apache 2.0 | Hugging Face, safetensors |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2B | no disponible | Si (imagen) | Apache 2.0 | Hugging Face, safetensors |
| Gemma 3 4B (referencia) | 4B | 128K | Si (imagen) | Gemma Terms | Hugging Face, GGUF |

La comparativa directa con el Qwen3.5-2B original es la mas relevante: comparten arquitectura y tamano, pero el abliterated elimina los rechazos y el GGUF facilita el despliegue local. Frente a Gemma 3 4B, el modelo de Qwen es mas pequeno y tiene licencia Apache 2.0 mas permisiva, aunque no hay datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo original: puede generar contenido sensible, ofensivo o peligroso sin filtros, lo que desaconseja su uso en produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a modelos de ~2B: la precision factual y el razonamiento complejo son limitados frente a modelos de mayor tamano.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir un valor concreto.
- Los idiomas soportados no estan documentados; el modelo base Qwen3.5 es multilingue, pero no hay confirmacion en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir politicas de plataformas o normativas sectoriales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- El soporte de video aparece en la plantilla Jinja pero no se detalla su implementacion efectiva en llama.cpp.
- La cuantizacion Q4_K_M puede degradar la calidad en tareas de razonamiento y vision frente a Q6_K; se recomienda validar en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
