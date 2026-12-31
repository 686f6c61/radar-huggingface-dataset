# ASPal8/ajoy-150m-chat

## Resumen

ajoy-150m-chat es el modelo conversacional de la serie Nadi (BanglaLLM) desarrollado por ASPal8, un modelo de lenguaje causal de 149,06 millones de parametros entrenado desde cero con enfoque principal en bengala (95 % bengala / 5 % ingles). Se trata de un ajuste por instrucciones (SFT) sobre el modelo base ASPal8/ajoy-150m-base, con datos bengalies de Cohere Aya, enmascaramiento de perdida solo en la respuesta y una mezcla de replay del 15 % para reducir el coste de alineamiento.

Resuelve un problema especifico: disponer de un modelo conversacional ligero, totalmente abierto (Apache 2.0) y entrenado nativamente en bengala, con tokenizador propio y soporte correcto de la ortografia bengali (ZWJ/ZWNJ, matras, conjunciones). Su relevancia radica en que la mayoria de los modelos pequenos multilingues tratan el bengala como idioma secundario con tokenizadores ineficientes; aqui la fertilidad es de 1,233 tokens por palabra.

Arquitectura Qwen3ForCausalLM de 18 capas, 768 de dimension oculta, GQA 12Q/4KV, QK-Norm, SwiGLU, RoPE y embeddings atados, con una ventana de contexto de 2048 tokens. Es un modelo de investigacion y experimentacion, no apto para tareas factuales de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, 18 capas, 768 hidden, GQA 12Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 149.059.584 (149,06 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible de forma explicita; el repo incluye pesos safetensors y ONNX (tamano del repo 0,4 GB) |
| Idiomas soportados | bengala (bn) e ingles (en) |
| Licencia | Apache 2.0 (con terminos de datos de origen: CC BY-SA 4.0, ODC-By 1.0, Apache 2.0) |
| Formato de pesos | safetensors, ONNX; tokenizador SentencePiece (`spm.model`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso con la configuracion de Qwen3: 18 capas, dimension oculta de 768, atencion con query compartida por grupos (12 cabezas de query y 4 de key/value), normalizacion QK-Norm, activacion SwiGLU, RoPE y embeddings atados entre entrada y salida. El tokenizador es un SentencePiece Unigram propio de 32.768 tokens con fertilidad de 1,233 tokens por palabra en bengala, seguro ante ZWJ y con tokens ChatML reservados.

El preentrenamiento desde cero uso una mezcla del 95 % bengala (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y un 5 % de ingles limpio (FineWeb-Edu, Wikipedia). Las salvaguardas de limpieza incluyen normalizacion NFC segura para bengala conservando ZWJ/ZWNJ (por ejemplo `র‍্যাব`), eliminacion explicita de caracteres asamés (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicacion entre fuentes. El ajuste conversacional se realizo con datos bengalies de Cohere Aya (Apache 2.0), enmascaramiento `-100` solo sobre la respuesta del asistente y una mezcla de replay del 15 % del preentrenamiento para minimizar el deterioro de capacidades. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto multi-turno en bengala con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Instrucciones basicas en bengala: listas numeradas, explicaciones breves, resumenes y rellenado de huecos.
- Identidad definida como asistente bengali (responde correctamente a "tumi ke?").
- Capacidad limitada de mezcla de codigo bengali-ingles (code-switching tecnico).
- Generacion de texto en ingles en menor medida (solo 5 % de la mezcla de entrenamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- No se documenta uso de decodificacion especulativa.

## Casos de uso

- Prototipado de chatbots bengalies: el modelo genera respuestas coherentes de varias frases en bengala con formato ChatML y hasta 2048 tokens de contexto, adecuado para evaluar pipelines de atencion al cliente en fase de investigacion.
- Investigacion sobre tokenizacion de lenguas indicas: su tokenizador SentencePiece de 32.768 tokens con fertilidad de 1,233 tokens por palabra sirve como referencia para comparar estrategias de vocabulario en bengala.
- Experimentos de alineamiento con bajo coste computacional: con 149 M de parametros puede ajustarse en una unica GPU consumer, lo que permite estudiar tecnicas de SFT, enmascaramiento de perdida y replay sin grandes presupuestos.
- Generacion de texto educativo en bengala: el modelo produce listas, explicaciones breves y borradores de ejercicios (como se muestra en los ejemplos de identidad, listas y cultura del model card).
- Entrenamiento y evaluacion de destilacion: puede actuar como estudiante en experimentos de destilacion desde modelos mayores hacia bengala, comparando perplejidad y precision en `belebele_bn` y `global_mmlu_bn`.
- Integracion en aplicaciones web ligeras: los pesos ONNX y safetensors permiten despliegues embebidos o en el navegador (Transformers.js con `tokenizer.json` con `byte_fallback=True`) para demos y prototipos de bajo consumo.
- Benchmarking de modelos indicos: su perplejidad en dominios retenidos (`val_wiki` 27,01; `val_web` 26,77; `val_en` 22,68; `sft_val_answer` 18,29) sirve como linea base para modelos bengalies pequenos.

## Benchmarks y rendimiento

Perplejidad en dominios retenidos (publicada en el model card):

| Split | Loss | Perplexity | Bits/Token |
|---|---:|---:|---:|
| `val_wiki` | 3,2960 | 27,01 | 4,755 |
| `val_web` | 3,2874 | 26,77 | 4,743 |
| `val_en` | 3,1214 | 22,68 | 4,503 |
| `sft_val_answer` | 2,9064 | 18,29 | 4,193 |

Benchmarks estandar en bengala (zero-shot):

| Benchmark | Metrica | Puntuacion | Linea base aleatoria | Muestras |
|---|---|---:|---:|---:|
| `belebele_bn` | acc_norm | 26,67 % | 25,0 % | 300 |
| `global_mmlu_bn` | acc_norm | 25,33 % | 25,0 % | 300 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-0,8 GB en bfloat16 (149 M de parametros a 2 bytes por peso), menos de 0,4 GB en int8. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con amplio margen; tambien CPU.
- Cabe en GPU consumer sin dificultad, incluso en GPU integradas y en el navegador mediante ONNX/Transformers.js.
- Opciones de despliegue: transformers, text-generation-inference (el repo tiene el tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se convierte a GGUF (no publicado), y Transformers.js con `tokenizer.json`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| ajoy-150m-chat | 149,06 M | 2048 | bn, en | Apache 2.0 | Perplexity 18,29-27,01; belebele_bn 26,67 %; global_mmlu_bn 25,33 % |
| ajoy-150m-base | 149,06 M | no disponible | bn, en | no disponible | Modelo base del que deriva el chat; sin metricas de chat |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables para contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Con 149,06 M de parametros no memoriza de forma fiable hechos del mundo: el model card muestra errores factuales sin editar (atribuye el Durga Puja de Bengala Occidental a Bangladesh y fecha la independencia de la India el 1 de enero de 1947 en lugar del 15 de agosto).
- Riesgo de alucinacion en fechas, geografia y detalles tecnicos; no apto para tareas de alto riesgo ni respuestas factuales.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgo de idioma: entrenado al 95 % en bengala; el rendimiento en ingles es inferior y la mezcla de codigo puede degradarse.
- Filtrado explicito de asamés (`ৰ`, `ৱ`) en los datos: el modelo no esta pensado para asamés y podria comportarse de forma deficiente en ese idioma.
- Puntuaciones en benchmarks cercanas a la linea base aleatoria (`belebele_bn` 26,67 % frente a 25,0 %; `global_mmlu_bn` 25,33 % frente a 25,0 %): no usar para tareas de razonamiento o conocimiento.
- Licencia Apache 2.0 en pesos y codigo, pero sujeta a las condiciones de los datos de origen: CC BY-SA 4.0 (Wikipedia), ODC-By 1.0 (FineWeb-2 y FineWeb-Edu), Sangraha (bengali verificado) y Cohere Aya (Apache 2.0).
- Uso previsto por el autor: investigacion abierta, educacion y experimentacion ligera; no para produccion con requisitos factuales.
- No se documenta soporte de tool calling, agentes ni cuantizaciones prepublicadas en GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-chat
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
