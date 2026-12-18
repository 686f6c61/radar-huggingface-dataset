# Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya es un proyecto de cuantizacion y publicacion en curso creado por el usuario Adolphsson, que parte del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (FP8, licencia MIT, 48 shards, 510,3 GB) y le aplica una abliteracion (eliminacion de la subespacio de rechazo) para producir una variante "uncensored" distribuida en formato GGUF compatible con llama.cpp.

El repositorio funciona como registro de construccion (build log) en tiempo real: en el momento de la ultima actualizacion (17 de diciembre de 2026) la descarga del modelo base estaba en curso (300,4 de 510,3 GB) y las etapas de abliteracion, conversion a Q8_0, cuantizacion IQ4-MAYA, empaquetado, vision, DSpark y evaluacion estaban pendientes. No hay pesos finales publicados ni resultados de benchmarks medidos todavia.

La relevancia de esta ficha es limitada por ahora: se trata de un artefacto en construccion, sin descargas ni validacion independiente, cuya utilidad practica dependera de que se completen las etapas y se publiquen las metricas prometidas (HarmBench-320 por profundidad de bits, MMLU/GSM8K/NIAH y perdida de capacidad frente a la linea base 1017).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; la model card menciona expertos enrutados, Engram y DSpark, pero no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base), Q8_0 (puente completo de 8 bits), IQ4-MAYA (mapa mixto de expertos Q4_K/IQ4_XS, Engram Q6_K, overrides F32/float-path) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards compatibles con llama.cpp); pesos base en FP8 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. Lo unico que se puede inferir del texto es que el modelo base emplea expertos enrutados (routed experts), un componente denominado Engram y un drafter denominado DSpark, lo que sugiere una arquitectura MoE con decodificacion especulativa, aunque no se aportan detalles tecnicos.

El proceso de construccion descrito consiste en: descarga del modelo base FP8 (510,3 GB, 48 shards); aplicacion de vectores de abliteracion de `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` (subespacio de rechazo de rango 2 proyectado fuera de `attn.wo_b` y `ffn.shared_experts.w2`, 80 tensores en capas 0-39, con s=1,6; los expertos enrutados, Engram y DSpark permanecen identicos bit a bit al base); conversion FP8 a Q8_0 como puente; y cuantizacion posterior a IQ4-MAYA mediante Project Maya. La abliteracion se aplica localmente desde un archivo de vectores de 40 kB sobre el FP8 propio de DeepSeek, no sobre la copia de 510 GB del autor original.

## Capacidades

- Generacion de texto (pipeline declarado: text-generation).
- Razonamiento y capacidades generales del modelo base: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: la model card menciona un "vision tower" y un "DSpark drafter" como entregables pendientes, lo que sugiere soporte de vision y decodificacion especulativa, pero no se confirma su estado ni funcionamiento.
- Modo "uncensored": se pretende eliminar el rechazo mediante abliteracion, pero la propia model card indica que la cifra de cumplimiento (3/100 en HarmBench-320) es de mrfakename sobre Q8_0 y que no se publicara como "uncensored" hasta medirla en este build.

## Casos de uso

- Investigacion sobre abliteracion y alineacion: el repositorio permite estudiar el efecto de proyectar un subespacio de rechazo de rango 2 sobre 80 tensores en capas 0-39, comparando el modelo base con la variante abliterada en tareas de cumplimiento y seguridad.
- Evaluacion de cuantizacion mixta IQ4-MAYA: sirve para analizar el compromiso entre tamano (471 GB frente a 760 GB del puente Q8_0) y calidad en un modelo de gran escala, con mapas de expertos Q4_K/IQ4_XS y Engram en Q6_K.
- Despliegue local con llama.cpp: una vez publicados los shards GGUF, el modelo podria ejecutarse en entornos con llama.cpp, aunque el tamano (cientos de GB) exige hardware de servidor y no cabe en GPU de consumo.
- Generacion de texto sin filtros de rechazo: para casos de investigacion que requieran respuestas no censuradas, siempre que se asuma el riesgo de contenido inapropiado y se respete la licencia MIT.
- Pruebas de seguridad y red-teaming: como objeto de estudio para medir la robustez de las salvaguardas tras la abliteracion, mediante HarmBench-320 y suites de capacidad.
- Comparacion de pipelines de conversion: el registro documenta el flujo FP8 a Q8_0 a IQ4-MAYA con eliminacion progresiva de shards fuente, util como referencia tecnica para otros proyectos de cuantizacion.
- Vision y decodificacion especulativa: si se completan el vision tower y el DSpark drafter, podrian habilitar tareas multimodales y generacion acelerada, aunque no hay confirmacion de su estado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas de HarmBench-320, MMLU, GSM8K y NIAH estan pendientes y que se mediran por separado para Q8_0 e IQ4-MAYA, reportando la perdida de capacidad frente a la linea base 1017.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de los entregables es de 760 GB (puente Q8_0) y 471 GB (pack IQ4-MAYA), lo que implica requisitos de memoria muy elevados, propios de servidores multi-GPU.
- GPU recomendadas: no disponible; por el volumen de pesos, se necesitarian nodos con multiples aceleradores de datacenter (A100, H100 u equivalentes), aunque no se especifica.
- Cabe en GPU de consumo: no, dado el tamano de los shards (cientos de GB).
- Opciones de despliegue: llama.cpp (shards GGUF compatibles); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica explicitamente que no se hara ninguna afirmacion de velocidad hasta medirla en su hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya | no disponible | no disponible | sin benchmarks publicados | MIT | en construccion (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | MIT | disponible (FP8, 510,3 GB) |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | HarmBench-320: 3/100 (Q8_0, segun el autor) | no disponible | disponible |
| Adolphsson/DeepSeek-V4.1-Flash-1017-UNCENSORED-MTP-Maya-Q4-K-IQ4-GGUF | no disponible | no disponible | no disponible | no disponible | disponible (release anterior) |

## Limitaciones y advertencias

- El repositorio es un registro de construccion en curso: no hay pesos finales publicados ni verificacion independiente.
- La abliteracion elimina salvaguardas de rechazo; el modelo puede generar contenido inapropiado o danino y no debe usarse en produccion sin filtros adicionales.
- La cifra de cumplimiento (3/100 en HarmBench-320) procede de mrfakename sobre Q8_0 y no ha sido medida en este build; la propia model card advierte que la cuantizacion a 4 bits reduce el cumplimiento.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial, pero el uso de una variante abliterada conlleva responsabilidad legal y etica por parte del usuario.
- El modelo base tiene 510,3 GB en FP8 y los entregables 760 GB (Q8_0) y 471 GB (IQ4-MAYA), lo que descarta su ejecucion en hardware de consumo.
- No hay afirmaciones de velocidad ni de calidad validadas; las estimaciones de tiempo del build asumen 11 MB/s de descarga y pueden sufrir retrasos.

## Enlaces

- Hugging Face: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Abliteracion (vectores): https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Project Maya: https://github.com/mw00/project-maya
- Release anterior Q4/Q8 (1017): https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1017-UNCENSORED-MTP-Maya-Q4-K-IQ4-GGUF
- Release anterior Q8_0 (1017): https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1017-UNCENSORED-Q8_0-GGUF
- Hilo de discusion de la peticion 1214: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1017-UNCENSORED-MTP-Maya-Q4-K-IQ4-GGUF/discussions/1
