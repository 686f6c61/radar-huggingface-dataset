# Brianhero23/PebbleLM-V1-80M-Release

## Resumen

PebbleLM-V1-80M es un modelo de lenguaje compacto de 80,2 millones de parámetros, desarrollado por Brianhero23 y entrenado desde cero con una arquitectura estilo Llama-3 de tipo profundo y estrecho (20 capas, d_model de 576). Está diseñado como un asistente conversacional exclusivamente en inglés que se identifica como "Pebble" y que puede ejecutarse en hardware modesto, lo que lo sitúa en la categoría de los pequeños modelos de lenguaje (small language models, SLM) orientados a despliegue local y experimentación.

El modelo se publica como una instantánea del checkpoint final de SFT (supervised fine-tuning) del pipeline de entrenamiento, que incluye aproximadamente 70.000 millones de tokens de preentrenamiento, unos 20.000 millones de tokens de ajuste supervisado y un refresco posterior de unos 1.000 millones de tokens centrado en matemáticas, ciencia y código. Los repositorios de entrenamiento (base, SFT y DPO) permanecen privados, y se ofrece además una build GGUF lista para ejecutar en el repositorio asociado.

Su relevancia radica en que demuestra que un modelo entrenado íntegramente desde cero en una única GPU (RTX PRO 6000 de 96 GB) puede superar ligeramente a Gemma 3 270M y GPT-2 124M en la media de cinco benchmarks de conocimiento y sentido común, aunque queda por detrás de SmolLM2 135M. La licencia Apache-2.0 facilita su uso comercial y su integración en pipelines de transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (20 capas, d_model 576, GQA con 9 cabezas de consulta y 3 de clave/valor, head_dim 64, FFN SwiGLU de 1536, RMSNorm con ε = 1e-5, embeddings atados) |
| Parametros totales | 80.239.680 (80,24 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE con θ = 500.000) |
| Tipos de cuantizacion | FP16 y Q8_0 publicados en el repositorio GGUF; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio asociado |

## Arquitectura y entrenamiento

PebbleLM-V1-80M es un transformer decoder-only con una configuración "profunda y estrecha": 20 capas con una dimensión de modelo de solo 576, atención con grouped-query attention (9 cabezas de consulta frente a 3 de clave/valor, head_dim 64), feed-forward SwiGLU de 1536 y normalización RMSNorm. Emplea embeddings atados y un vocabulario propio de 16.384 tokens basado en BPE a nivel de byte, orientado al inglés. El contexto máximo es de 2.048 tokens con RoPE configurado con θ = 500.000.

El entrenamiento se realizó desde cero en tres fases sobre una única RTX PRO 6000 de 96 GB. La primera fase de preentrenamiento consumió aproximadamente 70.000 millones de tokens de FineWeb-Edu, C4, Wikipedia, Cosmopedia, OpenWebMath, FineMath, OpenMathInstruct y CodeParrot, empaquetados en bloques de 2.048 tokens con pérdida en todos los tokens. La segunda fase de SFT usó unos 20.000 millones de tokens de SmolTalk, UltraChat, Tulu-3, OpenHermes, OpenOrca, SlimOrca, Nemotron, Alpaca, Dolly, problemas matemáticos (GSM8K, MetaMathQA, orca-math, OpenMathInstruct), aritmética sintética y fuentes de small-talk e identidad, con pérdida únicamente en los turnos del asistente y un único system prompt canónico. La tercera fase, un refresco de unos 1.000 millones de tokens, se centró en matemáticas de forma cerrada ("Final answer: N"), ciencia, código y diálogo para recuperar conocimiento del mundo sin degradar la conversación. No se menciona el uso de RLHF o DPO en el checkpoint publicado.

## Capacidades

- Generación de texto conversacional en inglés, con una persona fija ("Pebble") y un system prompt canónico.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño del modelo.
- Aritmética simple y problemas matemáticos de forma cerrada, entrenados explícitamente pero fiables solo en operaciones sencillas.
- Generación de código y respuesta a preguntas de ciencia, reforzadas en la fase de refresco.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system, user y assistant.
- Compatibilidad con text-generation-inference y endpoints, según las etiquetas del repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe nula: vocabulario y corpus son exclusivamente en inglés.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno de hasta 2.048 tokens de contexto en un portátil o en una GPU de consumo, lo que lo hace adecuado para prototipos de chatbots y demos sin dependencia de la nube.
- Educación y experimentación con LLM: al estar entrenado desde cero y publicarse el checkpoint final de SFT, sirve para estudiar el efecto de las distintas fases de entrenamiento, la tokenización BPE personalizada y las curvas de scaling en modelos pequeños.
- Generación de texto de bajo coste en producción: su reducido tamaño permite desplegarlo con llama.cpp, Ollama o TGI en contenedores ligeros para tareas de completado, resumen corto o reescritura de frases en inglés.
- Prácticas de aritmética y problemas de palabra simples: la fase de refresco con "Final answer: N" lo hace útil como base para tutores automáticos de operaciones básicas, siempre con validación posterior.
- Filtrado y clasificación de texto en inglés: puede emplearse como modelo generador de etiquetas o reformulador en pipelines de preprocesamiento donde el coste por token es crítico.
- Evaluación comparativa de modelos pequeños: su inclusión en harnesses de benchmarks como ARC, HellaSwag o PIQA permite contrastar arquitecturas profundas y estrechas frente a alternativas como SmolLM2 o Gemma 3 270M.
- Base para fine-tuning específico de dominio: al ser Apache-2.0 y caber en una sola GPU de consumo, es un punto de partida económico para ajustar tareas concretas en inglés con datasets propios.

