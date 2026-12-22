# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen3-VL-32B-Instruct, previamente sometido a un proceso de "abliteration" por parte de huihui-ai y convertido por el usuario divinetribe. Se trata de un modelo denso de 32.000 millones de parametros de la familia Qwen3-VL, capaz de procesar texto e imagenes (image-text-to-text) con una ventana de contexto de 262.000 tokens, disenado para ejecutarse en local sobre Apple Silicon.

El modelo combina dos modificaciones sobre el Qwen3-VL original de Alibaba: por un lado, la abliteration, que proyecta fuera la direccion de rechazo del modelo para reducir negativas ante consultas benignas pero sensibles; por otro, la cuantizacion 4-bit afin con group size 64 en MLX, que reduce el peso en disco a unos 17-19,6 GB para que quepa en Macs de 32 GB. Es relevante porque, segun el autor, se trata de la primera cuantizacion en formato MLX de un Qwen3-VL abliterated, cubriendo un nicho (vision-lenguaje sin censura, 100% on-device) que las builds de lmstudio-community y mlx-community no ofrecian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 32B (modelo denso; no MoE) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens (256K nativos segun Qwen3-VL upstream) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | Ingles (segun model card y metadatos) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-32B-Instruct) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 `huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated`, que a su vez deriva de Qwen3-VL-32B-Instruct de Alibaba Qwen. La arquitectura es la de Qwen3-VL: un transformer denso multimodal que acepta texto e imagenes (una o varias) y produce texto. Para video, el modelo ingiere frames individuales; segun la model card, Qwen3-VL sustituyo T-RoPE por timestamps textuales explicitos para el procesamiento de video.

Sobre el entrenamiento original de Qwen3-VL no se aportan en la informacion disponible datos de tokens, composicion del dataset ni si hubo RLHF o DPO. La modificacion de abliteration sigue el metodo de proyeccion de la direccion de rechazo descrito por Arditi et al. (2024, arXiv:2406.11717), aplicado por huihui-ai sobre el modelo Instruct. La conversion a MLX 4-bit la realizo divinetribe con `mlx-vlm` 0.4.4.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de texto e imagenes.
- Preguntas y respuestas visuales sobre una sola imagen (visual Q&A).
- Razonamiento multi-imagen: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Comprension de video mediante ingesta por frames con timestamps textuales.
- OCR y extraccion de texto de imagenes y documentos.
- Conversacion multi-turno con ventana de contexto de 262.000 tokens.
- Ejecucion local en Apple Silicon sin nube ni claves de API.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con formato de mensajes de vision.
- Modo "uncensored": la abliteration reduce los rechazos ante consultas benignas pero sensibles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Revision de documentos sensibles en local: el modelo permite hacer OCR y analisis de NDA, registros medicos o declaraciones selladas sin que el contenido salga del equipo, algo relevante en flujos de compliance donde una API de vision en la nube registraria el documento.
- Pruebas de moderacion de contenido: la abliteration reduce los rechazos ante entradas "edgy" pero benignas, lo que facilita evaluar clasificadores y flujos de moderacion sin que el propio modelo se niegue a procesar los casos de prueba.
- Investigacion en seguridad: analisis de imagenes y prompts que un modelo con salvaguardas estrictas rechazaria, con fines de red-teaming y estudio de robustez.
- Asistente visual on-device en Mac: preguntas sobre capturas, fotos o diagramas en un portatil de 32 GB o mas, sin latencia de red ni coste por token.
- Comparacion y resumen de multiples imagenes: por ejemplo, contrastar dos diagramas de arquitectura o resumir un volcado de capturas de pantalla, aprovechando la ventana de 262.000 tokens.
- Analisis de video por frames: extraccion de frames con timestamps y consultas sobre el contenido, util en revision de material grabado.
- Prototipado de pipelines multimodal en local: gracias al servidor OpenAI-compatible, se puede integrar en scripts existentes que esperan el formato de mensajes de vision de OpenAI sin cambiar de proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 17-19,6 GB en disco para los pesos 4-bit; el autor indica que "pide un Mac de 32 GB" y que va "agil en 64 GB o mas".
- GPU recomendadas: Apple Silicon (Mac con memoria unificada de 32 GB o superior). No es un formato pensado para GPU NVIDIA; para estas haria falta otra cuantizacion (GGUF, AWQ, etc.) del modelo base.
- Cabe en GPU consumer: si, en Macs de 32 GB o mas; no se documenta soporte para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: `mlx-vlm` (Python y CLI), `mlx_vlm.server` como servidor local compatible con OpenAI, y en general el ecosistema MLX/MLX-LM. No aplica vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que es "rapido" en 64 GB+.

## Comparativa con modelos similares

| Modelo | Modalidad | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | texto + imagen | ~17-19,6 GB | 262K | Apache 2.0 | Unica build MLX abliterated de Qwen3-VL segun el autor |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (BF16) | texto + imagen | no disponible (repo de referencia) | 262K | Apache 2.0 | Checkpoint fuente abliterated, sin cuantizar |
| Builds MLX de Qwen3-VL no abliterated (lmstudio-community, mlx-community) | texto + imagen | 3-bit a 8-bit | 262K | Apache 2.0 | Sin abliteration; cubren el rango de cuantizacion |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (mismo autor) | texto | ~75 GB | no disponible | no disponible | Solo texto; requiere 96 GB+ |
| gemma-4-31b-it-abliterated-4bit-mlx (mismo autor) | texto | ~17 GB | no disponible | no disponible | Solo texto; coding diario en 32 GB+ |
| Hermes-4-14B-abliterated-4bit-mlx (mismo autor) | texto | ~8 GB | no disponible | no disponible | Solo texto; 16 GB Macs |

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo; no es una mejora general de capacidades y puede aumentar la probabilidad de respuestas inapropiadas o de alucinacion en temas sensibles. El uso responsable recae en el usuario.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; conviene validar salidas en tareas de OCR o compliance.
- Idioma: los metadatos solo declaran ingles; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 heredada de Qwen3-VL-32B-Instruct; el uso comercial esta permitido con las obligaciones de la licencia, pero el usuario sigue sujeto a los terminos upstream.
- Formato exclusivo MLX: no es directamente ejecutable en GPU NVIDIA ni en el ecosistema llama.cpp/vLLM sin reconvertir a partir del modelo base.
- Requiere Apple Silicon con al menos 32 GB de memoria unificada; en 16 GB no cabe.
- La cuantizacion 4-bit puede degradar ligeramente la precision frente al BF16 original, especialmente en tareas de OCR fino o razonamiento visual complejo.
- No se documentan capacidades de tool calling ni de agentes; si el flujo las requiere, habria que evaluarlo empiricamente.
- El modelo se publica como cuantizacion de un tercero (huihui-ai) y no cuenta con validacion oficial de Alibaba Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- AirGap AI: https://nicedreamzwholesale.com/airgap/
