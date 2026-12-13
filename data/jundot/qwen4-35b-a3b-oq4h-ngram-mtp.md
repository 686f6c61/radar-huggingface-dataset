# Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-ngram-mtp es una cuantizacion mixta en formato oQh trellis del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint ha sido producido por el usuario Jundot mediante la herramienta oQ de oMLX, orientada al ecosistema MLX de Apple. El modelo base combina 35.000 millones de parametros totales con 3.000 millones activos por token, e incorpora un modulo de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 20.000 millones de parametros.

La relevancia de esta ficha radica en que muestra una estrategia de cuantizacion de baja precision (4,932 bits por peso de media, excluyendo la tabla n-gram) que mantiene la tabla n-gram en BF16 original y permite descargarla a SSD mediante la funcion SSD N-gram Offload de oMLX, reduciendo la memoria residente a 22,4 GB. El checkpoint ocupa 63,4 GB en disco y requiere oMLX 0.8.6rc2 o superior, ademas de Trust Remote Code por el tokenizador y el renderizado de chat implementados en Python dentro del repositorio.

La arquitectura del modelo base es un transformer MoE con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). Esta pensado para cargas multimodales de imagen y texto, con licencia Apache 2.0 heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; incluye encoder de vision y cabeza MTP |
| Parametros totales | 56.823 millones logicos en el checkpoint (35.038 M en el modelo de lenguaje, 20.480 M en embeddings n-gram, 0.447 M en vision, 0.859 M en cabeza MTP); el modelo base declara 35B totales y 3B activos |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, trellis 4-bit row scale, trellis 5-bit row scale, affine 6-bit grupo 64, trellis 6-bit row scale, affine 8-bit grupos 64 y 128, BF16 e I64; media efectiva de 4,932 bits/peso sin la tabla n-gram y 8,921 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2, libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35.000 millones de parametros totales y 3.000 millones activos. La arquitectura combina Gated DeltaNet (una variante de atencion lineal con estado recurrente) con Qwen Sparse Attention, y utiliza flujos residuales con compuerta. El checkpoint incluye cuatro componentes diferenciados: el modelo de lenguaje (35.038 M de parametros logicos), la tabla de embeddings n-gram (20.480 M), el encoder de vision (0.447 M) y la cabeza de prediccion multi-token (0.859 M). La presencia de la cabeza MTP sugiere decodificacion especulativa o generacion multi-token en el modelo base.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Respecto a la cuantizacion, el planificador oQ asigna bits por tensor: el 24,1% de los pesos logicos se almacena en trellis 4-bit, el 32,6% en trellis 5-bit, el 36,9% en BF16 (principalmente la tabla n-gram) y el resto en combinaciones de affine 4, 6 y 8 bits. El formato trellis almacena codigos en lugar de niveles equiespaciados, lo que segun el autor mejora la calidad por bit a costa de una decodificacion unos pocos por ciento mas lenta que el formato oQe.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision incluido.
- Prediccion multi-token mediante la cabeza MTP, orientada a decodificacion especulativa.
- Recuperacion aumentada mediante tabla de embeddings n-gram de 20.000 millones de parametros, con soporte de descarga a SSD.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona que las metricas de calidad se midieron con thinking desactivado, lo que implica soporte de etiquetas think en el modelo base.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y oMLX, con 22,4 GB de pesos residentes si se activa SSD N-gram Offload, lo que permite ejecutarlo en equipos con memoria unificada de 32 GB o superior.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de digitalizacion.
- Generacion asistida con n-gram: la tabla de embeddings n-gram de 20.000 millones de parametros puede emplearse para mejorar la coherencia en dominios especificos, manteniendola en SSD para no consumir RAM.
- Decodificacion especulativa: la cabeza MTP permite acelerar la generacion en motores compatibles, util en entornos de baja latencia como asistentes interactivos.
- Prototipado e investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto del formato trellis frente a affine en tareas de codigo y multilingues, con metricas KL publicadas.
- Despliegue en estaciones de trabajo Mac: con oMLX 0.8.6rc2 o superior, se puede integrar en pipelines locales de analisis multimodal sin depender de GPU dedicadas.
- Evaluacion comparativa de tecnicas de cuantizacion: util para equipos que comparan oQe frente a oQh en tareas de codigo Python y documentos multilingues.

## Benchmarks y rendimiento

El autor publica divergencia KL respecto al modelo BF16 en oMLX, con valores mas bajos mejores. La tabla compara oQe y oQh al mismo nivel; la fila oQ4 corresponde a este checkpoint (oQ4h-mtp), mientras que la variante con tabla n-gram en BF16 mide Aya KL 0,0637 y code KL 0,00659.

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en memoria con SSD N-gram Offload activado: 22,4 GB (20,9 GiB); la cache KV y los buffers de ejecucion se suman a esa cifra.
- Tamano completo del repositorio: 63,4 GB (59,0 GiB), de los cuales 40,96 GB corresponden a la tabla n-gram en BF16.
- GPU recomendadas: el checkpoint esta en formato MLX, por lo que esta orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada); no se indica compatibilidad con CUDA.
- Cabe en consumer GPU: no aplicable en el sentido habitual; requiere equipos Apple con memoria unificada suficiente (32 GB o mas recomendable para dejar margen a KV cache y buffers).
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato oQh trellis v2.
- Latencia y throughput: no disponibles; el autor indica que la decodificacion es unos pocos por ciento mas lenta que el formato oQe al mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-ngram-mtp (este) | 35B totales / 3B activos + 20B n-gram | No disponible | oQh trellis (MLX) | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B oQ4h (sin n-gram BF16) | 35B totales / 3B activos | No disponible | oQh trellis (MLX) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B oQe oQ4 | 35B totales / 3B activos | No disponible | MLX estandar (oQe) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento absoluto (benchmarks estandar) para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- Necesita Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio; esto implica riesgos de seguridad si no se revisa el codigo.
- El checkpoint no es portable a otros motores MLX distintos de oMLX ni a ecosistemas CUDA (vLLM, TGI, llama.cpp, Ollama).
- La tabla n-gram en BF16 ocupa 40,96 GB en disco; sin SSD N-gram Offload, la memoria residente crece de forma significativa.
- La decodificacion es unos pocos por ciento mas lenta que el formato oQe al mismo nivel.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponibles; las metricas Aya cubren 7 idiomas pero no se especifica su lista.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
