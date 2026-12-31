# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits con formato MLX del modelo multimodal Qwen3-VL-32B-Instruct en su variante "abliterated" de huihui-ai, publicada por el usuario divinetribe. Se trata de un modelo vision-lenguaje denso de 32.000 millones de parametros que acepta texto e imagenes como entrada y genera texto, disenado para ejecutarse localmente en equipos Apple Silicon (Mac con 32 GB de memoria unificada o mas) sin depender de la nube ni de claves de API.

El modelo resuelve dos necesidades concretas: por un lado, llevar un VLM de gama alta a inferencia local en Mac mediante cuantizacion de 4 bits (grupo de 64) usando el ecosistema MLX (`mlx-vlm` 0.4.4); por otro, ofrecer una version con la direccion de rechazo suprimida ("abliteration" mediante proyeccion de direccion de rechazo, Arditi et al., 2024), orientada a flujos de investigacion en seguridad, pruebas de moderacion de contenido y OCR de documentos sensibles donde el andamiaje de seguridad del modelo original introduce ruido. Hereda la ventana de contexto de 262.000 tokens (256.000 nativos) de la familia Qwen3-VL y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL densa, multimodal image-text-to-text (transformer con torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo y la model card; recuento no verificado por Hugging Face) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 K tokens (256 K nativos, segun el modelo Qwen3-VL original) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX); el modelo base BF16 esta disponible en huihui-ai |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-32B-Instruct) |
| Formato de pesos | MLX safetensors |
| Modalidades | Texto + imagen -> texto |
| Tamano en disco | ~17 GB (model card); 19.6 GB de tamano del repositorio en Hugging Face |
| Libreria | mlx, mlx-vlm 0.4.4 |
| Hardware objetivo | Apple Silicon, Mac con 32 GB+ de memoria unificada |
| Modelo base | huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (BF16 abliterated) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-VL en configuracion densa de 32B con capacidades de vision-lenguaje: procesa entradas de texto e imagen (una o varias imagenes, y video mediante ingesta por fotogramas) y produce texto. Segun la model card, Qwen3-VL sustituyo T-RoPE por marcas de tiempo textuales explicitas para el manejo de video, y comparte la ventana de contexto de 256K tokens nativos (262K declarados) de la serie Qwen3 de solo texto. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

La modificacion "abliterated" proviene de huihui-ai y consiste en la proyeccion de la direccion de rechazo segun Arditi et al. (2024), lo que suprime la tendencia del modelo a rechazar consultas benignas pero potencialmente sensibles. La cuantizacion a 4 bits affine con group size 64 fue realizada por divinetribe con `mlx-vlm` 0.4.4 sobre los pesos BF16 abliterated. La model card indica que se trata de la primera cuantizacion en formato MLX de un Qwen3-VL abliterated.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262 K tokens.
- Comprension de imagen individual: respuesta a preguntas visuales, descripcion y analisis de contenido.
- Razonamiento multi-imagen: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Comprension de video mediante ingesta por fotogramas con marcas de tiempo textuales.
- OCR y extraccion de texto de documentos e imagenes.
- Razonamiento y resolucion de problemas en tareas de vision-lenguaje (capacidad general de la familia Qwen3-VL).
- Modo conversacional con plantilla de chat aplicada via `apply_chat_template` de `mlx-vlm`.
- Servidor local compatible con la API de OpenAI (`mlx_vlm.server`), que acepta el formato estandar de mensajes con vision.
- Nota: la model card no documenta de forma explicita tool calling, function calling ni modo "thinking"; no se han confirmado en la informacion disponible.

## Casos de uso

