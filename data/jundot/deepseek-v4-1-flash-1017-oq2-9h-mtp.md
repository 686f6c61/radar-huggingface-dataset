# Jundot/DeepSeek-V4.1-Flash-1017-oQ2.9h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.9h-mtp es una cuantizacion mixta de precision del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Jundot bajo el identificador Jundot/DeepSeek-V4.1-Flash-1017-oQ2.9h-mtp. El modelo original es un mixture-of-experts (MoE) multimodal de tipo vision-lenguaje desarrollado por DeepSeek, con 552B parametros en el backbone de lenguaje, 197B adicionales en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B, lo que suma 763B parametros logicos en el checkpoint cuantizado.

La contribucion de esta ficha no es el modelo base, sino el esquema de cuantizacion oQh (oQh v1, formato heredado) implementado sobre la libreria MLX de Apple. oQh aplica una transformada de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite reasignar ese ahorro a mas bits en las tensores mas sensibles. El resultado es un checkpoint de 344,24 GiB con un promedio efectivo de 3,874 bits por peso, pensado para ejecutarse en un Apple M5 Ultra con 256 GB de memoria unificada.

Es relevante ahora porque demuestra que es posible comprimir un MoE multimodal de escala frontier a menos de 4 bits por peso manteniendo divergencia KL baja respecto al original (0,25 en FLORES+, 0,058 en Aya para el nivel oQ2.9), y porque depende de un runtime especifico (oMLX 0.8.0 o superior) que introduce un formato de pesos propietario dentro del ecosistema MLX. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-lenguaje con tablas Engram y modulo MTP |
| Parametros totales | 763,205B logicos en el checkpoint cuantizado; 100.743.040.818 parametros segun metadatos del Hub (corresponde al backbone del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 3-bit row scale, oQh 4-bit row scale, Engram affine 4-bit grupo 32, MXFP4 grupo 32, affine 8-bit grupo 64, BF16, MXFP8 grupo 32, FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), formato oQh; requiere oMLX 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de lenguaje de 551,566B parametros logicos, un encoder de vision de 0,485B, un modulo MTP de 14,225B y 196,929B en tablas Engram de n-gramas. La arquitectura combina expertos enrutados con expertos compartidos: en el checkpoint cuantizado, las proyecciones de atencion y los expertos compartidos se mantienen en grupos afines de 8 bits, mientras que el embedding de tokens, la cabeza de salida, el router y la proyeccion de salida de atencion wo_a se conservan en BF16. Las tablas Engram se almacenan en grupos afines de 4 bits con tamano de grupo 32, y el encoder de vision permanece en BF16. El modulo MTP conserva los formatos originales FP4 y FP8.

La innovacion tecnica de esta ficha es el esquema oQh: antes de cuantizar, los pesos de los expertos se rotan mediante una transformada de Hadamard, lo que reduce la necesidad de escalas por grupo y libera espacio que se reinvierte en codigos mas anchos para los tensores enrutados mas sensibles. Segun la model card, oQh mantiene el mismo tamano de archivo que oQe pero mejora la divergencia KL entre un 9% y un 38% segun nivel y conjunto de evaluacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es una actualizacion menor de DeepSeek-V4.1-Flash con mejoras declaradas en tareas de razonamiento.
- Generacion de codigo: la model card reporta mejoras en tareas de codigo, evaluadas con KL sobre fuente Python.
- Capacidades agenticas: el modelo base incorpora mejoras en tareas agenticas segun la model card.
- Vision-lenguaje: pipeline image-text-to-text, con encoder de vision de 0,485B parametros conservado en BF16.
- Prediccion multi-token (MTP): modulo de 14,225B parametros que permite decodificacion especulativa y generacion de varios tokens por paso.
- Tablas Engram: 196,929B parametros en tablas de n-gramas que aportan memoria asociativa sobre secuencias.
- Soporte multilingue: la evaluacion de cuantizacion usa FLORES+ y Aya con prompts en 7 idiomas, lo que sugiere cobertura multilingue en el modelo base, aunque la lista exacta de idiomas no esta disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint esta optimizado para un M5 Ultra con 256 GB de memoria unificada, lo que permite ejecutar un MoE multimodal frontier en una estacion de trabajo sin GPU dedicada, usando oMLX 0.8.0 o superior.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas, combinando el encoder de vision en BF16 con el backbone de lenguaje cuantizado.
- Generacion de codigo en entornos con memoria limitada: el nivel oQ2.9 mantiene una KL de 0,047 en codigo Python segun la model card, lo que lo hace adecuado para asistentes de programacion que deben caber en un unico equipo.
- Evaluacion de esquemas de cuantizacion: investigadores que comparan oQe frente a oQh pueden usar este checkpoint como referencia reproducible para medir divergencia KL en FLORES+, Aya y codigo.
- Prototipado de agentes multimodales: el modulo MTP y las mejoras agenticas del modelo base permiten construir pipelines de razonamiento multi-paso con decodificacion especulativa en local.
- Investigacion multilingue: los prompts en 7 idiomas usados en la evaluacion (FLORES+, Aya) permiten estudiar el impacto de la cuantizacion en tareas de traduccion y generacion multilingue.
- Despliegue de demostraciones privadas: al ser un checkpoint MIT de 344 GiB, puede alojarse en infraestructura propia sin dependencia de APIs externas, siempre que se cuente con hardware Apple compatible.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, reporta divergencia KL respecto al checkpoint original (expertos enrutados FP4, resto FP8; menor es mejor) para distintos niveles de cuantizacion:

