# 1bit-MONSTER/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por zai-org, con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones de parametros activos por token. Este repositorio concreto, `1bit-MONSTER/GLM-4.7-Flash-GGUF`, es un espejo (mirror) del GGUF cuantizado `UD-Q4_K_XL` publicado originalmente por Unsloth, re-alojado sin modificar los bytes del archivo original.

El valor de esta ficha radica en que incluye mediciones de rendimiento reales del archivo cuantizado en hardware Strix Halo con backend Vulkan (1185 tok/s en prefill y 63,4 tok/s en generacion), lo que permite estimar el rendimiento en equipos con memoria unificada. La licencia MIT y el formato GGUF lo hacen adecuado para despliegue local en entornos de desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. La cuantizacion aplicada es UD-Q4_K_XL, una cuantizacion dinamica de 4 bits desarrollada por Unsloth (Dynamic 2.0) que asigna precision variable segun la sensibilidad de cada capa, con correccion mediante imatrix (matriz de importancia) para preservar la calidad en las capas mas criticas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es `zai-org/GLM-4.7-Flash`, y el GGUF deriva de `unsloth/GLM-4.7-Flash-GGUF` en la revision `0d32489ecb9db6d2a4fc93bd27ef01519f95474d`.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` esta presente en el repo).
- Razonamiento y procesamiento de lenguaje natural en general, propio de un modelo de la familia GLM.
- Capacidad de ejecucion local en hardware con memoria unificada (Strix Halo) mediante el motor 1bit y la ruta GGUF de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo Strix Halo con 63,4 tok/s de generacion, suficiente para interaccion en tiempo real sin depender de la nube.
- Prototipado de aplicaciones con LLM en desarrollo: al ser un GGUF de ~17,5 GB, puede cargarse en llama.cpp o en el motor 1bit para pruebas de integracion antes de pasar a produccion.
- Investigacion sobre cuantizacion: el archivo UD-Q4_K_XL con imatrix sirve como referencia para evaluar la perdida de calidad de la cuantizacion dinamica frente al modelo en precision completa.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con licencia MIT, es apto para procesar datos que no pueden salir de la organizacion.
- Generacion de texto por lotes en prefill: con 1185 tok/s de prefill, es viable procesar prompts largos en tareas de resumen o clasificacion en lote.
- Evaluacion comparativa de motores de inferencia: las mediciones publicadas permiten comparar el rendimiento del backend Vulkan frente a la ruta HRX GPU en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si incluye mediciones de rendimiento de inferencia en Strix Halo con backend Vulkan (septiembre de 2026):

| Metrica | Valor |
|---|---|
| Prefill (pp512) | 1185 tok/s |
| Generacion (tg128) | 63,4 tok/s |
| Hardware | Strix Halo, backend Vulkan |
| Nota | El backend Vulkan fue eliminado del motor; las cifras en HRX GPU estan pendientes de re-medicion |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa ~17,5 GB en disco; en inferencia se necesita memoria suficiente para cargar los pesos cuantizados, aproximadamente 18-20 GB considerando overhead.
- GPU recomendadas: Strix Halo (memoria unificada) es el hardware de referencia con mediciones publicadas; GPUs con 24 GB o mas de VRAM (RTX 4090, A100, H100) son adecuadas.
- Cabe en GPU consumer: si, en GPUs con 24 GB de VRAM o en equipos con memoria unificada de 32 GB o mas.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m GLM-4.7-Flash-UD-Q4_K_XL.gguf --device hrx`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 63,4 tok/s de generacion y 1185 tok/s de prefill en Strix Halo con Vulkan (mediciones de septiembre de 2026).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones del GGUF de Unsloth; no se han re-cuantizado ni convertido los pesos.
- Las mediciones de rendimiento publicadas corresponden a un backend (Vulkan) que ya ha sido eliminado del motor 1bit; las cifras en la ruta HRX GPU estan pendientes de re-medicion.
- La licencia MIT se declara heredada del modelo base, pero el repositorio upstream no incluye texto de licencia; este repo tampoco incluye archivo LICENSE (decision documentada en el propio card).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni sobre capacidades de tool calling o agentes.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- El modelo tiene 0 likes y 539 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantizacion original (Unsloth): https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Revision del modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67
