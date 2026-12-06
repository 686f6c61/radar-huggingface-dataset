# ahmedihamdy/Ternary-Bonsai-2-2B-ANE

## Resumen

Ternary-Bonsai-2-2B-ANE es una conversión a Core ML de un modelo multimodal de lenguaje y visión de 2B parámetros, empaquetado para ejecutarse íntegramente en el Apple Neural Engine (ANE) de los Macs con Apple Silicon. Lo publica el usuario ahmedihamdy sobre el trabajo previo de Prism ML (Bonsai) y el modelo base Qwen/Qwen3.5-2B, y se distribuye bajo licencia Apache 2.0. La relevancia reside en su estrategia de despliegue: en lugar de competir por la GPU unificada con MLX o Metal, todos los operadores del modelo se compilan como ML Programs multifunción de Core ML con estado persistente (`MLState`), de modo que la inferencia no consume memoria de GPU.

El modelo combina una arquitectura híbrida Gated DeltaNet más Grouped-Query Attention (18 capas DeltaNet y 6 capas GQA en el decodificador) con una torre de visión de 24 bloques ViT y un cabezal de vocabulario de 248.320 tokens. Los pesos están cuantizados en ternario (2 bits) mediante el esquema de Prism ML, con blobs de tablas de búsqueda compartidos de 8 bits para los pesos. El contexto nativo es de 8.192 tokens, gestionado con estado KV persistente por ranura.

