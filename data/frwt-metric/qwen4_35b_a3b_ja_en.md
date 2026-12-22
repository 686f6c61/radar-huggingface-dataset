# frwt-metric/Qwen4_35b_a3b_ja_en

## Resumen

Qwen4_35b_a3b_ja_en es un parche de pesos sobre el modelo oficial Qwen/Qwen4-35B-A3B-FP8 que anula 53.492 filas de la matriz `lm_head.weight` correspondientes a caracteres no japoneses ni ingleses (chino simplificado, cirílico, hangul, vietnamita y bytes UTF-8 truncados). El objetivo es reducir la aparición de caracteres extranjeros en las respuestas en japones e ingles sin alterar el comportamiento del modelo en el resto de casos. Lo publica el usuario frwt-metric y se apoya en el trabajo previo de executionakata (Qwen4-35B-A3B-ja-kit).

La relevancia es práctica: el modelo base Qwen4-35B-A3B-FP8, con arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos según la nomenclatura A3B), tiende a mezclar caracteres de otros alfabetos en respuestas en japones e ingles. Este parche corrige ese problema sin tocar las filas de japones, ingles ni codigo, y está pensado para usarse con vLLM (safetensors FP8), no con GGUF. No reduce el tamaño del modelo ni el consumo de VRAM: las filas anuladas siguen presentes en el fichero de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base Qwen/Qwen4-35B-A3B-FP8) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del modelo base en safetensors); el parche no modifica la cuantizacion |
| Idiomas soportados | ja, en |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) para scripts y README; Apache-2.0 para zero_rows.txt y el safetensors modificado |
| Formato de pesos | safetensors (un unico shard modificado: model-00032-of-00033.safetensors, ~4 GB) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es un parche post-entrenamiento sobre los pesos oficiales de Qwen/Qwen4-35B-A3B-FP8. La arquitectura subyacente es la del modelo base (MoE con 35B totales y 3B activos), pero la model card no aporta detalles adicionales sobre capas, atencion o datos de entrenamiento del modelo original.

La intervencion técnica consiste en poner a cero 53.492 filas de `lm_head.weight` (BF16, forma [248320, 2048]) mediante el script `apply_zero_rows.py`, que solo usa la biblioteca estándar de Python. El desglose de filas anuladas por tipo de carácter es: 25.464 de kanji chino simplificado, 18.580 de cirílico, 6.807 de hangul, 2.389 de latino (vietnamita) y 252 de bytes UTF-8 truncados. A diferencia de la versión `coding` de ja-kit, este parche no debilita las 92.205 filas de inglés: las deja con los valores oficiales. El script copia y reescribe únicamente `model-00032-of-00033.safetensors` y enlaza simbólicamente los 32 shards restantes. Se incluyen hashes sha256 de verificación antes y después de aplicar el parche.

## Capacidades

- Generacion de texto en japones e ingles heredada del modelo base Qwen4-35B-A3B-FP8.
- Supresion de caracteres chinos simplificados, cirilicos, hangul y vietnamitas en las respuestas mediante el anulado de filas de la capa de salida.
- Preservacion intacta de las filas de japones, ingles y codigo (no se aplica la debilitacion de ingles de ja-kit coding).
- Compatibilidad con vLLM en formato safetensors FP8 (no compatible con GGUF; para GGUF se recomienda el ja-kit original).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento del modelo base.
- El parche no anade capacidades nuevas: solo restringe la generacion de ciertos alfabetos.

## Casos de uso

- Generacion de texto en japones en produccion con vLLM: el parche reduce la aparicion de caracteres chinos o cirilicos mezclados en respuestas en japones, un problema documentado en el modelo oficial. Se aplica sobre el safetensors FP8 y se sirve con vLLM.
- Traduccion japones-ingles: en las pruebas del autor, cinco frases traducidas con este parche y con ja-kit coding dieron resultados identicos carácter a carácter, por lo que es adecuado para tareas de traduccion donde se quiere evitar contaminacion de alfabetos.
- Despliegue en GPU Blackwell (RTX PRO 6000, SM120): la model card recomienda combinarlo con el PR #75862 de vLLM, que acelera la inferencia FP8 (de 26,96 ms a 14,56 ms por paso en 8 paralelos según el autor del PR).
- Servicio de chat en japones con sampling controlado: al anular filas, los logits de esos caracteres quedan en 0.0 (no en -inf), por lo que es necesario fijar `top_k=20` o `min_p` ≥ 0.01 para que la supresion sea efectiva.
- Evaluacion comparativa de parches linguisticos: el repositorio sirve como referencia reproducible (sha256 de antes y despues, script de aplicacion) para medir el efecto de anular filas en el head de salida.
- Pipelines que ya usan Qwen4-35B-A3B-FP8 en vLLM: el parche se integra sustituyendo un unico shard safetensors en una copia del directorio oficial, sin cambiar el resto de la configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de velocidad e inferencia:

