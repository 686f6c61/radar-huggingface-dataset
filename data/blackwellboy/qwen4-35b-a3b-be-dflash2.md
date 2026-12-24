# BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2

## Resumen

Qwen4-35B-A3B-BE-DFlash2 es un modelo "drafter" de decodificacion especulativa (speculative decoding) para el modelo objetivo Qwen4-35B-A3B en su variante BE (BlackwellBoy Edition, distribuida en NVFP4 y en el pack Basalt Spark). No es un modelo generativo independiente: propone tokens candidatos que el modelo objetivo verifica, de modo que la calidad de las respuestas finales la determina el modelo objetivo y lo que cambia es la velocidad de inferencia.

Lo publica el usuario BlackwellBoy y se construye a partir de RadixArk/Qwen4-35B-A3B-Dflash2, con los 81 tensores ajustados (fine-tuning) sobre respuestas generadas por el propio modelo objetivo (on-policy) y estados ocultos capturados de la version NVFP4. Tiene 395.158.784 parametros (aproximadamente 395 M), 5 capas, cuantizacion BF16, tamano de bloque 8 (7 borradores por paso) y un repositorio de 0,8 GB.

Su relevancia es practica: es un reemplazo directo ("drop-in") del drafter de RadixArk, con la misma arquitectura, nombres y formas de tensores y el mismo `config.json`, y funciona en Hibana, SGLang y vLLM. Sobre un DGX Spark con los pesos NVFP4 del objetivo, mejora el rendimiento de 129 a 148 tok/s en codigo con Hibana `--fast`, y en vLLM con paralelismo de tensores sobre dos DGX Spark pasa de 290 a 320 tok/s totales con 4 usuarios y de 552 a 580 tok/s con 16 usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter para decodificacion especulativa DFlash2 (5 capas, bloque de 8 con 7 borradores) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un modelo MoE; el objetivo Qwen4-35B-A3B si lo es, pero este artefacto es el drafter) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en `model.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16; 81 tensores) |
| Tamano del repositorio | 0,8 GB (790 MB) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 y BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4 |
| Libreria / motores | sglang (tag); compatible con Hibana, SGLang y vLLM |
| Pipeline | text-generation |
| Descargas / likes | 268 descargas, 0 likes |
| Creacion / actualizacion | 2026-12-08 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un drafter de 5 capas con tamano de bloque 8 (hasta 7 tokens borrador por paso de verificacion) que sigue la receta de DFlash2 de RadixArk. Se inicializa desde RadixArk/Qwen4-35B-A3B-Dflash2 y se ajustan los 81 tensores, manteniendo identicos la arquitectura, los nombres y formas de tensores y el `config.json`, por lo que sustituye al drafter original sin cambios en la configuracion del motor. El entrenamiento sigue la receta de Blackfrost-AI/Cyber-Frost-35B-DFlash2: 19.875 respuestas generadas por el propio modelo objetivo (on-policy), 23 millones de tokens de prosa, chat y codigo, con un 30 % de las respuestas incluyendo modo de razonamiento (etiquetas think); se usaron los estados ocultos del objetivo capturados de la version NVFP4.

La funcion de perdida combina una "LK-lambda token loss" que mezcla divergencia KL y variacion total y optimiza directamente la tasa de aceptacion, calculada sobre los 64 tokens mas probables del objetivo, mas una perdida de selector de candidatos top-16 y ponderaciones por posicion iguales a la raiz cuadrada de la probabilidad de que el verificador alcance cada posicion del borrador. Se usan 256 anclas por respuesta, lote efectivo de 32 respuestas, AdamW con lr 1,5e-4, decaimiento coseno, 5 % de warmup, recorte de gradiente 1,0 y pesos EMA. Entrenamiento de 1.400 pasos (unas 2,25 epocas) en un unico DGX Spark; los pesos publicados son el mejor checkpoint EMA (paso ~1.340), con la aceptacion en held-out plana a partir del paso ~420.

## Capacidades

- No genera respuestas finales de forma autonoma: propone tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica; la calidad de la respuesta es la del objetivo.
- Decodificacion especulativa con verificacion por bloque en SGLang (`--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16`, `--speculative-use-block-verification`).
- Compatibilidad con Hibana (`--fast` y `--exact`), SGLang y vLLM, en cualquier punto donde cargue el drafter DFlash2 de RadixArk.
- Funciona con el objetivo Qwen4-35B-A3B BE en NVFP4, con el pack Basalt Spark y con el Qwen4-35B-A3B estandar.
- Aceptacion de 2,865 tokens por paso en 260 respuestas BE en held-out (prosa 2,034; chat 2,422; codigo 4,632).
- Mayor ganancia en codigo, donde los bloques de tokens predecibles son frecuentes; ganancia pequena en prosa.
- No tiene capacidades propias de razonamiento, codigo, matematicas, vision o tool calling; esas capacidades dependen del modelo objetivo.
- Salida determinista con un drafter fijo en Hibana; en Basalt las respuestas greedy son identicas byte a byte que con el drafter original (48/48).
- No soporta multiidioma de forma independiente ni modo de pensamiento propio (el 30 % de los datos de entrenamiento incluian etiquetas think del objetivo, pero como senal de entrenamiento).

## Casos de uso

- Aceleracion de servidores de codigo asistido: el drafter eleva la aceptacion en codigo a 4,632 tokens/paso (frente a 4,504 del drafter original) y en Hibana `--fast` pasa de 129 a 148 tok/s, por lo que es adecuado en asistentes de autocompletado y generacion de codigo donde el objetivo es Qwen4-35B-A3B.
- Despliegue en hardware limitado (DGX Spark): con el objetivo en NVFP4, el par completo cabe en un DGX Spark y el drafter ocupa solo 790 MB, lo que permite decodificacion especulativa sin mover el modelo a GPUs de mayor memoria.
- Servicio multi-usuario en vLLM con tensor parallelism sobre dos DGX Spark: el rendimiento total agregado sube de 290 a 320 tok/s con 4 usuarios y de 552 a 580 tok/s con 16 usuarios, por lo que escala mejor en despliegues compartidos.
- Sustitucion directa del drafter de RadixArk en infraestructuras existentes: al compartir arquitectura, tensores y `config.json`, basta cambiar la ruta del drafter en SGLang, vLLM o Hibana sin reconfigurar el objetivo.
- Pipelines de generacion de texto largo con requisitos de latencia (batch offline): la aceptacion media de 2,865 tokens/paso sobre respuestas BE held-out reduce el numero de pasos de verificacion respecto a 2,845 del original.
- Experimentacion con decodificacion especulativa en entornos de investigacion: el modelo sirve como caso reproducible de ajuste de drafter con perdidas orientadas a la tasa de aceptacion (KL + variacion total y selector top-16).
- Generacion greedy reproducible en Basalt: al producir salidas identicas byte a byte al drafter original (48/48) con mayor tasa de aceptacion (0,78 frente a 0,75 en codigo; 0,61 frente a 0,56 en prosa), es util donde se exige determinismo en la salida.

## Benchmarks y rendimiento

Datos publicados en la model card. Un usuario, decodificacion greedy, modo de pensamiento desactivado, respuestas de 400 tokens, 8 prompts de codigo y 8 de prosa, 3 rondas, pesos BE NVFP4 en un DGX Spark:

| Motor | Tipo | Este drafter (tok/s) | Stock (tok/s) | Tokens/ronda, este vs stock |
|---|---|---:|---:|---|
| Hibana `--fast` | codigo | 148 | 129 | 5,16 vs 4,90 (+5 %) |
| Hibana `--fast` | prosa | 74 | 71 | 2,40 vs 2,35 (+2 %) |
| Hibana `--exact` | codigo | 109 | 104 | 4,88 vs 4,71 (+4 %) |
| Hibana `--exact` | prosa | 58 | 56 | 2,40 vs 2,39 (+0,5 %) |
| Basalt (pack BE-Spark) | codigo | 199 | 197 | empatado |
| Basalt (pack BE-Spark) | prosa | 124 | 122 | empatado |

Varios usuarios, vLLM con tensor parallelism sobre dos DGX Spark (tok/s totales):

| Usuarios | Este drafter | Stock |
|---:|---:|---:|
| 1 | 167-173 | 167-172 |
| 4 | 320 | 290 |
| 16 | 580 | 552 |

Aceptacion en held-out (260 respuestas BE): 2,865 tokens/paso frente a 2,845 del stock; prosa 2,034 (stock 2,001), chat 2,422 (stock 2,381), codigo 4,632 (stock 4,504). No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K, y no tendria sentido medirlos en el drafter, ya que la calidad de salida la fija el modelo objetivo.

## Requisitos de hardware

- VRAM estimada del drafter: unos 0,8 GB en BF16 (pesos publicados), independientemente del objetivo; la memoria total dependera del modelo objetivo Qwen4-35B-A3B y de su cuantizacion (NVFP4 en el despliegue de referencia).
- Hardware de referencia: un unico DGX Spark para el par objetivo NVFP4 + drafter; dos DGX Spark con tensor parallelism en vLLM para el escenario multi-usuario.
- GPU recomendadas: no hay datos publicados para GPUs de datacenter (A100, H100) ni para tarjetas de consumo (RTX 4090 u otras); la model card solo documenta DGX Spark.
- Cabe en GPU de consumo: no disponible (no se documenta; el drafter pesa 790 MB, pero se necesita ademas el objetivo de 35B/A3B).
- Opciones de despliegue: Hibana (`hibana serve qwen4 --fast --draft /path/to/Qwen4-35B-A3B-BE-DFlash2`), SGLang (`python -m sglang.launch_server --model-path BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4 --speculative-algorithm DFLASH --speculative-draft-model-path BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2 --speculative-dflash-block-size 8 --speculative-draft-kv-cache-dtype bf16 --speculative-use-block-verification`) y vLLM.
- Latencia y throughput: 148 tok/s (codigo, Hibana `--fast`), 74 tok/s (prosa, Hibana `--fast`), 109 y 58 tok/s en Hibana `--exact`; 199 y 124 tok/s en Basalt; 167-173 tok/s con un usuario y 580 tok/s con 16 usuarios en vLLM sobre dos DGX Spark.
- Entrenamiento: 1.400 pasos en un solo DGX Spark, con los pesos finales en el paso ~1.340.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-DFlash2 (este) | Drafter DFlash2 | 395.158.784 | no disponible | 148 tok/s codigo en Hibana `--fast`; aceptacion 2,865 tok/paso | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 (stock) | no disponible | no disponible | 129 tok/s codigo en Hibana `--fast`; aceptacion 2,845 tok/paso | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Drafter (receta de referencia) para Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-BE-NVFP4 | Modelo objetivo (generativo) | 35B totales, A3B activos (MoE) | no disponible | evaluado como objetivo en todos los datos anteriores | no disponible | Hugging Face |

Los tres primeros son drafter de decodificacion especulativa, no modelos comparables por calidad de respuesta: la comparacion relevante es la tasa de aceptacion y el throughput sobre el mismo objetivo. Frente a otros drafts de distintos modelos no hay datos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo independiente: no produce respuestas por si mismo; la calidad depende del modelo objetivo Qwen4-35B-A3B.
- Ganancia limitada en prosa: con 5 capas el drafter solo puede predecir un numero reducido de tokens, y las mejoras en prosa son de entre el 0,5 % y el 2 % (Basalt queda empatado).
- En Hibana el texto greedy cambia al cambiar de drafter, porque los kernels de verificacion no son invariantes de lote y los empates cercanos pueden invertirse; con un drafter fijo la salida es determinista. En Basalt la salida greedy es identica byte a byte (48/48).
- El pack Basalt publicado mantiene el drafter original: aunque este tiene mayor tasa de aceptacion (0,78 frente a 0,75 en codigo; 0,61 frente a 0,56 en prosa), los tokens por ronda son iguales.
- Los datos de rendimiento provienen de uno o dos DGX Spark con pesos NVFP4; no hay mediciones publicadas en otras GPUs, cuantizaciones ni arquitecturas.
- Idiomas soportados no disponibles; la cobertura linguistica depende del modelo objetivo y de los datos de entrenamiento (prosa, chat y codigo, sin desglose por idioma).
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad especificas del drafter; la verificacion del objetivo mitiga la propagacion de tokens erroneos, pero no elimina los sesgos del objetivo.
- Licencia Apache 2.0 declarada en los metadatos del Hub, sin informacion adicional en la model card sobre restricciones de uso comercial.
- Camino de actualizacion recomendado por el autor: cualquier punto donde se cargue el drafter de RadixArk puede pasar a este; no modificar `config.json` ni los nombres de tensores.
- En produccion conviene fijar la version exacta de los pesos: se publican hashes SHA-256 de `model.safetensors` (`3d235e14ccbd6d54ec4b82250d795a66e4ef271d169ec9c2f12001dcb8b47f16`) y `config.json` (`62812584d0cb5a1824a8141d7996cd546a97df952fe785a8e6e0c07e96a0801f`).

## Enlaces

- Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2
- Modelo objetivo NVFP4: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Drafter base (stock): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta de entrenamiento: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
