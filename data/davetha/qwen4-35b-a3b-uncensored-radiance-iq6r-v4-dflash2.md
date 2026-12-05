# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 es una cuantizacion empaquetada del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin los rechazos alineados del modelo original) de la familia Qwen4 en configuracion MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario davetha en Hugging Face, no el desarrollador original del modelo base, y su valor anadido no es el modelo en si sino el formato de despliegue: un contenedor Radiance 2.5.0 pensado para dos GPU de 32 GB con tensor parallelism 2, con un drafter de decodificacion especulativa DFlash2 de RadixArk ya fusionado.

El paquete aplica una cuantizacion propietaria denominada IQ6R-V4: los expertos enrutados y las entradas del tronco trellis (`attn_qg`, `ssm_inz`) se ajustan con GPTQ a 6 bits sobre una malla trellis computada con rotacion fwht128 y act order, calibrada con las mismas matrices de Hessian que la build IQ4R-V4 del mismo autor; el resto de pesos se rotan a int8, los mezcladores de hiperconexion y la tabla de n-gramas quedan en E4M3 y la torre de vision se conserva. El resultado ocupa unos 47,4 GiB y requiere Radiance 2.5.0 o superior.

Es relevante por dos motivos concretos: primero, demuestra un pipeline de cuantizacion de 6 bits sobre un MoE de 35B con drafter especulativo integrado, algo poco habitual en el ecosistema; segundo, apunta explicitamente a hardware ROCm/RDNA4 (las dos tarjetas de 32 GB del titulo encajan con Radeon RX 9070 XT o similares), un nicho con muy pocas builds optimizadas. El autor advierte que el modelo cumplira peticiones que el original rechaza y que la responsabilidad de uso recae en quien lo despliega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre tronco hibrido con atencion y componentes SSM (entradas `attn_qg`, `ssm_inz`), mezcladores de hiperconexion y torre de vision |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | 200K tokens (segun la configuracion de servido incluida) |
| Tipos de cuantizacion | IQ6R-V4: GPTQ 6-bit trellis computado en expertos enrutados y tronco; int8 rotado en el resto; E4M3 en mezcladores y tabla de n-gramas; int8 rotado en los lineales del drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` propietario de Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que en inferencia se traduce en un coste computacional por token comparable a un modelo denso de 3B pero con la capacidad representacional de 35B. El identificador del paquete menciona explicitamente componentes SSM (`ssm_inz`) y atencion (`attn_qg`), lo que sugiere un tronco hibrido con capas de estado recurrente combinadas con atencion clasica, ademas de mezcladores de hiperconexion (hyper-connections) que sustituyen o complementan las conexiones residuales. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; la unica modificacion documentada es el proceso de "abliteration" que elimina la alineacion de rechazo del modelo original.

La innovacion tecnica del paquete es doble. Por un lado, la cuantizacion IQ6R-V4 combina GPTQ con una malla trellis rotada (fwht128, transformada de Walsh-Hadamard de 128 puntos) y act order, calibrada sobre los Hessians de una build anterior de 4 bits, lo que reduce el error de cuantizacion en los expertos enrutados. Por otro, se fusiona el drafter Qwen4-35B-A3B-Dflash2 de RadixArk, un modelo de difusion por bloques que actua como borrador para decodificacion especulativa con ventana adaptativa, cuyos lineales se cuantizan a int8 rotado. El resultado es un unico contenedor que sirve modelo y drafter de forma conjunta.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4 esta orientado a tareas de razonamiento general, aunque no hay datos publicados de benchmarks en la informacion disponible.
- Codigo y matematicas: capacidad esperable por la familia Qwen4, sin verificacion documentada en esta ficha.
- Vision: la torre de vision se conserva intacta en la cuantizacion, por lo que el modelo mantiene entrada multimodal de imagenes.
- Decodificacion especulativa: el drafter DFlash2 integrado acelera la generacion mediante difusion por bloques con ventana adaptativa.
- Contexto largo: la configuracion de servido fija 200K tokens con KV cache en int8.
- Sin alineacion de rechazo: el proceso de abliteration elimina las negativas del modelo original, de modo que responde a peticiones que la version alineada rechazaria.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en dos GPU de consumo de 32 GB: el contenedor esta disenado para `tp: 2` sobre dos tarjetas de 32 GB con ROCm y RDNA4, de modo que un par de Radeon RX 9070 XT o similar puede servir un MoE de 35B con contexto de 200K sin recurrir a hardware de centro de datos.
- Investigacion sobre cuantizacion de MoE: el paquete incluye las recetas `.recipe` de cuantizacion y del drafter, lo que permite reproducir o modificar el proceso IQ6R-V4 sobre el mismo modelo base y comparar con la build IQ4R-V4.
- Evaluacion de decodificacion especulativa: al fusionar DFlash2, sirve para medir la ganancia real de un drafter de difusion por bloques sobre un MoE cuantizado a 6 bits en hardware AMD.
- Procesamiento de documentos largos con vision: la combinacion de 200K de contexto, torre de vision conservada y KV cache int8 permite analizar expedientes, informes o PDFs extensos con imagenes incrustadas en una sola pasada.
- Experimentacion sin restricciones de alineacion: para investigadores que estudian el comportamiento de modelos abliterated en tareas de red teaming o analisis de sesgos, el modelo responde a peticiones que la version alineada rechaza.
- Servicio local en estacion de trabajo ROCm: el `docker run` documentado con acceso a `/dev/kfd` y `/dev/dri` permite levantar el servicio en una maquina Linux con dos GPU AMD sin infraestructura adicional.
- Prototipado de asistentes con contexto largo: 200K tokens y 3B activos por token permiten mantener conversaciones multi-turno extensas con latencia contenida en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el estado es "uploaded" y que los resultados de velocidad y sanity se estan midiendo y se anadiran mas adelante.

## Requisitos de hardware

- VRAM estimada: unos 47,4 GiB de pesos, repartidos entre dos GPU de 32 GB (aproximadamente 23,7 GiB por tarjeta), mas la KV cache en int8 para el contexto configurado.
- GPU recomendadas: dos GPU AMD de 32 GB con ROCm y arquitectura RDNA4 (por ejemplo Radeon RX 9070 XT); el autor tambien menciona CDNA2 en su comunidad, lo que incluye MI210/MI250.
- GPU NVIDIA: no hay configuracion documentada para CUDA; el contenedor usa `/dev/kfd` y `/dev/dri`, propios de ROCm.
- Cabe en consumer GPU: si, en el escenario de dos tarjetas de 32 GB; no cabe en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior mediante el contenedor `stilldeadcode/radiance:2.5.0`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario.
- Latencia y throughput: no disponible; pendiente de publicacion por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 | 35B totales / 3B activos | 200K | Contenedor Radiance `.rad` | Apache 2.0 | 2 GPU AMD de 32 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Multi-GPU generico |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 | 35B totales / 3B activos | no disponible | Contenedor Radiance `.rad` | Apache 2.0 | Configuracion de 4 bits, menor huella |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter | no disponible | no disponible | no disponible | Se usa junto al modelo principal |

La comparativa se limita a variantes del mismo modelo base porque no hay datos de rendimiento publicados que permitan contrastarlo con otras familias. La diferencia principal entre las builds de davetha es la cuantizacion: IQ4R-V4 reduce la huella a cambio de mayor perdida de precision, mientras que IQ6R-V4 prioriza fidelidad y anade el drafter DFlash2.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la alineacion de rechazo, por lo que puede generar contenido danino, ilegal o inseguro. El autor declara explicitamente que la responsabilidad de uso recae en quien lo despliega.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el proceso de cuantizacion a 6 bits puede incrementarlo ligeramente respecto al modelo en precision completa, aunque no hay mediciones publicadas.
- Sesgos: no hay informacion disponible sobre la evaluacion de sesgos del modelo base ni de la build cuantizada.
- Idiomas: no disponible; no se documenta que idiomas soporta el modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin alineacion puede incumplir normativas sectoriales o legislacion aplicable; la licencia no exime de esa responsabilidad.
- Dependencia de un runtime propietario: el formato `.rad` solo se sirve con Radiance 2.5.0 o superior, lo que limita la portabilidad y ata el despliegue a ese ecosistema.
- Hardware restringido: la configuracion incluida asume ROCm y dos GPU de 32 GB; no hay ruta documentada para CUDA ni para una sola GPU.
- Estado incompleto: la model card indica que las mediciones de velocidad y sanity estan pendientes, por lo que no hay garantia publicada de que el contenedor funcione correctamente en todas las configuraciones.
- Cero adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build IQ4R-V4 del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
