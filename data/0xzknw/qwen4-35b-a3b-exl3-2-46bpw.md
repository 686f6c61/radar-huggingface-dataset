# 0xzknw/Qwen4-35B-A3B-EXL3-2.46bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.46bpw es una cuantizacion EXL3 de 2,46 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario 0xzknw mediante la herramienta MLXL3 y esta pensada para inferencia en ExLlamaV3 (CUDA) y en el motor MLXL3 (Apple Silicon). El objetivo es reducir un modelo MoE de 35.000 millones de parametros a unos 14,20 GB de pesos principales (mas una tabla de embeddings n-gram separada de 15,68 GB), manteniendo una divergencia KL baja frente al BF16 original.

El modelo base es un MoE con 35.000 millones de parametros totales de los que 32.200 millones son expertos enrutados y solo una fraccion pequena esta siempre activa (de ahi la denominacion A3B, en torno a 3.000 millones activos). Incorpora atencion lineal GatedDeltaNet combinada con atencion completa, un indexador, hiper-conexiones, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una torre de vision, lo que lo convierte en un modelo image-text-to-text. La cuantizacion es relevante porque permite ejecutar un MoE de este tamano en hardware de gama alta de consumo o en un Mac con suficiente RAM y SSD rapido, algo imposible con los pesos BF16.

