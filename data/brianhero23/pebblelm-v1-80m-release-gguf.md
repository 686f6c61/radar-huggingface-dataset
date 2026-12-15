# Brianhero23/PebbleLM-V1-80M-Release-GGUF

## Resumen

PebbleLM-V1-80M es un modelo de lenguaje compacto de 80,24 millones de parametros, desarrollado por Brianhero23 y entrenado desde cero con una arquitectura de estilo Llama-3 profunda y estrecha (20 capas, d_model 576). Esta disenado como un asistente conversacional en ingles que se identifica como "Pebble" y que puede ejecutarse en hardware modesto, lo que lo convierte en una opcion interesante para experimentacion, prototipado y despliegue en entornos con recursos limitados.

El modelo fue entrenado integramente en una unica GPU RTX PRO 6000 de 96 GB, con un pipeline de tres fases: ~70.000 millones de tokens de preentrenamiento, ~20.000 millones de tokens de ajuste supervisado (SFT) y una fase final de refresco de matematicas, ciencia y codigo de ~1.000 millones de tokens. La version publicada en este repositorio es un snapshot del checkpoint SFT mas reciente convertido a GGUF mediante el conversor oficial de llama.cpp.

Su relevancia actual reside en que demuestra que es posible entrenar desde cero un modelo conversacional funcional con solo 80 millones de parametros y una ventana de contexto de 2.048 tokens, compitiendo en benchmarks con modelos como GPT-2 124M y Gemma 3 270M, y ofreciendo una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama-3 (20 capas, d_model 576, GQA 9Q/3KV, head_dim 64, FFN SwiGLU 1536, RMSNorm, embeddings atados) |
| Parametros totales | 80.239.680 (80,24 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE con theta = 500.000) |
| Tipos de cuantizacion | FP16 (f16) y Q8_0 (cuantizacion GGUF) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe version safetensors en el repo `Brianhero23/PebbleLM-V1-80M-Release`) |

## Arquitectura y entrenamiento

PebbleLM-V1-80M emplea una arquitectura transformer de estilo Llama-3 con atencion de consultas agrupadas (GQA) de 9 cabezas de consulta y 3 cabezas KV, dimension de cabeza de 64, capas feed-forward SwiGLU de 1536 unidades, normalizacion RMSNorm con epsilon 1e-5 y embeddings atados. El vocabulario es de 16.384 tokens mediante un BPE a nivel de byte personalizado y orientado al ingles. La arquitectura es deliberadamente profunda y estrecha (20 capas con d_model 576), una eleccion que prioriza la profundidad representacional sobre la anchura en un presupuesto de parametros muy reducido.

El entrenamiento se estructuro en cuatro fases. El preentrenamiento (~70.000 millones de tokens) utilizo FineWeb-Edu, C4, Wikipedia, Cosmopedia, OpenWebMath, FineMath, OpenMathInstruct y CodeParrot, empaquetados en bloques de 2.048 tokens con perdida en todos los tokens. El ajuste supervisado (~20.000 millones de tokens) empleo SmolTalk, UltraChat, Tulu-3, OpenHermes, OpenOrca, SlimOrca, Nemotron, Alpaca y Dolly, ademas de problemas matematicos (GSM8K, MetaMathQA, orca-math, OpenMathInstruct) y fuentes sinteticas de aritmetica, charla y identidad, con perdida solo en turnos del asistente y un unico prompt de sistema canonico. La tercera fase (~1.000 millones de tokens) fue un refresco de matematicas cerradas, ciencia, codigo y dialogo para recuperar conocimiento del mundo sin degradar la conversacion. La cuarta fase (~100 millones de tokens) fue un ajuste corto ponderado hacia saludos, cortesia y turnos vagos de una palabra (~30% de los tokens de perdida), para evitar que respuestas como "Hey!" o "Hello?" cayesen en rechazos genericos.

## Capacidades

