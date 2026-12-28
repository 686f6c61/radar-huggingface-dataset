# davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 es una cuantizacion de la variante "uncensored" (obtenida mediante tecnicas de abliteration/Heretic) del modelo Swift-Qwen4-35B-A3B, empaquetada en el formato de contenedor Radiance por el usuario davetha. El modelo base original es de ukisai, y esta version concreta deriva de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, sobre el que se aplica la receta de cuantizacion IQ4R-V4 calibrada con GPTQ.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denotado como "A3B"). La cuantizacion reduce los expertos enrutados a 4 bits, lo que permite ejecutar el modelo en GPUs de consumo de gama alta. Ademas, se ha fusionado (merged in) un borrador de decodificacion especulativa: el Qwen4-35B-A3B-Dflash2 de RadixArk.

El interes actual de esta ficha reside en que es una opcion reciente (publicada el 25 de diciembre de 2026) orientada a ejecucion en GPUs AMD RDNA4/ROCm, con la promesa de un rendimiento muy alto (578,1 tok/s en una prueba de humo con una sola peticion y tp 2 en dos R9700). La eliminacion de los filtros de seguridad (uncensored) la hace relevante para usos creativos o de investigacion sin restricciones, aunque con las advertencias habituales de este tipo de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); cuantizacion IQ4R-V4 con contenedor Radiance y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (segun el nombre del modelo, no confirmado en la model card) |
| Parametros activos | ~3B (denotado "A3B" en el nombre) |
| Longitud de contexto | 200K (segun la configuracion de servicio `-tp1.radiance.yaml`, con KV en int8) |
| Tipos de cuantizacion | IQ4R-V4 (expertos enrutados a 4 bits, calibracion GPTQ); el modelo base existe en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario Radiance (`.rad`); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B de parametros totales y aproximadamente 3B activos por token. Esta version es una cuantizacion del checkpoint Heretic bf16 de OS-Software, que a su vez es una abliteration del modelo original de ukisai (Swift-Qwen4-35B-A3B). El proceso de abliteration ("Heretic") modifica los pesos para eliminar la direccion de rechazo del modelo, manteniendo intactos los expertos enrutados segun la model card.

La cuantizacion se realizo con `rad-convert` de Radiance 2.13.0 usando la receta IQ4R-V4, calibrada con el conjunto de calibracion del modelo base original (Qwen4-35B-A3B), ya que la abliteration deja sin cambio los expertos. El contenedor se ha probado con Radiance 2.9.0 o posterior, en configuracion tensor-parallel 2 sobre dos AMD R9700. Adicionalmente, se ha integrado el drafter DFlash2 de RadixArk para decodificacion especulativa, lo que explica el alto throughput observado en la prueba de humo.

## Capacidades

