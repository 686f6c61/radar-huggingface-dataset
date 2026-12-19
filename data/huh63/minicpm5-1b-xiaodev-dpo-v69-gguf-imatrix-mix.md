# hUh63/MiniCPM5-1B-XiaoDev-DPO-v69-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v69 (GGUF, imatrix-mix) es una distribucion cuantizada en formato GGUF de un modelo de chat de aproximadamente 1.000 millones de parametros derivado de `openbmb/MiniCPM5-1B`. Lo publica el usuario `hUh63` y esta pensado para ejecutarse directamente con `llama.cpp`, sin adaptadores ni configuracion adicional. Se ofrece en cinco precisiones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), todas generadas a partir del mismo checkpoint bf16 fusionado y cuantizadas con una matriz de importancia (imatrix) y tipos mixtos por tensor.

El modelo parte de la arquitectura Llama del checkpoint base (hidden 1536, 24 capas, 16 cabezas de atencion, 2 cabezas KV, vocabulario de 130.560 tokens y embeddings no atados) y ha sido ajustado mediante LoRA sobre la base congelada, con una linea de SFT/DPO identificada como "XiaoDev" en su etapa v69. Su relevancia practica radica en que ocupa menos de 1 GB en Q4_K_M y algo mas de 1 GB en Q6_K, lo que permite inferencia local en CPU o en GPU de gama baja, con soporte de chino e ingles.

