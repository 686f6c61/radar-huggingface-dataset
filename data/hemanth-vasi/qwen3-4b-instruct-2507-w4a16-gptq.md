# Hemanth-Vasi/Qwen3-4B-Instruct-2507-W4A16-GPTQ

## Resumen
Qwen3-4B-Instruct-2507-W4A16-GPTQ es una version cuantizada a 4 bits de los pesos (W4A16) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario Hemanth-Vasi en Hugging Face. La cuantizacion se ha realizado con GPTQ mediante llm-compressor y se distribuye en formato compressed-tensors, pensado para inferencia de baja memoria y baja latencia en vLLM.

El modelo base es un transformer de 4.000 millones de parametros de la familia Qwen3 en su revision Instruct-2507, orientado a generacion de texto conversacional. La cuantizacion reduce el tamano de pesos de aproximadamente 7,64 GiB en BF16 a unos 2,48 GiB, lo que permite ejecutarlo en GPU de consumo y en entornos de servidor con VRAM limitada.

Su relevancia radica en que ofrece un compromiso medido entre ahorro de memoria y calidad: la evaluacion publicada con lm-eval (limite de 100 muestras) muestra una caida de solo 0,01 en gsm8k y sin variacion en arc_challenge frente al modelo BF16, ademas de una mejora de la latencia TTFT en GPU L4.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, 36 capas, 252 proyecciones Lineales) |
| Parametros totales | 4.000 millones (4.0B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ, formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GPTQ de Qwen/Qwen3-4B-Instruct-2507. Se ha aplicado GPTQModifier en modo W4A16 sobre todas las capas Lineales del modelo base (252 proyecciones en 36 capas de transformer). La capa lm_head y los embeddings compartidos se mantienen en precision completa. El resultado en disco pasa de unos 7,64 GiB en BF16 a aproximadamente 2,48 GiB en W4A16.

La calibracion se realizo con el split train_sft del dataset HuggingFaceH4/ultrachat_200k, usando 256 muestras barajadas en formato de conversacion con max_seq_length=2048. No se ha publicado informacion sobre el entrenamiento del modelo base en la model card proporcionada (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos quedan como no disponibles.

## Capacidades
- Generacion de texto conversacional multi-turno en el idioma del modelo base (idiomas no disponibles en la informacion proporcionada).
- Razonamiento y matematicas: la evaluacion incluida (gsm8k 5-shot) sugiere buen rendimiento en tareas aritmeticas.
- Comprension lectora y conocimiento general: la evaluacion de arc_challenge (0-shot) se usa como referencia de capacidades generales.
- Inferencia acelerada con vLLM y server compatible con la API de vLLM (endpoints_compatible).
- Uso a traves de la libreria transformers y de text-generation-inference segun las etiquetas del repositorio.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Chatbots de atencion al cliente: el modelo puede gestionar conversaciones multi-turno y su huella de memoria reducida (unos 2,48 GiB) permite desplegarlo en GPU NVIDIA L4 24GB con baja latencia de primer token.
- Asistente aritmetico o de resolucion de problemas: el rendimiento medido en gsm8k (0,90 exact match) lo hace adecuado para tutorizacion o generacion de explicaciones paso a paso sobre problemas matematicos basicos.
- Despliegue en entornos de GPU de consumo: con 2,48 GiB de pesos, es candidato para ejecutarse en tarjetas de gama media como la RTX 4090 o incluso en GPU con menos VRAM, siempre que se verifique el formato y el runtime soportado.
- Servidor de inferencia con vLLM: la compatibilidad con el comando `vllm serve` permite integrarlo en un backend OpenAI-compatible para aplicaciones web.
- Clasificacion o extraccion de informacion en pipelines internos: la caida minima de calidad frente al BF16 en las metricas publicadas sugiere que puede usarse como modelo de referencia en tareas auxiliares de generacion.
- Prototipado academico o investigacion: la cuantizacion reduce el coste de experimentacion y la licencia Apache 2.0 facilita su incorporacion en proyectos de codigo abierto.

## Benchmarks y rendimiento
Resultados publicados en la model card con lm-eval (limite de 100 muestras):

| Benchmark | Metrica | BF16 baseline | W4A16 (GPTQ) | Delta |
|---|---:|---:|---:|---:|
| gsm8k (5-shot) | exact_match (strict) | 0,91 | 0,90 | -0,01 |
| arc_challenge (0-shot) | acc_norm | 0,53 | 0,53 | 0,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval y otros) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: el repositorio ocupa 2,7 GB y los pesos W4A16 se estiman en unos 2,48 GiB (dato publicado en la model card). A ello hay que sumar el consumo de la KV cache segun la longitud de contexto y el batch.
- GPU recomendadas: NVIDIA L4 24GB es la plataforma en la que se midio la latencia; otras GPU con al menos 8-12 GB de VRAM deberian ser suficientes para inferencia individual.
- GPU de consumo: el modelo cabe en GPU consumer (por ejemplo RTX 4090 o tarjetas con 8-16 GB), siempre que el runtime soporte el formato compressed-tensors/GPTQ.
- Opciones de despliegue: vLLM (comando `vllm serve Hemanth-Vasi/Qwen3-4B-Instruct-2507-W4A16-GPTQ --max-model-len 4096`), transformers y text-generation-inference segun las etiquetas del repositorio. Compatibilidad con llama.cpp u Ollama no disponible en la informacion proporcionada.
- Latencia: TTFT medio del servidor vLLM en L4 24GB con carga lm-eval: 108,2 ms (W4A16) frente a 147,8 ms (BF16). Throughput no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (BF16 original) | 4,0B | no disponible | gsm8k 0,91; arc_challenge 0,53 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-W4A16-GPTQ | 4,0B (pesos 4 bits) | no disponible | gsm8k 0,90; arc_challenge 0,53 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (AWQ, otras GPTQ) | 4,0B | no disponible | no disponible | Apache 2.0 (en principio) | no disponible |

## Limitaciones y advertencias
- Evaluacion con `--limit 100`: las metricas publicadas se basan en un subconjunto pequeno de lm-eval, por lo que pueden no representar el rendimiento completo.
- Riesgo de alucinacion: como modelo generativo de 4B, puede producir contenido incorrecto o inventado, especialmente en dominios especializados.
- Idiomas soportados no disponibles en la informacion proporcionada: conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Restricciones de licencia: la licencia publicada es Apache 2.0, aunque debe verificarse la licencia del modelo base antes de su uso comercial.
- Cuantizacion W4A16: la precision reducida de pesos puede degradar tareas no evaluadas; no hay garantia de que la caida sea igual de pequena fuera de gsm8k y arc_challenge.
- Formato compressed-tensors/GPTQ: no es compatible con todos los runtimes; llama.cpp y Ollama no figuran como soportados en la informacion disponible.
- Contexto y sesgos: no hay datos publicados sobre sesgos ni sobre la longitud maxima de contexto soportada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Hemanth-Vasi/Qwen3-4B-Instruct-2507-W4A16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- llm-compressor: https://github.com/vllm-project/llm-compressor