- Generacion de texto en ingles (idiomas adicionales no declarados).
- Razonamiento y resolucion de aritmetica (comprobado en el smoke test: "answers arithmetic correctly").
- Generacion de codigo funcional (verificado que escribe codigo que funciona).
- Decodificacion especulativa mediante DFlash2, con aceleracion notable en generacion de codigo.
- Modo sin censura (abliterated): elimina los rechazos del modelo base ante solicitudes que este rechazaria.
- Soporte multilingue: no disponible (no se declara en la model card).
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Generacion de codigo en produccion sobre GPUs AMD: el modelo escribe codigo funcional y, con DFlash2, alcanza 578,1 tok/s en un prompt corto con tp 2; puede integrarse en pipelines de autocompletado o generacion de code en entornos ROCm/RDNA4.
- Investigacion sobre modelos sin censura: sirve para estudiar el efecto de la abliteration en un MoE de 35B comparando directamente con el modelo base original o con las versiones Heretic sin cuantizar.
- Evaluacion de cuantizacion IQ4R-V4 en expertos MoE: al estar calibrada con el set original y publicarse con recetas, permite estudiar la perdida de calidad de la cuantizacion 4-bit en expertos enrutados.
- Inferencia en GPU de consumo con presupuesto de 24 GB: con la configuracion por defecto de 200K de contexto, en una tarjeta de 24 GB se puede reducir `max-model-len` o delegar parte de los expertos a RAM del host, segun indicaciones del autor.
- Generacion de texto creativo sin restricciones: para escritura de narrativa, guiones o contenido donde las censuras del modelo base sean un obstaculo.
- Prototipado local con decodificacion especulativa: como banco de pruebas para medir el impacto del drafter DFlash2 en latencia y throughput en hardware AMD RDNA4.
- Despliegue en entornos ROCm con Docker: el autor proporciona una linea `docker run` con la imagen `stilldeadcode/radiance:2.9.0`, lo que facilita montar un servidor local reproducible.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks formales. La unica cifra oficial es una prueba de humo:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput (prueba de humo) | 578,1 tok/s | Prompt corto de codigo, una sola peticion, DFlash2 activo, tp 2 sobre 2x AMD R9700, Radiance 2.9.0 |
| Perdida de KL vs bf16 | No medida | El autor declara no disponer de contenedor bf16 de referencia para este modelo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 42,8 GB, lo que incluye el contenedor `.rad`, las recetas y la configuracion YAML; el peso efectivo en inferencia es menor.
- GPU aplicables segun el autor: 2x AMD Radeon R9700 (RDNA4, 24-32 GB segun SKU) en tp 2; el modelo ha sido probado y validado con esa configuracion.
- Segun el autor, cabe en una tarjeta de 24 GB con ajustes: bajar `max-model-len` o dejar que Radiance aloje algunos expertos en RAM del host.
- No hay recomendaciones publicadas para NVIDIA (A100, H100, RTX 4090), aunque la cuantizacion a 4 bits y los 3B activos hacen plausible su ejecucion en una RTX 4090 si se dispone de un backend compatible.
- Backend de despliegue: Radiance (imagen Docker `stilldeadcode/radiance:2.9.0` o superior); llama.cpp, vLLM, Ollama y TGI no estan soportados oficialmente para este contenedor propietario.
- Latencia y throughput: 578,1 tok/s en la prueba de humo descrita (una sola peticion, prompt corto, tp 2, DFlash2).
- Requiere ROCm y acceso a dispositivos `/dev/kfd` y `/dev/dri`, con grupos `video` y `render`.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Cuantizacion | Licencia | Disponibilidad en HF | Notas |
|---|---|---|---|---|---|---|
| Este modelo (davetha IQ4R-V4 + DFlash2) | ~35B / ~3B | 200K (config YAML) | IQ4R-V4 + DFlash2 | Apache 2.0 | Si (5644 descargas, 2 likes) | Formato Radiance, ROCm/RDNA4 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B / ~3B | no disponible | bf16 | segun el modelo base | Si (enlazado en la card) | Version bf16 sin cuantizar del mismo linaje |
| ukisai/Swift-Qwen4-35B-A3B | ~35B / ~3B | no disponible | bf16 | Apache 2.0 (enlazado en la card) | Si | Modelo original, con filtros de seguridad |
| davetha IQ6R-V4 + DFlash2 | ~35B / ~3B | 200K | IQ6R-V4 (6 bits) | Apache 2.0 | Si (hermano de este) | Mayor calidad, mayor uso de memoria |

## Limitaciones y advertencias

- La abliteration ("Heretic") elimina los rechazos del modelo base, lo que puede incrementar la generacion de contenido sensible, sesgado o danino; no hay filtrado de seguridad de fabrica.
- No se ha medido la perdida de calidad (KL) frente al modelo en bf16, por lo que la fidelidad de la cuantizacion 4-bit no esta cuantificada.
- El autor califica la unica evaluacion disponible como "smoke test, not a benchmark": no hay benchmarks formales ni comparaciones rigurosas.
- Formato propietario Radiance (`.rad`): no es portable a llama.cpp, vLLM, Ollama ni GGUF, y requiere la imagen Docker de Radiance 2.9.0 o posterior.
- Idiomas soportados no declarados; no se garantiza rendimiento en castellano u otros idiomas distintos del ingles.
- No se documentan capacidades de tool calling, function calling ni agentes.
- En una tarjeta de 24 GB es necesario reducir la ventana de contexto o descargar expertos a RAM del host, con la penalizacion de velocidad correspondiente.
- El repositorio tiene 42,8 GB, lo que exige bastante espacio en disco para el despliegue.
- La informacion procede de una model card muy breve: no se ofrece composicion de datasets, detalles de RLHF/DPO, ni datos sobre el entrenamiento original.
- Licencia Apache 2.0 declarada, pero se remite a un LICENSE alojado en otro repositorio (ukisai/Swift-Qwen4-35B-A3B); verificar los terminos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Modelo base (Heretic): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo original (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Version hermano IQ6R-V4 + DFlash2: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Comunidad Launch80 (Discord): https://discord.gg/launch80
