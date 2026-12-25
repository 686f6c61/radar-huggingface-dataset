# executionakata/Qwen4-35B-A3B-ja-coding-GGUF

## Resumen

Qwen4-35B-A3B-ja-coding-GGUF es una redistribución en formato GGUF del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE de unos 56.376 millones de parámetros totales (etiqueta "A3B" indica aproximadamente 3.000 millones de parámetros activos, aunque el dato exacto de activos no figura en la información). El autor, executionakata, aplica un kit de su propia creación (Qwen4-35B-A3B-ja-kit v0.5.0) para optimizar en frío la capa de salida (output.weight) de forma condicional a la generación en japonés e inglés, sin reentrenar el modelo base.

La modificación concreta aísla todas las capas del Transformer (blk.0..39) y la segunda shard PLE (per_layer_token_embd.weight) de forma bit a bit frente al original Unsloth, y reduce el peso de salida: pone a cero 53.492 filas de lenguas extranjeras (incluido chino), atenúa 92.205 filas de prosa inglesa condicionalmente y mantiene intactas 102.623 filas de japonés, código, Rust y tokens especiales. El objetivo es evitar fugas de chino en modelos orientados a código y conversación en japonés.

El paquete se publica en nueve cuantizaciones Unsloth Dynamic (UD-Q4_K_S a UD-Q8_K_XL), entre 34,18 GB y 62,29 GB totales en dos shards, y está pensado para ejecutarse directamente en llama.cpp, LM Studio, Ollama y Strata sin logit_bias ni LoRA en tiempo de inferencia. Su relevancia actual radica en que ofrece una variante de código abierto (Apache-2.0) lista para usar en un modelo MoE grande con ventana de contexto no documentada y un énfasis especial en evitar contaminación lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta A3B), con PLE (per-layer token embedding); Qwen4 |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (etiqueta: 35B) |
| Parametros activos | Aproximadamente 3.000 millones (por la etiqueta "A3B"); dato exacto no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | Japones (ja) e ingles (en); lenguas extranjeras, incluido chino, suprimidas en output.weight |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts de aproximadamente 56.376 millones de parámetros totales, del que solo una fracción (etiqueta A3B) se activa por token. La redistribución conserva íntegramente todas las capas del transformer (blk.0..39) y el mecanismo PLE en la segunda shard (per_layer_token_embd.weight), y no modifica ni reentrena el modelo. Todo el trabajo del autor se concentra en output.weight: aplica un pre-procesado training-free con el perfil `--profile coding` del kit y una sonda Paired Loop-Invariant Probe (`probe_ja_v2_loop_inv.npz`), que produce una selección condicional de filas (cero en 53.492 lenguas extranjeras/chino, atenuación en 92.205 de prosa inglesa y conservación exacta de 102.623 filas de japonés, código, Rust y tokens especiales). El autor describe el proceso como "no-zh-leak" (ausencia de fuga de chino) y lo verifica con 248.320 líneas de comparación de diferencias, con 0 errores.

No se han documentado en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición, RLHF, DPO), ni innovaciones de decodificación especulativa o atención lineal. El paquete incluye la advertencia de que la cuantización UD-Q4_K_XL ha sido la única verificada en GPU real; el resto se validó por comparación de ficheros y sondas.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés (pipeline: no disponible).
- Programación orientada al perfil "coding": se conservan intactos tokens de código, incluido Rust (traits `Fn`, `Eq`, `Ord`, `Hz` y `.take()`), Python (`unittest` 7/7 PASS) y cadenas con fidelidad exacta (p. ej. `café.csv`, `設定.json`, `行列表現`, `能否`).
- Escritura de prosa en japonés (modo "Novel" mencionado en los releases 0.6.0 del kit).
- Supresión activa de lenguas extranjeras en la salida (0/0 en pruebas de fuga de 10.000 tokens visibles).
- Think mode: las etiquetas think se citan de forma indirecta en la recomendación de parámetros de muestreo para el razonamiento de Qwen4-35B-A3B; no se documenta su funcionamiento concreto.
- Compatibilidad de endpoints (tag `endpoints_compatible`) y uso con llama.cpp, LM Studio, Ollama y Strata.
- No se documentan capacidades de visión ni audio; se remite a `mmproj`/`MTP` de la distribución sin modificar de Unsloth.

