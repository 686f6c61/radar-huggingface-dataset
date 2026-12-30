# eightman999/Jtoq-V1-X

## Resumen

Jtoq-V1-X es un modelo de vision-lenguaje (VLM) de tipo base, derivado de Qwen/Qwen3.5-9B-Base y publicado por el usuario eightman999 en Hugging Face. Su rasgo diferencial es una adaptacion profunda del tokenizador al japones: el vocabulario se reduce de 248.320 a 128.000 entradas eliminando scripts no japoneses ni ingleses y tokens de cola poco frecuentes, mientras que el vocabulario japones se multiplica por 8,8 (de 5.477 a 48.411 tokens kana y japones mixto mediante Continue-BPE). Como consecuencia, el modelo pasa de unos 9,4B a 8,42B parametros, al reducirse `embed_tokens` y `lm_head` de 2,03B a 1,05B, manteniendo intacta la torre de vision de 27 capas y los 33 tokens especiales de chat, VLM, tool, think y audio.

El objetivo es mejorar la eficiencia y el coste por caracter en japones: segun las mediciones del autor sobre un corpus de 4,08 millones de caracteres, la tasa de compresion mejora entre un 9 % y un 28 % segun el dominio, con una reduccion agregada del 17,81 % de tokens en japones, a cambio de un aumento del 4,26 % de tokens en ingles. Esto tiene impacto directo en longitud efectiva de contexto, coste de inferencia y velocidad de entrenamiento para aplicaciones japonesas.

Es relevante ahora porque demuestra que la adaptacion agresiva del tokenizador combinada con preentrenamiento continuado permite especializar un modelo regulatorio abierto y multilingue en japones con solo 700 millones de tokens adicionales, preservando las capacidades multimodales de la arquitectura original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5, con torre de vision de 27 capas, backbone de texto de 32 capas y tokenizador ByteLevel BPE modificado (Continue-BPE) |
| Parametros totales | ~8.424.152.304 (8,42B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y bfloat16; el autor no documenta formatos cuantizados) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura multimodal de Qwen/Qwen3.5-9B-Base: un backbone de texto de 32 capas y una torre de vision (`model.visual.*`) de 27 capas, mas 33 tokens especiales compartidos de chat, VLM, tool, think y audio. La unica modificacion estructural es en `embed_tokens` y `lm_head`, que se recortan de 2,03B a 1,05B parametros al reducir el vocabulario a 128.000 entradas: 127.936 tokens BPE base (71.739 tokens originales de Qwen3.5 con cierre de merges exacto y 56.197 tokens japoneses inducidos por Continue-BPE), 33 tokens especiales (127.936-127.968) y 31 huecos de padding (127.969-127.999) para alineacion a 128. El autor declara roundtrip sin perdidas al 100 % bajo normalizacion NFC.

El preentrenamiento continuado es en dos etapas sobre 700 millones de tokens. La inicializacion copia exactamente los pesos de los tokens originales conservados y usa Fast Vocabulary Transfer (media de las filas de subtoken embeddings y `lm_head` originales, seleccionada por ablacion de BPB en el paso 0). La etapa 1 (150M tokens, 572 pasos) calienta `embed_tokens` y `lm_head` con `lr=2e-4`, decaimiento coseno, `seq_len=4096` y batch global de 262.144 tokens por paso, con backbone y ViT congelados. La etapa 2 (550M tokens, 2.098 pasos) desequianala el backbone de 32 capas (`lr=2e-5`) y las capas de embedding y salida (`lr=5e-5`), manteniendo bit-exactos `model.visual.*` y las filas de tokens especiales VLM. El corpus se compone de aproximadamente un 60,5 % japones general (FineWeb-2 Edu JA, FineWeb-2 JA, Wikipedia JA), 23,6 % ficcion y literatura japonesa (Narou SFW, Aozora Bunko) y 15,9 % ingles y codigo de replay (FineWeb-Edu EN, CodeParrot Clean). No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto y continuacion de texto en japones e ingles, con compresion superior en japones que la version base de Qwen3.5.
- Procesamiento de imagen mas texto (pipeline `image-text-to-text`) e inferencia multimodal directa mediante `AutoProcessor` con `images=[...]`.
- Tokenizacion sin perdidas bajo NFC con cierre completo de merges BPE.
- Compatibilidad con tokens especiales de chat, tool calling, razonamiento think y audio heredados de Qwen3.5 (33 tokens remapeados de forma consistente).
- Capacidades de codigo y texto en ingles mantenidas a traves del replay (15,9 % del corpus de CPT).
- Adecuado como modelo base para SFT, DPO o RL posteriores y para preentrenamiento continuado adicional.
- No es un modelo instructivo ni afinado para agentes: no dispone de post-entrenamiento documentado.