## Benchmarks y rendimiento

Resultados zero-shot sobre las particiones de test completas, con puntuación por log-verosimilitud de las opciones de respuesta (acc_norm donde la tarea lo define), medidos con el mismo harness para todos los modelos:

| Modelo | ARC-e | ARC-c | HellaSwag | PIQA | WinoGrande | OpenBookQA | LAMBADA | MMLU | GSM8K | avg 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| PebbleLM-V1-80M | 41,5 | 25,1 | 31,4 | 61,0 | 51,6 | 29,0 | 27,1 | 25,4 | 0,3 | 42,1 |
| Gemma 3 270M | 35,4 | 22,6 | 32,9 | 57,6 | 49,7 | 27,0 | 14,4 | 23,9 | 1,1 | 39,6 |
| GPT-2 124M | 39,5 | 22,4 | 31,0 | 62,2 | 50,2 | 26,4 | 31,1 | 22,9 | 0,9 | 41,0 |
| SmolLM2 135M | 58,4 | 29,1 | 43,0 | 68,5 | 50,6 | 32,4 | 42,8 | 24,5 | 2,2 | 49,9 |

La media "avg 5" corresponde a la media de ARC-e, ARC-c, HellaSwag, PIQA y WinoGrande. GSM8K es generativo y, para este checkpoint de SFT, se ejecuta con la plantilla de chat. PebbleLM-V1-80M supera a Gemma 3 270M y GPT-2 124M en la media de cinco tareas, pero queda por detrás de SmolLM2 135M en todas las métricas principales salvo en MMLU, donde lo supera ligeramente (25,4 frente a 24,5).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 (bfloat16) los pesos ocupan aproximadamente 160 MB, más el overhead de activaciones y caché KV para 2.048 tokens; en Q8_0, alrededor de 80-90 MB. El repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se ha entrenado en una RTX PRO 6000 de 96 GB, pero la inferencia no requiere ese hardware. Funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), text-generation-inference (TGI), llama.cpp, Ollama y cualquier runtime compatible con GGUF. Las etiquetas del repositorio indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | avg 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PebbleLM-V1-80M | 80,24 M | 2.048 | 42,1 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM2 135M | 135 M | no disponible en la informacion proporcionada | 49,9 | Apache-2.0 (segun el modelo original) | Hugging Face |
| Gemma 3 270M | 270 M | no disponible en la informacion proporcionada | 39,6 | Gemma Terms of Use | Hugging Face |
| GPT-2 124M | 124 M | 1.024 | 41,0 | MIT | Hugging Face |

PebbleLM-V1-80M es el más pequeño de los cuatro y el único entrenado desde cero con vocabulario propio en esta comparativa. Frente a SmolLM2 135M, que obtiene mejores resultados en la media de cinco tareas, PebbleLM compensa con un tamaño menor y una licencia permisiva. Frente a Gemma 3 270M y GPT-2 124M, ofrece una media superior con menos parámetros, aunque con un contexto más corto que GPT-2 y sin datos de contexto publicados para los otros dos en la información disponible.

## Limitaciones y advertencias

- Solo inglés: tanto el vocabulario como todo el corpus de entrenamiento son en inglés, por lo que no se debe esperar un rendimiento aceptable en otros idiomas.
- Conocimiento del mundo limitado: con 80 millones de parámetros y un vocabulario de 16.384 tokens, ARC-c, MMLU y OpenBookQA se sitúan cerca del techo de los modelos pequeños.
- Aritmética poco fiable: aunque se entrena explícitamente, solo es fiable en operaciones simples; el resultado zero-shot en GSM8K (0,3) está muy lejos de ser útil.
- Riesgo de alucinación y sesgos: el texto generado puede ser incorrecto o sesgado, y el modelo no es adecuado para usos críticos de seguridad.
- Contexto corto: la ventana de 2.048 tokens limita las conversaciones largas y el procesamiento de documentos extensos.
- Sin datos de benchmarks generativos más allá de GSM8K: no se han publicado resultados de HumanEval ni de otras tareas de código en la información disponible.
- Licencia Apache-2.0 para el modelo, pero los corpus de entrenamiento conservan sus licencias originales, lo que conviene revisar antes de un uso comercial a gran escala.
- Los repositorios de entrenamiento (base, SFT y DPO) son privados, lo que limita la reproducibilidad completa del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- Build GGUF (FP16 / Q8_0): https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release-GGUF
