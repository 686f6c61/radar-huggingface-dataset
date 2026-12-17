# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2 es una cuantizacion empaquetada del modelo Qwen4-35B-A3B-Uncensored, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de la familia Qwen4 y con las capas de rechazo eliminadas (uncensored/abliterated). El paquete lo publica el usuario davetha en formato propietario Radiance 2.5.0, pensado para ejecutar el modelo completo en una unica GPU de 32 GB, e incorpora ademas el drafter de difusion en bloques Qwen4-35B-A3B-Dflash2 de RadixArk para decodificacion especulativa.

La relevancia de esta publicacion reside en la combinacion de tres factores: una cuantizacion muy agresiva (expertos enrutados en trellis de 3 bits, resto en int8 rotado) que reduce el peso a unos 38,8 GB de repositorio, la integracion de un drafter de decodificacion especulativa para recuperar velocidad en GPUs de gama alta de consumo, y la orientacion explicita a ROCm/RDNA4 (tarjetas AMD de 32 GB como la familia RX 9000). Su licencia Apache 2.0 y el mantenimiento de la torre de vision amplian su interes para despliegues locales sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con componentes SSM/attention (etiquetas `attn_qg`, `ssm_inz`), hyper-connection mixers y torre de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 200K (segun la configuracion de servicio incluida) |
| Tipos de cuantizacion | IQ3R-V4: expertos enrutados en trellis computado de 3 bits (GPTQ-fitted, fwht128-rotated, act order); entradas de troncal en 5 bits; resto int8 rotado; mixers hyper-connection y tabla n-gram en E4M3; linears del drafter en int8 rotado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance 2.5.0 (`.rad`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B de arquitectura MoE con 35B de parametros totales y 3B activos por token, lo que le confiere un coste de inferencia propio de un modelo de 3B pese a la capacidad de un 35B. La model card del paquete menciona explicitamente componentes de attention y SSM (`attn_qg`, `ssm_inz`), hyper-connection mixers y una torre de vision conservada, lo que indica una arquitectura hibrida con capacidad multimodal. El proceso de "uncensoring" (abliteracion) se realizo en el modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`; no se detalla en la informacion disponible el dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica de este paquete concreto es doble. Por un lado, la cuantizacion IQ3R-V4 aplica un trellis computado de 3 bits a los expertos enrutados, calibrado con las Hessianas del modelo original y con rotacion fwht128 y orden de activacion, lo que permite comprimir un MoE de 35B hasta un contenedor de 38,8 GB con perdida controlada. Por otro, se fusiona el drafter Qwen4-35B-A3B-Dflash2 de RadixArk, un modelo de difusion en bloques que actua como borrador en decodificacion especulativa con ventana adaptativa, disenado para acelerar la generacion en GPUs AMD ROCm/RDNA4. La configuracion incluida fija un contexto de 200K con KV en int8.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidad multimodal: la torre de vision se mantiene en la cuantizacion, por lo que el modelo conserva entrada de imagenes.
- Modo sin censura: el modelo responde a peticiones que el Qwen4 original rechaza (abliterated).
- Decodificacion especulativa integrada mediante el drafter Dflash2 con ventana adaptativa, orientada a reducir latencia.
- Contexto de hasta 200K tokens en la configuracion de servicio suministrada.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en GPU de 32 GB: el contenedor Radiance permite servir el modelo completo en una unica tarjeta de 32 GB (por ejemplo, una AMD RDNA4 de gama alta) con contexto de 200K, algo inviable con el modelo en precision nativa.
- Despliegue en hardware AMD ROCm: la configuracion y el contenedor estan preparados para ROCm y RDNA4, con comando Docker que expone `/dev/kfd` y `/dev/dri`, lo que facilita entornos de investigacion sobre GPUs AMD.
- Investigacion sobre cuantizacion de MoE: el paquete incluye las recetas (`.recipe`) y la configuracion YAML, utiles para reproducir o adaptar el esquema IQ3R-V4 a otros modelos Qwen4.
- Analisis de imagenes en local: al conservarse la torre de vision, el modelo puede procesar entradas visuales junto con texto en entornos sin conexion.
- Generacion de texto sin restricciones de contenido para casos de estudio de seguridad o red teaming: el modelo responde a peticiones que el original rechaza, lo que lo hace adecuado para evaluar filtros y politicas de moderacion.
- Evaluacion de decodificacion especulativa: el drafter Dflash2 fusionado permite medir el impacto de la decodificacion especulativa en throughput y latencia sobre GPUs de consumo.
- Prototipado de asistentes conversacionales con contexto largo: los 200K tokens de ventana permiten mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el estado es "uploaded" y que las mediciones de velocidad y sanidad se anadiran proximamente. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 38,8 GB en disco; la configuracion de servicio esta pensada para una unica GPU de 32 GB con KV en int8 y ventana de 200K, por lo que se requiere al menos una tarjeta de 32 GB.
- GPU recomendadas: tarjetas AMD RDNA4 de 32 GB (etiqueta `rocm`, `rdna4`), asi como GPUs de 32 GB o mas en general; no se especifican modelos concretos de NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: cabe en tarjetas de 32 GB; no cabe en GPUs de 24 GB o menos con esta cuantizacion y contexto completo.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior mediante contenedor Docker (`stilldeadcode/radiance:2.5.0`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que se estan midiendo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2 | 35B totales / 3B activos | 200K | Radiance (.rad) | Apache 2.0 | Hugging Face (davetha) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible (drafter) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B original | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base y drafter para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el Qwen4 original rechaza. El autor advierte explicitamente de que el usuario es responsable del uso; no es adecuado para despliegues de cara al publico sin moderacion adicional.
- La cuantizacion de 3 bits en los expertos enrutados puede degradar la calidad respecto al modelo en precision nativa; no hay mediciones publicadas de la perdida.
- Dependencia de un runtime propietario: el formato `.rad` solo es compatible con Radiance 2.5.0 o superior, lo que limita la portabilidad frente a GGUF o safetensors.
- Soporte de hardware restringido: la configuracion esta orientada a ROCm/RDNA4 y a una unica GPU de 32 GB; no se documenta funcionamiento en otras plataformas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Sin benchmarks ni mediciones de velocidad: el estado del repositorio es "uploaded" y las pruebas estan pendientes.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ3R-V4-DFlash2
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
