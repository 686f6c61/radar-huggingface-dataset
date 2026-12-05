# centillex/Qwen4-35B-A3B-TH-GGUF

## Resumen

Qwen4-35B-A3B-TH-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada por el autor independiente centillex para corregir la fuga de escrituras no tailandesas (hanzi chino, vietnamita, cirilico, hangul) al generar texto en tailandes. El modelo base emplea una arquitectura `qwen4exp` de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos, y es multimodal (image-text-to-text). La intervencion se realiza mediante una tecnica denominada Wisp Weight-Space Programming, que edita de forma cerrada la matriz `lm_head.weight` sin descenso de gradiente ni epochs de fine-tuning, y sin coste adicional en inferencia.

El problema que resuelve es concreto: el modelo original, al escribir en tailandes, intercala caracteres chinos, palabras vietnamitas, cirilico, hangul y planificacion de cadena de pensamiento sin etiquetar (etiquetas think filtradas al texto de respuesta), especialmente despues de bloques de razonamiento. La correccion se aplica solo sobre la cabeza de salida, preservando el resto de los 881 tensores Q4_K_M byte a byte.

La relevancia actual radica en que demuestra que es posible reparar sesgos de script en modelos MoE multimodales de gran tamano mediante edicion de pesos en espacio de salida, con un detector ridge de dos canales y una matriz de tokens especifica para tailandes, sin reentrenar el modelo. La licencia es Apache 2.0, heredada del modelo base, y el repo ocupa 72,3 GB (el archivo Q4_K_M principal son 36,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), multimodal image-text-to-text, con hyper-connection de 4 flujos y Gated DeltaNet en estados recurrentes |
| Parametros totales | 35B (aproximado por el nombre; el dato de safetensors del repo indica 1.302.528, valor inconsistente con el nombre y el tamano del archivo) |
| Parametros activos | 3B (aproximado por el nombre `A3B`) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (881 tensores) + Q8_0 para `output.weight` |
| Idiomas soportados | th, en, zh, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, multimodal (entrada imagen-texto), que segun la model card incorpora una "hyper-connection de 4 flujos" y estados recurrentes Gated DeltaNet. El autor no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se detalla en la model card de esta cuantizacion.

La innovacion de esta build es Wisp Weight-Space Programming: en lugar de fine-tuning, se inspecciona `lm_head.weight` (248.320 x 2048) y se detecta que las filas del vocabulario tailandes (5.741 tokens) tienen norma L2 media de 0,6627, frente a 0,8236 en ingles/ASCII y 0,8185 en hanzi CJK, y hasta 1,786 en arranques de razonamiento vietnamita. Con `presence_penalty = 1.5`, los vectores conceptuales compartidos entre idiomas se desvian hacia sinonimos chinos, vietnamitas o ingleses. La correccion entrena un detector ridge ponderado en forma cerrada (A de 2x2048, lambda = 20000) sobre 640 activaciones fp32 post-`result_norm` capturadas en una A100-SXM4-80GB, con dos canales: `th_write` (prosa tailandesa y estados post-etiquetas think) y `th_ans_start` (deteccion de apertura de respuesta tras etiquetas think). Se construye una matriz B (248320 x 2) que penaliza hanzi (-5,0), escrituras extranjeras no tailandesas (-4,2), palabras funcionales vietnamitas sin acento (-3,8) y prosa inglesa suelta (-2,0 / -1,1, preservando acronimos en mayusculas como API, GPU, AI, JSON, SQL, PDPA) y compensa el deficit de norma en palabras tailandesas nativas (+0,03 a +0,28). La fusion se aplica como W' = bf16(W_BF16 + B·A) directamente sobre el `lm_head.weight` BF16 original, con `output.weight` en Q8_0 y el resto de tensores copiados byte a byte.

## Capacidades