## Casos de uso

- Preentrenamiento continuado especifico de dominio en japones: el vocabulario expandido reduce el coste por caracter y permite continuar entrenando sobre corpus legales, clinicos o industriales con menos tokens por documento.
- Procesamiento de documentos japoneses escaneados con OCR y analisis conjunto: el pipeline `image-text-to-text` permite recibir la imagen y producir resumen o extraccion, con la torre de vision congelada y operativa.
- Generacion de codigo y asistencia tecnica en ingles: la parte de replay en ingles y codigo mantiene capacidades de continuacion de codigo, aunque con una pequena penalizacion de tokens en ingles.
- Construccion de asistentes conversacionales en japones tras SFT: los tokens de chat y tool estan preservados y remapeados, por lo que un afinado posterior con SFT puede aprovechar plantillas de conversacion y function calling.
- Investigacion en tokenizacion eficiente para lenguas de bajos recursos: el modelo sirve como estudio de caso documentado de Continue-BPE y Fast Vocabulary Transfer con evaluacion cruzada por BPB y BPC.
- Base para adaptacion multimodal en productos japoneses (busqueda visual, moderacion de imagenes con texto): la combinacion de torre de vision intacta y tokenizador japones optimizado reduce el coste de contexto en japones.
- Evaluacion comparativa de modelos VLM bajo metricas agnosticas de tokenizador (BPB, BPC): los puntos de control intermedios publicados (Step 0, Stage 1, Final) permiten analizar el efecto del CPT.

## Benchmarks y rendimiento

El autor publica evaluacion de compresion de tokenizador y de perdida de lenguaje mediante BPB (bits por byte UTF-8) y BPC (bits por caracter) sobre documentos crudos, que son agnosticos al tokenizador. No se publican benchmarks estandar como MMLU, HumanEval o GSM8K.

Compresion de tokenizador frente a Qwen3.5-9B-Base sobre `eval_v2` (4,08 millones de caracteres):

| Dominio | Qwen3.5-9B-Base (248k) c/tok | Jtoq-V1-X (128k) c/tok | Reduccion de tokens |
|---|---:|---:|---:|
| Kokkai (actas de la Dieta) | 2,012 | 2,784 | -27,75 % |
| Aozora Bunko (limpio) | 1,451 | 1,900 | -23,62 % |
| Dialogo | 1,863 | 2,400 | -22,38 % |
| FineWeb JA | 1,826 | 2,266 | -19,44 % |
| Wikipedia JA | 1,576 | 1,927 | -18,20 % |
| Japanese PD | 1,238 | 1,460 | -15,18 % |
| LLM-jp | 2,208 | 2,426 | -8,98 % |
| Total JA (4,08M chars) | 1,572 | 1,913 | -17,81 % |
| Ingles SWE (referencia) | 3,120 | 2,992 | +4,26 % tokens |

Evaluacion cross-tokenizer (80 documentos retenidos por suite; menor es mejor):

| Checkpoint | eval_ja_general BPB / BPC (c/t) | eval_ja_novel BPB / BPC (c/t) | eval_en_code BPB / BPC (c/t) |
|---|---:|---:|---:|
| Qwen3.5-9B-Base (248k baseline) | 0,6430 / 1,8141 (1,837) | 1,0083 / 2,9989 (1,489) | 0,3273 / 0,3332 (3,542) |
| Jtoq-V1-X Step 0 (FVT init) | 1,2072 / 3,4073 (2,275) | 1,7377 / 5,1687 (1,944) | 0,3596 / 0,3651 (3,491) |
| Jtoq-V1-X Stage 1 (150M tok) | 0,7063 / 2,0043 (2,275) | 1,0462 / 3,1156 (1,944) | 0,3529 / 0,3561 (3,491) |
| Jtoq-V1-X Final (700M tok) | 0,6668 / 1,8820 (2,275) | 0,9754 / 2,9013 (1,944) | 0,3471 / 0,3524 (3,491) |

