# biscet/Qwen4-35B-A3B-Q4-VOLTA-MTP

## Resumen

Qwen4-35B-A3B-Q4-VOLTA-MTP es un complemento de prediccion multi-token (MTP) de 55,3 MB disenado para acelerar la inferencia del modelo base biscet/Qwen4-35B-A3B-Q4-VOLTA, una cuantizacion Q4 de un modelo Qwen4 de 35.000 millones de parametros con arquitectura MoE (35B-A3B). Lo desarrolla el usuario biscet y se distribuye en formato GGUF bajo licencia Apache 2.0.

El componente actua como draft model en un esquema de decodificacion especulativa: propone tres tokens a la vez que el modelo base verifica, reduciendo el numero de rondas de verificacion necesarias para generar una secuencia. Segun los datos del autor, en una V100 de 32 GiB la tasa de aceptacion sube del 49,76% al 53,30% y el throughput de decodificacion pasa de 213,02 a 222,79 tokens/s (+4,59%), con coincidencia exacta en los 64.545 tokens generados respecto a la linea base.

Su relevancia es practica: permite mejorar el rendimiento en hardware Volta (V100) sin cambiar el modelo objetivo ni la calidad de las salidas, mediante un fichero adicional cargado con ThunderLLM v2.3.0. El modelo esta orientado a ruso e ingles y a tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de prediccion multi-token (MTP) para el modelo base Qwen4-35B-A3B (MoE); arquitectura interna no detallada |
| Parametros totales | No disponible para el draft (55,3 MB en disco). El modelo base es 35B-A3B segun su nombre; recuento sin verificar |
| Parametros activos | No disponible (el modelo base es A3B segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (badge de la model card); el modelo base asociado es Q4 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El fichero es un draft model de prediccion multi-token que propone tres tokens por ronda para que el modelo objetivo los verifique, integrándose en el motor de inferencia ThunderLLM v2.3.0 mediante un loader externo. El draft se basa en el checkpoint V14 step 16, afinado sobre continuaciones generadas con el perfil Swift Standard RU. La actualizacion V17 sustituye 81 entradas sobrantes de su vocabulario de draft de 120.864 tokens, mientras el modelo objetivo sigue usando los 248.320 IDs de token completos. No se detalla la arquitectura interna del draft ni el volumen de datos de entrenamiento.

El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parametros con aproximadamente 3.000 millones activos, segun la nomenclatura del nombre. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles.
- Aceleracion de decodificacion mediante prediccion multi-token y verificacion especulativa (hasta tres tokens propuestos por ronda).
- Compatibilidad con modos de razonamiento del modelo base (la model card distingue metricas durante y despues del razonamiento).
- Soporte de prompt caching (desactivado en los benchmarks publicados).
- Integracion con el motor ThunderLLM v2.3.0 mediante loader externo y opcion `--optimize-mtp`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de inferencia en GPU Volta (V100): el draft mejora el throughput un 4,59% en el perfil Standard RU, lo que resulta util en entornos con hardware V100 donde no se puede migrar a GPUs mas recientes.
- Servicios de generacion de texto en ruso: los 48 prompts de benchmark son en ruso y la aceptacion mejoro en los 48; es adecuado para aplicaciones que priorizan idioma ruso.
- Tareas de matematicas y razonamiento: el benchmark reporta la mayor aceptacion (64,98%) y la mayor tasa de decodificacion (251,24 tokens/s) en la categoria Math.
- Generacion de codigo asistida: la categoria Code alcanza un 56,10% de aceptacion y 229,05 tokens/s, adecuada para autocompletado en entornos de desarrollo.
- Redaccion y Q&A: las categorias Writing y Q&A mejoran su throughput un 4,11% y un 6,10% respectivamente, utiles en chatbots y generacion de contenido.
- Experimentacion con decodificacion especulativa: el repositorio incluye scripts de verificacion (`verify_benchmarks.py`) y 48 registros emparejados, lo que lo hace util para investigar tecnicas de draft models.

## Benchmarks y rendimiento

Resultados publicados por el autor en una V100 de 32 GiB, perfil ThunderLLM Standard RU, MTP depth 3, temperatura 0,5, seed 191616, prompt caching desactivado:

| Metrica | MTP integrado | VOLTA-MTP | Cambio |
|---|---:|---:|---:|
| Tokens de draft aceptados | 49,76% | 53,30% | +3,54 pp |
| Durante razonamiento | 48,55% | 51,90% | +3,35 pp |
| Despues del razonamiento | 51,44% | 55,27% | +3,83 pp |
| Rondas que aceptan los tres tokens | 31,29% | 35,26% | +3,96 pp |
| Rondas de verificacion | 25.890 | 24.831 | -1.059 |
| Throughput de decodificacion | 213,02 tok/s | 222,79 tok/s | +4,59% |
| Tiempo de decodificacion | 302,77 s | 289,49 s | -13,28 s |

Por tarea:

| Tarea | Aceptacion | Decodificacion (tok/s) | Ganancia |
|---|---:|---:|---:|
| Q&A (20) | 44,24% -> 48,39% | 199,43 -> 211,60 | +6,10% |
| Code (10) | 52,76% -> 56,10% | 219,62 -> 229,05 | +4,29% |
| Math (9) | 62,11% -> 64,98% | 244,89 -> 251,24 | +2,59% |
| Writing (9) | 42,97% -> 46,01% | 195,85 -> 203,90 | +4,11% |

Los 64.545 tokens generados coincidieron entre ambas configuraciones. Intervalos bootstrap del 95%: +3,13 a +3,96 pp en aceptacion y +3,96% a +5,23% en velocidad.

## Requisitos de hardware

- El draft ocupa 55,3 MB en disco; el requisito de VRAM lo determina el modelo base Qwen4-35B-A3B en Q4, no disponible en la informacion proporcionada.
- GPU de referencia en los benchmarks: NVIDIA V100 de 32 GiB.
- No se dispone de datos de VRAM estimada para consumer GPUs ni de latencia en otras GPUs.
- Despliegue: ThunderLLM v2.3.0 con loader externo y opcion `--optimize-mtp`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 222,79 tokens/s en V100 con el perfil Standard RU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Aceptacion | Throughput (V100) | Licencia |
|---|---|---:|---:|---:|---|
| MTP integrado en Q4-VOLTA | Draft MTP nativo | no disponible | 49,76% | 213,02 tok/s | Apache 2.0 |
| Q4-VOLTA-MTP V14 + IDs originales | Draft MTP externo | 55,3 MB | 53,137% | 222,19 tok/s | Apache 2.0 |
| Q4-VOLTA-MTP V17 | Draft MTP externo | 55,3 MB | 53,30% | 222,79 tok/s | Apache 2.0 |

No se dispone de comparativas con draft models de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- El draft solo es util junto al modelo base Qwen4-35B-A3B-Q4-VOLTA y al motor ThunderLLM v2.3.0; no funciona de forma autonoma.
- Los benchmarks se limitan a 48 prompts en ruso sobre una V100; no hay validacion en otros idiomas, tareas ni GPUs.
- El recuento de parametros del modelo base no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre.
- El vocabulario del draft (120.864 tokens) es un subconjunto del vocabulario objetivo (248.320 IDs); cambios en el modelo base pueden invalidar el draft.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El modelo tiene 4 descargas y 0 likes en el momento de la consulta; es un proyecto poco validado por la comunidad.
- La model card marca `inference: false`; el uso requiere el loader externo de ThunderLLM.

## Enlaces

- Hugging Face: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-MTP
- Modelo base: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA
- Perfil de autor: https://huggingface.co/biscet
- Repositorio ThunderLLM: https://github.com/biscet/ThunderLLM
- Release ThunderLLM v2.3.0: https://github.com/biscet/ThunderLLM/releases/tag/v2.3.0
- Documentacion MTP externo: https://github.com/biscet/ThunderLLM/blob/v2.3.0/docs/swift-volta.md#external-mtp
- Benchmarks Swift Volta: https://github.com/biscet/ThunderLLM/blob/v2.3.0/docs/benchmarks/swift-volta-v14.md
- Licencia: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-MTP/blob/main/LICENSE
- Metodologia de benchmark: BENCHMARKS.md (en el repositorio del modelo)
- Registros de benchmark: mtp-v17.json (en el repositorio del modelo)
- Script de verificacion: verify_benchmarks.py (en el repositorio del modelo)
