# Harsha001/NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX

## Resumen

NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX es una cuantizacion GGUF en formato ROCmFPX del modelo Mistral 5 Flash (422.000 millones de parametros totales, 24.000 millones activos, arquitectura MoE) tras un proceso de abliteration realizado por mrfakename para eliminar los rechazos del modelo original. La cuantizacion la publica el usuario Harsha001 y esta disenada especificamente para ejecutarse en equipos con 128 GB de memoria unificada, como el AMD Strix Halo, conservando los 512 expertos por capa sin poda.

El archivo unico ocupa 91,5 GB y emplea una receta mixta de 1,69 bits por peso: las partes que intervienen en cada token usan `Q4_0_ROCMFP4_STRIX` (ROCmFP4 rapido, con K/V de atencion en ROCmFP4 de doble escala), los 512 expertos se cuantizan en `ROCmIQ1_S` calibrado con un importance matrix de conversaciones de razonamiento y tool calling, el indexador de atencion dispersa permanece en BF16 y el embedding de tokens usa `Q6_K` estandar.

Su relevancia radica en que demuestra que un modelo MoE de 422B puede caber en hardware de consumo profesional con memoria unificada de 128 GB, a costa de una perdida medible de calidad (perplejidad de 3,091 frente a 2,239 en chats de agente; 7,795 frente a 3,037 en prosa inglesa). Requiere una build especifica del fork ROCmFPX del 18 de diciembre de 2026 o posterior, ya que llama.cpp estandar, LM Studio y Ollama no pueden cargar todavia esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mistral 5 Flash), con atencion dispersa e indexador; detalles internos no disponibles |
| Parametros totales | 433.775.172.924 (segun metadatos del Hub; la model card indica 422B) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa `-c 32768` y se recomienda empezar con 32K en 128 GB |
| Tipos de cuantizacion | GGUF ROCmFPX: `Q4_0_ROCMFP4_STRIX` (partes densas), `ROCmIQ1_S` (expertos), BF16 (indexador), `Q6_K` (embedding); 1,69 bits por peso de media |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (un unico archivo de 91,5 GB) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Flash, un transformer de tipo Mixture of Experts con 422B parametros totales y 24B activos por token, que incorpora atencion dispersa con un indexador de tokens y un drafter MTP (multi-token prediction) integrado, aunque este ultimo no ha sido probado en esta cuantizacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Sobre el modelo base se aplico un proceso de abliteration por parte de mrfakename para eliminar los rechazos, y posteriormente Harsha001 convirtio los pesos a GGUF con el conversor del fork ROCmFPX (un port del soporte de Mistral 5 de llama.cpp upstream), genero un importance matrix a partir de conversaciones de razonamiento y tool calling escritas por NemoChonk Nano, y ejecuto `llama-quantize` con la receta `Q4_0_ROCMFP4_STRIX` para las partes densas y `ROCmIQ1_S` para los expertos, con escalas de tensor ROCmFPX (`LLAMA_ROCMFPX_TENSOR_SCALE=1`). La model card indica que los tensores editados por mrfakename coinciden exactamente con los pesos originales en el GGUF de precision completa, pero que el archivo cuantizado no ha sido verificado en ese aspecto.

## Capacidades

- Generacion de texto conversacional en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Modo de razonamiento configurable mediante `reasoning_effort` (`low` o `high`): el modelo piensa antes de responder.
- Tool calling y function calling, habilitado con `--jinja` para activar la plantilla de chat propia del modelo.
- Razonamiento multi-paso y uso en agentes, segun la calibracion del importance matrix con chats de tool calling y razonamiento.
- Texto unicamente: la entrada de imagen no esta probada en esta cuantizacion.
- El drafter MTP integrado del modelo base no esta probado en este archivo.
- Sin censura (abliterated): los rechazos del modelo original han sido eliminados.

## Casos de uso

