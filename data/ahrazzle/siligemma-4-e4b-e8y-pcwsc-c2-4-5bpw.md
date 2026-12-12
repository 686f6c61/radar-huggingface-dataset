# ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw

## Resumen

SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw es una cuantizacion de 4,5 bits por peso del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario ahrazzle bajo licencia Apache 2.0. El checkpoint empaqueta las 342 proyecciones lineales del modelo de lenguaje (3.945.267.200 pesos) en el formato de retículo Gosset E8 denominado SQ4_E8Y, mientras que embeddings, normas, torres de vision y audio y cabezas no lineales se mantienen en bfloat16. El resultado es un checkpoint de 11,6 GB en disco (10,76 GiB) frente a los 16,04 GiB del modelo de referencia, una compresion de 1,49x sobre el total.

El interes tecnico del release no esta en la cuantizacion en si, sino en el analisis que lo motiva: el autor documenta que Gemma-4-E4B-it contiene proyecciones de anchura reducida (per_layer_input_gate, per_layer_projection y proyecciones de atencion estrechas) cuyas matrices de Gram de activacion colapsan a rango efectivo tan bajo como 1,00, lo que rompe la cuantizacion Hessiana estandar. La solucion combina amortiguamiento Wishart, escalado por canal en orden no conmutativo respecto a la rotacion Hadamard de bloque 8, un guard de rango bajo que sustituye el error feedback de Cholesky por proyeccion E8 estatica cuando el rango efectivo baja de 32, y empaquetado directo en registros del reticulo E8.

Es un artefacto de investigacion (tag research), no un modelo entrenado desde cero: hereda las capacidades del Gemma-4-E4B-it original, incluida la entrada image-text-to-text, y solo modifica la representacion numerica de los pesos lineales. Su relevancia actual es doble: demuestra que la cuantizacion a 4,5 bpw puede mantener perplejidad cercana a BF16 en un modelo multimodal con proyecciones problematicas, y publica una ablacion controlada de cinco brazos con recibos de benchmark verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con cuantizacion de reticulo Gosset E8 |
| Parametros totales | 6.887.229.258 |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SQ4_E8Y a 4,5044 bpw (payload de 144 bytes por 256 pesos = 4,5000 bpw, mas escalas inversas de columna FP16); embeddings, normas, torres de vision y audio en bfloat16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 11,6 GB) |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-E4B-it, un transformer multimodal de tipo Gemma4ForConditionalGeneration con 42 capas de lenguaje y 342 proyecciones lineales cuantizables. Este release no reentrena ni hace fine-tuning: aplica una pasada unica de cuantizacion post-entrenamiento sobre el checkpoint instruct original. El empaquetado SQ4_E8Y usa superbloques de 256 pesos que ocupan 144 bytes cada uno: una super-escala FP32, 8 sub-escalas uint8, una mascara de coset de 32 bits y 128 bytes de nibbles de 4 bits con paridad par. La verificacion offline sobre los 493.158.400 bloques E8 confirma cero violaciones de paridad y una diferencia maxima de roundtrip de escala FP16 de 0,00390625.

