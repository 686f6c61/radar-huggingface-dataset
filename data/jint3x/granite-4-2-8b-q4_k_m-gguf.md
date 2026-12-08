# Jint3x/granite-4.2-8b-Q4_K_M-GGUF

## Resumen

Esta ficha describe la cuantización GGUF Q4_K_M de `ibm-granite/granite-4.2-8b`, publicada por el usuario Jint3x como artefacto de un trabajo académico de cuantización. No es un modelo original, sino una conversión a 4 bits del modelo Granite 4.2 de 8B parámetros de IBM, generada con llama.cpp y sin calibración (sin imatrix, data-free). El resultado ocupa 5,35 GB y 4,86 bits por peso, lo que permite ejecutarlo en una única GPU de 16 GB.

El modelo base es un transformer denso de 8.791.592.960 parámetros con licencia Apache 2.0, orientado a generación de texto y razonamiento con modo thinking activado por defecto en su plantilla de chat. Esta cuantización preserva el tokenizador original (mismos token ids, sin token BOS añadido) y está pensada para servir con llama.cpp/llama-server.

Su relevancia es práctica: demuestra que una cuantización Q4_K_M sin calibración mantiene una degradación moderada frente al modelo FP16 (MMLU 68,25 % frente a 69,82 %; GSM8K estricto 75,6 % frente a 80,0 %), con un acuerdo top-1 del 84,2 % y una perplejidad en WikiText-2 de 21,28 frente a 22,15 del F16. Es un artefacto de interés para quienes quieran desplegar Granite 4.2 8B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.2 de IBM); pesos en formato GGUF |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor sugiere servir con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (Q4_K a 4,5 bpw y Q6_K a 6,56 bpw; normas en F32); 4,86 bits/peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.347.917.984 bytes; SHA-256 `f2d471d91f19da0ee319d144209b7aa8352464bb343291ca8aa36a52a3ff0616`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM con 8,79 mil millones de parámetros. Esta publicación no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens ni las etapas de alineación (RLHF/DPO) del modelo original; esa información correspondería a la model card de `ibm-granite/granite-4.2-8b`, no incluida aquí.

El proceso de cuantización sí está documentado: conversión a BF16 con `convert_hf_to_gguf.py --outtype bf16` (sin pérdida) y posterior `llama-quantize` a Q4_K_M con llama.cpp (tag v1.1.1, commit `1579b02`). No se usó imatrix ni datos de calibración. Los tensores q/k/o, gate/up, token_embd y la mitad de attn_v y ffn_down quedan en Q4_K; la cabeza de salida y la otra mitad de attn_v y ffn_down en Q6_K; las normas en F32. El tokenizador GGUF reproduce los mismos token ids que el de HF y, como el original, no añade token BOS.

## Capacidades

- Generación de texto conversacional y razonamiento: el modelo base es un modelo de razonamiento con modo thinking activado por defecto en la plantilla de chat (se desactiva con `enable_thinking=False`).
- Razonamiento matemático: evaluado en GSM8K con 8-shot chain of thought.
- Conocimiento general y multitema: evaluado en MMLU (57 asignaturas).
- Razonamiento de sentido común: evaluado en HellaSwag.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo para prototipado: el archivo de 5,35 GB cabe en una GPU de 16 GB y se sirve con `llama-server -m granite-4.2-8b-Q4_K_M.gguf -ngl 99 -c 8192`, lo que permite probar Granite 4.2 8B en estaciones de trabajo con una sola tarjeta.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia Q4_K_M frente a AWQ W4A16 y FP16 en pruebas reproducibles con lm-eval, útil en docencia e investigación sobre compresión de modelos.
- Razonamiento matemático asistido: con el modo thinking y plantilla de chat, puede resolver problemas de aritmética y álgebra paso a paso; el autor reporta 75,6 % estricto en GSM8K (8-shot CoT).
- Asistente conversacional local sin conexión: al ejecutarse con llama.cpp en local, es adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Generación de texto y respuesta a preguntas sobre conocimiento general: su rendimiento en MMLU 5-shot (68,25 %) lo hace viable para tareas de QA y resumen en dominios generales.
- Base para ajuste fino o destilación experimental: al ser un GGUF de un modelo Apache 2.0, puede servir como punto de partida para experimentos de evaluación de calidad tras cuantización en pipelines de investigación.