- Interrogacion visual sobre imagenes en local: el modelo analiza una imagen y responde preguntas sobre ella en una Mac de 32 GB o mas, sin ida y vuelta a la nube, adecuado para flujos con datos sensibles que no deben salir del equipo.
- Razonamiento sobre multiples imagenes: comparacion de dos diagramas o resumen de un volcado de capturas de pantalla, aprovechando la ventana de contexto larga para incluir varias imagenes y su descripcion en una misma peticion.
- Comprension de video por fotogramas: extraccion de fotogramas con marcas de tiempo y consulta sobre secuencias, por ejemplo transcripcion de pasos de un tutorial grabado.
- OCR de documentos en entornos con requisitos de privacidad: extraccion de texto de documentos que no pueden enviarse a APIs de vision en la nube (informes medicos, documentos bajo NDA, actuaciones judiciales selladas), citado explicitamente por la model card para flujos de cumplimiento.
- Pruebas de moderacion de contenido y seguridad: la abliteration suprime los rechazos ante consultas "benignas pero controvertidas", util para evaluar clasificadores o probar respuestas del propio modelo sin el ruido de la capa de seguridad original.
- Revision de documentos para flujos de cumplimiento: la model card menciona el caso de revision de NDA, registros medicos y deposiciones selladas en flujos sensibles, donde el procesamiento local evita el registro del contenido en terceros.
- Integracion como endpoint local: mediante `mlx_vlm.server` se expone un endpoint `http://localhost:8080/v1/chat/completions` compatible con OpenAI, lo que permite conectar herramientas existentes basadas en la API de OpenAI sin claves ni telemetria.
- Automatizacion de analisis de documentos escaneados: combinacion de OCR y razonamiento sobre el texto extraido en una sola llamada local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: modelo de ~17 GB en disco; la model card indica que cabe comodamente en un Mac de 32 GB de memoria unificada y funciona con fluidez en 64 GB o mas.
- GPU: diseñado para Apple Silicon (chip de Apple); no hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, no compatible con CUDA.
- Capacidad en GPU de consumo: orientado a Mac; para NVIDIA habria que recurrir al modelo base BF16 o a otras cuantizaciones (GGUF) no incluidas en esta publicacion.
- Despliegue: `mlx-vlm` (Python API, CLI y servidor OpenAI-compatible via `python -m mlx_vlm.server`).
- Latencia y throughput: no disponibles; la model card solo califica el rendimiento como "snappy" en 64 GB+, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Abliterated | Licencia |
|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | 32B | 262 K | MLX safetensors 4-bit | Si | Apache 2.0 |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (base) | 32B | 262 K | BF16 safetensors | Si | Apache 2.0 |
| Cuantizaciones MLX de Qwen3-VL (lmstudio-community / mlx-community) | 32B | 262 K | MLX 3-bit a 8-bit | No | Apache 2.0 |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (mismo autor) | 70B | no disponible en la info | MLX 8-bit, ~75 GB | Si | no disponible en la info |

El diferencial de este modelo frente a las cuantizaciones MLX de Qwen3-VL de lmstudio-community y mlx-community es la abliteration; frente a su base BF16, la reduccion de ~17 GB y la ejecucion en Mac de 32 GB; frente a las opciones de solo texto del mismo autor, la modalidad de imagen. No se han publicado comparaciones de rendimiento numericas en la informacion disponible.

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo: el modelo puede responder a consultas que el Qwen3-VL original rechazaria. La propia model card advierte de que no es una mejora general de capacidades y exige uso responsable.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en tareas de OCR y vision: no hay evaluaciones publicadas que cuantifiquen la fiabilidad del modelo cuantizado a 4 bits.
- Cuantizacion: la reduccion a 4 bits affine (group size 64) puede degradar la calidad respecto a los pesos BF16; no hay datos de la perdida concreta.
- Licencia: Apache 2.0 heredada del modelo base; el uso comercial esta permitido bajo esa licencia, pero la responsabilidad sobre el uso de la variante abliterated recae en el usuario.
- Plataforma: formato MLX, exclusivo para Apple Silicon; no utilizable directamente con vLLM, llama.cpp, Ollama ni TGI.
- Datos no verificados: el recuento de parametros no esta verificado por Hugging Face y no se dispone de resultados de benchmarks.
- El modelo no muestra soporte documentado de tool calling ni de etiquetas think en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Perfil del autor: https://huggingface.co/divinetribe
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
- Equipo Qwen: https://huggingface.co/Qwen
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- AirGap AI (flujo de cumplimiento mencionado): https://nicedreamzwholesale.com/airgap/