Lectura directa: en general japones el modelo final queda ligeramente por encima del baseline (0,6668 frente a 0,6430 BPB), mientras que mejora en novela japonesa (0,9754 frente a 1,0083) y en ingles/codigo (0,3471 frente a 0,3273, es decir, empeora ligeramente en este ultimo). El autor no publica evaluaciones de tareas (razonamiento, matemáticas, QA).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. A 8,42B parametros en bfloat16 (2 bytes por peso) se requieren aproximadamente 16,9 GB solo de pesos, cifra coherente con el tamano del repositorio (16,9 GB). Cargar en FP32 ronda los 33,7 GB.
- GPU recomendadas: no indicadas por el autor. Los modelos de ~9B en bfloat16 suelen ejecutarse en H100 80 GB, A100 40/80 GB o, con cuantizacion int8/int4, en GPUs de 24 GB como RTX 4090 o L40S. No hay ejecuciones publicadas que confirmen estas cifras.
- Consumer GPU: no hay datos publicados de ejecucion en consumer GPU. Por peso bruto en bfloat16 (16,9 GB), un unico 4090 de 24 GB resultaria justo y dependera de la cuantizacion empleada, que el autor no documenta.
- Opciones de despliegue: el autor solo documenta transformers (`AutoProcessor`, `Qwen3_5ForConditionalGeneration`, `torch_dtype=torch.bfloat16`, `device_map="auto"`). No menciona vLLM, llama.cpp, Ollama ni TGI, y el modelo no tiene pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Qwen/Qwen3.5-9B-Base | ~9,4B | no disponible | no disponible en la informacion proporcionada | Hugging Face | Modelo base del que se deriva; 248.320 tokens de vocabulario |
| Jtoq-V1-X | ~8,42B | no disponible | Apache-2.0 | Hugging Face | Vocabulario de 128.000 tokens, -17,81 % de tokens en japones |
| Otros VLM base abiertos de ~9B | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

No se dispone de cifras de rendimiento en tareas (MMLU, HumanEval, GSM8K) de Jtoq-V1-X ni de comparativas con otros VLM de tamano similar, por lo que la comparativa queda limitada a parametros, vocabulario y compresion de tokenizador.

## Limitaciones y advertencias

- Es un modelo base (CPT), no instruido: no responde a instrucciones ni tiene post-entrenamiento de seguridad, alineacion o preferencias; requiere SFT/DPO antes de uso en produccion conversacional.
- Riesgo de alucinacion inherente a modelos base; no hay evaluaciones de fidelidad ni de generacion segura.
- El vocabuario reduce drasticamente los tokens de script no japones ni ingles: para chino, coreano, arabe, cirilico u otros alfabetos la tokenizacion sera ineficiente o degradada.
- En ingles y codigo hay un incremento del 4,26 % de tokens y un empeoramiento de BPB (0,3471 frente a 0,3273), por lo que no es un modelo optimo para cargas en ingles.
- La longitud de contexto no esta documentada; no se puede garantizar el comportamiento en secuencias largas ni la longitud maxima soportada por el tokenizador adaptado.
- Los pesos del modelo de vision y los tokens especiales VLM se mantienen bit-exactos tras el CPT: si el modelo base tiene sesgos en vision o en tool calling, se heredan intactos.
- Datos de arquitectura como atencion, tipo de posicional o licencia de la version base de Qwen3.5 no constan en la informacion proporcionada; se recomienda verificar la licencia y las condiciones del modelo base antes de uso comercial.
- No se publican resultados en benchmarks estandar ni mediciones de latencia, throughput o despliegue en vLLM/Ollama, por lo que las estimaciones de coste deben obtenerse mediante pruebas propias.
- El modelo tiene 0 descargas y 0 likes en Hub y fue creado el 29 de diciembre de 2026: no existe comunidad, issues ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/Jtoq-V1-X
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
