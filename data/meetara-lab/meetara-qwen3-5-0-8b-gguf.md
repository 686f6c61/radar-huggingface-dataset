# meetara-lab/meetara-qwen3.5-0.8b-gguf

## Resumen
meetara-qwen3.5-0.8b-gguf es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el autor meetara-lab. Se trata de un transformer de aproximadamente 752 millones de parámetros orientado a generación de texto y conversación, con soporte multimodal (imagen+texto) mediante un proyector mmproj incluido en el propio repositorio.

El paquete está pensado para inferencia local y offline-first con llama.cpp, Ollama y runtimes compatibles con GGUF, y se distribuye bajo licencia Apache 2.0. La cuantización publicada es Q4_K_M, con un archivo principal de 0,49 GiB y un proyector VL de 0,19 GiB, lo que lo hace ejecutable en hardware de consumo.

Su relevancia actual radica en que permite desplegar un asistente conversacional con detección de dominio, emoción e intención definida en la propia plantilla de chat (según el autor, un sistema de 20 capas "baked-in"), sin necesidad de código backend adicional. El repositorio no documenta la longitud de contexto nativa, los idiomas soportados ni pruebas de rendimiento propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer), versión base-tuned; proyector multimodal mmproj incluido para entrada imagen+texto |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (único publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye archivo mmproj: `meetara-vl-qwen3.5-0.8b.gguf` |

## Arquitectura y entrenamiento
El modelo es una cuantización Q4_K_M del modelo base Qwen/Qwen3.5-0.8B, generada con llama.cpp. No se documenta en la model card el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas específicas del build cuantizado. El autor declara que la revisión exacta del código fuente, los comandos de conversión y las sumas de verificación no están documentados en el repositorio y deben verificarse antes de reproducir el build.

El elemento diferencial del build es la plantilla de chat embebida: incluye lo que el autor denomina 20 capas de detección de dominio, emoción, intención y contexto (patrones de rechazo, patrones contextuales, n-gramas, clústeres semánticos, entre otros), que se aplican en tiempo de ejecución sin código backend. Esta funcionalidad depende de que el runtime procese la plantilla Jinja embebida (en llama.cpp mediante `--jinja`).

## Capacidades
- Generación de texto conversacional multi-turno en local y sin conexión.
- Entrada multimodal imagen+texto mediante el proyector `meetara-vl-qwen3.5-0.8b.gguf` y `llama-mtmd-cli` o `llama-server --mmproj`.
- Detección automática de dominio, emoción, intención y contexto mediante la plantilla de chat con "20 capas" declaradas por el autor (rechazo de peticiones dañinas, desambiguación contextual, n-gramas, clústeres semánticos).
- Respuestas estructuradas orientadas a asistencia empática y conversacional.
- Compatibilidad con API compatible OpenAI a través de `llama-server`.
- Ejecución en Ollama, llama.cpp y llama-cpp-python.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistente conversacional offline en dispositivos locales: el modelo se ejecuta con Ollama o llama.cpp sin red ni backend, ideal para entornos con requisitos de privacidad; el tamaño de 0,49 GiB del archivo Q4_K_M lo permite en portátiles y equipos sin GPU dedicada.
- Soporte emocional o acompañamiento en aplicaciones de bienestar: las capas de detección de emoción e intención embebidas permiten clasificar el mensaje del usuario y generar respuestas empáticas estructuradas sin código adicional.
- Atención al cliente de bajo coste en entornos con conectividad limitada: la API compatible OpenAI de `llama-server` permite integrarlo detrás de interfaces existentes, y la detección de dominio integrada ayuda a enrutar consultas.
- Procesamiento de imágenes con texto en local: mediante `llama-mtmd-cli` o `--mmproj`, el modelo puede describir imágenes o responder preguntas sobre ellas sin enviar datos a servicios externos.
- Prototipado rápido de asistentes y chatbots: el tamaño reducido y la distribución en GGUF permiten iterar en CPU sin infraestructura GPU.
- Filtrado previo de peticiones dañinas en aplicaciones de cara al público: la capa de patrones de rechazo embebida se aplica como primera barrera en tiempo de generación.
- Educación y demos de IA local: el repositorio incluye ejemplos mínimos de instalación y ejecución para incorporarlo en talleres o pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios en la información proporcionada. El autor remite a la model card de Qwen/Qwen3.5-0.8B para detalles, benchmarks y limitaciones del modelo base, sin incluir datos numéricos en este repositorio.

## Requisitos de hardware
- Archivo principal Q4_K_M: 0,49 GiB; proyector VL: 0,19 GiB. El tamaño del archivo no equivale al consumo de memoria: el runtime, la longitud de contexto y el offload a GPU afectan al uso real.
- Consumo mínimo de RAM/VRAM: no medido por el autor; debe medirse en el hardware objetivo.
- Cabe en hardware de consumo (CPU o GPU integrada) por su tamaño; GPU recomendadas específicas: no disponibles.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3.5-0.8b-gguf:Q4_K_M`), `llama-server --jinja`, `llama-cpp-python` y `llama-mtmd-cli` para visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado datos comparativos en la información disponible. La comparativa natural sería con el modelo base Qwen/Qwen3.5-0.8B (mismos parámetros y licencia Apache 2.0, distribuido en safetensors para transformadores), frente a esta cuantización Q4_K_M en GGUF; cualquier otra alternativa no está documentada en el repositorio.

## Limitaciones y advertencias
- La cuantización Q4_K_M puede degradar la calidad de salida respecto al modelo base en fp16; el autor no aporta mediciones comparativas.
- No se documentan sesgos conocidos, tasas de alucinación ni datos de evaluación de seguridad; las respuestas pueden ser inexactas y no deben sustituir consejo profesional cualificado.
- No se especifican idiomas soportados ni longitud de contexto nativa; el ejemplo de la model card fija 4096 tokens en la inicialización.
- Las 20 capas de detección dependen de que el runtime procese la plantilla de chat embebida; en versiones antiguas de llama.cpp u Ollama puede no aplicarse.
- El soporte multimodal requiere una build reciente de llama.cpp (mediados de 2025 o posterior) con `llama-mtmd-cli`.
- La revisión exacta del modelo base, los comandos de conversión y los checksums no están documentados en el repositorio; hay que verificarlos antes de reproducir el build.
- Licencia Apache 2.0 permisiva, pero el autor explica que los términos y limitaciones del modelo base están en la card de Qwen/Qwen3.5-0.8B.

## Enlaces
- Repositorio GGUF: https://huggingface.co/meetara-lab/meetara-qwen3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime recomendado: llama.cpp (https://github.com/ggerganov/llama.cpp) y Ollama (https://ollama.com)
- Otros enlaces relevados en la búsqueda web: no disponibles.
