# amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4

## Resumen

Muse-Spark-Open-816B-A42B-Quark-MXFP4 es una version cuantizada por AMD del modelo multimodal Muse-Spark-Open-816B-A42B, desarrollado originalmente por meta-models. Se trata de un modelo de generacion condicional de gran escala (arquitectura MuseSparkForConditionalGeneration) que acepta texto, imagen, video y audio como entrada y produce texto como salida, con un total de 435.489.473.024 parametros en pesos y 42B activos segun la nomenclatura del checkpoint base.

La contribucion de este checkpoint es la cuantizacion de los expertos MoE enrutados a OCP MXFP4 (pesos estaticos y activaciones dinamicas) mediante AMD-Quark v0.12, manteniendo el resto de parametros en bf16. Esto reduce el tamano del repositorio a aproximadamente 1014 GB y permite servir el modelo en GPUs AMD Instinct MI350/MI355 con SGLang o vLLM sobre ROCm.

Es relevante ahora porque ofrece una ruta de despliegue lista para produccion sobre hardware AMD para un modelo MoE multimodal de mas de 400B parametros, con recetas de baja latencia que incluyen decodificacion especulativa DFlash V2 y soporte de parsers de razonamiento y tool calling. La licencia es la muse-model-license (categoria "other"), por lo que su uso comercial debe revisarse en el archivo LICENSE.md del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseSparkForConditionalGeneration (MoE multimodal; detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 435.489.473.024 |
| Parametros activos | 42B (segun la nomenclatura 816B-A42B del checkpoint base) |
| Longitud de contexto | no disponible en la informacion proporcionada (la receta vLLM limita el servicio a 32.768 tokens) |
| Tipos de cuantizacion | OCP MXFP4 (8-bit) en expertos MoE enrutados, excepto capas 0 y 61; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de meta-models/Muse-Spark-Open-816B-A42B y emplea la arquitectura MuseSparkForConditionalGeneration, un modelo MoE con capacidad multimodal de entrada (texto, imagen, video y audio) y salida textual. La cuantizacion aplicada mediante AMD-Quark v0.12 convierte los expertos MoE enrutados a OCP MXFP4 con cuantizacion estatica de pesos y dinamica de activaciones, excluyendo explicitamente las capas 0 y 61 del bloque del language model, ademas de lm_head, atencion, gates, proyecciones pre/post expert, vision y audio, que permanecen en bf16.

Los scripts de cuantizacion publicados registran una plantilla LLMTemplate para el tipo de modelo muse_spark, con convertidores de pesos que dividen las proyecciones fusionadas gate_up_proj y down_proj mediante SplitFusedExperts antes de cuantizar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El despliegue recomendado incluye decodificacion especulativa DFlash V2 con el modelo borrador RadixArk/Muse-Spark-Open-DFlash2 en la receta de SGLang.

## Capacidades

- Generacion de texto a partir de entradas multimodales: texto, imagen, video y audio.
- Razonamiento con esfuerzo configurable mediante el parametro reasoning_effort (por ejemplo, "high") y parser de razonamiento dedicado (muse).
- Soporte de tool calling / function calling, con parser especifico muse y opcion de eleccion automatica de herramienta en vLLM.
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool calling y del modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento (parser muse) y decodificacion especulativa DFlash V2 para baja latencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas que incluyan imagenes o capturas enviadas por el usuario, gracias a su soporte multimodal de entrada y a un despliegue vLLM configurado con hasta 32.768 tokens de contexto.
- Analisis de documentos y capturas en soporte tecnico: al aceptar imagen y video como entrada, permite interpretar capturas de error, diagramas o grabaciones de pantalla y devolver texto estructurado con la resolucion.
- Asistentes con acceso a herramientas: su soporte de tool calling con parser muse y eleccion automatica de herramienta lo hace adecuado para agentes que consultan APIs, bases de datos o sistemas internos en varios pasos.
- Razonamiento profundo en tareas complejas: el modo de razonamiento con reasoning_effort ajustable y el parser de razonamiento permiten activar pasos intermedios de analisis en problemas de planificacion o analisis de codigo.
- Procesamiento masivo offline de contenido multimedia: la cuantizacion MXFP4 reduce la huella del modelo y las recetas con TP4/TP8 permiten procesar lotes de transcripciones y descripciones de video en infraestructura AMD Instinct MI350/MI355.
- Generacion de codigo asistida en pipelines internos: el soporte de tool calling y de razonamiento permite integrarlo en flujos de revision o generacion de codigo donde el modelo consulta documentacion o ejecuta herramientas externas.
- Servicios de baja latencia en produccion: la receta de SGLang con decodificacion especulativa DFlash V2 y EP4/TP4 esta orientada a reducir la latencia en atencion interactiva sobre clústeres mi355x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Instinct MI350/MI355 con ROCm sobre Linux.
- VRAM estimada: el repositorio pesa aproximadamente 1014 GB; con TP4 (receta SGLang) se reparte entre 4 GPUs MI355X, y con TP8 (receta vLLM) entre 8 GPUs MI355X.
- Receta SGLang: TP4 + EP4, backend de atencion AITER, backend MoE FlyDSL, mem-fraction-static 0.85, decodificacion especulativa DFlash con 8 tokens de borrador y draft model RadixArk/Muse-Spark-Open-DFlash2.
- Receta vLLM: tensor-parallel-size 8, backend de atencion ROCM_AITER_FA, chunked prefill, max-model-len 32768, max-num-seqs 128, max-num-batched-tokens 8192 y gpu-memory-utilization 0.90.
- GPU de consumo (RTX 4090 u otras): no viable con los requisitos de memoria descritos; no se proporcionan datos para ese escenario.
- Opciones de despliegue documentadas: SGLang (imagen lmsysorg/sglang-rocm:muse-spark-open) y vLLM (imagen vllm/vllm-openai-rocm:muse-spark-open). No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la receta SGLang se describe como optimizada para baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4 | 435.489.473.024 totales, 42B activos | no disponible (servicio vLLM a 32.768) | MXFP4 en expertos MoE + bf16 | muse-model-license | AMD MI350/MI355 |
| meta-models/Muse-Spark-Open-816B-A42B | 816B-A42B (segun nombre) | no disponible | bf16 | no disponible en la informacion | no disponible |
| RadixArk/Muse-Spark-Open-DFlash2 | Modelo borrador de decodificacion especulativa | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base; deben evaluarse antes de un despliegue en produccion.
- Existe riesgo de alucinacion inherente a modelos generativos de gran escala; no se han publicado evaluaciones de fiabilidad en esta informacion.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- La cuantizacion MXFP4 en expertos MoE puede introducir degradacion de calidad frente al checkpoint bf16 original; no hay benchmarks publicados que la cuantifiquen.
- Licencia muse-model-license (categoria "other"): las condiciones de uso comercial estan en LICENSE.md y deben revisarse antes de explotar el modelo en productos.
- El despliegue documentado esta orientado exclusivamente a AMD MI350/MI355 con ROCm y Linux; no se garantiza funcionamiento en otras plataformas.
- La receta vLLM fija un limite de servicio de 32.768 tokens y usa --language-model-only, por lo que en ese modo no se sirve el camino multimodal.
- Las capas 0 y 61 y los componentes de vision y audio se mantienen en bf16, por lo que el consumo de memoria no es homogeneo en todas las capas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Muse-Spark-Open-DFlash2
- Documentacion AMD-Quark: https://quark.docs.amd.com/latest/index.html
- SGLang cookbook (Muse Spark Open): https://lmsysorg.mintlify.app/cookbook/autoregressive/Meta/MuseSparkOpen#hw=mi355x&strategy=low-latency&quant=mxfp4
- Receta vLLM: https://recipes.vllm.ai/meta-models/Muse-Spark-Open-816B-A42B?hardware=mi355x&variant=mxfp4
- Anuncio de soporte AMD en SGLang: https://www.lmsys.org/blog/2026-10-15-meta-muse-spark-open#amd-support
- Licencia: https://huggingface.co/amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4/blob/main/LICENSE.md
