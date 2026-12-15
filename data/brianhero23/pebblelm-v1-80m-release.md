# Brianhero23/PebbleLM-V1-80M-Release

## Resumen

PebbleLM-V1-80M es un modelo de lenguaje compacto de 80,2 millones de parámetros desarrollado por Brianhero23 y entrenado desde cero con una arquitectura estilo Llama-3 de tipo "deep and narrow" (20 capas, d_model 576). Está especializado en inglés y diseñado como asistente conversacional ligero que puede ejecutarse en hardware modesto, lo que lo hace relevante para escenarios de despliegue en el borde, prototipado rápido y experimentación educativa con modelos pequeños.

El entrenamiento se realizó íntegramente en una única GPU RTX PRO 6000 (96 GB) y combinó aproximadamente 70.000 millones de tokens de preentrenamiento, 20.000 millones de tokens de ajuste supervisado (SFT) y una fase final de refresco de matemáticas, ciencia y código de unos 1.000 millones de tokens. El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors para la librería transformers y una versión GGUF (FP16 y Q8_0) en un repositorio separado.

Con 2.048 tokens de contexto y un vocabulario personalizado de 16.384 tokens, PebbleLM-V1-80M se posiciona en la categoría de modelos ultracompactos, donde compite con alternativas como SmolLM2 135M, Gemma 3 270M y GPT-2 124M. Su interés principal radica en que, pese a su tamaño reducido, incorpora un pipeline de entrenamiento cuidadosamente estructurado con fases específicas de conversación y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (deep and narrow) |
| Parametros totales | 80.239.680 (80,24 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE con theta = 500.000) |
| Tipos de cuantizacion | FP16 y Q8_0 disponibles en el repositorio GGUF; bfloat16 en transformers |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (FP16 / Q8_0) |

Detalles adicionales de arquitectura: 20 capas, d_model 576, atención con GQA de 9 cabezas de query y 3 de KV (head_dim 64), FFN SwiGLU de dimensión 1536, embeddings atados (tied), normalización RMSNorm con epsilon 1e-5 y vocabulario de 16.384 tokens mediante BPE a nivel de byte personalizado y orientado al inglés.

## Arquitectura y entrenamiento

PebbleLM-V1-80M emplea un transformer decoder-only estándar con atención de consulta agrupada (GQA), función de activación SwiGLU en la FFN y normalización RMSNorm. La elección de una arquitectura "profunda y estrecha" (20 capas con dimensión 576) permite mantener una capacidad razonable con solo 80 millones de parámetros, a costa de una ventana de contexto limitada a 2.048 tokens. El vocabulario de 16.384 tokens, construido con BPE a nivel de byte y enfoque en inglés, reduce el tamaño de la matriz de embeddings respecto a vocabularios multilingües.

El entrenamiento se estructuró en cuatro fases. Primero, un preentrenamiento de aproximadamente 70.000 millones de tokens sobre FineWeb-Edu, C4, Wikipedia, Cosmopedia, OpenWebMath, FineMath, OpenMathInstruct y CodeParrot, empaquetados en bloques de 2.048 tokens con pérdida en todos los tokens. Después, un ajuste supervisado de unos 20.000 millones de tokens con datasets conversacionales (SmolTalk, UltraChat, Tulu-3, OpenHermes, OpenOrca, SlimOrca, Nemotron, Alpaca, Dolly), problemas matemáticos (GSM8K, MetaMathQA, orca-math, OpenMathInstruct) y fuentes sintéticas de aritmética, charla e identidad, con pérdida únicamente en los turnos del asistente y un prompt de sistema canónico. La tercera fase refrescó matemáticas, ciencia y código con unos 1.000 millones de tokens para recuperar conocimiento del mundo sin degradar la conversación. Finalmente, una pasada corta de unos 100 millones de tokens ponderó saludos, cortesía y turnos vagos de una palabra (alrededor del 30 % de los tokens de pérdida) para evitar respuestas de rechazo ante mensajes como "Hey!" o "Hello?".

## Capacidades