La version v69 corrige dos regresiones de la release anterior (v14): el rendimiento en aritmetica numerica libre y la degradacion en generacion de texto largo (longitud media de respuesta reducida a la mitad y autorrepeticion de 6-gramas multiplicada por un orden de magnitud). Para ello se amplia la capacidad LoRA y se recompone el mezclado de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (hidden 1536, 24 capas, 16 cabezas de atencion, 2 cabezas KV, vocabulario 130.560, embeddings no atados) |
| Parametros totales | 1.080.632.832 (~1,0 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y validado a <=1024 tokens en el arnes de evaluacion; contextos mas largos no probados |
| Tipos de cuantizacion | F16 (referencia), Q8_0, Q6_K, Q5_K_M, Q4_K_M, todas con imatrix y tipos mixtos por tensor |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | minicpm-model-license (etiquetada como `other`) |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de estilo Llama con 24 capas, dimension oculta de 1536, 16 cabezas de atencion y 2 cabezas KV (atencion agrupada por consultas), vocabulario de 130.560 tokens y embeddings no atados. El ajuste se realiza con LoRA sobre el modelo base congelado en bf16, calculando la perdida unicamente sobre el tramo de respuesta (los tokens del prompt estan enmascarados). No hay actualizaciones de parametros completos, ni fusion de pesos entre etapas, ni enrutado de modelos en inferencia.

El entrenamiento consta de tres etapas secuenciales sobre el mismo adaptador LoRA (r=32, alpha=64, aplicado a las 24 capas; la release anterior usaba r=16/alpha=32 en las capas 18-23). La etapa 1 parte de la base mas un adaptador SFT previo (LR 2e-5, 2 epocas, 435 items); la etapa 2 continua con LR 1e-5, 1 epoca y 495 items; la etapa 3 con LR 6e-6, 1 epoca y 619 items. Se usa AdamW (beta 0.9/0.95), weight decay 0.01, warmup lineal del 5% de los pasos, decaimiento coseno hasta el 10% del LR pico, batch size 1 sin acumulacion de gradientes, semilla 7 y computo bf16. La composicion de datos incluye unos 255 items nucleares de chat/formato/rechazo presentes en todas las etapas, entre 74 y 163 items de aritmetica (tablas de multiplicar, sumas 1..N, problemas verbales de dos pasos, porcentajes, descuentos, fracciones, orden de operaciones), 40 items de QA factual corta, 24 items de seguimiento estricto de instrucciones y un bloque en ingles (eleccion multiple, QA factual, problemas verbales, tareas de formato).

La cuantizacion se realiza con `llama-quantize` usando una imatrix generada con `llama-imatrix` sobre 6,4 MB de texto de calibracion (24 fragmentos de 512 tokens, con `--process-output` y `--parse-special`). Las recetas de tipos por tensor son: Q8_0 deja embeddings y capa de salida en F16; Q6_K sube a q8_0 `token_embd`, `attn_q`, `attn_k`, `attn_v`, `ffn_down` y la capa de salida; Q5_K_M sube esos mismos tensores a q6_K; Q4_K_M usa q5_K en `token_embd`, `attn_q` y `attn_k`, q6_K en `attn_v`, `ffn_down` y capa de salida, y Q4_K_M en el resto.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con plantilla de chat especifica sin bloque de razonamiento (`chat_template_nothink.jinja`).
- Aritmetica numerica basica y de varios pasos: tablas de multiplicar, sumas, porcentajes, descuentos, fracciones y orden de operaciones, incorporada explicitamente en el mezclado de datos de v69.
- Generacion de texto largo, con un bloque de escritura extensa anadido para mitigar la degradacion observada en v14.
- Seguimiento estricto de instrucciones y tareas de formato.
- QA factual de respuesta corta.
- Eleccion multiple y problemas verbales en ingles.
- Comportamiento de rechazo (refusal) entrenado en los items nucleares de chat.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional local en CPU: con Q4_K_M (746 MB) o Q5_K_M (836 MB) el modelo cabe en cualquier portatil y puede servir respuestas de chat en chino e ingles sin GPU dedicada, usando `llama.cpp` o bindings derivados.
- Clasificacion y respuesta factual corta en pipelines de datos: los 40 items de QA factual del entrenamiento permiten usarlo para extraer respuestas breves sobre documentos segmentados, siempre con contexto <=1024 tokens.
- Generacion de texto de formato controlado: tareas de seguimiento estricto de instrucciones y formatos, util para rellenar plantillas JSON o listas con estructura fija en aplicaciones internas.
- Prototipado de chatbots bilingues zh/en en entornos con restricciones de memoria: el par de idiomas cubre casos de soporte en chino e ingles con un unico archivo GGUF de ~1 GB.
- Evaluacion y experimentacion en investigacion: al ser un modelo de 1B con recetas de cuantizacion documentadas (imatrix, tipos por tensor), sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos pequenos.
- Educacion y tutoria basica de aritmetica: el bloque de aritmetica (multiplicaciones, sumas, porcentajes, descuentos) lo hace adecuado para ejercicios guiados de matematicas elementales, con verificacion humana de resultados.
- Razonamiento corto en aplicaciones embebidas: con F16 (2,17 GB) o Q8_0 (1,34 GB) se puede desplegar en dispositivos con poca VRAM o memoria unificada para tareas de generacion de texto de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre un conjunto independiente de 150 items comparando v69 con la release anterior (v14), pero no se incluyen las cifras en el texto proporcionado. Tampoco se aportan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en Q4_K_M, 0,84 GB en Q5_K_M, 1,05 GB en Q6_K, 1,34 GB en Q8_0 y 2,17 GB en F16, segun los tamanos de archivo publicados. A esto se suma la memoria de la cache KV, pequena dado el contexto de <=1024 tokens y las 2 cabezas KV.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060) es suficiente para todas las cuantizaciones; en Q4_K_M y Q5_K_M cabe incluso en iGPU con memoria unificada. Para F16 se recomienda al menos 4 GB de VRAM.
- Cabe en GPU consumer: si, en todas las cuantizaciones, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: `llama.cpp` (formato nativo), Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp y cualquier runtime que acepte GGUF. La model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponible. El autor indica que el entrenamiento se realizo en una unica maquina de CPU, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v69 (GGUF) | ~1,0 B | <=1024 tokens (validado) | zh, en | minicpm-model-license | GGUF (5 precisiones) | Fine-tune LoRA con DPO y aritmetica reforzada |
| openbmb/MiniCPM5-1B (base) | ~1,0 B | no disponible en la informacion | zh, en | minicpm-model-license | safetensors (HF) | Checkpoint base del que deriva este modelo |
| Otros modelos de ~1B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado: el modelo solo se ha entrenado y validado a <=1024 tokens; no hay garantias de comportamiento correcto con contextos mas largos.
- Solo chino e ingles: no se documenta soporte de castellano ni de otros idiomas, por lo que su uso en espanol no esta validado.
- Riesgo de alucinacion: es un modelo de 1B con QA factual corta en el entrenamiento; no se han publicado tasas de alucinacion ni evaluaciones de fidelidad.
- Aritmetica: aunque v69 anade datos aritmeticos, la model card reconoce que en v14 la aritmetica numerica libre se mantenia en el nivel del modelo base; no hay cifras publicadas de la mejora en v69.
- Licencia: `minicpm-model-license` (etiquetada como `other`), con enlace a la model card de `openbmb/MiniCPM5-1B`. Es necesario revisar sus terminos antes de uso comercial; no se detallan restricciones en la informacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Plantilla de chat especifica: debe usarse `chat_template_nothink.jinja`; no se documenta un modo con bloque de razonamiento.
- Cuantizacion: Q4_K_M es la variante mas pequena que, segun el autor, puntua dentro del ruido del modelo de referencia en su suite de 150 items; no se publican las cifras.
- Uso en produccion: al ser un fine-tune comunitario sobre una base de 1B, conviene validar el comportamiento en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v69-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Licencia: https://huggingface.co/openbmb/MiniCPM5-1B