- Generacion de texto conversacional en ingles con identidad de asistente ("Pebble") y prompt de sistema canonico.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano del modelo.
- Aritmetica simple y problemas matematicos de palabras, entrenados explicitamente aunque con fiabilidad limitada.
- Generacion de codigo basica, entrenada en la fase de refresco con CodeParrot y fuentes de codigo.
- Dialogo multiturno dentro de la ventana de contexto de 2.048 tokens.
- Manejo de saludos, cortesia y turnos breves gracias a la fase de refresco de turnos cortos.
- No se ha documentado soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No dispone de capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar conversaciones multiturno basicas en ingles con una ventana de 2.048 tokens, lo que permite validar flujos de chat y prompts de sistema antes de migrar a modelos mayores.
- Despliegue en dispositivos con recursos muy limitados: con 80 millones de parametros y un fichero Q8_0 de 85,9 MB, cabe en moviles, Raspberry Pi o portatiles sin GPU dedicada, ideal para demos offline.
- Educacion e investigacion sobre entrenamiento desde cero: el pipeline documentado (preentrenamiento, SFT, refresco) sirve como referencia reproducible para estudiar el efecto de cada fase en un modelo pequeno.
- Generacion de texto auxiliar en pipelines de datos: puede emplearse para tareas de etiquetado ligero, resumenes cortos o reescritura de frases en ingles donde no se requiera alta precision.
- Chatbot de soporte basico para entornos controlados: responde saludos y consultas simples en ingles, adecuado para pruebas internas o entornos de laboratorio.
- Benchmarking y evaluacion comparativa: al estar entrenado con un harness comun frente a GPT-2 124M, Gemma 3 270M y SmolLM2 135M, sirve como linea base para experimentos de eficiencia en modelos pequenos.
- Aplicaciones de aritmetica simple: puede resolver operaciones basicas y problemas de palabras sencillos, util para demos educativas de matematicas elementales.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre las particiones completas de test, con puntuacion por verosimilitud de las opciones de respuesta (acc_norm donde la tarea lo define), medida con el mismo harness para todos los modelos:

| Modelo | ARC-e | ARC-c | HellaSwag | PIQA | WinoGrande | OpenBookQA | LAMBADA | MMLU | GSM8K | avg 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| PebbleLM-V1-80M | 41,3 | 24,7 | 31,3 | 61,5 | 51,0 | 28,2 | 27,9 | 25,4 | 0,8 | 42,0 |
| Gemma 3 270M | 35,4 | 22,6 | 32,9 | 57,6 | 49,7 | 27,0 | 14,4 | 23,9 | 1,1 | 39,6 |
| GPT-2 124M | 39,5 | 22,4 | 31,0 | 62,2 | 50,2 | 26,4 | 31,1 | 22,9 | 0,9 | 41,0 |
| SmolLM2 135M | 58,4 | 29,1 | 43,0 | 68,5 | 50,6 | 32,4 | 42,8 | 24,5 | 2,2 | 49,9 |

`avg 5` es la media de ARC-e, ARC-c, HellaSwag, PIQA y WinoGrande. GSM8K es generativo y para este checkpoint SFT se ejecuta con la plantilla de chat.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 90 MB en Q8_0 y 161 MB en FP16, mas el overhead de la ventana de contexto (2.048 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entrena en una RTX PRO 6000 de 96 GB, pero para inferencia basta una GTX 1060, RTX 3060 o superior, e incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (incluye Modelfile en el repositorio), y transformers con la version safetensors. Compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | avg 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PebbleLM-V1-80M | 80,24 M | 2.048 | 42,0 | Apache-2.0 | GGUF y safetensors en HF |
| Gemma 3 270M | 270 M | no disponible | 39,6 | no disponible | HF |
| GPT-2 124M | 124 M | 1.024 | 41,0 | no disponible | HF |
| SmolLM2 135M | 135 M | no disponible | 49,9 | no disponible | HF |

PebbleLM-V1-80M supera a Gemma 3 270M y a GPT-2 124M en la media de cinco tareas pese a tener menos parametros, aunque queda por detras de SmolLM2 135M, que lidera claramente el grupo. La ventaja de PebbleLM es su licencia Apache-2.0 y su enfasis en conversacion en ingles con un pipeline de entrenamiento documentado.

## Limitaciones y advertencias

- Solo ingles: tanto el vocabulario como el corpus completo son en ingles, por lo que no es adecuado para otros idiomas.
- Conocimiento del mundo limitado: 80 millones de parametros y un vocabulario de 16k implican techos bajos en ARC-c, MMLU y OpenBookQA.
- Aritmetica poco fiable: aunque se entrena explicitamente, solo es fiable en operaciones simples; GSM8K zero-shot (0,8) esta muy lejos de ser util.
- Riesgo de alucinacion y sesgos: el texto generado puede ser incorrecto o sesgado; no es apto para usos criticos de seguridad.
- Ventana de contexto corta (2.048 tokens), lo que limita conversaciones largas y documentos extensos.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los corpus de entrenamiento conservan sus licencias originales, lo que conviene revisar antes de productos derivados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release-GGUF
- Repositorio safetensors: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
