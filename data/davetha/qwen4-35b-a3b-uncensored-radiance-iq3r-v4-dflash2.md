# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2 es una cuantizacion empaquetada del modelo Qwen4-35B-A3B-Uncensored de OpenUncensored, publicada por el usuario davetha. Se trata de un contenedor de Radiance 2.5.0 disenado para ejecutarse en una unica tarjeta de 32 GB, con el drafter de difusion por bloques Qwen4-35B-A3B-Dflash2 de RadixArk integrado para decodificacion especulativa. El modelo base es una variante "abliterated" (sin censura) de un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos.

La relevancia de esta publicacion es doble: por un lado, demuestra un formato de cuantizacion propietario (IQ3R-V4) que combina trellis de 3 bits para expertos enrutados, int8 rotado para el resto de pesos y E4M3 para los mixers de hiperconexion; por otro, integra decodificacion especulativa mediante un drafter de difusion por bloques, una tecnica poco habitual en el ecosistema de inferencia local. El objetivo es permitir servir un MoE de 35B con contexto de 200K en hardware de consumo y en GPUs AMD RDNA4/CDNA2 mediante ROCm.

El estado del repositorio es "building": segun la model card, los archivos se subiran cuando finalice la conversion, por lo que en el momento de redactar esta ficha no hay pesos descargables ni resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con mezcla de expertos enrutados; incluye torre de vision y modulos SSM (campo `ssm_inz`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 200K tokens (segun la configuracion de servicio incluida) |
| Tipos de cuantizacion | IQ3R-V4: expertos enrutados en trellis de 3 bits (GPTQ-fitted, fwht128-rotated, act order); entradas de tronco (`attn_qg`, `ssm_inz`) a 5 bits; resto int8 rotado; mixers de hiperconexion y tabla n-gram en E4M3; torre de vision sin cuantizar; lineales del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` de Radiance 2.5.0 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B de parametros totales y 3B activos por token, lo que lo situa en la categoria de modelos dispersos de gran capacidad pero coste de inferencia reducido. La model card menciona explicitamente modulos SSM (`ssm_inz`) junto con atencion (`attn_qg`), lo que sugiere una arquitectura hibrida entre atencion y state space models, aunque no se detalla la proporcion ni la disposicion de estas capas. Tambien se confirma la presencia de una torre de vision, por lo que el modelo base es multimodal.

El proceso de cuantizacion es el elemento tecnico mas destacado. Los expertos enrutados se ajustan con GPTQ sobre las matrices de Hessian del modelo original y se almacenan en un trellis de 3 bits con rotacion FWHT de 128 dimensiones y orden de activaciones (act order). Las entradas de tronco se mantienen a 5 bits para preservar calidad, el resto de pesos se rotan y cuantizan a int8, y los mixers de hiperconexion y la tabla n-gram usan E4M3. El drafter DFlash2, basado en difusion por bloques, conserva sus lineales en int8 rotado. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO; la model card del repositorio solo documenta el proceso de conversion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de vision gracias a la torre visual conservada en la cuantizacion.
- Capacidad de codigo y matematicas, presumible en un modelo Qwen4, aunque no verificada en esta publicacion.
- Modo sin censura ("abliterated"): responde a peticiones que el modelo original rechaza.
- Decodificacion especulativa integrada mediante el drafter DFlash2 de difusion por bloques.
- Contexto largo de hasta 200K tokens con KV cache en int8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el formato IQ3R-V4 permite estudiar el impacto de trellis de 3 bits con rotacion FWHT en la calidad de un MoE, comparando contra cuantizaciones GGUF equivalentes en bits por peso.
- Evaluacion de decodificacion especulativa con drafters de difusion: el contenedor integra DFlash2, lo que facilita medir aceleraciones reales frente a decodificacion autoregresiva estandar en un mismo binario.
- Despliegue en una unica GPU de 32 GB: la configuracion de servicio incluida (`tp1`, 200K de contexto, KV int8) esta pensada para servir el modelo en tarjetas como la Radeon RX 7900 XTX o GPUs profesionales de 32 GB sin necesidad de tensor parallelism.
- Procesamiento de documentos largos con vision: la combinacion de contexto de 200K y torre visual permite tareas de analisis de PDFs extensos o informes con graficos en un solo paso.
- Experimentacion en ROCm y RDNA4: el stack Radiance esta orientado a AMD, por lo que el modelo sirve como banco de pruebas para pipelines de inferencia en CDNA2 y RDNA4.
- Generacion de contenido sin restricciones de filtrado: util en entornos de investigacion sobre seguridad y alineamiento donde se necesita medir el comportamiento de modelos sin capas de rechazo.
- Prototipado de asistentes con contexto largo en local: gracias a los 3B activos, el coste por token es bajo y permite iterar rapidamente en una sola maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor esta disenado para una unica tarjeta de 32 GB; el formato IQ3R-V4 reduce los expertos a 3 bits y el resto a int8, lo que encaja en ese presupuesto con KV cache int8 para 200K de contexto.
- GPU recomendadas: tarjetas AMD de 32 GB con soporte ROCm (RDNA4 y CDNA2 segun los tags); no se documenta soporte CUDA.
- GPU de consumo: cabe en GPUs de 32 GB; no se indica compatibilidad con tarjetas de 24 GB o menos.
- Despliegue: exclusivamente mediante Radiance 2.5.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.5.0`; requiere acceso a `/dev/kfd` y `/dev/dri`, grupo `video` y `render`, y `memlock` ilimitado.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 deberia reducir la latencia frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2 | 35B | 3B | 200K | `.rad` (Radiance) | Apache 2.0 | En construccion, sin pesos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B | 3B | no disponible | safetensors (presumible) | no disponible | Publicado |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | no disponible | Publicado |

La comparativa con alternativas de cuantizacion estandar (GGUF Q4_K_M, AWQ, GPTQ) no puede completarse porque no hay datos de calidad ni de rendimiento publicados para este contenedor.

## Limitaciones y advertencias

- El repositorio esta en estado "building": no hay archivos de pesos disponibles en el momento de la consulta, por lo que el modelo no es utilizable todavia.
- El formato `.rad` es propietario de Radiance y no es compatible con vLLM, llama.cpp, Ollama ni TGI; el despliegue queda atado a la imagen Docker de StillDeadcode y a ROCm.
- El modelo es "abliterated" y responde a peticiones que el original rechaza; el autor advierte explicitamente de la responsabilidad del usuario. No hay evaluacion de seguridad publicada.
- La cuantizacion a 3 bits en expertos puede degradar tareas de razonamiento y codigo; no se aportan mediciones de perplexity ni de benchmarks comparativos.
- Riesgo de alucinacion inherente al modelo base, agravado potencialmente por la cuantizacion agresiva.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 del contenedor no garantiza que el modelo base tenga la misma licencia; conviene verificar la del repositorio OpenUncensored antes de uso comercial.
- El contexto de 200K con KV int8 requiere memoria adicional significativa; en una tarjeta de 32 GB el margen real puede ser menor del anunciado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