## Casos de uso

- Desarrollo de software en entornos japoneses: el modelo sirve como copiloto local de código para Rust y Python con verificación de rasgos y `unittest`, manteniendo tokens de código intactos y evitando colaciones de chino en los identificadores y cadenas.
- Atención al cliente en japonés: conversaciones multi-turno con salida controlada y sin fugas de idiomas no deseados, gracias a la supresión de 0/0 lenguas extranjeras verificada en 5.994 posiciones.
- Documentación técnica bilingüe japonés-inglés: generación de manuales y resúmenes con fidelidad literal de cadenas (nombres de fichero, claves JSON) validada por pruebas de ida y vuelta.
- Generación de prosa y novelas en japonés: uso del modo "Novel" (recomendado en los releases 0.6.0) para borradores largos, con la reducción de colaciones en prosa de un 54 % (1,24 frente a un valor base no explicitado) documentada en `ja_novel`.
- Inferencia local en estaciones de trabajo con GGUF: despliegue en LM Studio, Ollama o llama.cpp sin necesidad de logit_bias ni LoRA; por ejemplo, el autor ha probado `llama-server` CUDA13 2.86.1 con UD-Q4_K_XL, cargando en 8,7 s y ~12,7–12,8 tok/s.
- Agentes de código y tareas multi-paso: con `top_k=20` y muestreo recomendado (temperature=1.0, top_p=0.95, min_p=0.0, repeat_penalty=1.0) se obtienen 80/80 respuestas completas (`stop`) en `opencode_ja_eval.py`, lo que lo hace utilizable como agente en pipelines.
- Evaluación y control de calidad lingüística: la sonda de loop-invariance y el kit permiten validar la ausencia de fuga de chino en entornos de producción antes de desplegar.

## Benchmarks y rendimiento

| Metrica | UD-Q4_K_XL (IQ4_NL PLE), lp=1 | UD-Q4_K_XL (IQ4_NL PLE), lp=2 | Solo UD-Q4_K_XL verificado en GPU; resto por diff de ficheros |
| --- | ---: | ---: | --- |
| code Top-1 / KL / PPL | 99,00 % / 0,00086 / 1,976 (base 1,982) | 99,40 % / 0,00087 / 1,960 (base 1,966) | — |
| english Top-1 / KL / PPL | 97,50 % / 0,00179 / 5,443 | 98,10 % / 0,00176 / 5,419 | — |
| agent Top-1 / KL | 99,30 % / 0,00088 | 99,50 % / 0,00206 | — |
| ja_novel PPL (mejora) | 36,217 (−3,94 %) | 36,170 (−3,94 %) | — |
| ja_novel ingles/1k (k=20) | 1,24 (−54,4 %) | 1,19 (−56,3 %) | — |
| Top-64 palabras prohibidas | 0 / 5.994 (base 1.355) | 0 / 5.994 (base 1.346) | — |

Test de humo en llama.cpp (llama-server CUDA 13 2.86.1, IQ4_NL shard 2): carga en 8,7 s, 12,7–12,8 tok/s, 4/4 cadenas japonesas retenidas, 0/0 lenguas extranjeras, 0 caracteres U+FFFD.

Configuración con PLE Q8_0 de 21,76 GB (opción para usuarios de Strata): code KL 0,00087 (PPL 1,955) en lp=1 y 0,00087 (PPL 1,948) en lp=2; ja_novel PPL 36,112 (−3,92 %) y 35,928 (−3,89 %); Top-64 prohibidas 0/5.994. En `opencode_ja_eval.py` (lp=1 con 3 semillas y 60 respuestas; lp=2 con 20 respuestas) se alcanzaron 80/80 (`stop`), 0/0 lenguas extranjeras (límite Wilson 95 % superior 1,01/10k) y suites C y R en 1,000.