- Agentes de tool calling en local: el modelo soporta function calling con `--jinja` y ha sido calibrado con chats de razonamiento y tool calling, por lo que es adecuado para pipelines de agentes que ejecutan herramientas en un equipo Strix Halo con 128 GB.
- Asistente conversacional multilingue: cubre 12 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi, con contexto de 32K configurable.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` permite usar el modo `low` para respuestas rapidas o `high` para tareas que requieren cadenas de razonamiento largas.
- Experimentacion con modelos sin censura: util para investigacion sobre comportamiento de modelos abliterated y evaluacion de sesgos, dado que los rechazos han sido eliminados.
- Despliegue en hardware AMD con memoria unificada: el formato ROCmFPX (Vulkan y HIP/ROCm) esta pensado para GPUs AMD, y el archivo cabe en un Strix Halo de 128 GB con los 512 expertos completos.
- Pruebas de cuantizacion extrema en MoE: sirve como referencia para estudiar el impacto de cuantizar expertos a menos de 2 bits por peso (perplejidad 3,091 en chats de agente frente a 2,239 en precision completa).
- Servidor de inferencia local con llama-server: el ejemplo de la model card arranca `llama-server` con `-ngl 999 -fa on --jinja -c 32768`, apto para exponer una API compatible con endpoints.

## Benchmarks y rendimiento

La model card publica mediciones de calidad de la cuantizacion frente a los pesos de precision completa de mrfakename, ejecutadas en CPU:

| Metrica | Precision completa | Strix build (91,5 GB) |
|---|---:|---:|
| Perplejidad en chats de agente y tool calling | 2,239 | 3,091 |
| KL divergence en chats de agente | 0 | 0,438 |
| Mismo token top en chats de agente | 100% | 81,2% |
| Perplejidad en texto plano en ingles | 3,037 | 7,795 |
| KL divergence en texto plano en ingles | 0 | 1,097 |
| Mismo token top en texto plano en ingles | 100% | 65,7% |

El test de agente usa chats de tool calling con razonamiento no vistos durante la calibracion (ventanas de 2048 tokens); el test de ingles usa ventanas de 512 tokens. La model card advierte que, con menos de 2 bits por peso en los expertos, el archivo es un paso claro por debajo del modelo completo, especialmente en prosa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 91,5 GB para el archivo de pesos; en un equipo de 128 GB de memoria unificada se recomienda empezar con contexto de 32K y subirlo si la memoria lo permite.
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada es el objetivo declarado; el soporte ROCmFPX cubre Vulkan y HIP/ROCm. Las GPUs AMD no estan probadas todavia segun la model card.
- GPU de consumo: el archivo no cabe en GPUs de consumo con menos de 91,5 GB de VRAM; solo es viable en equipos con memoria unificada de 128 GB o GPUs de datacenter con suficiente VRAM.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (build `main` del 18 de diciembre de 2026 o posterior), con `llama-server` o `llama-quantize`. llama.cpp estandar, LM Studio y Ollama no pueden cargar el archivo todavia.
- Latencia y throughput: no disponibles; las mediciones de calidad se hicieron en CPU y no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX (este) | 422B totales / 24B activos | No especificado (ejemplo con 32K) | Mistral 5 Ecosystem Open-Weight License | GGUF ROCmFPX, 91,5 GB, requiere fork ROCmFPX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales de Mistral AI |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos en precision completa, abliterated |
| Mistral 5 Flash (modelo original) | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Lanzamiento oficial de Mistral AI |

La comparativa se limita a las variantes del mismo modelo base, ya que no hay datos de modelos de otra familia con arquitectura y tamano equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: la cuantizacion a 1,69 bits por peso reduce el porcentaje de mismo token top al 65,7% en prosa inglesa y eleva la perplejidad de 3,037 a 7,795. Es un paso claro por debajo del modelo completo, sobre todo en texto plano.
- Requiere una build especifica: HV3002/ROCmFPX `main` del 18 de diciembre de 2026 o posterior. llama.cpp estandar, LM Studio y Ollama no pueden cargar el archivo todavia.
- Solo texto y probado en CPU: la entrada de imagen, el drafter MTP integrado y las GPUs AMD no estan probados.
- La verificacion de que la abliteration sobrevive a la cuantizacion solo se hizo en el GGUF de precision completa; el archivo cuantizado no ha sido comprobado en ese aspecto.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia de Mistral a empresas con mas de 1.000 millones de USD de ingresos anuales y a cualquiera que ofrezca el modelo como servicio.
- Modelo sin censura: los rechazos han sido eliminados, por lo que puede generar contenido que el modelo original rechazaria; requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva de los expertos puede incrementarlo.
- No es un lanzamiento oficial de Mistral: el credito del modelo corresponde a Mistral AI y el de la abliteration a mrfakename.
- Longitud de contexto no especificada en la model card; el ejemplo usa 32K y el limite real depende de la memoria disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Harsha001/NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Version abliterated de mrfakename: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
