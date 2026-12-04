# FoolDev/Janus-35B-HERETIC

## Resumen

Janus-35B es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) con aproximadamente 34.700 millones de parámetros totales y unos 3.000 millones activos por token, derivado de Qwen 3.6 35B-A3B. Lo publica el usuario FoolDev en Hugging Face como fork de empaquetado: la model card indica explícitamente que este repositorio no entrena ni cuantiza nada, sino que redistribuye el archivo Q4_K_M de llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, una versión "abliterated" (sin rechazos) del modelo base de Qwen, junto con un envoltorio de Ollama propio.

El modelo se presenta con orientación a razonamiento, conversación, uso de herramientas y capacidades de agente, con soporte declarado de 22 idiomas (entre ellos castellano) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 según la propia ficha. Su relevancia actual radica en combinar una arquitectura MoE de huella activa reducida (apta para hardware de consumo en cuantización Q4) con contexto muy largo y una política de rechazo atenuada, lo que lo hace atractivo para despliegues locales y experimentación sin restricciones de contenido.

Conviene subrayar desde el principio que la información de entrenamiento y destilación que aparece en la model card está marcada por el propio autor como no verificada: el modelo base no reclama esos datasets ni ese profesor, y uno de los conjuntos listados no es públicamente accesible. La ficha siguiente refleja lo declarado, distinguiendo lo verificable de lo atribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen 3.6 35B-A3B) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 nativo / 1.010.000 extensible (según model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en este repo) |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko, de, ar, tr, pl, sv, nl, he, id, uk, fa, pt, ms, fi, el (22) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf; repo de 176,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 34,7B parámetros totales y aproximadamente 3B activos por token, heredada de Qwen 3.6 35B-A3B. El pipeline declarado es image-text-to-text, e incluye un proyector de visión que el envoltorio de Ollama incorpora desde la versión 0.9.18, de modo que el modelo acepta entradas de imagen además de texto. El contexto nativo es de 262.144 tokens, con extensión declarada hasta 1.010.000.

Sobre el entrenamiento, la model card es transparente y contradictoria a la vez: menciona un profesor "Claude Fable 5" y una lista de datasets (Creative_Writing_ShareGPT_Enhanced, rStar-Coder, dataclaw-peteromallet, Opus-4.7-Reasoning, UltraData-Math, Crow-Heretic-TeichAI-Unified), pero a continuación aclara que el modelo base actual no los reclama, que no se reproducen ni miden en este repositorio y que Opus-4.7-Reasoning no es públicamente accesible (respuesta 401). La relación con el modelo base es "quantized": este repo redistribuye byte a byte el Q4_K_M de llmfan46, sin entrenamiento ni cuantización propia. La innovación técnica destacable es la abliteración (eliminación de la dirección de rechazo en las capas del modelo base), no una técnica de atención o decodificación novedosa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento (thinking) registrado como capacidad en el build local de Ollama.
- Capacidades de código y matemáticas (herencia de los datasets de destilación atribuidos, no verificados).
- Soporte de tool calling / function calling mediante plantilla específica incluida en el repo.
- Uso como agente y razonamiento multi-paso.
- Multimodal: entrada de imagen junto con texto a través del proyector de visión.
- Multilingüe en 22 idiomas, incluido castellano.
- Comportamiento "uncensored": rechazos atenuados en la capa base.

## Casos de uso

- Asistencia conversacional local: con ~3B parámetros activos y cuantización Q4_K_M, puede ejecutarse en una estación de trabajo con GPU de consumo para chats multi-turno de larga duración, aprovechando la ventana de contexto extendida.
- Análisis de documentos extensos: la ventana nativa de 262.144 tokens permite resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Agentes con herramientas: la plantilla de tool calling incluida facilita integrarlo en flujos que consulten APIs, bases de datos o sistemas de archivos, con razonamiento multi-paso.
- Generación de código en pipelines: adecuado para autocompletado, revisión y generación de tests en entornos de desarrollo, integrándose vía Ollama o llama.cpp en herramientas de CI.
- Procesamiento de imágenes con texto: el proyector de visión permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en aplicaciones de soporte técnico.
- Experimentación en investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar comportamiento sin rechazos, sesgos y robustez frente a prompts adversarios en entornos controlados.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y soporte multilingüe para mercados con varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de 34,7B ocupa en torno a 20-22 GB, por lo que la inferencia completa requiere aproximadamente 24 GB de VRAM para caber con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) para el Q4_K_M con contexto contenido; A100 40/80 GB o H100 para contexto largo y mayor throughput; configuraciones multi-GPU para explotar los 262K tokens nativos.
- GPU de consumo: cabe en RTX 4090 y, con cuantizaciones menores no publicadas en este repo, en GPUs de 16-24 GB; por debajo de 16 GB requeriría descarga parcial a RAM (offload) con penalización de latencia.
- Despliegue: Ollama (soporte oficial del repo, con one-liner vía Hugging Face o build local con Modelfile), llama.cpp por ser formato GGUF, y vLLM/TGI solo si se dispone de los pesos en safetensors, que este repo no incluye.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Janus-35B (este) | ~34,7B | ~3B | 262K nativo | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen 3.6 35B-A3B (base original) | ~34,7B | ~3B | 262K | Apache 2.0 | Pesos completos en HF |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | ~34,7B | ~3B | 262K | Apache 2.0 | GGUF en HF |
| FoolDev/Thanatos-27B-HERETIC (hermano) | ~27B (denso) | 27B | no disponible | Apache 2.0 | GGUF en HF |

La comparación con modelos de otras familias (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La atribución de datasets y del profesor "Claude Fable 5" está marcada por el propio autor como no verificada; no debe tratarse como registro de entrenamiento.
- Al ser una variante abliterated/uncensored, el modelo puede producir contenido que otros modelos rechazarían; requiere filtrado y moderación externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la atenuación de rechazos y por la falta de benchmarks publicados.
- El repositorio ha cambiado de modelo base varias veces (0.7.0, 0.8.0, 0.9.0, 0.10.x, 0.11.0), lo que puede provocar inconsistencias entre pulls; conviene verificar la etiqueta descargada.
- Solo se publica una cuantización (Q4_K_M); no hay pesos en safetensors ni otras precisiones en este repo.
- La ventana extensible a 1.010.000 tokens no está respaldada por benchmarks de rendimiento en contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre posibles sesgos recae en el desplegador.
- Soporte de visión dependiente de la versión de Ollama; en versiones antiguas la etiqueta es solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo base (Heretic): https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo hermano: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Dataset Creative_Writing_ShareGPT_Enhanced: https://huggingface.co/datasets/Crownelius/Creative_Writing_ShareGPT_Enhanced
- Dataset rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset dataclaw-peteromallet: https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet
- Dataset Opus-4.7-Reasoning: https://huggingface.co/datasets/Crownelius/Opus-4.7-Reasoning (no accesible públicamente)
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset Crow-Heretic-TeichAI-Unified: https://huggingface.co/datasets/Crownelius/Crow-Heretic-TeichAI-Unified
