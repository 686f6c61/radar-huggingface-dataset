# d0rk/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA-ko-keep-english

## Resumen

Qwen3.8-Flash-Next-Multilingual-Fix-LoRA-ko-keep-english es un adaptador LoRA de corrección multilingüe publicado por el usuario d0rk sobre el modelo base Qwen/Qwen3.8-Flash-Next. No es un modelo completo, sino un parche de una sola columna (la columna 19 de `lora_B`, correspondiente al detector de coreano) sobre un adaptador previo de LPFchan. Su propósito es muy concreto: permitir que el modelo escriba coreano con naturalidad sin que se filtren caracteres chinos simplificados (hanzi) ni otros alfabetos, pero sin penalizar los términos técnicos en inglés y los fragmentos de código que los desarrolladores coreanos usan de forma habitual.

El adaptador original aplicaba un desplazamiento negativo de logits (−1,8) a cualquier token ASCII mientras el modelo generaba coreano, lo que empujaba al modelo a transliterar o parafrasear identificadores como `docker`, `nginx` o `useState`. Esta variante pone a cero ese desplazamiento en 102.556 filas correspondientes a tokens ASCII, manteniendo intacta la supresión de hanzi (−4,81) y de otros alfabetos no latinos (−3,59). El resultado es un adaptador que preserva el inglés técnico dentro de prosa coreana.

El modelo base es multimodal (pipeline image-text-to-text), con un tokenizador BPE de 248.320 entradas de vocabulario, y el adaptador se distribuye tanto en formato PEFT (safetensors) como en GGUF. Por su naturaleza de parche sobre `lm_head`, su utilidad principal es afinar la calidad de salida en asistentes de código y documentación técnica para hablantes de coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base Qwen/Qwen3.8-Flash-Next; el adaptador modifica únicamente `lm_head` (columna 19 de `lora_B`) |
| Parametros totales | 9.282.560 (adaptador LoRA); el modelo base no se distribuye en este repositorio |
| Parametros activos | no disponible (el adaptador no es MoE; el modelo base no se detalla) |
| Longitud de contexto | no disponible en la informacion del adaptador; la evaluacion del autor usa 512K con YaRN 2.0 sobre el modelo base |
| Tipos de cuantizacion | El adaptador se ofrece en safetensors (PEFT) y GGUF (F16 en las filas parcheadas); el modelo base admite NVFP4 segun la evaluacion |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: es un parche derivado del adaptador LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA (v3.2, revisión `2e7a71b9685ceca7edb794bb0f20b0d6153beef4`). El método original emplea detectores de idioma regresados con Ridge sobre los pesos de `output.weight` (la matriz `lm_head`), de modo que cada rango de `lora_B` actúa como un detector que penaliza los logits de tokens de un alfabeto concreto cuando el modelo está generando en otro idioma. El adaptador tiene rango 37 y `alpha = 37`, por lo que la escala efectiva es 1,0.

La modificación de esta variante consiste en poner a `0.0` todas las filas de la columna 19 (detector de coreano) cuyo token decodifique a ASCII puro: 77.095 filas que estaban a −1,8 (69.449 palabras y 7.646 fragmentos de código) y 25.461 filas que estaban a −0,8 (23.676 palabras y 1.785 fragmentos). El resto de `lora_A`, las otras 36 columnas de `lora_B` y el diseño del fichero son idénticos bit a bit al original, verificado con un diff de bytes completo. La clasificación de tokens se hizo con el tokenizador del modelo base (BPE a nivel de byte, 248.320 entradas). El fichero GGUF recibió el mismo parche. No se documenta ningún entrenamiento adicional con RLHF, DPO ni datos nuevos.

## Capacidades

- Generación de texto en coreano con supresión de filtraciones de hanzi simplificado y de alfabetos no latinos.
- Preservación literal de términos técnicos en inglés dentro de prosa coreana (`docker`, `nginx`, `commit`, `return`, `import`).
- Preservación de fragmentos de código ASCII (`.get`, `_id`, `.com`, `_name`) y de palabras en Titlecase (`Docker`, `React`, `Python`, `Kubernetes`).
- Mantiene sin cambios el comportamiento sobre tokens en mayúsculas y camelCase (`API`, `JSON`, `GPU`, `useState`), que ya no estaban penalizados.
- Al estar construido sobre un modelo multimodal (image-text-to-text), hereda las capacidades del modelo base, aunque el adaptador solo afecta a la capa de salida.
- No añade tool calling, agentes ni modo de razonamiento propios: son capacidades del modelo base, no documentadas en la información del adaptador.

## Casos de uso

- Asistentes de código para desarrolladores coreanos: el adaptador evita que el modelo translitere identificadores técnicos al coreano, de modo que una respuesta como "`docker compose`를 재시작하면" conserva los términos en inglés tal y como aparecen en el código real.
- Documentación técnica bilingüe coreano-inglés: permite generar guías donde los nombres de comandos, ficheros de configuración y APIs se mantienen en ASCII sin reescrituras ni paráfrasis.
- Chat de soporte para equipos de ingeniería: al suprimir la filtración de hanzi, reduce el riesgo de que aparezcan caracteres chinos en respuestas en coreano, un problema que el autor mide en un 7,5% de respuestas con el modelo base sin parchear.
- Generación de mensajes de commit y revisiones de código: mantiene intactos los fragmentos de código y los nombres de símbolos dentro de explicaciones en coreano.
- Traducción técnica coreano-inglés: el adaptador preserva los términos en inglés en el texto de destino, lo que facilita la coherencia terminológica en glosarios de ingeniería.
- Despliegue en entornos con restricciones de LoRA: al tocar solo `lm_head`, el adaptador puede fusionarse en el checkpoint (W ← bf16(W + B·A)) y servirse en backends que rechazan LoRA, como el backend b12x NVFP4 MoE de vLLM en DGX Spark.

