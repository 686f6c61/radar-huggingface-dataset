# Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Jundot. Se trata de una version de precision mixta pensada para el runtime MLX de Apple (oMLX 0.8.6rc2 o superior), que reduce el modelo original a una media efectiva de 3.585 bits por peso (3.094 bits/weight excluyendo las tablas Engram) manteniendo el modulo de prediccion multi-token (MTP) y el codificador de vision.

El modelo subyacente es un modelo de lenguaje y vision de arquitectura mixture-of-experts (MoE) con 552B parametros en el modelo de lenguaje, 197B en tablas Engram de n-gramas y un modulo MTP de 14B, lo que da un total logico de unos 763B parametros y un tamano de repositorio de 342 GB. La ficha es relevante porque documenta una tecnica de cuantizacion agresiva (trellis codes con planificador de bits por tensor) que permite ejecutar un modelo de esta escala en hardware Apple con offload de las tablas Engram a SSD.

La licencia es MIT, heredada del modelo fuente, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) vision-lenguaje con tablas Engram y cabeza MTP |
| Parametros totales | 763,205B logicos en el checkpoint (551,881B LM + 196,614B Engram + 14,225B MTP + 0,485B vision); metadatos del Hub: 93.682.351.746 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit con row scale; MXFP4 group 32; MXFP8 group 32; affine 8-bit group 64; affine 4-bit group 32 (Engram); BF16; FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oQh trellis (oQh v2), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un MoE vision-lenguaje de DeepSeek que combina un modelo de lenguaje de 552B parametros con 197B de tablas Engram de n-gramas y un modulo de prediccion multi-token (MTP) de 14B, ademas de un codificador de vision de 0,485B. El checkpoint incluye el modelo de lenguaje, las tablas Engram, el codificador de vision y la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de este checkpoint es el formato oQh trellis (oQh v2), que almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, lo que conserva mas calidad por bit. El planificador oQ elige los bits por tensor para mantener el tamano de archivo similar al de oQe en el mismo nivel. Segun la model card, la decodificacion es unos pocos por ciento mas lenta que oQe. Frente a oQe en el nivel oQ2.5, la divergencia KL respecto a la referencia oQ4e-ngram-mtp baja de 0.101 a 0.0554 en Aya (-45%) y de 0.00562 a 0.00238 en codigo Python (-58%). El checkpoint requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo.

## Capacidades

- Generacion de texto y razonamiento, con mejoras declaradas en coding-agent, long-horizon y research-math respecto a DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017.
- Capacidades de vision: el pipeline es image-text-to-text e incluye codificador de vision.
- Llamada a herramientas en paralelo (parallel tool calling), que segun la model card acorta el tiempo de tarea de extremo a extremo.
- Prediccion multi-token (MTP) mediante la cabeza incluida en el checkpoint.
- Soporte de agentes y razonamiento multi-paso (declarado en la model card como coding-agent y long-horizon).
- Capacidades multilingues: no disponible (la evaluacion Aya cubre 304 documentos en 7 idiomas, pero no se listan los idiomas soportados).
- Modo de razonamiento: no disponible.

## Casos de uso

- Ejecucion local en Apple Silicon con oMLX: el checkpoint esta disenado para el runtime MLX de Apple y permite cargar un MoE de 763B parametros logicos en un Mac con suficiente memoria unificada, con la opcion de mantener las tablas Engram en SSD mediante el ajuste SSD N-gram Offload.
- Agentes de codigo de largo horizonte: el modelo declara mejoras en coding-agent y long-horizon, y el MTP acelera la generacion, por lo que es adecuado para tareas de edicion de codigo multi-archivo con tool calling en paralelo.
- Investigacion matematica asistida: la model card cita mejoras en research-math, util para flujos de resolucion de problemas con verificacion paso a paso.
- Pipelines de vision-lenguaje: el pipeline image-text-to-text y el codificador de vision permiten tareas de descripcion de imagenes, extraccion de informacion de documentos o QA visual, siempre que el runtime MLX soporte la entrada de imagen.
- Evaluacion de cuantizacion en investigacion: el checkpoint publica metricas de divergencia KL frente a oQe y oQ4e, lo que lo hace util como referencia para estudiar el impacto de trellis codes a baja precision.
- Servicio de inferencia con offload de memoria: las tablas Engram de 122.9 GB pueden residir en SSD y leerse solo las filas necesarias por token, lo que permite servir el modelo en maquinas con memoria limitada a costa de latencia de disco.
- Prototipado de agentes con herramientas paralelas: el parallel tool calling reduce el tiempo de tarea en escenarios con multiples llamadas independientes, como consultas a APIs o busquedas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa publicada es la divergencia KL frente a la referencia oQ4e-ngram-mtp:

| Metrica | oQe oQ2.5 | oQh oQ2.5 | Variacion |
|---|---|---|---|
| Aya KL (304 documentos, 7 idiomas) | 0.101 | 0.0554 | -45% |
| Code KL (64 documentos Python) | 0.00562 | 0.00238 | -58% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 219.1 GB / 204.1 GiB con SSD N-gram Offload activado (las tablas Engram de 122.9 GB permanecen en SSD). El KV cache y los buffers de runtime se suman a esa cifra.
- GPU recomendadas: no disponible; el checkpoint es para MLX, orientado a Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no disponible; el tamano de 342 GB y los 204.1 GiB en memoria con offload exceden la memoria de GPUs de consumo convencionales.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requisito obligatorio); otros motores MLX no pueden cargar el formato oQh trellis (solo oQe usa el formato MLX estandar).
- Latencia y throughput estimados: no disponible; la model card indica que la decodificacion es unos pocos por ciento mas lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros logicos | Contexto | Calidad (KL vs oQ4e) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp (este) | 763,205B | no disponible | Aya 0.0554 / Code 0.00238 | MIT | Hugging Face, requiere oMLX 0.8.6rc2+ |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp | mismo modelo base | no disponible | Aya 0.101 / Code 0.00562 | MIT | Hugging Face, formato MLX estandar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | mismo modelo base | no disponible | referencia | MIT | Hugging Face |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh v2.
- El formato oQh trellis es especifico de oMLX; otros motores MLX que soporten el modelo no podran ejecutar este checkpoint (para eso existe la variante oQe).
- La decodificacion es unos pocos por ciento mas lenta que oQe.
- El offload de las tablas Engram a SSD introduce latencia dependiente del almacenamiento y de las filas leidas por token.
- Con 3.585 bits/weight de media, la cuantizacion es agresiva y puede degradar tareas sensibles a precision; la model card solo reporta KL frente a la referencia, no benchmarks de tarea.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados.
- Licencia MIT, por lo que no hay restricciones adicionales conocidas para uso comercial, pero el modelo base puede tener condiciones propias no reflejadas en esta ficha.
- Los metadatos del Hub indican 93.682.351.746 parametros de pesos completos, cifra que no coincide con los 763,205B logicos del checkpoint; conviene verificar antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante oQe: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
