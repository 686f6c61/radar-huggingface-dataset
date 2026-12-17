# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix es una cuantizacion comunitaria del modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La ficha la publica el usuario davetha y combina tres modificaciones: la receta de cuantizacion Radiance IQ4R-V4, la integracion de DFlash2 para decodificacion especulativa y la fusion previa a la cuantizacion del adaptador Multilingual-Fix LoRA de LPFchan (rango 29, aplicado solo sobre `lm_head`, fuerza 1.0).

El objetivo declarado es ejecutar el modelo en una unica GPU de 32 GB con Radiance 2.5.0 o superior, orientado a hardware AMD ROCm/RDNA4. El adaptador Multilingual-Fix corrige deriva entre alfabetos y caracteres Hanzi espurios en respuestas que no son en ingles. El repositorio ocupa 42,8 GB e incluye el contenedor `.rad`, la configuracion de servicio a 200K de contexto con KV en int8 y las recetas de cuantizacion.

Es relevante porque ilustra el ecosistema de cuantizaciones especializadas para MoE de gran tamano fuera del circuito oficial de llama.cpp/GGUF, con enfasis en despliegue en GPU de consumo y aceleracion mediante decodificacion especulativa. El autor indica que las mediciones de velocidad y sanity checks estan pendientes de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el modelo base es Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 200K tokens (segun la configuracion de servicio incluida) |
| Tipos de cuantizacion | IQ4R-V4 (cuantizacion Radiance de 4 bits con rango implicito) |
| Idiomas soportados | Multilingue; el adaptador Multilingual-Fix corrige deriva entre alfabetos en respuestas no inglesas. Lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.5.0+); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, emplea una arquitectura MoE con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token a la vez que mantiene la capacidad de un modelo de mayor tamano. Sobre esta base, el autor aplica un pipeline de cuantizacion propietario de Radiance: la receta IQ4R-V4 convierte el checkpoint bf16 usando matrices Hessian de calibracion, y como el adaptador Multilingual-Fix modifica `lm_head`, se fuerza la recuantizacion del tronco y de los expertos (sin opcion `--reuse`).

La innovacion principal de esta ficha es la integracion de DFlash2, un mecanismo de decodificacion especulativa con ventana adaptativa que acelera la generacion en GPUs de consumo. El adaptador Multilingual-Fix LoRA (rango 29, solo `lm_head`, fuerza 1.0) se fusiona antes de cuantizar para mitigar caracteres Hanzi sueltos y deriva entre alfabetos en respuestas en idiomas distintos del ingles. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades multilingues mejoradas respecto al base gracias al adaptador Multilingual-Fix, que reduce caracteres Hanzi espurios y mezcla de alfabetos en respuestas no inglesas.
- Decodificacion especulativa mediante DFlash2 con ventana adaptativa, pensada para acelerar la inferencia en GPU de consumo.
- Contexto de hasta 200K tokens segun la configuracion de servicio incluida, con KV cache en int8.
- Compatibilidad con hardware AMD ROCm/RDNA4 y con una unica GPU de 32 GB.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada (depende del modelo base Qwen4-35B-A3B).
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una unica tarjeta de 32 GB con cuantizacion IQ4R-V4 y KV en int8, lo que permite ejecutar un MoE de 35B en estaciones de trabajo con RTX 5090, RX 7900 XTX o similares bajo Radiance 2.5.0.
- Servicio de chat multilingue: el adaptador Multilingual-Fix reduce la deriva entre alfabetos y los caracteres Hanzi espurios en respuestas en castellano, frances, aleman u otros idiomas, un problema habitual en modelos Qwen al responder fuera del ingles.
- Generacion de texto con contexto largo: la configuracion de servicio admite 200K tokens, adecuada para resumir documentos extensos, analizar codebases completos o mantener conversaciones multi-turno con historial amplio.
- Aceleracion de inferencia en produccion: DFlash2 introduce decodificacion especulativa con ventana adaptativa, util para reducir la latencia por token en despliegues interactivos donde el throughput importa.
- Evaluacion de cuantizaciones: el repo incluye las recetas `.recipe` usadas, lo que permite reproducir el pipeline de cuantizacion y comparar IQ4R-V4 frente a otras cuantizaciones del mismo modelo base.
- Despliegue en entornos AMD ROCm: la ficha esta etiquetada para ROCm y RDNA4, lo que la hace candidata para clústeres o estaciones con GPUs AMD donde el soporte de cuantizaciones GGUF es limitado.
- Prototipado de agentes con tool calling: si el modelo base Qwen4-35B-A3B soporta function calling (no confirmado en esta ficha), el modelo cuantizado serviria para pruebas de agentes en local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las mediciones de velocidad y sanity checks estan pendientes de publicacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20-24 GB para los pesos en IQ4R-V4 (35B a ~4 bits) mas overhead de KV cache en int8 para contexto largo; el autor disena la configuracion para una unica GPU de 32 GB.
- GPU recomendadas: tarjetas de 32 GB como RTX 5090 o AMD Radeon RX 7900 XTX (RDNA4/ROCm segun las etiquetas del repo). No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs de 32 GB; en GPUs de 24 GB requeriria reducir contexto o la precision del KV cache.
- Opciones de despliegue: Radiance 2.5.0 o superior es obligatorio para el contenedor `.rad`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; pendiente de medicion por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix | 35B totales / 3B activos | 200K | IQ4R-V4 (`.rad`) | Apache 2.0 | Hugging Face, repo de 42,8 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | bf16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos | 200K (segun receta) | IQ4R-V4 (`.rad`) | Apache 2.0 | Hugging Face |

La diferencia frente al base y frente a la variante sin Multilingual-Fix es la fusion del adaptador LoRA antes de cuantizar, que obliga a recuantizar tronco y expertos, y la correccion de deriva entre alfabetos en respuestas no inglesas. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; dependen del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en esta ficha; el autor aun no ha publicado sanity checks.
- Limitaciones de contexto o idioma: el adaptador Multilingual-Fix mitiga pero no garantiza la eliminacion total de caracteres Hanzi espurios o deriva entre alfabetos; la lista exacta de idiomas soportados no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del adaptador LoRA de LPFchan por separado.
- Requiere Radiance 2.5.0 o superior; no es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- El formato `.rad` es propietario del ecosistema Radiance, lo que limita la portabilidad frente a GGUF o safetensors.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- Las mediciones de velocidad y calidad estan pendientes; no se recomienda su uso en produccion sin validacion previa.
- El adaptador LoRA solo afecta a `lm_head`, por lo que su efecto se limita a la capa de salida y no corrige problemas en el tronco del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin Multilingual-Fix: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Adaptador LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