## Benchmarks y rendimiento

Evaluación del autor sobre `nvidia/Qwen3.8-Flash-Next-FP4-Local` en vLLM, una DGX Spark (GB10) con decodificación especulativa MTP de 4 tokens, caché KV FP8 y contexto de 512K con YaRN 2.0. El adaptador se fusionó en `lm_head`. Se usaron 40 prompts en coreano × 2 muestras por brazo, sin system prompt, con temperatura 1,0, top_p 0,95 y thinking desactivado.

| Métrica | Stock | ko-keep-english (fusionado) |
|---|---:|---:|
| Respuestas en coreano con filtración de hanzi | 7,5% (6/80) | 0% (0/80), p = 0,028 (Fisher) |
| — prompts generales / técnicos | 10% / 5% | 0% / 0% |
| Términos técnicos en inglés conservados literalmente | 100% (78/78) | 98,7% (77/78) |
| Respuestas mayoritariamente no coreanas | 1 | 0 |
| Proporción de hangul sobre letras | 73,9% | 73,1% |
| tok/s en decodificación, coreano (longitud de aceptación MTP) | 32,9 (2,06) | 33,0 (2,04) |
| tok/s en decodificación, 4 peticiones concurrentes en coreano, agregado | 78,2 | 78,0 |
| tok/s en decodificación, código (longitud de aceptación MTP) | 50,3 (3,20) | 45,5 (2,87) |

El único término no conservado fue `enable` en una explicación sobre systemd. No se pudieron medir el adaptador original en este stack porque este no admite LoRA.

## Requisitos de hardware

- El adaptador en sí ocupa 9.282.560 parámetros (formato PEFT y GGUF), por lo que su huella es mínima; el requisito real lo marca el modelo base Qwen3.8-Flash-Next, cuyos pesos no se detallan en la información disponible.
- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador añade un coste despreciable.
- GPU recomendadas: el autor valida sobre una DGX Spark (GB10) con backend NVFP4; no se documentan otras configuraciones.
- Despliegue con vLLM: `vllm serve <checkpoint> --enable-lora --max-lora-rank 64 --lora-modules ko-keep-en=./peft` (el rango 37 no es un bucket estándar, por eso se usa 64).
- Despliegue con llama.cpp: `llama-server -m <GGUF del modelo base> --lora qwen3.8-flash-next-multilingual-fix-ko-keep-english.gguf`.
- Alternativa de fusión: si el backend rechaza LoRA (por ejemplo, `B12xExperts does not support LoRA`), fusionar el adaptador en `lm_head` con el script `merge_lm_head.py` (solo numpy) y servir el checkpoint resultante.
- Throughput medido en el entorno del autor: 33,0 tok/s en coreano y 45,5 tok/s en código, con 78,0 tok/s agregados en 4 peticiones concurrentes en coreano.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| d0rk/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA-ko-keep-english | LoRA sobre Qwen3.8-Flash-Next | 9.282.560 (adaptador) | no disponible (base evaluada a 512K) | ko, en | Apache-2.0 | Preserva inglés técnico en prosa coreana |
| LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA (v3.2) | LoRA sobre Qwen3.8-Flash-Next | no disponible | no disponible | multilingüe | Apache-2.0 | Penaliza también tokens ASCII en coreano (−1,8) |
| Qwen/Qwen3.8-Flash-Next (modelo base) | Multimodal image-text-to-text | no disponible | no disponible | multilingüe | no disponible | Sin parche de filtrado de idioma |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y servir el modelo base Qwen/Qwen3.8-Flash-Next por separado.
- Solo cubre coreano e inglés; no corrige filtraciones en otros pares de idiomas.
- La evaluación se limita a 80 muestras de 40 prompts y a un único stack de hardware y software; los resultados no son necesariamente extrapolables.
- El autor no pudo medir el adaptador original en el mismo stack, por lo que la comparación con el upstream no está validada de forma directa.
- El rendimiento en código cae de 50,3 a 45,5 tok/s y la longitud de aceptación MTP baja de 3,20 a 2,87 en el entorno medido.
- El fichero GGUF conserva la cadena `general.description` del upstream, que puede no reflejar el parche aplicado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero el aviso de la sección 4(b) obliga a indicar los cambios realizados respecto al adaptador original.
- Algunos builds de vLLM no admiten LoRA en absoluto; en ese caso es obligatorio fusionar el adaptador antes de servir.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/d0rk/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA-ko-keep-english
- Adaptador original: https://huggingface.co/LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint FP4 usado en la evaluación: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Revisión del adaptador original citada: `2e7a71b9685ceca7edb794bb0f20b0d6153beef4`
