# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits del modelo vision-lenguaje Qwen3-VL-32B-Instruct, publicada por el usuario divinetribe en formato MLX para su ejecucion local en Apple Silicon. Parte del modelo abliterado de huihui-ai, que a su vez deriva del Qwen3-VL-32B-Instruct original de Alibaba Qwen. El resultado es un modelo multimodal (entrada de texto e imagen, salida de texto) de 33.357 millones de parametros, empaquetado en aproximadamente 19,6 GB, pensado para Macs con 32 GB de memoria unificada o mas.

El modelo resuelve el problema de ejecutar un VLM de 32B completamente en local en hardware de consumo Apple, sin dependencia de la nube ni de claves de API. La cuantizacion 4-bit afina con grupo de tamano 64 reduce el peso a unos 17 GB en disco, manteniendo una ventana de contexto de 262.144 tokens (256 K nativos de la familia Qwen3-VL). La abliteracion aplica proyeccion de la direccion de rechazo (Arditi et al., 2024) para suprimir las negativas del modelo ante consultas benignas pero sensibles.

Es relevante ahora porque, segun el autor, se trata de la primera cuantizacion en formato MLX de un Qwen3-VL abliterado; las builds MLX no abliteradas de mlx-community y lmstudio-community cubren de 3 a 8 bits pero ninguna incorpora abliteracion. El modelo esta orientado a investigacion de seguridad, moderacion de contenido, OCR de documentos sensibles y flujos de trabajo donde el contenido no debe salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 33.357.390.064 (33,36 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256 K nativos) |
| Tipos de cuantizacion | 4-bit afina, group size 64 (MLX) |
| Idiomas soportados | en (segun metadatos y model card) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-32B-Instruct) |
| Formato de pesos | MLX safetensors |
| Tamano del repositorio | 19,6 GB (pesos en disco ~17 GB) |
| Modalidades | texto + imagen de entrada, texto de salida |
| Libreria | mlx / mlx-vlm 0.4.4 |
| Modelo base | huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL en su variante densa de 32B, un transformer multimodal que procesa texto e imagenes y genera texto. Acepta imagenes individuales, multiples imagenes y video mediante ingesta fotograma a fotograma; Qwen3-VL sustituyo el T-RoPE por marcas de tiempo textuales explicitas para el manejo temporal del video. La ventana de contexto es de 256 K tokens nativos, ampliable a 262 K segun la model card.

Sobre el proceso de entrenamiento del modelo original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset ni si hubo RLHF o DPO). La innovacion tecnica documentada en esta ficha es la abliteracion de huihui-ai, que aplica una proyeccion sobre la direccion de rechazo siguiendo el metodo de Arditi et al. (2024) para eliminar las negativas del modelo ante consultas benignas pero sensibles. Posteriormente, divinetribe realizo la conversion a 4-bit MLX con mlx-vlm 0.4.4, aplicando cuantizacion afina con grupo de 64 sobre los pesos BF16 abliterados.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de texto e imagenes.
- Preguntas y respuestas visuales sobre una sola imagen.
- Razonamiento multi-imagen: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Comprension de video mediante ingesta fotograma a fotograma con marcas de tiempo textuales.
- OCR y extraccion de texto de documentos, incluidos documentos no convencionales.
- Conversacion multi-turno con contexto largo (hasta 262 K tokens).
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con formato de mensajes de vision.
- Ejecucion totalmente en local sin telemetria ni claves de API.
- Supresion de rechazos ante consultas benignas pero sensibles gracias a la abliteracion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el resto no disponible.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Preguntas y respuestas visuales en local: el modelo procesa una imagen y responde en lenguaje natural sin salida a la nube, adecuado para Macs de 32 GB o mas.
- Razonamiento multi-imagen: comparar dos diagramas o resumir un conjunto de capturas de pantalla, aprovechando la entrada de multiples imagenes y el contexto de 262 K tokens.
- Comprension de video: analizar video mediante ingesta fotograma a fotograma con marcas de tiempo textuales, util para resumen de contenido audiovisual.
- OCR de documentos sensibles: extraer texto de documentos donde una API de vision en la nube registraria el contenido, como NDA, historiales medicos o declaraciones selladas.
- Revision de documentos para flujos de cumplimiento: procesar material confidencial en local, alineado con el caso de uso AirGap AI citado por el autor.
- Investigacion de seguridad y pruebas de moderacion de contenido: la abliteracion evita que las capas de seguridad del modelo original generen ruido en pruebas con contenido limite pero benigno.
- Integracion en pipelines de desarrollo local: desplegar el servidor compatible con OpenAI en `localhost:8080` para conectar herramientas que consuman la API de chat con vision.
- Prototipado de asistentes multimodales en Apple Silicon: usar la CLI o mlx-vlm para iterar rapidamente sobre casos de vision sin coste de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 17 GB de pesos en disco; requiere un Mac con 32 GB de memoria unificada como minimo y funciona con fluidez en 64 GB o mas.
- GPU recomendadas: Apple Silicon (serie M) con 32 GB o mas de memoria unificada. No aplica a GPU NVIDIA o AMD, ya que el formato MLX es exclusivo de Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas; no es compatible con GPU discretas de consumo tipo RTX 4090 por el formato MLX.
- Opciones de despliegue: mlx-vlm (Python), CLI `python -m mlx_vlm.generate` y servidor local `python -m mlx_vlm.server` compatible con la API de OpenAI. vLLM, llama.cpp, Ollama y TGI no son aplicables al formato MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | 33,36 B | 262 K | texto + imagen | MLX 4-bit | Apache 2.0 | Abliterado, primera cuantizacion MLX de un Qwen3-VL abliterado |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated | 32 B (BF16) | 262 K | texto + imagen | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; ~224.000 descargas/30 dias segun el autor |
| Builds MLX de mlx-community / lmstudio-community (Qwen3-VL) | 32 B | 262 K | texto + imagen | MLX 3-8 bit | Apache 2.0 | Sin abliteracion |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31 B | no disponible | texto | MLX 4-bit | no disponible | Solo texto, ~17 GB, para Macs de 32 GB o mas |

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo del modelo; no es una mejora general de capacidades y puede aumentar la probabilidad de generar contenido inapropiado o inseguro. El autor recomienda uso responsable.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible; como todo VLM, puede describir incorrectamente el contenido de imagenes.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo BF16 original, especialmente en tareas de OCR fino o razonamiento visual complejo; no se aportan mediciones de la perdida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso queda sujeto a la licencia upstream de Qwen3-VL y a las obligaciones de atribucion correspondientes.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a CPU generica sin reconversion.
- El contexto de 262 K tokens puede exceder la memoria disponible en Macs de 32 GB al combinarse con imagenes de alta resolucion; no se documentan limites practicos.
- La model card incluye afirmaciones de marketing del autor (numero de descargas, estrellas en GitHub) que no constituyen evaluacion tecnica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- AirGap AI (caso de uso citado por el autor): https://nicedreamzwholesale.com/airgap/
