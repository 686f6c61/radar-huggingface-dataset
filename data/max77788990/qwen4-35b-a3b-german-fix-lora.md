# Max77788990/Qwen4-35B-A3B-German-Fix-LoRA

## Resumen

Qwen4-35B-A3B German Fix LoRA es un adaptador LoRA de atencion disenado para corregir un problema concreto de code-switching en las respuestas en aleman del modelo base Qwen/Qwen4-35B-A3B: la filtracion de palabras en ingles y caracteres CJK dentro de frases alemanas. Lo desarrolla el usuario independiente Max77788990 y se publica bajo licencia Apache 2.0, la misma del modelo base. No es un modelo completo, sino un adaptador PEFT de rango 16 que se aplica sobre el modelo base ya entrenado.

El adaptador resuelve un fallo de calidad linguistica muy especifico pero relevante en produccion: el modelo base intercala terminos en ingles ("Das ist ein whole neuer Ansatz", "probably") y, en menor medida, caracteres hanzi sueltos dentro de palabras alemanas. El LoRA se entrena con pares de preferencia generados por el propio modelo base actuando como corrector, lo que permite reducir la tasa de respuestas con al menos una palabra en ingles del 63 % al 11 % en una evaluacion A/B emparejada de 62 respuestas alemanas.

El adaptador se distribuye en dos formatos: safetensors PEFT para transformers/Unsloth y GGUF f16 para uso directo en llama.cpp mediante `--lora`. Solo toca proyecciones de atencion y de Gated-DeltaNet (no los expertos), lo que lo hace ligero (22,2 millones de parametros, ~0,1 GB de repo) y compatible con apilamiento junto a otros adaptadores de capa de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B); solo proyecciones de atencion y Gated-DeltaNet |
| Parametros totales | 22.179.840 (adaptador); el modelo base Qwen4-35B-A3B es de 35B totales con 3B activos |
| Parametros activos | no disponible en la informacion proporcionada (el base es MoE A3B) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | LoRA en f16 (GGUF) y safetensors PEFT; entrenado con QLoRA 4-bit |
| Idiomas soportados | de (aleman); ingles y codigo como controles, sin germanizar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (f16 para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 y dropout 0, aplicado exclusivamente sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, in_proj_b, in_proj_a, out_proj`. Es decir, toca la atencion y las proyecciones de Gated-DeltaNet del modelo base, pero no las capas de expertos del MoE. Se entrena con QLoRA de 4 bits mediante Unsloth sobre el modelo base Qwen4-35B-A3B.

El entrenamiento usa un esquema de preferencias tipo ORPO: perdida NLL sobre la respuesta elegida menos un termino de preferencia (β·logsigmoid del log-odds ratio, con β = 0,1), restringido a los tramos donde la respuesta elegida y la rechazada difieren. Los pares se generan en dos rondas: la primera con 584 pares y la segunda con 1.357 pares, incluyendo 228 pares on-policy generados con el adaptador de la ronda 1. El conjunto de prompts son 822 (790 en aleman y 32 controles en ingles, traduccion y codigo), con 78 prompts A/B excluidos del entrenamiento. La deteccion de palabras en ingles usa hunspell (de_DE) y wordfreq (zipf_en ≥ 3,0 y diferencia zipf_en − zipf_de ≥ 1,5), ignorando codigo y URLs. Hiperparametros de la ronda 2: lr 1e-4, 2 epocas (329 pasos × 8 pares), warmup 15 pasos, longitud maxima 2048. La precision de preferencia en held-out sube de 0,545 a 0,864.

## Capacidades

- Correccion de code-switching en aleman: reduce palabras en ingles y caracteres CJK en respuestas generadas en aleman.
- Preservacion de terminos legitimos: mantiene nombres propios, codigo, URLs y prestamos aceptados ("Single Point of Failure", titulos de libros, nombres de instituciones).
- Control de idioma: las respuestas en ingles siguen en ingles; las traducciones y el codigo no se germanizan.
- Compatibilidad con modo thinking: evaluado con thinking activado en llama.cpp.
- Apilamiento con otros adaptadores: puede combinarse con adaptadores de capa de salida como LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA mediante `--lora a.gguf,b.gguf`.
- Ajuste de intensidad en tiempo de ejecucion: `--lora-scaled ...:0.8` permite modular el efecto.
- No anade capacidades nuevas de vision, audio, tool calling ni agentes; esas dependen del modelo base.

## Casos de uso

- Atencion al cliente en aleman: desplegar el modelo base con este LoRA para que las respuestas a usuarios germanoparlantes no mezclen terminos en ingles ni caracteres CJK, manteniendo un tono profesional y coherente en conversaciones multi-turno.
- Generacion de contenido editorial en aleman: redaccion de articulos, newsletters y textos de marketing donde la pureza idiomatica es un requisito de marca y la presencia de anglicismos no deseados penaliza la calidad percibida.
- Documentacion tecnica localizada: produccion de manuales y guias en aleman a partir de especificaciones, conservando terminos tecnicos en ingles cuando son estandar y evitando filtraciones accidentales.
- Asistentes conversacionales de dominio publico: chatbots de administracion o sanidad en aleman donde la mezcla de idiomas en una misma frase resulta confusa o poco fiable para el usuario final.
- Traduccion y postedicion: uso como capa de control sobre el modelo base para tareas de traduccion al aleman, verificando que la salida no contamine el texto meta con terminos de origen.
- Evaluacion de calidad linguistica en pipelines: integracion como paso de correccion en un pipeline de generacion alemana, con posibilidad de comparar A/B encendiendo y apagando el adaptador por peticion (scale 0/1) sin recargar el modelo.
- Investigacion sobre control de idioma en LLM: base reproducible para estudiar tecnicas de preferencia (ORPO) aplicadas a la correccion de code-switching en modelos multilingues.

## Benchmarks y rendimiento

Evaluacion A/B emparejada en llama.cpp b13017 (Qwen4-35B-A3B UD-Q6_K_XL + Engram Q8_0, adaptador conmutado por peticion con escala 0/1, sampling de produccion, thinking activado). 78 prompts no usados en entrenamiento: 62 en aleman (22 de evaluacion held-out y 40 sin usar) y 16 controles (ingles, codigo, traduccion).

| Metrica (62 respuestas en aleman) | Base | Ronda 1 | Ronda 2 (esta release) |
|---|---:|---:|---:|
| Respuestas con al menos una palabra en ingles | 63 % | 23 % | 11 % (7/62) |
| Palabras en ingles por 1.000 palabras | 3,25 | 0,98 | 0,24 |
| Respuestas con caracteres CJK (por ejecucion) | 14,5 | 1 | 1 |
| Respuestas con caracteres cirilicos (por ejecucion) | 0 / 1 | 1 | 0 |

Revision manual de los 7 aciertos de la ronda 2: 4 deslices reales (`symptoms`, `fewer`, `planned`, `lower`) y 3 terminos en ingles legitimos. Errores reales restantes: 5 de 62 respuestas (8 %). Controles: el ingles sigue en ingles, el codigo y las traducciones se mantienen correctos. Efectos secundarios: respuestas ~17 % mas largas y coste de ~6 % en velocidad de decodificacion en llama.cpp con LoRA en runtime (las pesos fusionados no tienen coste). Precision de preferencia held-out: 0,545 → 0,864; log-odds medio: 0,534 → 1,401.

## Requisitos de hardware

- El adaptador en si ocupa ~0,1 GB (22,2 M de parametros en safetensors; GGUF f16 equivalente), por lo que el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (el autor evalua con UD-Q6_K_XL y UD-Q8_K_XL).
- GPU recomendadas: no disponible en la informacion proporcionada para el base; el adaptador no impone requisitos adicionales.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`), transformers + PEFT (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`), Unsloth para entrenamiento y exportacion GGUF.
- Latencia y throughput: el LoRA en runtime cuesta ~6 % de velocidad de decodificacion en llama.cpp (medido en la ronda 1); los pesos fusionados no anaden coste.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Max77788990/Qwen4-35B-A3B-German-Fix-LoRA | LoRA (atencion/GDN) | 22,2 M (adaptador) | no disponible | Correccion de code-switching en aleman via ORPO | apache-2.0 |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (capa de salida, lm_head) | no disponible | no disponible | Amortiguacion de tokens no deseados en la salida para varios idiomas | no disponible |
| Qwen/Qwen4-35B-A3B (base) | MoE transformer | 35B totales / 3B activos | no disponible | Modelo base multimodal image-text-to-text | apache-2.0 |

El adaptador de LPFchan actua en la capa de salida y desde la v3.0 tambien amortigua palabras en ingles para idiomas de escritura latina; el de Max77788990 se entrena con pares de preferencia en aleman y actua solo en atencion/GDN, por lo que ambos son complementarios y pueden apilarse. La combinacion no ha sido medida por el autor.

## Limitaciones y advertencias

- No es una correccion completa: palabras en ingles poco frecuentes pueden colarse y algunos terminos legitimos en ingles se conservan a proposito.
- Entrenado y evaluado solo en aleman; otros idiomas no han sido probados.
- Evaluado unicamente en llama.cpp con UD-Q6_K_XL; otras cuantizaciones deberian comportarse de forma similar pero no se midieron.
- Las respuestas son ~17 % mas largas con el adaptador activo, lo que puede afectar a costes y latencia en produccion.
- El LoRA en runtime penaliza ~6 % la velocidad de decodificacion; conviene fusionar pesos para eliminar ese coste.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el adaptador no corrige la veracidad del modelo base.
- Sesgos: no documentados; el adaptador hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propios terminos que deben verificarse.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; proyecto independiente sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Issue de contexto: https://github.com/QwenLM/Qwen4/issues/15
- Adaptador complementario: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- PR de Unsloth para exportacion GGUF: unsloth PR #21389 (referenciado en la model card)