| Nivel | Tamano | Tamano sin Engram | KL FLORES+, oQe -> oQh | KL Aya, oQe -> oQh | KL Codigo, oQe -> oQh |
|---|---|---|---|---|---|
| oQ2 | 291,5 GiB | 176,8 GiB | 0,59 -> 0,40 (-32%) | 0,20 -> 0,14 (-31%) | 0,16 -> 0,11 (-32%) |
| oQ2.5 | 318,9 GiB | 204,2 GiB | 0,43 -> 0,28 (-34%) | 0,14 -> 0,084 (-38%) | 0,11 -> 0,068 (-38%) |
| oQ2.7 | 329,5 GiB | 214,7 GiB | 0,27 | 0,069 | no disponible |
| oQ2.9 | 344,2 GiB | 229,5 GiB | 0,25 | 0,058 | no disponible |
| oQ3 | 354,8 GiB | 240,0 GiB | 0,26 -> 0,23 (-9%) | 0,060 -> 0,051 (-15%) | 0,056 -> 0,047 (-16%) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 344,24 GiB de almacenamiento del checkpoint; el modelo esta optimizado para un Apple M5 Ultra con 256 GB de memoria unificada, lo que implica que el runtime debe gestionar la carga por capas o el mapeo de pesos fuera del espacio residente.
- GPU recomendadas: Apple M5 Ultra con 256 GB de memoria unificada. No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el formato oQh depende de MLX y de oMLX, no de CUDA.
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte de oQh. Las versiones anteriores de oMLX no pueden cargar el checkpoint. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/DeepSeek-V4.1-Flash-1017-oQ2.9h-mtp | 763,205B logicos (checkpoint cuantizado) | no disponible | oQh (MLX) | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | 552B lenguaje + 197B Engram + 14B MTP | no disponible | safetensors original | MIT | Hugging Face |
| Versiones oQe del mismo modelo base | mismos parametros logicos | no disponible | MLX estandar | MIT | Hugging Face, compatible con cualquier motor MLX que soporte el modelo |
| Versiones oQ2.7 y oQ3 del mismo checkpoint | mismos parametros logicos | no disponible | oQh (MLX) | MIT | Hugging Face, requieren oMLX 0.8.0+ |

No se dispone de informacion sobre modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Formato heredado: la model card indica que este checkpoint usa oQh v1 y sera actualizado al formato oQh trellis (oQh v2), por lo que puede quedar obsoleto.
- Dependencia de runtime: requiere oMLX 0.8.0 o superior; versiones anteriores no pueden cargarlo, lo que limita la portabilidad frente a oQe, que funciona en cualquier motor MLX compatible.
- Divergencia respecto al original: aunque la KL es baja (0,25 en FLORES+, 0,058 en Aya para oQ2.9), existe degradacion medible frente al checkpoint sin cuantizar.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; el modelo base no documenta tasas de alucinacion en esta ficha.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista exacta de idiomas no estan disponibles; la evaluacion solo cubre 7 idiomas en FLORES+ y Aya.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el checkpoint depende de oMLX y del ecosistema MLX; conviene revisar la licencia del runtime.
- Hardware: el checkpoint esta disenado para un M5 Ultra con 256 GB; no se documenta su funcionamiento en GPUs CUDA ni en equipos con menos memoria.
- Parametros del Hub: el metadato de parametros totales (100.743.040.818) no coincide con los 763,205B logicos del checkpoint, probablemente porque refleja solo una parte del modelo base; conviene no usar ese dato como referencia de tamano real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.9h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
