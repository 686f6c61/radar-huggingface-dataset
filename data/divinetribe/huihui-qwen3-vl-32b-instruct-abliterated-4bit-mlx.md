# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen3-VL de 32B, en su variante "abliterated" (con la direccion de rechazo suprimida) y ajustada para inferencia local en Apple Silicon. Lo publica el usuario divinetribe a partir del checkpoint BF16 de huihui-ai, que a su vez deriva del Qwen3-VL-32B-Instruct de Alibaba. El modelo acepta texto e imagenes como entrada y produce texto, con una ventana de contexto de 262 000 tokens (256 000 nativos segun el modelo original).

Su relevancia practica esta en que permite ejecutar un modelo vision-lenguaje de 32B completamente en local sobre un Mac con 32 GB de memoria unificada o mas, sin depender de APIs en la nube. La cuantizacion 4-bit affine con group size 64 reduce el peso en disco a unos 17 GB (19,6 GB de repositorio), lo que lo hace viable en equipos de consumo. La abliteracion elimina los mecanismos de rechazo del modelo original, algo relevante para investigacion de seguridad, pruebas de moderacion de contenido y flujos de OCR de documentos sensibles donde la censura del modelo introduce ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 32B (dense, segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262 000 tokens (256 000 nativos, segun Qwen3-VL upstream) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer denso multimodal de la familia Qwen3-VL de Alibaba, disenado para entrada de texto e imagen (single-image, multi-image y video por ingestion de frames) con salida de texto. Una innovacion destacable de Qwen3-VL es que sustituye T-RoPE por marcas de tiempo textuales explicitas para la comprension de video. La ventana de contexto de 256 000 tokens nativos es la misma que la de la serie Qwen3 solo-texto.

Sobre ese checkpoint, huihui-ai aplica abliteration, es decir, proyeccion de la direccion de rechazo siguiendo el metodo de Arditi et al. (2024, arXiv:2406.11717), para suprimir los comportamientos de negativa ante consultas benignas pero sensibles. Posteriormente divinetribe convierte el checkpoint BF16 a 4-bit MLX usando mlx-vlm 0.4.4. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Comprension de imagen individual, multiples imagenes (comparacion de diagramas, resumen de capturas de pantalla) y video mediante ingestion por frames.
- OCR y extraccion de texto de documentos e imagenes.
- Conversacion multi-turno con contexto largo (hasta 262 000 tokens).
- Inferencia local en Apple Silicon sin conexion a la nube ni claves de API.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con formato de mensajes de vision.
- Comportamiento sin rechazos ante consultas benignas pero sensibles, gracias a la abliteration.
- No se especifica soporte de tool calling, function calling, modo thinking ni agentes en la informacion disponible.

## Casos de uso

- Preguntas y respuestas visuales en local: el modelo responde sobre una imagen sin enviar datos a la nube, gracias a la inferencia MLX en un Mac de 32 GB o mas. Adecuado cuando la confidencialidad de la imagen es critica.
- Revision de documentos con OCR sensible: procesar NDA, historiales medicos o declaraciones selladas localmente evita que el contenido del documento quede registrado en APIs de vision en la nube.
- Comparacion de multiples imagenes: contrastar dos diagramas o resumir un volcado de capturas de pantalla aprovechando la entrada multi-imagen y el contexto de 262 000 tokens.
- Comprension de video por frames: analizar grabaciones mediante ingestion de frames con marcas de tiempo textuales, sin salir del equipo local.
- Investigacion de seguridad y pruebas de moderacion: la abliteration permite interrogar al modelo sobre contenido sensible sin que los rechazos automaticos interfieran en la evaluacion de la robustez de sistemas de moderacion.
- Asistente de escritorio integrado en flujos de desarrollo: el servidor local compatible con OpenAI permite conectar herramientas tipo Claude Code u otras aplicaciones que hablen el formato de chat completions con vision.
- Analisis de imagenes en entornos sin red: despliegue en portatiles MacBook en escenarios air-gapped donde no hay acceso a internet ni a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 17 GB en disco para los pesos 4-bit; el autor indica que funciona comodamente en un Mac de 32 GB y con mayor fluidez en 64 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (MacBook Pro, Mac Studio). No esta pensado para GPU NVIDIA, al ser formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 32 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python y CLI), servidor local `mlx_vlm.server` compatible con OpenAI; no aplica vLLM, llama.cpp, Ollama ni TGI por ser formato MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | texto + imagen | ~17 GB | 262 000 tokens | Apache 2.0 | MLX, Apple Silicon |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated | texto + imagen | BF16 (sin cuantizar) | 262 000 tokens | Apache 2.0 | safetensors |
| Qwen3-VL-32B-Instruct (upstream, sin abliterar) | texto + imagen | segun cuantizacion | 256 000 tokens nativos | Apache 2.0 | safetensors y builds MLX de lmstudio-community / mlx-community |
| gemma-4-31b-it-abliterated-4bit-mlx (mismo autor) | solo texto | ~17 GB | no disponible | no disponible | MLX, Apple Silicon |

El modelo se distingue de las builds MLX de Qwen3-VL de lmstudio-community y mlx-community (que cubren de 3 a 8 bits) por incluir la abliteration; el autor afirma que es la primera cuantizacion MLX de un Qwen3-VL abliterado.

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo: el modelo puede responder a solicitudes que el Qwen3-VL original rechazaria. No es una mejora general de capacidades y el uso responsable es responsabilidad del desplegador.
- Riesgo de alucinacion en tareas de OCR y descripcion de imagenes, comun en modelos vision-lenguaje; conviene validar salidas en produccion.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 heredada del Qwen3-VL-32B-Instruct, con obligaciones de atribucion y aviso de cambios.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales sin reconvertir el formato.
- Requiere al menos 32 GB de memoria unificada; en equipos de 16 GB no es viable.
- El recuento de parametros de 32B procede de la nomenclatura del modelo base y no esta verificado por la plataforma.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en pipelines que lo requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base (abliterated BF16): https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion huihui-ai: https://huggingface.co/huihui-ai
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- AirGap AI: https://nicedreamzwholesale.com/airgap/