## Requisitos de hardware

- VRAM estimada: entre 34,18 GB (UD-Q4_K_S) y 62,29 GB (UD-Q8_K_XL) de pesos; sumar KV cache y activaciones no disponibles. Con `llama.cpp` y PLE IQ4_NL, la carga real de la cuantización Q4_A_K_XL ronda 36,24 GB de pesos.
- GPU recomendadas: A100 80 GB y H100 80 GB para las cuantizaciones superiores; en GPUs de 48 GB, las Q4/UD-Q5; para las Q6/Q8 se requieren 64–80 GB.
- GPU de consumo: las cuantizaciones Q4 (34,18–36,24 GB) no caben en 24 GB (RTX 4090) sin offload a RAM/CPU. El autor ha verificado UD-Q4_K_XL en GPU real con llama.cpp, pero no especifica el modelo de GPU; en placas de 24 GB cabría un offload parcial.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y Strata; el autor menciona `--ple-gguf` para sustituir la shard PLE por la oficial Q8_0.
- Latencia y throughput: ~12,7–12,8 tok/s en el test de humo de `llama-server` con UD-Q4_K_XL; tiempo de carga 8,7 s. El resto de cuantizaciones sin medición en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Qwen4-35B-A3B-ja-coding-GGUF | ~56.376 M totales (A3B) | no disponible | Code Top-1 99,0–99,4 % (tests propios del autor) | Apache-2.0 | GGUF en el Hub |
| Qwen/Qwen4-35B-A3B (base) | ~56.376 M (A3B) | no disponible | Referencia de las pruebas del autor (base) | Apache-2.0 | pesos base/GGUF en el Hub |
| unsloth/Qwen4-35B-A3B-GGUF | ~56.376 M (A3B) | no disponible | Sin diferencias en las capas; base para el parche | Apache-2.0 | GGUF UD-* en el Hub |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF (0.6.0) | ~56.376 M (A3B) | no disponible | Release mas reciente del kit (sin datos comparativos) | Apache-2.0 | GGUF UD-* en el Hub |

## Limitaciones y advertencias

- El parche de `output.weight` es específico para japonés e inglés; las lenguas extranjeras (incluido el chino) quedan explícitamente suprimidas, por lo que el modelo no es adecuado para tareas multilingües generales.
- Sesgos: no se documentan sesgos del modelo base ni del parche; la redistribución hereda los del base Qwen4-35B-A3B.
- Riesgo de alucinación: no evaluado en la información disponible; como en cualquier LLM, persiste la posibilidad de inventar contenido.
- Contexto máximo no disponible: no se documenta el tamaño de ventana ni límites de idioma más allá del filtrado de salida.
- Muestreo obligatorio: con `top_k=20` (o `min_p >= 0.01`) recomendado, porque el filtrado usa `logit = 0.0` y no `-inf`; sin esa configuración el filtro puede no comportarse como se espera.
- La única cuantización verificada con generación en GPU es UD-Q4_K_XL; el resto solo se validó con comparación de ficheros (248.320 líneas de diff, 0 errores).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe adjuntar la licencia y los avisos de copyright originales.
- En producción, el tamaño de pesos (34–62 GB) exige planificación de memoria; las cuantizaciones Q4 pueden no caber en GPUs de 24 GB sin offload.
- El repositorio tiene 300,6 GB por contener las nueve cuantizaciones; conviene descargar solo la cuantización necesaria.
- Al modelo base se le atribuye un "thinking mode" de etiquetas think recomendado con parámetros de muestreo Qwen4; el parche no documenta su comportamiento concreto ni si se conserva plenamente tras la modificación de la capa de salida.

## Enlaces

- https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- https://github.com/executionakata/Qwen4-35B-A3B-ja-kit/releases/tag/v0.6.0