La ficha del autor reporta una perplejidad de 7,592 frente a 7,479 del BF16 en wikitext-2, con un 84,19 % de acuerdo top-1, y supera en calidad a la cuantizacion de 2,0 bpw de SourceHat-Labs. Los datos de evaluacion se limitan a texto enciclopedico en ingles y no hay benchmarks de tareas ni evaluacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: atencion lineal GatedDeltaNet + atencion completa con indexador, hiper-conexiones, cabeza MTP y torre de vision |
| Parametros totales | 35.000 millones (modelo base); 7.092.521.456 en el safetensors de este repo (pesos cuantizados) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B del modelo base); 32.200 millones son expertos enrutados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2 bpw (expertos enrutados capas 8-31), 3 bpw (expertos capas 0-7 y 32-39), 4 bpw (atencion lineal, atencion completa, indexador, experto compartido, capa MTP), 8 bpw (cabeza de salida), 6 bpw (tabla n-gram); media de 2,47 bpw en el decodificador |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), compatible con exllamav3 y MLXL3; tabla n-gram en archivo separado `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa en las 24 capas centrales (capas 8-31) y 16 capas en los extremos (0-7 y 32-39). Combina atencion lineal GatedDeltaNet con atencion completa e indexador, ademas de hiper-conexiones, proyecciones PLE y una cabeza MTP para decodificacion especulativa. Incluye una torre de vision que lo habilita para tareas image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion EXL3 aplica un codebook `mul1` con `--out_scales auto` y tasas de bits enteras. Los expertos enrutados de las capas centrales reciben 2 bpw (media de 2,27 bpw por capa) y ocupan 4,93 GB; los de los extremos reciben 3 bpw (media de 3,22 bpw) y ocupan 4,90 GB, siguiendo el orden de asignacion "ends first" de ExLlamaV3. Las partes siempre activas usan 4 bpw (0,72 GB), la cabeza de salida 8 bpw (0,51 GB) y embeddings, hiper-conexiones, routers, proyecciones PLE y normas quedan sin cuantizar (1,79 GB). La calibracion emplea la mezcla estandar de ExLlamaV3 (250 filas x 2.048 tokens) y pondera las matrices de Hessian de los expertos por afinidad de enrutamiento (`-mae 0.01`). La tabla de embeddings n-gram (160 millones de filas x 128) se cuantiza a 6 bpw con el codec trellis n-gram de ExLlamaV3 y se guarda aparte en 15,68 GB, ya que solo se leen unas pocas filas por token.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text gracias a la torre de vision incluida sin cuantizar.
- Capacidad de codigo y matematicas propia del modelo base (no medida en esta cuantizacion).
- Soporte de tool calling y function calling segun el modelo base (no verificado en esta cuantizacion).
- Razonamiento multi-paso y uso como agente, sujeto a las capacidades del modelo base.
- Decodificacion especulativa mediante la cabeza MTP (cuantizada a 4 bpw, aunque su calidad como draft no se ha medido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: con el motor MLXL3 2.0.49 o superior, el modelo corre de forma nativa leyendo la tabla n-gram desde el SSD, lo que permite disponer de un MoE de 35.000 millones de parametros en un Mac con RAM suficiente para los 14,20 GB de pesos principales.
- Inferencia en GPU de consumo: los 14,20 GB de pesos principales caben en tarjetas de 16 GB o mas, y con la tabla n-gram en SSD permite servir un modelo multimodal de gran tamano sin infraestructura de centro de datos.
- Asistente conversacional multimodal: la torre de vision sin cuantizar y la plantilla de chat Jinja de Qwen4 permiten construir un chatbot que acepte imagenes y texto en conversaciones multi-turno.
- Prototipado de agentes con tool calling: al conservar las capacidades del modelo base y la cabeza MTP para decodificacion especulativa, sirve para probar flujos de agentes en local antes de escalar a versiones BF16.
- Investigacion en cuantizacion: la ficha incluye mediciones de divergencia KL y acuerdo top-k frente al BF16, lo que lo convierte en un punto de referencia para estudiar el impacto de distintas tasas de bits en un MoE.
- Evaluacion de calidad de cuantizaciones alternativas: al compararse directamente con la build de 2,0 bpw de SourceHat-Labs, es util para decidir que compromiso entre tamano y calidad conviene en un despliegue concreto.
- Generacion de codigo en pipelines locales: el modelo base soporta generacion de codigo y tool calling, y esta cuantizacion permite integrarlo en entornos de desarrollo sin GPU de centro de datos (rendimiento no medido en esta build).

## Benchmarks y rendimiento

| Modelo | Tamano texto (sin n-grams) | KL(BF16‖quant) | KL(quant‖BF16) | Acuerdo top-1 | Top-2 | Top-3 | Perplejidad |
|---|---|---|---|---|---|---|---|
| Este EXL3 2,46 bpw | 12,84 GB | 0,1755 | 0,1701 | 84,19 % | 57,12 % | 33,52 % | 7,592 (+0,113) |
| SourceHat-Labs 2,0 bpw | 12,35 GB | 0,2362 | 0,2272 | 81,25 % | 51,28 % | 27,62 % | 7,766 (+0,288) |
| BF16 oficial | — | 0 | 0 | 100 % | 100 % | 100 % | 7,479 |

Medido con `eval/model_diff.py` de ExLlamaV3 sobre 100 filas x 2.048 tokens de wikitext-2 test, una sola ejecucion por modelo. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) ni evaluacion humana en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 14,20 GB para los pesos principales (texto + MTP + torre de vision) mas 15,68 GB para la tabla n-gram, que puede residir en SSD y leerse por filas.
- GPU recomendadas: tarjetas CUDA con 16 GB o mas de VRAM para los pesos principales; el modelo requiere ExLlamaV3 con soporte Qwen4 (posterior a 1.6.9, commit `3843db68` o mas reciente).
- Consumer GPU: cabe en tarjetas de 16 GB o mas (por ejemplo, RTX 4080/4090 de 16-24 GB) siempre que la tabla n-gram se mantenga en SSD.
- Apple Silicon: soportado nativamente en MLXL3 engine 2.0.49 o superior, con la tabla n-gram leida desde el SSD.
- Opciones de despliegue: ExLlamaV3 (CUDA) y MLXL3 (Apple Silicon). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (perplejidad wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este EXL3 2,46 bpw | 35B MoE (7,09B en safetensors) | no disponible | 7,592 | Apache-2.0 | Hugging Face, ExLlamaV3/MLXL3 |
| SourceHat-Labs EXL3 2,0 bpw | 35B MoE | no disponible | 7,766 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 | 35B MoE | no disponible | 7,479 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion de calidad se limita a texto enciclopedico en ingles (wikitext-2); no se midieron otros idiomas ni codigo.
- Las filas evaluadas tienen como maximo 2.048 tokens, por lo que no se valida el comportamiento en contextos largos.
- Cada modelo se midio una sola vez, sin repeticiones, por lo que las cifras tienen ruido no cuantificado.
- No se probaron generacion libre, chat, tool calling ni vision; las cifras provienen de logits sobre texto fijo.
- La capa MTP se cuantizo pero no se midio la calidad de sus borradores para decodificacion especulativa.
- Solo se probo el entorno ExLlamaV3 descrito; no hay garantia de funcionamiento en otros motores.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son inherantes al modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Es necesario conservar `ngram_embedding.safetensors` en el directorio del modelo y usar una version de ExLlamaV3 con soporte Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/Qwen4-35B-A3B-EXL3-2.46bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Commit con soporte Qwen4: https://github.com/turboderp-org/exllamav3/commit/3843db68ce634d28129a09b5dd234e697127ca11
- Herramienta MLXL3: https://github.com/0xZKnw/mlxl3
- Cuantizacion de comparacion (SourceHat-Labs 2,0 bpw): https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw
