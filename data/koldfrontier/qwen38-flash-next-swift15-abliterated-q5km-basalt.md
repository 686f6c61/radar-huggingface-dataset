# koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-basalt

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un empaquetado cuantizado en formato `.basalt` del checkpoint Qwen3.8-Flash-Next al que se le han aplicado dos LoRA publicadas por terceros: una LoRA de ajuste fino denominada Swift-1.5 y una LoRA de "abliteración" que elimina la dirección de rechazo. El autor del empaquetado es el usuario de Hugging Face koldfrontier, y el resultado se distribuye para el motor Basalt y su port para V100 llamado Lapilli, no para llama.cpp ni para el ecosistema GGUF estándar.

El interés técnico del paquete está en la receta de cuantización, no en el modelo base. El Q5_K_M estándar de llama.cpp rechaza los K-quants en filas cuyo ancho no es múltiplo de 256, lo que en esta arquitectura afecta a `ffn_down_exps` y `ffn_down_shexp` (640 columnas) y a `per_layer_token_embd` (160 columnas). El autor publica una receta con overrides explícitos (`q5_1` para las down experts, `iq4_nl` para el embedding por capa) y documenta métricas de perplejidad y divergencia KL medidas contra una referencia F16 del propio modelo.

La relevancia es acotada pero real: es uno de los pocos paquetes que documenta con cifras el efecto de distintas precisiones sobre las capas down de una arquitectura Qwen4-Exp, y muestra que el brazo de mayor precisión (q8_0) no fue el mejor en KLD. El pack ocupa 122,2 GB y solo es legible por el motor Basalt/Lapilli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp (`qwen4exp`), con tensores `ffn_down_exps`, `ffn_down_shexp`, `ssm_out` y `per_layer_token_embd` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M con overrides: `q5_1` en down experts, `iq4_nl` en `per_layer_token_embd`, `q5_K` en gate/up, `q6_K` en atención |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia del modelo base; las LoRA mantienen las suyas) |
| Formato de pesos | `.basalt` (122.228.152.221 bytes); GGUF equivalente publicado en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un checkpoint de Qwen con arquitectura etiquetada como `qwen4exp`. Los tensores citados en la model card (`ffn_down_exps`, `ffn_down_shexp`, `ssm_out`, `per_layer_token_embd`) apuntan a una arquitectura híbrida con componentes de mezcla de expertos y de space-state model, aunque la información disponible no detalla la proporción ni el número de expertos. El paquete final tiene 48 bloques (`blk.0` a `blk.47`).

Sobre ese base se aplicaron dos LoRA con `llama-export-lora`: primero Swift-1.5 (ajuste fino de nchapman) y después la LoRA de abliteración de nazeshinjite, que consiste en una dirección de rechazo de rango 1 en F32 con alpha 1.0 sobre 192 tensores repartidos entre `ffn_down_shexp` y `ssm_out`. No hay información sobre el volumen de tokens de entrenamiento del base ni sobre el proceso de alineación (RLHF/DPO) empleado.

La innovación documentada es la receta de cuantización: se fuerza `q5_1` en las capas down porque llama.cpp rechaza K-quants en filas de 640 columnas, y se fuerza `iq4_nl` en `per_layer_token_embd` porque el motor Basalt solo acepta IQ4_NL, Q5_0, Q8_0 o BF16 en ese tensor, y este viaja en crudo en la sección GGUF sin pasar por `dense.index`, por lo que `--compat-bf16` no lo rescata. El resto conserva las elecciones de Q5_K_M.

## Capacidades

- Generación de texto autoregresiva, según el pipeline declarado `text-generation`.
- Razonamiento y código: heredados del modelo base Qwen3.8-Flash-Next, sin evaluación específica en este paquete.
- Respuesta directa sin rechazos: la LoRA de abliteración elimina la dirección de rechazo; el autor reporta cuatro sondeos puntuales sin negativas, sin batería formal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre cuantización de arquitecturas híbridas: el paquete sirve para reproducir el harness `basalt-bench --quality 16` y comparar el efecto de `q5_1`, `q8_0` e `iq4_nl` sobre las capas down, con la referencia F16 del propio modelo como base de KL.
- Despliegue en hardware V100: es uno de los pocos packs validados explícitamente en 2x V100-SXM2 de 32 GB con el fork Lapilli, lo que lo hace adecuado para clústeres con GPU Volta que no pueden usar llama.cpp estándar.
- Estudio de alineación y seguridad: permite analizar el comportamiento de un modelo con la dirección de rechazo suprimida mediante una LoRA de rango 1, útil para investigación sobre mecanismos de negativa.
- Evaluación de motores alternativos: sirve como caso de prueba para el motor Basalt y su conversor `tools/convert/convert.py`, dado que ejercita rutas de compatibilidad (`--compat-bf16`, secciones crudas) poco habituales.
- Comparación de linajes de ajuste fino: junto al pack hermano Tinfield-1-Swift-Ablit, permite comparar el mismo par de LoRA sobre dos bases distintas con el mismo harness de 16 chunks.
- Reproducción de métricas de compresión: los valores de PPL, KLD y top-1 publicados permiten validar implementaciones propias de cuantización contra un resultado de referencia documentado byte a byte.