| Medicion | Antes | Despues | Diferencia |
|---|---:|---:|---:|
| Generacion, 1 peticion (maquina A, mediana de 5) | 278,6 tok/s | 249,9 tok/s | -10% |
| Generacion, 8 peticiones simultaneas (maquina A, mediana de 5) | 1.204,5 tok/s | 1.284,8 tok/s | +7% |
| Lectura de ~109.000 tokens de entrada (maquina A, mediana de 3) | 25.852 tok/s | 26.436 tok/s | +2% |
| Generacion, 1 peticion (maquina B, 1 medicion) | 291,3 tok/s | 333,2 tok/s | +14% |
| Generacion, 8 peticiones simultaneas (maquina B, 1 medicion) | 1.278,3 tok/s | 1.329,9 tok/s | +4% |

Condiciones: 2x RTX PRO 6000 Blackwell Max-Q, `--tensor-parallel-size 2`, `--kv-cache-dtype nvfp4`, `--moe-backend triton`, decodificacion especulativa MTP de 3 tokens, generacion de 512 tokens. La comparacion mezcla cambios de version de vLLM y el PR #75862, por lo que no aísla el efecto del PR. El autor del PR reporta, en una GPU y con KV cache BF16, una reduccion del tiempo por paso de 26,96 ms a 14,56 ms (-46%) y una bajada de KL media frente a BF16 de 0,0288 a 0,0168 (-42%).

## Requisitos de hardware

- El parche no reduce el tamano del modelo: el consumo de VRAM es el del Qwen4-35B-A3B-FP8 oficial (no se especifica cifra exacta en la informacion disponible).
- GPU recomendadas segun la model card: RTX PRO 6000 Blackwell (SM120), con configuracion de 2 GPU y tensor parallelism 2 en las mediciones del autor.
- No se documenta si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue: vLLM (probado con `vllm/vllm-openai:qwen4`, commit f247de72b). El PR #75862 se aplica sobre `vllm/vllm-openai:nightly-fc6955592016cc3ab267446c9613936ef35e7823`, no sobre la imagen qwen4.
- Throughput medido: 249,9-333,2 tok/s en generacion individual y 1.284,8-1.329,9 tok/s con 8 peticiones simultaneas (ver tabla de benchmarks).
- No compatible con llama.cpp ni Ollama en este formato; para GGUF se recomienda el ja-kit original de executionakata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| frwt-metric/Qwen4_35b_a3b_ja_en (este) | 35B totales / 3B activos | no disponible | Parche de filas de lm_head para ja/en en safetensors FP8 | MITNC-1.0 (scripts) + Apache-2.0 (pesos) | safetensors |
| executionakata/Qwen4-35B-A3B-ja-kit (coding) | 35B / 3B | no disponible | Anula 53.492 filas extranjeras y debilita 92.205 filas de ingles | Apache-2.0 | GGUF |
| executionakata/Qwen4-35B-A3B-ja-kit (ja-strict) | 35B / 3B | no disponible | Anula 53.492 filas extranjeras sin debilitar ingles | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B | no disponible | Modelo oficial sin parche | Apache-2.0 | safetensors FP8 |

La diferencia clave frente a ja-kit coding es que este parche no toca las filas de ingles y esta orientado a vLLM/safetensors en lugar de GGUF. Frente al modelo base, anula los alfabetos no deseados pero no reduce tamano ni VRAM.

## Limitaciones y advertencias

- Los logits de las filas anuladas quedan en 0.0, no en -inf: el parche no prohibe completamente esos caracteres. Es obligatorio usar `top_k=20` o `min_p` ≥ 0.01 en el sampling.
- Solo se ha verificado con vLLM `vllm/vllm-openai:qwen4` (commit f247de72b); otros motores o versiones no estan probados.
- El repositorio de Hugging Face solo contiene el shard modificado `model-00032-of-00033.safetensors` y no incluye los otros 32 shards ni los ficheros de configuracion: por si solo no permite ejecutar el modelo.
- El script `apply_zero_rows.py` crea enlaces simbolicos al directorio original; borrar la carpeta oficial rompe la instalacion.
- La evaluacion del efecto del parche es muy limitada: solo 5 frases de traduccion, sin medir la tasa de caracteres extranjeros en textos largos.
- La licencia MITNC-1.0 excluye a Anthropic, PBC y sus afiliados y sistemas; el uso comercial esta permitido para el resto, pero conviene revisar el texto de la licencia.
- El parche hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B-FP8; no se documentan mitigaciones adicionales.
- El PR #75862 de vLLM no estaba fusionado en main a fecha 2026-12-22 y parte de su aceleracion FP8 solo aplica con el backend Humming para MoE (no con `--moe-backend triton`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frwt-metric/Qwen4_35b_a3b_ja_en
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- ja-kit original en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- ja-kit original en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- PR de vLLM #75862: https://github.com/vllm-project/vllm/pull/75862
- Licencia MITNC-1.0 (origen): https://github.com/the-shop/mitnc (commit c60939f)