## Benchmarks y rendimiento

Resultados reportados por el autor (Kaggle T4, decodificación greedy, thinking desactivado, lm-eval `ad8737ae`, semilla 1234). Este modelo servido con `llama-server` (CUDA, 1 GPU); original y AWQ con vLLM.

| Benchmark | Original (FP16) | AWQ W4A16 | Este modelo (Q4_K_M) |
|---|---|---|---|
| MMLU 5-shot | 69,82 % | 67,81 % | 68,25 % |
| HellaSwag acc_norm | 74,6 % | 74,0 % | 73,9 % |
| GSM8K estricto / flexible | 80,0 / 79,6 % | 73,6 / 76,8 % | 75,6 / 77,6 % |

| Métrica WikiText-2 (`llama-perplexity -c 2048`, 141 chunks) | Valor |
|---|---|
| Perplejidad | 21,28 (frente a 22,15 del F16) |
| Divergencia KL media | 0,324 nats/token (mediana 0,041; p99 8,1) |
| Acuerdo top-1 de token | 84,2 % |

El autor advierte que los subconjuntos son pequeños (error estándar aproximado de 1,4 puntos en MMLU y HellaSwag, y 2,7 en GSM8K) y que en pruebas pareadas este modelo no difiere de forma significativa del AWQ en ningún benchmark. También señala que la relación de perplejidad de 1,002 que reporta la herramienta se calcula sobre una referencia reconstruida (21,23), no sobre la ejecución F16 real (22,15).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 5,35 GB; con contexto de 8192 tokens y caché KV en FP16 la huella total ronda los 7-9 GB, por lo que cabe en una GPU de 16 GB.
- GPU recomendadas: el autor lo validó en una T4 (16 GB) de Kaggle. Por tamaño, también es apto para RTX 4080/4090 (16-24 GB), A10, L4 y A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM; en 8 GB requeriría reducir contexto o usar offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) es el soportado de forma nativa; también es compatible con runtimes que aceptan GGUF (Ollama, LM Studio). No se documenta soporte de vLLM o TGI para este archivo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU 5-shot | GSM8K estricto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (Q4_K_M) | 8,79 B | no disponible | 68,25 % | 75,6 % | Apache 2.0 | GGUF |
| Granite 4.2 8B original (FP16) | 8,79 B | no disponible | 69,82 % | 80,0 % | Apache 2.0 | safetensors |
| Granite 4.2 8B AWQ W4A16 (Jint3x) | 8,79 B | no disponible | 67,81 % | 73,6 % | Apache 2.0 | AWQ |

La comparación con modelos de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B) no está disponible en la información proporcionada, ya que el autor solo compara contra las variantes del propio Granite 4.2 8B.

## Limitaciones y advertencias

- Cuantización sin calibración: al no usar imatrix ni datos de calibración, la degradación puede ser mayor en dominios alejados de la distribución de evaluación; el GSM8K estricto cae 4,4 puntos frente al FP16.
- Pérdida de fidelidad en la distribución: divergencia KL media de 0,324 nats/token y p99 de 8,1 indican colas de error apreciables en algunos tokens.
- Subconjuntos de evaluación pequeños: los resultados tienen error estándar de 1,4-2,7 puntos, por lo que las diferencias frente a AWQ no son concluyentes.
- Modo thinking activado por defecto: si no se renderiza con `enable_thinking=False`, las respuestas incluyen razonamiento y consumen más tokens de los esperados.
- Sesgos y alucinaciones: no hay información específica en la documentación proporcionada; se heredan los del modelo base, no evaluados aquí.
- Idiomas: no se documenta la cobertura lingüística de esta cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero se mantienen las condiciones e intención de uso del modelo base de IBM.
- Repositorio de autor único con 0 descargas y 0 likes: no hay validación comunitaria de la integridad más allá del SHA-256 publicado.
- Compatibilidad: pensado para llama.cpp; no se garantiza funcionamiento en otros motores de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jint3x/granite-4.2-8b-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Cuantización AWQ comparada: https://huggingface.co/Jint3x/granite-4.2-8b-AWQ-W4A16
- Código, logs y resultados: https://github.com/Jint3x/Quantization_Coursework
