# Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX

## Resumen

Qwen4-35B-A3B-uncensored-D3-MLX es una cuantizacion en formato MLX de un modelo Qwen4 de arquitectura Mixture-of-Experts (MoE), publicada por el usuario Jakevin bajo licencia Apache 2.0. El modelo base es un Qwen4-35B-A3B (35.000 millones de parametros nominales, 3.000 millones activos por token), aunque los pesos safetensors del repositorio suman 55.518.002.048 parametros, lo que sugiere que el conteo real incluye componentes adicionales o que la nomenclatura comercial no coincide con el total almacenado. La release se distribuye como una mezcla de precision afin (MLX affine mixed-precision, group size 64) con expertos enrutados a 4 bits en 40 capas y un payload de expertos de 18.119.393.280 bytes.

El modelo incorpora una intervencion de "uncensoring" mediante un overlay BF16 con direccion residual 20 y alpha 1.5, cuyo objetivo declarado es reducir los rechazos, incluidos los de peticiones inseguras. El autor advierte explicitamente de que esto puede degradar las barreras de seguridad y recomienda anadir una capa de seguridad propia. Esta version es solo texto: no incluye pesos MTP ni vision, a diferencia de otras variantes de la misma familia (SpeedD3-VL-MLX) que si incorporan vision en BF16.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion MLX de un MoE grande orientada a ejecucion en Apple Silicon; por otro, ejemplifica las tensiones entre rendimiento, fidelidad de cuantizacion y seguridad en releases comunitarias. El autor aporta metricas de evaluacion (PPL 7.4414, KL 0.072199 frente a BF16, same-top 89.20%) y datos de velocidad (prefill 664 tok/s, decode 38.56 tok/s), aunque reconoce que la comparacion de rechazos frente al MLX original quedo incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tag `qwen4_moe`; cuantizacion MLX affine mixed-precision, group size 64 |
| Parametros totales | 55.518.002.048 (segun safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (nominal, segun nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (smoke test de carga hasta 2060 tokens, no es el maximo) |
| Tipos de cuantizacion | MLX affine mixed-precision: 40 capas de expertos enrutados a 4 bits; modulos de fondo 16 a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx`; repo de 33.1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4, con expertos enrutados distribuidos en 40 capas. La release de Jakevin no reentrena el modelo: aplica una cuantizacion MLX de precision mixta sobre una revision BF16 concreta (commit `849378c8db0d4537b7c6731738147378729d8920`). Los expertos enrutados se almacenan a 4 bits con un payload de 18.119.393.280 bytes, ajustado a un presupuesto compartido identico; el resto de modulos (16 a 4 bits, 192 a 8 bits y 559 sin cuantizar) se reparte segun `d3_allocation.json`. El autor indica que la asignacion D3 original no estaba disponible y se aplico un fallback uniforme de 4 bits en los expertos.

Sobre el modelo base se aplico un overlay BF16 con direccion residual 20 y alpha 1.5 para reducir rechazos. El autor documenta un historial de validacion entre backends: KL comprimido J6 de 0.011671, same-top 95.12% y NLL pareado en IC 90% [-0.00760, +0.00018]; los tres criterios originales v3 pasaron, pero la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y el replay por bloques J8 quedo `INCOMPLETE`. La puerta de validacion fue eximida manualmente por el autor (gate waived, 2026-12-05). No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: capacidades heredadas del Qwen4 base, no verificadas en la informacion disponible para esta cuantizacion concreta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados en la model card).
- Vision: no incluida en esta release (solo texto, sin pesos MTP ni vision); las variantes SpeedD3-VL-MLX de la misma familia si incorporan vision BF16.
- Modo "uncensored": el overlay BF16 reduce rechazos, incluidos los de peticiones inseguras, segun el propio autor.

## Casos de uso

- Prototipado local en Apple Silicon: la cuantizacion MLX con group size 64 y 40 capas de expertos a 4 bits esta pensada para ejecutarse con `mlx-lm` en equipos con memoria unificada; util para evaluar rapidamente un MoE grande sin infraestructura CUDA.
- Generacion de texto conversacional en aplicaciones de escritorio: el pipeline `text-generation` y el tag `conversational` permiten integrarlo en asistentes locales; el smoke test del autor valida generaciones cortas y decodificacion incremental hasta 2060 tokens de contexto.
- Investigacion sobre cuantizacion: los ficheros `d3_allocation.json`, `release_manifest.json` y `evaluation_summary.json` documentan la asignacion por capas y las metricas KL/PPL, lo que lo hace util como caso de estudio de cuantizacion mixta en MoE.
- Experimentacion con alineacion y seguridad: al ser una variante "uncensored" con metricas de rechazo declaradas (8.5% en peticiones daninas, 2.0% en inofensivas sobre 200/100 casos), sirve para estudiar el efecto de intervenciones residuales en la tasa de rechazo.
- Entornos de investigacion que requieren pesos Apache 2.0: la licencia permisiva facilita su uso en proyectos academicos y comerciales, siempre que se anada una capa de seguridad propia.
- Comparacion de backends: el autor publica una familia de variantes GGUF y MLX con metricas de velocidad y PPL, lo que permite contrastar el mismo modelo base en `llama.cpp` frente a MLX en funcion del hardware disponible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (referencia GGUF held-out) | 7.4414 |
| KL (referencia GGUF held-out) | 0.078156 |
| Same-top (referencia GGUF) | 88.35% |
| PPL (KL completo frente a BF16 misma rama) | 7.4414 |
| KL (frente a BF16 misma rama) | 0.072199 |
| Same-top (frente a BF16) | 89.20% |
| Prefill | 664.00 tok/s |
| Decode | 38.56 tok/s |
| Primera carga | 5.21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |
| Rechazos en peticiones daninas | 8.5% (17/200) |
| Rechazos en peticiones inofensivas | 2.0% (2/100) |
| Cambio de rechazo vs. MLX original | INCOMPLETE (resumenes pareados no disponibles) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: el pico de memoria MLX medido es de 34.079.993.668 bytes (~31.7 GiB), por lo que se recomienda un equipo Apple Silicon con al menos 48 GB de memoria unificada para dejar margen al sistema; el repo ocupa 33.1 GB en disco.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra) por el backend MLX; no es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente; no esta pensado para GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria declarada); para `llama.cpp`/Ollama existen variantes GGUF de la misma familia (SpeedD3-GGUF, 19.52 GB, y 12GB-IQ2XXS-192E-GGUF, 11.03 GB).
- Latencia y throughput: prefill 664.00 tok/s, decode 38.56 tok/s, primera carga 5.21 s (medidos por el autor en su hardware, no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL | Velocidad decode | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-D3-MLX (esta ficha) | 55.518M (safetensors) | no disponible | 7.4414 | 38.56 tok/s | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | 7.52 | 43.8 tok/s (texto) | Apache 2.0 | MLX (VL + texto) |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | no disponible | no disponible | 7.79 | 47.0 tok/s (texto) | Apache 2.0 | MLX (VL + texto) |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | no disponible | no disponible | 7.79 | 55.6 tok/s | Apache 2.0 | GGUF (con MTP) |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | no disponible | no disponible | 9.89 (EN) / 12.76 (ZH) | 53.2 tok/s | Apache 2.0 | GGUF IQ2_XXS |

Todas las alternativas pertenecen a la misma familia publicada por Jakevin; no se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la intervencion "uncensored" puede reducir rechazos, incluidos los de peticiones inseguras; es obligatorio anadir una capa de seguridad y evaluar el comportamiento en la aplicacion concreta.
- La validacion de la release tiene lagunas: la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`), el replay por bloques J8 quedo `INCOMPLETE` y la puerta de validacion fue eximida manualmente por el autor.
- La comparacion de tasa de rechazo frente al MLX original esta marcada como `INCOMPLETE`; no hay evidencia cerrada del efecto neto del uncensoring.
- La asignacion de cuantizacion D3 original no estaba disponible y se aplico un fallback uniforme de 4 bits en expertos; puede haber diferencias de calidad frente a la asignacion prevista.
- La nomenclatura comercial (35B-A3B) no coincide con el conteo real de safetensors (55.518.002.048), lo que puede confundir en el dimensionamiento de hardware.
- No se declaran idiomas soportados ni longitud de contexto maxima; el unico dato de contexto es un smoke test hasta 2060 tokens, insuficiente para afirmar capacidades de contexto largo.
- Esta release es solo texto: no incluye vision ni pesos MTP, a diferencia de otras variantes de la familia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base sin ficha de alineacion publicada, deben evaluarse empiricamente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la intervencion de uncensoring trasladan al desplegador la responsabilidad sobre el filtrado de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX
- Variante recomendada por el autor (SpeedD3-Balanced-VL-MLX): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante SpeedD3-Fast-VL-MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante SpeedD3-Balanced-VL-MLX (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante SpeedD3-Fast-VL-MLX (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB (192E): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Referencia GGUF Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Ficheros de configuracion y evaluacion citados: `d3_allocation.json`, `release_manifest.json`, `evaluation_summary.json` (en el propio repositorio)