El empaquetado está pensado para el ecosistema macOS: la aplicación Astronomical (Rust y Swift, Apache 2.0) sirve el modelo de forma nativa, ofrece descarga con un clic de 2,59 GB y expone una API local para integrarlo con agentes de código. Es, por tanto, una opción orientada a privacidad y a inferencia local en Mac, no un modelo pensado para servidores con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Grouped-Query Attention (18 capas DeltaNet + 6 capas GQA) con torre de visión ViT de 24 bloques |
| Parametros totales | 2B (aproximado, según nombre del modelo y base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Ternario (2 bits) con tablas de búsqueda compartidas de 8 bits; torre de visión en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlprogram`, `mlmodelc`, multifunción con `MLState`) |
| Vocabulario | 248.320 tokens |
| Tamano del repo | 2,8 GB (descarga en la app: 2,59 GB) |
| Libreria | coreml |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El decodificador es un transformer híbrido: 24 capas en total, de las cuales 18 son capas Gated DeltaNet (atención lineal con recurrencia y convolución) y 6 son capas de Grouped-Query Attention. Esta mezcla reduce el coste de atención en contextos largos y encaja con el estado persistente que exige el ANE. La torre de visión consta de 24 bloques ViT con un fusionador espacial de parches 2×2, y admite hasta 512×512 píxeles por imagen (hasta 256 tokens visuales). El cabezal de salida cubre un vocabulario de 248.320 tokens.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). El modelo es una conversión y cuantización de `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, a su vez derivado de `Qwen/Qwen3.5-2B`; por tanto, las capacidades y sesgos heredan en gran medida los del modelo base. La innovación técnica destacable es el empaquetado Core ML: funciones múltiples (`prompt_128`, `prompt_32`, `reply_1`) que comparten un único blob de pesos, encadenamiento de IOSurface sin copias entre fragmentos (`chunk_00`, `chunk_01`, `output_head`), muestreo sobre memoria de superficie bloqueada y actualización in situ del estado KV por ranura mediante `slice_update` alineado a 64 bytes. Según el autor, `MLComputePlan` verifica cero operaciones fuera del ANE.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de 8.192 tokens.
- Razonamiento y generación de código (el autor cita respuestas a prompts de programación a 46 tok/s).
- Comprensión de imágenes (image-text-to-text) mediante la torre ViT, con hasta 256 tokens visuales por imagen.
- Soporte de tool calling / function calling, según la model card.
- Integración con agentes de código: la app Astronomical permite lanzar `claude`, `codex`, `opencode`, `copilot` o `pi` contra la API local.
- Ejecución 100 % en ANE con 0 GB de memoria GPU/MLX, lo que permite convivir con otras cargas gráficas.
- Capacidades multilingües: no disponibles en la información proporcionada (probablemente heredadas de Qwen3.5-2B, pero sin confirmar).

## Casos de uso

- Asistente local privado en Mac: el modelo se ejecuta sin salir del dispositivo y sin consumir GPU, adecuado para entornos donde la confidencialidad del texto es crítica y no se quiere depender de la nube.
- Copiloto de código en el escritorio: al integrarse con agentes como `claude` o `codex` mediante la API local de Astronomical, permite autocompletado y explicación de fragmentos sin enviar el código a servidores externos.
- Procesamiento de capturas y documentos con visión: la torre ViT permite describir pantallazos, extraer texto de imágenes o responder preguntas sobre diagramas, útil para soporte técnico o documentación.
- Automatización de tareas con tool calling: el modelo puede invocar funciones locales (scripts, APIs internas) en flujos de agentes de varios pasos, por ejemplo para organizar archivos o consultar datos.
- Desarrollo y pruebas sin GPU: al no usar Metal ni MLX, sirve para validar pipelines de agentes o de RAG en un Mac mientras la GPU atiende otras tareas (renderizado, edición de vídeo, juegos).
- Educación e investigación en eficiencia: su naturaleza ternaria y su despliegue en ANE lo convierten en un banco de pruebas para estudiar cuantización extrema y ejecución en aceleradores neuronales.
- Chatbot embebido en aplicaciones macOS: la API local y el tamaño de 2,59 GB facilitan incluirlo en herramientas de escritorio con requisitos modestos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es una velocidad de generación de 46 tok/s en la aplicación Astronomical, con 0 GB de memoria GPU y el 100 % del trabajo de prompt en el ANE, medido en un Mac con Apple Silicon no especificado.

## Requisitos de hardware

- Plataforma: exclusivamente Macs con Apple Silicon (ANE); no hay variante para GPU NVIDIA ni CPU genérica.
- Memoria: el paquete pesa 2,59 GB en descarga y 2,8 GB en el repositorio; el consumo de GPU/MLX es de 0 GB, aunque se requiere memoria unificada para el estado KV y las IOSurface.
- GPU recomendadas: no aplica; el modelo no usa GPU. El requisito es un chip Apple Silicon con ANE compatible (M1 o posterior, presumiblemente).
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos de gama de entrada, siempre que la app Astronomical sea compatible.
- Despliegue: aplicación Astronomical (Rust/Swift, Apache 2.0) con soporte nativo desde la versión v0.2.149; API local incluida. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato Core ML.
- Latencia y throughput: 46 tok/s citados por el autor; no se especifica el chip ni la longitud de prompt empleados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-ANE | 2B | 8.192 | Core ML (ANE) | Apache 2.0 | Hugging Face + app Astronomical |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B | no disponible | MLX 2-bit ternario | Apache 2.0 (según autor) | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada. La diferencia principal es el backend de ejecución: MLX y safetensors usan la GPU unificada, mientras que la versión ANE la libera por completo a cambio de atarse al ecosistema Core ML y macOS.

## Limitaciones y advertencias

- Dependencia total del ecosistema Apple: solo funciona en macOS con Apple Silicon y a través de Core ML; no es portable a Linux, Windows ni servidores con GPU.
- Contexto limitado a 8.192 tokens, inferior al de muchos modelos actuales; insuficiente para documentos muy largos o conversaciones extensas sin truncado.
- Cuantización ternaria: la precisión puede degradarse frente al modelo base Qwen3.5-2B en tareas de razonamiento complejo, matemáticas o código de alta dificultad; no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en dominios especializados o con contexto escaso.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al heredar el modelo base, pueden persistir sesgos de Qwen3.5-2B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; la app Astronomical también es Apache 2.0, aunque conviene revisar sus términos por separado.
- Trazabilidad limitada: el repositorio tiene 34 descargas y 0 likes, sin validación independiente de las afirmaciones de rendimiento del autor.
- El autor indica que el modelo está "creado usando Bonsai de Prism ML"; verificar la cadena de licencias de los pesos intermedios antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE
- Modelo base intermedio: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicación Astronomical: https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release para macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