La innovacion tecnica esta en el pipeline de cuantizacion, que fusiona cuatro mecanismos en una sola pasada. Primero, amortiguamiento Wishart: el escalado por columna usa covarianza amortiguada H_col + 0,015·h̄·I y el error feedback usa H_a = H + 0,15·h̄·I en precision Gram FP64, eliminando las 18 factorizaciones de Cholesky fallidas que aparecen con GPTQ sin amortiguar. Segundo, guard de escalado por canal en orden exacto no conmutativo: el escalado D_α se aplica estrictamente antes de la rotacion Hadamard de bloque 8, seleccionando el mejor MSE de salida E8 realizado entre α ∈ {0,0; 0,25; 0,375; 0,5} mas un fallback diadico potencia de 2 (253 capas eligieron α=0,5; 85 eligieron α=0,375; 2 eligieron α=0,25; 2 eligieron diadico α=0,5). Tercero, guard estatico de rango bajo: cuando el rango efectivo de la Gram de activacion cae por debajo de 32, el error feedback de Cholesky por superbloque 256 se sustituye automaticamente por proyeccion E8 estatica precondicionada (228 capas GPTQ ordenadas por activacion, 114 capas estaticas con guard de rango bajo, cero fallos de Cholesky). Cuarto, empaquetado directo en registros del reticulo E8 sin tablas de consulta.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del checkpoint instruct Gemma-4-E4B-it.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales ademas de texto.
- Razonamiento aritmetico basico verificado: el autor reporta el calculo exacto 17 x 23 = 391 bajo plantilla de chat y decodificacion greedy.
- Generacion de derivaciones tecnicas paso a paso en Markdown, segun los ejemplos archivados en chat_eval_verification.json.
- Soporte de modo thinking controlable mediante el parametro enable_thinking de la plantilla de chat (enable_thinking=False en las evaluaciones publicadas).
- Capacidad de recuperacion en contexto largo: 100% de acierto en NIAH con 9 preguntas en el brazo cuantizado.
- Idiomas: solo ingles declarado en la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de audio: la model card menciona torres de audio preservadas en bfloat16, pero no se detallan capacidades funcionales.

## Casos de uso

- Investigacion en cuantizacion de precisión reducida: sirve como referencia reproducible para estudiar el efecto del empaquetado E8 frente a GPTQ, AWQ y RTN en modelos multimodales con proyecciones de rango bajo, gracias a la ablacion de cinco brazos publicada.
- Despliegue de un modelo multimodal instruct en GPUs de gama alta con menor huella: el checkpoint de 10,76 GiB permite cargar el modelo completo donde el BF16 de 16,04 GiB no cabria junto a otros procesos, manteniendo perplejidad de WikiText-2 de 66,96 frente a 68,84 del original con grounding bos=2.
- Evaluacion de pipelines de vision-lenguaje en entornos de investigacion: al conservar las torres de vision intactas en bfloat16, se puede usar para probar flujos image-text-to-text sin reentrenar.
- Benchmarking de robustez out-of-domain: el autor publica perplejidad C4 OOD de 59,83 frente a 62,58 del BF16 con bos=2, lo que lo hace util como punto de comparacion en estudios de degradacion por cuantizacion.
- Prototipado de asistentes conversacionales en ingles con plantilla de chat: aplicando chat_template.jinja y decodificacion greedy se obtienen respuestas coherentes con derivaciones tecnicas, adecuadas para demos internas.
- Verificacion de recuperacion en contexto largo: el 100% en NIAH (9/9) lo hace apto para experimentos de needle-in-a-haystack donde se quiera medir si la cuantizacion preserva la atencion a largo alcance.
- Estudio de telemetria energetica en inferencia: el release incluye mediciones NVML a ~99 Hz en H200 SXM sobre decodificacion de 386 tokens, util para trabajos de eficiencia energetica.

## Benchmarks y rendimiento

Verificacion de recarga con grounding BOS (bos_token_id=2), 32.736 tokens por split:

| Brazo | WikiText-2 PPL (bos=2) | C4 OOD PPL (bos=2) |
|---|---:|---:|
| BF16 de referencia (google/gemma-4-E4B-it) | 68,8386 | 62,5761 |
| SQ4_E8Y convergido (este release) | 66,9615 (-1,8771) | 59,8317 (-2,7444) |

Ablacion controlada de 5 brazos, stream crudo sin formatear, 65.472 tokens por split, calibracion de 49.152 tokens, una NVIDIA H200 SXM:

