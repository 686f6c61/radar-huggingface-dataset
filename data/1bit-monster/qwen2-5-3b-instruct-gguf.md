# 1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF

## Resumen

1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF es un re-host del archivo GGUF Q4_K_M original de Qwen/Qwen2.5-3B-Instruct-GGUF, publicado por el usuario 1bit-MONSTER sin recuantizar ni modificar los bytes. El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de 3.397.103.616 parametros (3,4B) desarrollado por Alibaba Cloud, orientado a generacion de texto conversacional e instrucciones. Esta ficha se centra en el repositorio GGUF de 1bit-MONSTER, que reporta mediciones propias de calidad y rendimiento del archivo Q4_K_M.

La relevancia de este repositorio es doble: por un lado, proporciona mediciones reproducibles de calidad de la cuantizacion Q4_K_M frente al FP16 de referencia (88,5 % de coincidencia en top-1 y KLD medio de 0,0411), datos que el propio autor advierte que quedan por debajo de su umbral de calidad del 95 %; por otro, documenta el rendimiento del motor 1bit en hardware AMD Strix Halo (Ryzen AI MAX+ 395). El repositorio ocupa 2,1 GB y acumula 1151 descargas y 1 like.

La licencia es el punto critico para produccion: a diferencia de otros tamanos de Qwen2.5, el checkpoint de 3B se publica bajo Qwen Research License, no bajo Apache 2.0, y restringe el uso a investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, segun el modelo base) |
| Parametros totales | 3.397.103.616 (3,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Qwen Research License (qwen-research); uso no comercial, solo investigacion y evaluacion |
| Formato de pesos | GGUF (qwen2.5-3b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen2.5-3B-Instruct, es un transformer denso de 3,4B parametros de la familia Qwen2.5 de Alibaba Cloud, ajustado para instrucciones y conversacion. Este repositorio no contiene el modelo original ni lo transforma: es un re-host de los bytes de Qwen/Qwen2.5-3B-Instruct-GGUF en la revision 7dabda4d13d513e3e842b20f0d435c732f172cbe, sin recuantizacion, conversion ni nueva model card. Por tanto, la arquitectura, los datos de entrenamiento, el proceso de alineacion y cualquier innovacion tecnica del modelo base no se detallan en la informacion disponible; unicamente se confirma que corresponde a un checkpoint Instruct de Qwen2.5.

La aportacion tecnica del repositorio es la evaluacion del archivo Q4_K_M: 88,5 % de coincidencia en top-1 y KLD medio de 0,0411 frente al FP16 de Qwen (sha256 de referencia abfbd7569b55de15..., medido el 2026-12-16 con 8 x 512 sobre wikitext-2, en CPU, mediante llama-perplexity --kl-divergence de un fork 345dbad3c). El autor indica que su umbral para una cuantizacion anunciada es del 95 % y recomienda usar Q8_0 o superior si se prioriza la calidad.

## Capacidades

- Generacion de texto conversacional e instrucciones (etiqueta conversational).
- Compatible con endpoints (endpoints_compatible), pensado para despliegue mediante API.
- Uso en el motor 1bit con ruta GGUF de llama.cpp sobre GPU HRX.
- Capacidades de razonamiento, codigo, matematicas y tool calling del modelo base que no se detallan en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo de razonamiento explicito): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion local de LLM en AMD Strix Halo: ejecutar `1bit serve -m qwen2.5-3b-instruct-q4_k_m.gguf --device hrx` en un Ryzen AI MAX+ 395 para medir throughput y latencia del motor 1bit con un modelo de 3,4B en Q4_K_M.
- Investigacion academica sobre cuantizacion: usar el archivo junto con los datos de KLD (0,0411) y top-1 (88,5 %) para estudiar el efecto de Q4_K_M frente a FP16 en tareas de generacion.
- Prototipado de asistentes conversacionales: el modelo es Instruct y soporta formato conversacional, adecuado para pruebas de prompts y flujos multi-turno en laboratorio.
- Benchmarking de infraestructura: el repositorio publica pp512 de 2995 tok/s y tg128 de 91,7 tok/s en Strix Halo con Vulkan (septiembre de 2026), valido como referencia para comparar backends.
- Validacion de pipelines GGUF: probar la ruta llama.cpp dentro del motor 1bit con un solo archivo de 2,1 GB, integrable en scripts de CI o entornos de escritorio.
- Docencia y formacion: su tamano (3,4B en Q4_K_M) permite ejecutarlo en equipos modestos para explicar conceptos de cuantizacion y despliegue local, siempre en contexto de investigacion y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se proporcionan mediciones propias del repositorio:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a FP16 | 88,5 % | 8 x 512, wikitext-2, CPU, 2026-12-16 |
| KLD medio frente a FP16 | 0,0411 | Mismas condiciones; umbral del autor: 95 % / no especificado para KLD |
| pp512 (prefill) | 2995 tok/s | Strix Halo, backend Vulkan (2026-09) |
| tg128 (generacion) | 91,7 tok/s | Strix Halo, backend Vulkan (2026-09) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,1 GB; el archivo Q4_K_M de un modelo de 3,4B ocupa en el entorno de 2 GB, de modo que cabe en GPUs de 4 GB o superiores.
- GPU recomendadas: no hay recomendaciones explicitas del autor; el caso medido es AMD Strix Halo (Ryzen AI MAX+ 395 con Radeon 8060S y NPU XDNA 2).
- Consumer GPU: el tamano del archivo permite ejecutarlo en GPUs de gama media y baja con 4 GB o mas de VRAM, aunque no se publican mediciones en GPU NVIDIA o AMD de escritorio.
- Opciones de despliegue: motor 1bit (ruta GGUF de llama.cpp, dispositivo HRX), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: pp512 de 2995 tok/s y tg128 de 91,7 tok/s en Strix Halo con Vulkan; los numeros de la ruta HRX estan pendientes de volver a medirse segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF (Q4_K_M) | 3,4B | No disponible | Qwen Research License (no comercial) | Hugging Face, 2,1 GB |
| Qwen/Qwen2.5-3B-Instruct-GGUF (origen) | 3,4B | No disponible | Qwen Research License | Hugging Face, fuente del re-host |
| Qwen/Qwen2.5-3B-Instruct (FP16) | 3,4B | No disponible | Qwen Research License | Hugging Face |
| Otros modelos de ~3B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo checkpoint porque la informacion proporcionada no incluye datos de modelos alternativos de tamano o tarea similares.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 88,5 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para calidad.
- Licencia restrictiva: Qwen Research License, solo investigacion y evaluacion; el uso comercial requiere una licencia separada de Alibaba Cloud.
- No es un desarrollo propio de 1bit-MONSTER: es un re-host sin recuantizar ni recardar; la responsabilidad del modelo base es de Qwen.
- Mediciones de rendimiento obsoletas: los numeros de tok/s se tomaron con el backend Vulkan, ya eliminado del motor; los de la ruta HRX estan pendientes de re-medicion.
- Longitud de contexto, idiomas, sesgos y tasas de alucinacion no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 3,4B en cuantizacion Q4_K_M; no apto para tareas criticas sin validacion.
- Uso en produccion comercial bloqueado por licencia salvo acuerdo con Alibaba Cloud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