## Benchmarks y rendimiento

Mediciones del autor con `basalt-bench --quality 16` sobre wikitext-2 (16 chunks), referencia F16 del propio modelo (354.029.929.664 bytes):

| Pack | PPL | ln(PPL/base) | KLD mean | Mismo top-1 | Bytes |
|---|---|---|---|---|---|
| Este release (down experts q5_1) | 2,1877 | 0,03224 | 0,11384 | 91,52 % | 122.228.152.221 |
| Mismo modelo, down experts q8_0 | 2,1984 | 0,03712 | 0,11562 | 91,35 % | 128.532.190.671 |
| Mismo modelo, down experts iq4_nl | 2,2040 | 0,03966 | 0,12574 | 91,27 % | 114.663.725.515 |
| Referencia F16 | 2,1183 | — | — | — | 354.029.929.664 |

Comparación con el pack hermano sobre Tinfield-1 (mismo harness, referencias KL distintas):

| Pack | PPL | KLD mean | Top-1 |
|---|---|---|---|
| Este pack (base Qwen3.8-Flash-Next) | 2,1877 | 0,11384 | 3734 / 4080 |
| Tinfield-1-Swift-Ablit-Q5_K_M | 2,1147 | 0,09644 | 3752 / 4080 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 122,2 GB; en inferencia con el motor Basalt/Lapilli se reparte entre GPU, y el autor lo valida en 2x V100-SXM2 de 32 GB (64 GB totales), por lo que el reparto requiere offload o paralelismo entre las dos GPU.
- GPU recomendadas: V100-SXM2 32 GB (única configuración validada); no hay validación publicada en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo actual con 24 GB o menos.
- Opciones de despliegue: motor Basalt y fork Lapilli para V100 exclusivamente para el formato `.basalt`; para llama.cpp, LM Studio u Ollama hay que usar el repositorio GGUF equivalente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen3.8-Flash-Next + Swift-1.5 + abliterated) | no disponible | no disponible | `.basalt` | qwen-community-1.0 | Solo Basalt/Lapilli; validado en 2x V100 |
| koldfrontier/tinfield-1-swift-ablit-q5km-basalt | no disponible | no disponible | `.basalt` | según base Tinfield-1 | Mismo par de LoRA sobre otra base; PPL 2,1147 / KLD 0,09644 |
| koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-gguf | no disponible | no disponible | GGUF | qwen-community-1.0 | Mismos pesos para llama.cpp, LM Studio y Ollama |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | qwen-community-1.0 | Sin LoRA ni cuantizar; checkpoint original |

## Limitaciones y advertencias

- La abliteración no está evaluada con baterías formales: el autor solo reporta cuatro sondeos puntuales sin rechazos y declara explícitamente que no hay HarmBench ni XSTest detrás de la afirmación.
- El pack solo se ha validado en 2x V100-SXM2 32 GB con el fork Lapilli; no hay pruebas en otra hardware ni en otras versiones del motor.
- El formato `.basalt` no es legible por llama.cpp, LM Studio ni Ollama; para esos entornos hay que usar el repositorio GGUF separado.
- El F16 de referencia (354 GB) no se publica, por lo que la reproducibilidad exacta de las métricas de KL requiere regenerar la referencia desde los pesos originales.
- La comparación de KLD y top-1 con el pack Tinfield-1 no es directamente comparable: cada uno se midió contra la referencia F16 de su propio modelo base.
- La licencia qwen-community-1.0 impone condiciones de atribución y posibles restricciones de uso comercial; hay que revisar el texto completo antes de desplegar en producción. Las dos LoRA conservan licencias propias que también aplican.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la supresión de la dirección de rechazo puede aumentar la probabilidad de respuestas dañinas o no filtradas.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingüe sin verificación.
- El repositorio pesa 240,4 GB y contiene un único archivo de 122,2 GB, lo que complica la descarga y el almacenamiento en entornos con cuotas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-basalt
- GGUF equivalente: https://huggingface.co/koldfrontier/qwen38-flash-next-swift15-abliterated-q5km-gguf
- Pack hermano Tinfield-1: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Lapilli para V100: https://github.com/chris83-dev/lapilli-v100
