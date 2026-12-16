# Jundot/Qwen3.8-Flash-Next-oQ2h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2h-ngram-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario Jundot. El modelo base es una vista previa experimental de la arquitectura que precede a Qwen4: un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 125B parametros totales y 6B activos, acompanado de una tabla de embeddings n-gram de 51B parametros y un modulo de prediccion multi-token (MTP) de 4B. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual).

La relevancia de este checkpoint reside en la cuantizacion mixta de precision: aplica codigos trellis en lugar de niveles equiespaciados para conservar mas calidad por bit, con un promedio efectivo de 2,819 bits por peso (excluyendo la tabla n-gram) o 6,568 bits por peso para el checkpoint completo. El build mantiene la tabla n-gram en BF16 original en lugar de 4 bits, y puede residir en SSD mediante la opcion SSD N-gram Offload de oMLX, de modo que solo 45,4 GB (42,3 GiB) quedan residentes en memoria.

El checkpoint esta pensado para ejecutarse en oMLX 0.8.6rc2 o superior y no es compatible con versiones anteriores. Incluye el modelo de lenguaje, el embedding n-gram, el codificador de vision y la cabeza MTP, con licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; incluye modulo MTP |
| Parametros totales | 180,000B en el checkpoint (125,744B LM + 51,200B n-gram + 0,449B vision + 2,607B MTP); 125B en el modelo base |
| Parametros activos | 6B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit con row scale; affine 4-bit grupo 64; affine 8-bit grupos 64 y 128; BF16; I64. Promedio efectivo 2,819 bits/peso sin n-gram y 6,568 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (qwen-community-1.0) |
| Formato de pesos | MLX safetensors en formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una vista previa experimental de la arquitectura de Qwen4. Se trata de un MoE de vision-lenguaje con 125B parametros totales y 6B activos que combina Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention (QSA), ademas de flujos residuales con compuertas. El checkpoint anade una tabla de embeddings n-gram de 51,2B parametros y una cabeza de prediccion multi-token (MTP) de 2,607B parametros, junto con un codificador de vision de 0,449B parametros.

La cuantizacion se realizo con oQ, el esquema de precision mixta de oMLX, en formato oQh trellis v2. A diferencia de oQe, que usa niveles equiespaciados en formato MLX estandar, oQh almacena la mayoria de pesos como codigos trellis, lo que mejora la calidad por bit a costa de una decodificacion unos pocos por ciento mas lenta. El planificador oQ elige los bits por tensor, de modo que el archivo ocupa aproximadamente lo mismo que oQe en el mismo nivel. La distribucion de bits es: 22,649B en trellis 2-bit (12,583%), 70,464B en trellis 2.5-bit (39,147%), 27,682B en trellis 3-bit (15,379%), 2,517B en affine 4-bit (1,398%), 2,590B en trellis 6-bit (1,439%), 2,377B en affine 8-bit grupo 64 (1,320%) y 51,716B en BF16 (28,731%, correspondiente a la tabla n-gram). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Embeddings n-gram de gran escala (51,2B parametros) para mejorar la modelizacion de secuencias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): la model card menciona mediciones con thinking desactivado, lo que sugiere que el modelo base lo soporta, pero no se detalla su funcionamiento.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagen y texto, por lo que puede gestionar conversaciones multi-turno con entrada visual en equipos Apple Silicon mediante oMLX, aprovechando el offload de la tabla n-gram a SSD para reducir la memoria residente a 45,4 GB.
- Generacion de codigo asistida: el checkpoint incluye mediciones de divergencia KL sobre 64 documentos Python, lo que indica que el modelo base esta orientado tambien a tareas de codigo; puede integrarse en editores o pipelines de desarrollo con decodificacion MTP para reducir latencia.
- Analisis de documentos con imagenes: al combinar codificador de vision y LM, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo locales sin enviar datos a la nube.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como referencia para evaluar el impacto de codigos trellis frente a cuantizacion affine en modelos MoE grandes, con metricas KL publicadas frente a BF16.
- Despliegue en estaciones de trabajo Apple Silicon: con 42,3 GiB residentes y la tabla n-gram en SSD, es viable en equipos con 64 GB o mas de memoria unificada, permitiendo inferencia de un modelo de 125B activos en hardware de escritorio.
- Evaluacion de arquitecturas hibridas (DeltaNet + atencion dispersa): util para investigadores que quieran medir el comportamiento de Gated DeltaNet y QSA en tareas de lenguaje y vision antes de la disponibilidad general de Qwen4.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token en pipelines de inferencia propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de divergencia KL frente al modelo BF16 en oMLX, con thinking desactivado:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53%) | 0,0069 -> 0,0034 (-51%) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60%) | 0,0021 -> 0,001 (-52%) |
| oQ4 | 73,26 GB (oQ4e) / 73,17 GB | 0,0178 -> 0,0159 (-11%) | 0,0007 -> 0,0004 (-43%) |

