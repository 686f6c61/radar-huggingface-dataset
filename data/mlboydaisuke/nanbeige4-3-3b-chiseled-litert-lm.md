# mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM

## Resumen

Nanbeige4.3-3B-Chiseled-LiteRT-LM es una conversión a formato LiteRT-LM (`.litertlm`) del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, un fine-tune de Nanbeige/Nanbeige4.3-3B. La conversión la firma el usuario mlboydaisuke y está orientada a inferencia on-device: ejecutar un LLM de 3.000 millones de parámetros en CPU de móviles y ordenadores sin GPU, mediante la librería litert-lm de Google.

El modelo base es un transformer con una innovación arquitectónica destacable: es un "looped transformer", en el que cada token atraviesa sus 22 capas dos veces. La conversión ofrece dos cuantizaciones (int4 e int8) empaquetadas como ficheros `.litertlm` con grafos separados de prefill (128 tokens) y decode, activaciones en coma flotante y una ventana de contexto fijada en 4.096 tokens.

Su relevancia radica en que demuestra que modelos de 3B con razonamiento explícito (thinking mode activado por defecto) pueden ejecutarse en hardware móvil de consumo, con un fichero int4 de 2,6 GB que cabe en la memoria de un smartphone moderno, a costa de latencias altas en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas ("looped transformer": 22 capas recorridas dos veces por token) |
| Parametros totales | ~3B (nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (en la conversion LiteRT-LM; el modelo original acepta entradas mucho mas largas) |
| Tipos de cuantizacion | int4 (bloques de 32, embeddings en 8 bits) e int8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano de ficheros | int4: 2.578.020.368 bytes (~2,6 GB); int8: 4.199.841.104 bytes (~4,2 GB) |
| Grafo de inferencia | Prefill de 128 tokens + grafo de decode, activaciones float |
| Libreria | litert-lm (litert-lm-api==0.20.1) |
| Modelo base | WarCollarIndustries/Nanbeige4.3-3B-Chiseled (rev. 3dac7ece33bef560674f55c87060eb9a02af9a08) |
| Herramienta de conversion | hf-to-litertlm (commit ae1cf2e) con parche local para salida int4 |

## Arquitectura y entrenamiento

El modelo subyacente, Nanbeige4.3-3B, es un transformer con una modificación poco común: cada token pasa por sus 22 capas dos veces (looped transformer), lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Sobre esa base, WarCollarIndustries publicó el fine-tune Chiseled, cuya model card afirma menor uso medio de tokens de finalización y mayor precisión global que el modelo original en su propia evaluación de cinco suites; la conversión LiteRT-LM no verifica esa afirmación, ya que sus comprobaciones se hacen contra el propio Chiseled.

La conversión a LiteRT-LM genera dos ficheros independientes (int4 e int8) con grafos de prefill y decode separados y activaciones en coma flotante. Se realizó con la herramienta hf-to-litertlm más un cambio local para añadir la salida int4. No se dispone de información sobre el dataset de entrenamiento, número de tokens, proceso de alineación (RLHF/DPO) ni innovaciones de decodificación del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino.
- Modo razonamiento ("thinking") activado por defecto: el modelo emite una traza de razonamiento separada en `reply["reasoning_content"]`, desactivable con `ThinkingConfig(enable_thinking=False)` (no probado con estos ficheros).
- Razonamiento aritmético y de sentido común: el ejemplo de la model card resuelve un problema de velocidad media (60 km en 45 minutos → 80 km/h).
- Conversaciones multi-turno mediante `create_conversation` de LiteRT-LM (no probado con estos ficheros).
- Generación en streaming mediante `send_message_async`.
- Ejecución en CPU de Linux (Python 3.10+) y en Android (binario CLI de LiteRT-LM probado en Pixel 11 Pro).
- No hay evidencia de soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistentes on-device en Android: el fichero int4 (2,6 GB) se ejecuta en la CPU de un Pixel 11 Pro con LiteRT-LM, lo que permite integrar un asistente de texto sin conexión a red ni GPU en aplicaciones móviles.
- Aplicaciones de privacidad estricta: al ejecutarse localmente en CPU, los datos del usuario no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Resolución de problemas matemáticos y de razonamiento breve: el modelo produce trazas de razonamiento y respuestas finales (como el cálculo de velocidad media del ejemplo), útil en apps educativas o de cálculo asistido.
- Procesamiento de texto bilingüe inglés-chino en dispositivos de borde: traducción, resumen o reescritura de mensajes cortos en entornos sin GPU.
- Prototipado rápido en Linux sin GPU: con `pip install litert-lm-api==0.20.1` y un fichero de 2,6 GB se puede probar el modelo en CPU, aunque con latencias de varios minutos por pregunta.
- Evaluación de cuantización y despliegue móvil: útil para ingenieros que quieran comparar int4 frente a int8 en calidad y consumo de memoria (4,2 GB frente a 5,6 GB de RSS pico medidos en CPU Linux).
- Chat de turno corto con contexto acotado: para preguntas de menos de 4.096 tokens totales (plantilla, historial y respuesta), el modelo funciona como generador de texto generalista en inglés y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que, en 8 preguntas cortas con decodificación greedy, ambos ficheros (int4 e int8) dieron la misma respuesta visible en significado que el modelo original en CPU Linux, y que el int4 hizo lo mismo en la CPU de un Pixel 11 Pro; los tokens generados y el razonamiento difieren. No hay cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM para inferencia: int4 con pico de ~4,2 GB de memoria residente en CPU Linux; int8 con pico de ~5,6 GB (medido con el ejemplo de la model card).
- GPU recomendadas: no disponible; la conversión no se ha probado en GPU, NPU, Mac ni iPhone.
- Cabe en consumer GPU: no hay datos; el formato `.litertlm` está orientado a CPU y aceleradores LiteRT, no a CUDA.
- Despliegue: librería litert-lm (litert-lm-api==0.20.1) en Python 3.10+ sobre Linux; binario CLI de LiteRT-LM en Android (probado en Pixel 11 Pro). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de la máquina de prueba, cada fichero tardó varios minutos por pregunta, incluyendo la carga del modelo. No hay cifras de tokens/s.
- Limitación de tiempo: `send_message` bloqueante falla con `DEADLINE_EXCEEDED` a los 10 minutos en LiteRT-LM 0.18.1, 0.19.0 y 0.20.0; `send_message_async` en streaming no se detuvo a los 10 minutos en 0.20.0.
- Memoria de contexto: los ficheros se construyeron con 4.096 tokens; si un mensaje no cabe, LiteRT-LM devuelve `RESOURCE_EXHAUSTED` (0.19.1) o `INVALID_ARGUMENT` (0.19.2) y los mensajes posteriores de la misma conversación siguen fallando.
- Advertencia sobre Galaxy S26 GPU: no se probó; con una conversión int8 anterior del Nanbeige4.3-3B base, el servidor de sistema Android se reinició durante la primera ejecución en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-LiteRT-LM (este) | ~3B | 4.096 (en conversion) | `.litertlm` int4/int8 | Apache 2.0 | On-device CPU, thinking por defecto |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled | ~3B | no disponible (mayor que 4.096) | safetensors (presumible) | no disponible | Modelo base de esta conversion; fine-tune de Nanbeige4.3-3B |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible (mayor que 4.096) | no disponible | no disponible | Modelo original; el Chiseled reporta menor uso de tokens y mayor precision en su evaluacion propia |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 4.096 tokens en esta conversión, frente a entradas mucho más largas del modelo original; el límite incluye plantilla de chat, turnos previos, mensaje nuevo y tokens generados (incluida la traza de razonamiento).
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo midan.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 en la conversión; la licencia del modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled no se indica en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Thinking activado por defecto: consume tokens de contexto y tiempo de generación; la desactivación con `ThinkingConfig(enable_thinking=False)` no se probó con estos ficheros.
- Gestión del KV cache con thinking: LiteRT-LM elimina por defecto el razonamiento del KV cache tras cada respuesta y vuelve a prellenar el último turno sin él; en 0.20.1 una respuesta en streaming se marca como terminada mientras ese relleno ocurre en segundo plano y el siguiente mensaje espera.
- Límite de 10 minutos en llamadas bloqueantes `send_message`.
- No probado en GPU, NPU, Mac, iPhone, ni en móviles distintos del Pixel 11 Pro; el fichero int8 no se ejecutó en teléfono.
- Antecedente de inestabilidad en Galaxy S26 GPU con una conversión int8 anterior del modelo base (reinicio del servidor de sistema Android).
- Velocidad "aún en ajuste" según el autor; las actualizaciones están pendientes.
- Repositorio con 3 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM
- Modelo base (Chiseled): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Revisión concreta del modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/tree/3dac7ece33bef560674f55c87060eb9a02af9a08
- Modelo original Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Fichero int4: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int4.litertlm
- Fichero int8: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int8.litertlm
