# AdarshSingh7647/Eklav-Passage-8B-R1-10k

## Resumen

Eklav-Passage-8B-R1-10k es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen3-8B y ajustado mediante la receta Eklav descrita en el paper "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Lo desarrolla AdarshSingh7647 y forma parte de una coleccion de modelos que compara la receta Eklav frente a un fine-tuning supervisado estandar de cadena de pensamiento (std-CoT). En concreto, este checkpoint es el control emparejado de la comparacion de profesores: usa 10.000 filas de entrenamiento con trazas generadas por DeepSeek-R1, el mismo conjunto que los modelos destilados de gpt-oss-120b.

El modelo resuelve una tarea concreta de recuperacion de informacion: dado un par consulta-pasaje, decide si el pasaje es relevante. Para ello emite razonamiento dentro de etiquetas `` y termina con el token `true` o `false`; la puntuacion de relevancia se obtiene como la probabilidad del token `true` en la ultima posicion. En inferencia no se utiliza el contexto del profesor.

Es relevante porque ofrece un punto de comparacion reproducible y abierto (licencia Apache 2.0) para evaluar tecnicas de supervision de cadenas de razonamiento en reranking, con resultados medidos sobre el benchmark BRIGHT en 12 dominios. Su tamano de 8.190 millones de parametros lo situa en una franja desplegable en GPUs de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura `max_model_len=20000`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 por el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only, y se ajusta con LoRA de rango 32 y alpha 64 aplicada a todas las capas lineales, tasa de aprendizaje 1e-4 con decaimiento coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (merged) tras el entrenamiento LoRA. La receta Eklav se basa en "Elicited Key CoT Learning via Answer-Only Supervision": se supervisa unicamente la respuesta final, elicitando la cadena de pensamiento sin supervisar directamente el razonamiento intermedio.

El conjunto de entrenamiento son 10.000 filas con trazas de DeepSeek-R1, identicas a las empleadas en los modelos destilados de gpt-oss-120b, lo que permite un control emparejado entre profesores. La innovacion principal es metodologica: comparar como distintas estrategias de supervision del CoT (Eklav frente a std-CoT, Naive-SFT, controles de posicion y de longitud) afectan al rendimiento en reranking, con ablaciones publicadas en el paper.

## Capacidades

- Reranking pointwise de pasajes: emite razonamiento en `` y una decision final `true`/`false`, de la que se extrae la probabilidad como puntuacion de relevancia.
- Razonamiento explicito (thinking mode) habilitado mediante `enable_thinking=True` en la plantilla de chat.
- Generacion de texto conversacional heredada de Qwen3-8B.
- Soporte de plantilla de chat con roles system/user (formato Qwen3).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntua pares consulta-pasaje recuperados por un retriever de primera etapa (por ejemplo BM25 o embeddings) y reordena los resultados; su decision binaria con probabilidad asociada permite umbralizar y filtrar pasajes irrelevantes antes de pasarlos al generador.
- Busqueda cientifica y tecnica sobre dominios especializados: los resultados por dominio en BRIGHT (Biologia, Tierra, Economia, Psicologia, Robotica, StackOverflow, Sostenibilidad, LeetCode, Pony, AoPS, TheoQ, TheoT) muestran su utilidad en recuperacion con vocabulario tecnico.
- Recuperacion de documentacion de codigo y preguntas tecnicas: el rendimiento en StackOverflow (29.39 nDCG@10) y LeetCode (24.39) lo hace aplicable a asistentes de programacion que necesitan priorizar fragmentos de documentacion o hilos de soporte.
- Recuperacion para matematicas y dominios formales: con 28.68 en TheoQ y 42.08 en TheoT, puede emplearse en asistentes de resolucion de problemas que recuperan teoremas o enunciados relevantes.
- Evaluacion y reproduccion de investigacion: sirve como control emparejado frente a Std-SFT-Passage-8B-R1-10k para estudiar el efecto de la supervision Eklav con un mismo profesor y conjunto de datos.
- Despliegue en produccion con vLLM: el ejemplo del autor usa `vllm.LLM` con `max_model_len=20000`, `temperature=0`, `max_tokens=4096` y `logprobs=20`, lo que permite servir el reranker con decodificacion determinista y extraccion de probabilidades.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: la salida binaria probabilistica permite ordenar y descartar documentos con un umbral calibrado.

## Benchmarks y rendimiento

Resultados publicados en el paper para este modelo (BRIGHT, nDCG@10 x100):

| Metrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 31.62 |
| Std-SFT-Passage-8B-R1-10k (control emparejado) | 27.90 |

Desglose por dominio (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42.11 | 44.71 | 29.96 | 39.01 | 23.57 | 29.39 | 33.85 | 24.39 | 32.02 | 9.63 | 28.68 | 42.08 | 31.62 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- Cuantizacion a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque el autor no publica versiones cuantizadas y habria que generarlas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16; GPUs de 16 GB quedan justas y requeririan cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM (usado en el ejemplo del autor, con `max_model_len=20000`), transformers; llama.cpp/Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo genera razonamiento antes de la respuesta (`max_tokens=4096`), lo que incrementa la latencia frente a un clasificador directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT avg (nDCG@10 x100) | Licencia | Notas |
|---|---|---|---|---|---|
| Eklav-Passage-8B-R1-10k | 8.190 M | no disponible | 31.62 | Apache 2.0 | Profesor DeepSeek-R1, 10k filas |
| Std-SFT-Passage-8B-R1-10k | no disponible | no disponible | 27.90 | Apache 2.0 | Control std-CoT, mismo profesor y datos |
| Eklav-Passage-8B-GPTOSS-10k | no disponible | no disponible | no disponible | Apache 2.0 | Profesor gpt-oss-120b, 10k filas |
| Eklav-Passage-8B | no disponible | no disponible | no disponible | Apache 2.0 | Receta Eklav sobre Qwen3-8B (modelo principal) |

## Limitaciones y advertencias

- Es un reranker pointwise, no un generador de proposito general: su uso previsto es puntuar pares consulta-pasaje; emplearlo para otras tareas no esta validado.
- Requiere extraer la probabilidad del token `true` de los logprobs y aplicar las secuencias de parada documentadas; una integracion incorrecta invalida las puntuaciones.
- Genera razonamiento antes de responder, lo que aumenta latencia y coste de tokens en produccion.
- Rendimiento desigual por dominio: AoPS obtiene 9.63 frente a Earth con 44.71, lo que indica debilidad en dominios de matematicas competitivas.
- Riesgo de alucinacion en el razonamiento intermedio: el modelo puede justificar una decision incorrecta; la puntuacion debe tratarse como senal probabilistica, no como verdad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3-8B y de las trazas del profesor DeepSeek-R1.
- Idiomas soportados no documentados; el entrenamiento se realizo presumiblemente en ingles segun los dominios de BRIGHT.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- No se publican versiones cuantizadas ni resultados de benchmarks generales; la evaluacion se limita a BRIGHT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-R1-10k
- Paper: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Control emparejado: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-R1-10k
- Variante con profesor gpt-oss-120b: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