- Generación de texto conversacional en inglés con un prompt de sistema canónico que define la identidad "Pebble".
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño del modelo.
- Aritmética simple y problemas matemáticos de primaria (GSM8K y similares), con fiabilidad limitada a operaciones sencillas.
- Generación de código básico y fragmentos de ciencia, gracias al refresco final de matemáticas, ciencia y código.
- Conversación multiturno gestionada mediante plantilla de chat (chat template) propia del modelo.
- Respuestas coherentes a saludos y turnos cortos gracias a la fase de refresco de turnos cortos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio o móviles: con 80 millones de parámetros y pesos cuantizados a Q8_0, el modelo cabe en memoria de dispositivos de gama media y puede gestionar diálogos simples en inglés sin conexión a la nube.
- Prototipado educativo de pipelines de entrenamiento: al haberse entrenado desde cero con un pipeline documentado en cuatro fases, sirve como referencia para investigadores que quieran reproducir el proceso de preentrenamiento y SFT en hardware de una sola GPU.
- Generación de texto en entornos con recursos muy limitados: su tamaño permite ejecutarlo en CPU o en GPUs de consumo (por ejemplo, RTX 3060 o superiores) con latencia baja, adecuado para tareas de generación de texto breve o completado.
- Chatbots de atención al cliente para dominios muy acotados en inglés: aunque su conocimiento del mundo es limitado, un ajuste adicional (fine-tuning) sobre el checkpoint SFT puede adaptarlo a respuestas de un dominio concreto con contexto de 2.048 tokens.
- Generación de problemas matemáticos elementales y práctica aritmética: la fase de refresco de matemáticas lo hace útil para generar ejercicios simples o resolver operaciones básicas en aplicaciones educativas.
- Evaluación comparativa de modelos pequeños: sirve como baseline reproducible en benchmarks de modelos compactos (ARC, HellaSwag, PIQA, WinoGrande) con un harness común, como muestra la propia model card.
- Generación de código y fragmentos técnicos breves: aunque no es un modelo especializado, puede producir snippets sencillos en inglés y servir como punto de partida para tareas de autocompletado en editores ligeros.

## Benchmarks y rendimiento

Resultados zero-shot sobre las particiones de test completas, con puntuación por verosimilitud de las opciones de respuesta (acc_norm donde la tarea lo define) y el mismo harness para todos los modelos:

| Modelo | ARC-e | ARC-c | HellaSwag | PIQA | WinoGrande | OpenBookQA | LAMBADA | MMLU | GSM8K | avg 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| PebbleLM-V1-80M | 41,3 | 24,7 | 31,3 | 61,5 | 51,0 | 28,2 | 27,9 | 25,4 | 0,8 | 42,0 |
| Gemma 3 270M | 35,4 | 22,6 | 32,9 | 57,6 | 49,7 | 27,0 | 14,4 | 23,9 | 1,1 | 39,6 |
| GPT-2 124M | 39,5 | 22,4 | 31,0 | 62,2 | 50,2 | 26,4 | 31,1 | 22,9 | 0,9 | 41,0 |
| SmolLM2 135M | 58,4 | 29,1 | 43,0 | 68,5 | 50,6 | 32,4 | 42,8 | 24,5 | 2,2 | 49,9 |

El promedio "avg 5" corresponde a la media de ARC-e, ARC-c, HellaSwag, PIQA y WinoGrande. GSM8K es generativo y se ejecuta con la plantilla de chat para este checkpoint SFT. PebbleLM-V1-80M supera a Gemma 3 270M y GPT-2 124M en el promedio de cinco tareas, pero queda por detrás de SmolLM2 135M en la mayoría de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 160 MB en FP16 (solo pesos), alrededor de 80-100 MB en Q8_0, más el overhead de activaciones y caché KV para 2.048 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en una RTX PRO 6000 de 96 GB, pero para inferencia basta con GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con cuantización Q8_0.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama mediante el repositorio GGUF, text-generation-inference (el modelo está etiquetado como endpoints_compatible), y servidores compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en GPU de consumo, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | avg 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PebbleLM-V1-80M | 80,24 M | 2.048 | 42,0 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM2 135M | 135 M | no disponible en esta ficha | 49,9 | no disponible en esta ficha | Hugging Face |
| Gemma 3 270M | 270 M | no disponible en esta ficha | 39,6 | no disponible en esta ficha | Hugging Face |
| GPT-2 124M | 124 M | 1.024 | 41,0 | no disponible en esta ficha | Hugging Face |

PebbleLM-V1-80M es el más pequeño de los cuatro y el único entrenado explícitamente con un pipeline conversacional documentado en fases. SmolLM2 135M obtiene mejores resultados en todos los benchmarks mostrados, mientras que PebbleLM-V1-80M supera a Gemma 3 270M y GPT-2 124M en el promedio de cinco tareas.

## Limitaciones y advertencias

- Solo inglés: el vocabulario y todo el corpus de entrenamiento son en inglés, por lo que no debe usarse para otros idiomas.
- Conocimiento del mundo limitado: con 80 millones de parámetros y un vocabulario de 16.384 tokens, ARC-c, MMLU y OpenBookQA se sitúan cerca del techo de los modelos pequeños.
- Aritmética poco fiable: aunque se entrenó explícitamente, solo es fiable para operaciones simples; GSM8K zero-shot está muy lejos de ser útil a esta escala (0,8 en el benchmark).
- Riesgo de alucinación y sesgos: el texto generado puede ser incorrecto o sesgado; no es apto para usos críticos de seguridad.
- Contexto corto: 2.048 tokens limitan el uso en tareas que requieran documentos largos o conversaciones extensas.
- Licencia Apache-2.0: permite uso comercial, pero los corpus de entrenamiento conservan sus licencias originales, lo que puede introducir obligaciones adicionales según el caso de uso.
- Sin soporte documentado de tool calling, agentes, visión ni audio, lo que restringe su aplicación a tareas puramente textuales.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- Repositorio GGUF (FP16 / Q8_0): https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release-GGUF