| Brazo | WT2 PPL (raw) | C4 OOD PPL (raw) | MMLU (120 Q) | NIAH (9 Q) | Fallos Cholesky |
|---|---:|---:|---:|---:|---:|
| BF16 de referencia | 115,6760 | 224,3532 | 35,83% (43/120) | 100,0% (9/9) | — |
| RTN 4-bit (g=32) | 175,5831 | 211,6955 | 24,17% (29/120) | 100,0% (9/9) | — |
| AWQ sin guard (α=0,5) | 137,4431 | 223,4840 | 35,00% (42/120) | — | — |
| GPTQ sin amortiguar (a=0) | 110,3888 | 253,7199 | 31,67% (38/120) | — | 18 |
| SQ4_E8Y convergido (este release) | 114,1834 | 220,5647 | 32,50% (39/120) | 100,0% (9/9) | 0 |

Generacion con plantilla de chat oficial (enable_thinking=False, greedy, max_new_tokens=256): GSM8K 10/32 (31,25%). El autor atribuye los fallos restantes a explicaciones Markdown extensas que se truncan antes de la linea #### <answer> con el limite de 256 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en disco ocupa 10,76 GiB; con overhead de runtime (activaciones, cache KV, contexto) se debe prever margen adicional, aunque la informacion proporcionada no detalla una cifra exacta de VRAM en ejecucion.
- GPU recomendadas: el autor valido el modelo en NVIDIA H200 SXM; por tamano, cabe tambien en A100 de 40 GB y 80 GB, y en H100.
- GPU de consumo: con 10,76 GiB de pesos mas overhead, es plausible en RTX 4090 (24 GB) y RTX 3090 (24 GB); no se confirma en la informacion disponible para GPUs de 16 GB o menos.
- Opciones de despliegue: transformers con el runtime siliquant_e8y_runtime.py incluido por el autor; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato propietario.
- Latencia y throughput: no disponible. Solo se menciona telemetria NVML a ~99 Hz sobre decodificacion de 386 tokens en H200 SXM, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SiliGemma-4-E4B-E8Y (este release) | 6.887.229.258 | no disponible | SQ4_E8Y 4,5044 bpw | 32,50% (120 Q) | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (BF16) | no disponible en la informacion | no disponible | bfloat16 | 35,83% (120 Q) | no disponible en la informacion | Hugging Face |
| RTN 4-bit (g=32) sobre el mismo base | no disponible | no disponible | 4 bits grupo 32 | 24,17% (120 Q) | — | ablacion del autor |
| GPTQ sin amortiguar (a=0) sobre el mismo base | no disponible | no disponible | GPTQ | 31,67% (120 Q) | — | ablacion del autor |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son los brazos de la ablacion del propio autor sobre el mismo modelo base.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Formato propietario: SQ4_E8Y no es un formato estandar; requiere el runtime siliquant_e8y_runtime.py del autor y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita su uso en produccion convencional.
- Perdida de calidad medible: MMLU cae de 35,83% a 32,50% en la ablacion y GSM8K se queda en 31,25% con 256 tokens de generacion, con truncamiento de respuestas por verbosidad.
- Perplejidad en stream crudo: en la ablacion WT2 raw sube de 115,68 a 114,18 (mejora marginal) pero C4 OOD raw baja de 224,35 a 220,56, mientras que el brazo GPTQ sin amortiguar empeora C4 hasta 253,72; el comportamiento depende fuertemente del grounding bos=2, que es obligatorio para el checkpoint instruct.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; al ser una cuantizacion de un modelo instruct, hereda los sesgos y alucinaciones del base, no medidos en la informacion disponible.
- Uso comercial: la licencia es apache-2.0 segun la model card, pero el modelo base google/gemma-4-E4B-it puede tener sus propias condiciones; conviene verificar la licencia del base antes de un despliegue comercial.
- Artefacto de investigacion: el tag research y el caracter provisional de la telemetria (UNCONTROLLED_DATACENTER_PROVISIONAL_TELEMETRY) indican que no esta pensado como release de produccion estable.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados reportados.
- La model card no detalla longitud de contexto, composicion del dataset de calibracion mas alla de 49.152 tokens, ni comportamiento en tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de transformers: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