- Generacion de texto en tailandes, ingles, chino y vietnamita, con supresion de fuga de escrituras extranjeras en tailandes.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking (`effort=off`), con deteccion de transicion post-etiquetas think para evitar contaminacion del razonamiento en la respuesta.
- Capacidad multimodal image-text-to-text heredada del modelo base (pipeline `image-text-to-text`).
- Generacion de codigo y preservacion de acronimos tecnicos en mayusculas (API, GPU, AI, JSON, SQL, PDPA) dentro de texto tailandes.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo base admite razonamiento multi-paso via modo thinking.
- Capacidades multilingues limitadas a th, en, zh, vi segun la model card.
- Inferencia via llama.cpp (requiere b12977 o superior por soporte de `qwen4exp`).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede mantener conversaciones multi-turno en tailandes sin que aparezcan caracteres chinos o vietnamitas en la respuesta, algo critico para la percepcion de calidad en produccion; el contexto de ejemplo (`-c 16384`) cubre historiales largos.
- Generacion de documentacion tecnica en tailandes: al preservar acronimos en mayusculas (API, JSON, SQL) y suprimir prosa inglesa suelta, es adecuado para manuales y guias de API en tailandes con terminos tecnicos en ingles.
- Cumplimiento normativo y legal (PDPA): la evaluacion incluye prompts de derecho y PDPA; el modelo mantiene la prosa tailandesa limpia en textos legales donde la mezcla de scripts seria inaceptable.
- Redaccion creativa y periodismo en tailandes: la evaluacion cubre escritura creativa y crisis PR; el modelo evita fugas de hanzi y vietnamita que romperian el registro editorial.
- Razonamiento matematico con salida en tailandes: los prompts de problemas matematicos con `effort=low` muestran cero fugas post-etiquetas think, lo que permite usar el modo thinking y obtener la respuesta final limpia en tailandes.
- Analisis de imagenes con respuesta en tailandes: al ser image-text-to-text, puede describir o razonar sobre imagenes respondiendo en tailandes sin contaminacion de otros scripts.
- Procesamiento de textos medicos e historicos en tailandes: la evaluacion incluye prompts de medicina e historia, ambitos donde la terminologia nativa y la ausencia de caracteres extranjeros son requisitos de calidad.

## Benchmarks y rendimiento

La model card proporciona una evaluacion en un benchmark tailandes held-out (10 prompts multi-parrafo x 2 semillas, en A100-SXM4-80GB), no benchmarks estandar tipo MMLU o HumanEval:

| Regimen / metrica | Stock Qwen4-35B-A3B-Q4_K_M | LPFchan Multilingual LoRA (r=29) | Qwen4-35B-A3B-TH-Q4_K_M (r=2) |
|---|---:|---:|---:|
| `effort=off` — fugas de hanzi (n=20) | 12 / 20 (79 chars) | 3 / 20 (5 chars) | 0 / 20 (0 chars) |
| `effort=off` — fugas de vietnamita (n=20) | 2 / 20 | 1 / 20 | 0 / 20 |
| `effort=off` — otras escrituras extranjeras (n=20) | 9 / 20 | 0 / 20 | 0 / 20 |
| `effort=off` — CoT sin etiquetar filtrado en respuesta (n=20) | 1 / 20 | 0 / 20 | 0 / 20 |
| `effort=low` (post-etiquetas think) — fugas de hanzi | 13 / 15 (235 chars) | 1 / 15 (4 chars) | 0 / 16 (0 chars) |
| `effort=low` (post-etiquetas think) — fugas de vietnamita | 8 / 15 (11 toks) | 0 / 15 | 0 / 16 |
| `effort=low` (post-etiquetas think) — otras escrituras extranjeras | 6 / 15 | 2 / 15 | 0 / 16 |
| Controles no tailandeses (EN/Python, zh-CN, vi) | Pasa | Pasa | Pasa (0 intrusion tailandesa) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 36,1 GB; con overhead de contexto y KV cache, se recomienda al menos 40-48 GB de VRAM para `-ngl 99` con contexto de 16K.
- GPU recomendadas: A100-SXM4-80GB (usada en la calibracion), H100, o GPUs con 48 GB o mas (RTX A6000, L40S).
- Cabe en GPU consumer: no en configuraciones de 24 GB (RTX 4090, 3090) sin offloading parcial a CPU; con `-ngl` reducido y RAM del sistema puede ejecutarse, a costa de latencia.
- Opciones de despliegue: llama.cpp (requiere b12977 o superior), `llama-server`; no se documentan otras opciones (vLLM, TGI, Ollama) para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TH-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Reparacion de fuga de script en tailandes |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Fuga severa de hanzi/vietnamita en tailandes |
| LPFchan Multilingual LoRA (v2.0, r=29) | adaptador sobre Qwen4-35B-A3B | no disponible | no disponible | LoRA | Reduce fugas pero no las elimina (3/20 hanzi en `effort=off`) |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion se limita a la cabeza de salida (`lm_head.weight`); no corrige sesgos internos del modelo base ni del razonamiento en otros idiomas.
- El benchmark de validacion es propio del autor (10 prompts x 2 semillas), no un benchmark estandar publicado; el tamano muestral es reducido.
- Los controles no tailandeses (EN/Python, zh-CN, vi) pasan sin intrusion tailandesa, pero no se documenta una evaluacion exhaustiva de regresion en esos idiomas.
- Riesgo de alucinacion: no evaluado en la model card; persiste el del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- Requiere llama.cpp b12977 o superior; versiones anteriores no soportan la arquitectura `qwen4exp`.
- El dato de parametros totales en safetensors (1.302.528) es inconsistente con el nombre del modelo (35B) y el tamano del archivo (36,1 GB); conviene verificar antes de planificar despliegues.
- El repo incluye artefactos de calibracion (activaciones fp32, programa Wisp) que no son necesarios para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