El conjunto Aya comprende 304 documentos en 7 idiomas y el conjunto de codigo, 64 documentos Python. Los tamanos excluyen la tabla n-gram y la cabeza MTP. Para este build concreto (n-gram en BF16), las metricas son Aya KL 0,0685 y code KL 0,00316, frente a 0,0718 y 0,0034 del build oQ2h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- Memoria residente: 45,4 GB / 42,3 GiB con SSD N-gram Offload activado (la tabla n-gram de 102,4 GB permanece en SSD y solo se leen las filas necesarias por token). El cache KV y los buffers de ejecucion se suman a esta cifra.
- Tamano en disco del repositorio: 147,8 GB / 137,630 GiB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el checkpoint es de libreria MLX, orientado a Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: no hay datos especificos; por el volumen de memoria residente (42,3 GiB) se requiere un equipo con al menos 64 GB de memoria unificada en el ecosistema Apple Silicon.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (formato oQh trellis v2). Las versiones anteriores de oMLX no pueden cargarlo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la decodificacion es unos pocos por ciento mas lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2h-ngram-mtp (este) | 180B en checkpoint (125B LM, 6B activos) | no disponible | KL Aya 0,0685; KL code 0,00316 frente a BF16 | Qwen Community License 1.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen3.8-Flash-Next (base, BF16) | 125B LM (6B activos) + n-gram + MTP | no disponible | Referencia BF16 | Qwen Community License 1.0 | Hugging Face |
| Qwen3.8-Flash-Next oQ2h-mtp (n-gram 4-bit) | Igual que este, n-gram en 4 bits | no disponible | KL Aya 0,0718; KL code 0,0034 | Qwen Community License 1.0 | Hugging Face |
| Qwen3.8-Flash-Next oQ2e | Igual que este, cuantizacion affine | no disponible | KL Aya 0,153 (oQ2.5e); KL code 0,0069 | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- El modelo base es una vista previa experimental de la arquitectura de Qwen4, por lo que su comportamiento en produccion no esta validado de forma general.
- La cuantizacion de 2 bits promedio introduce divergencia respecto al BF16 (KL 0,0685 en Aya y 0,00316 en codigo), con posible degradacion en tareas sensibles a la precision.
- El modelo no esta disponible en formatos estandar como GGUF o safetensors MLX convencionales; la portabilidad a otros motores de inferencia no esta garantizada.
- La licencia Qwen Community License 1.0 impone condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Idioma y sesgos: no hay informacion disponible sobre idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como cualquier modelo de lenguaje, existe riesgo en tareas factuales.
- La tabla n-gram de 102,4 GB exige almacenamiento SSD rapido si se usa el modo de offload; sin el, la memoria residente aumenta considerablemente.
- El cache KV y los buffers de ejecucion no estan incluidos en la cifra de 42,3 GiB, por lo que el consumo real de memoria sera mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
