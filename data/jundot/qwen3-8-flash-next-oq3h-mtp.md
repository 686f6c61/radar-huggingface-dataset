# Jundot/Qwen3.8-Flash-Next-oQ3h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ3h-mtp es una cuantizacion mixta en formato oQh trellis del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot dentro del ecosistema oMLX. El modelo base es un avance experimental de la arquitectura que Qwen empleara en su familia Qwen4: un modelo de lenguaje y vision con mezcla de expertos (MoE) de 125 000 millones de parametros totales y 6000 millones activados, acompanado de una tabla de embeddings n-gram de 51 200 millones de parametros y un modulo de prediccion multi-token (MTP) de 2600 millones.

La relevancia de esta publicacion es doble. Por un lado, expone una arquitectura novedosa que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual), lo que la aleja del transformer denso convencional. Por otro, demuestra una tecnica de cuantizacion de precision mixta que almacena la mayor parte de los pesos como codigos trellis en lugar de niveles equiespaciados, logrando 3,756 bits por peso efectivos (4,110 bits si se incluye la tabla n-gram) con una divergencia KL frente al modelo BF16 notablemente inferior a la de la variante oQe equivalente.

El checkpoint esta pensado para ejecutarse exclusivamente en oMLX 0.8.6rc2 o posterior, sobre hardware Apple Silicon, y requiere descargar 92,5 GB de pesos. No es un modelo para servidores GPU convencionales ni para motores de inferencia genericos como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; incluye encoder de vision, tabla de embeddings n-gram y cabecera MTP |
| Parametros totales | 180 000 millones logicos (125 744 M en el LM, 51 200 M en n-gram, 449 M en vision, 2607 M en MTP) |
| Parametros activos | 6000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3, 3.5, 4 y 6 bits con escala por fila; affine 4 bits grupo 64; affine 8 bits grupos 64 y 128; BF16 para una fraccion minima; n-gram en affine 4 bits grupo 32. Media efectiva de 3,756 bits/peso sin n-gram y 4,110 bits/peso con n-gram |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato oQh trellis v2, compatible solo con oMLX |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 125 000 millones de parametros con 6000 millones activos por token. La model card del checkpoint no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha de Qwen/Qwen3.8-Flash-Next. Lo que si se describe es la estructura: un LM con Gated DeltaNet y Qwen Sparse Attention, flujos residuales con compuerta, un encoder de vision de 449 millones de parametros, una tabla de embeddings n-gram de 51 200 millones y una cabecera MTP de 2607 millones que permite decodificacion especulativa multi-token.

La innovacion principal de esta publicacion es la cuantizacion. El formato oQh almacena la mayoria de los tensores como codigos trellis, que conservan mas informacion por bit que la cuantizacion afina convencional. Un planificador oQ decide el numero de bits de cada tensor segun su sensibilidad, de modo que el archivo ocupa aproximadamente lo mismo que un build oQe del mismo nivel. El resultado medido: en el nivel oQ3, la divergencia KL frente a BF16 baja de 0,06 a 0,0242 en el conjunto Aya (304 documentos en 7 idiomas) y de 0,0021 a 0,001 en codigo Python, es decir, reducciones del 60 % y 52 % respectivamente. El coste es una decodificacion unos pocos por ciento mas lenta que oQe.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text) gracias al encoder de vision integrado.
- Generacion de codigo, con calidad de cuantizacion validada especificamente sobre 64 documentos Python.
- Capacidades multilingues: el conjunto de evaluacion Aya cubre 7 idiomas, aunque la lista oficial de idiomas soportados no esta publicada.
- Decodificacion especulativa mediante la cabecera MTP incluida en el checkpoint.
- Modo de razonamiento con etiquetas think, segun se desprende de la evaluacion con "thinking off" mencionada en la model card.
- No se documenta soporte explicito de tool calling ni de flujos de agentes en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Mac: el checkpoint esta disenado para oMLX sobre Apple Silicon, de modo que un equipo con memoria unificada suficiente puede ejecutar un modelo de 125 000 millones de parametros con vision sin depender de la nube.
- Analisis de documentos con imagenes: informes escaneados, capturas de pantalla o diagramas pueden enviarse junto con preguntas de texto gracias al encoder de vision de 449 millones de parametros.
- Generacion de codigo en local: la evaluacion especifica sobre documentos Python y la baja KL en ese dominio lo hacen adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Prototipado de arquitecturas Qwen4: al ser una vista previa experimental de la arquitectura de la proxima generacion, sirve para que investigadores evalúen Gated DeltaNet, QSA y Gated Residual antes de que existan modelos estables.
- Experimentacion con cuantizacion trellis: el checkpoint es un caso de estudio reproducible de precision mixta, con tablas de distribucion de bits y metricas KL publicadas, util para quien investigue compresion de modelos.
- Traduccion y procesamiento multilingue: el conjunto Aya de 7 idiomas sugiere competencia multilingue, aprovechable para tareas de traduccion o resumen en varios idiomas.
- Inferencia con offload de disco: la opcion SSD N-gram Offload de oMLX permite mantener la tabla de 32 GB en SSD y leer solo las filas necesarias, habilitando el despliegue en equipos con menos memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion:

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53 %) | 0,0069 -> 0,0034 (-51 %) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60 %) | 0,0021 -> 0,001 (-52 %) |

## Requisitos de hardware

- Pesos en memoria con SSD N-gram Offload activado: 60,5 GB (56,3 GiB); la cache KV y los buffers de ejecucion se suman a esa cifra.
- Sin offload, el checkpoint completo ocupa 92,476 GB (86,125 GiB) en disco, de los cuales 32 GB corresponden a la tabla n-gram.
- Hardware objetivo: Apple Silicon con memoria unificada; no hay soporte documentado para GPU NVIDIA o AMD.
- Motor de inferencia: exclusivamente oMLX 0.8.6rc2 o posterior. Las versiones anteriores no pueden cargar el formato oQh v2.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato trellis es propio de oMLX.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion es unos pocos por ciento mas lenta que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3h-mtp (este) | 125 B LM + 51 B n-gram + 2,6 B MTP | no disponible | Qwen Community 1.0 | oQh trellis, solo oMLX | Cuantizacion 3,756 bits/peso, vision y MTP incluidos |
| Qwen/Qwen3.8-Flash-Next (base) | 125 B MoE, 6 B activos | no disponible | Qwen Community 1.0 | Safetensors BF16 | Referencia de calidad; requiere mucha mas memoria |
| Build oQ3e del mismo modelo | 125 B LM + 51 B n-gram | no disponible | Qwen Community 1.0 | MLX estandar | Compatible con cualquier motor MLX; KL Aya 0,06 frente a 0,0242 del oQh |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otras familias.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: el checkpoint no carga en ninguna otra herramienta.
- El repositorio se re-cuantizo el 2026-12-13 al formato oQh v2; las copias anteriores (oQh v1) deben descargarse de nuevo.
- La licencia Qwen Community 1.0 impone condiciones especificas para uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- Al ser una vista previa experimental de la arquitectura Qwen4, no hay garantias de estabilidad ni de soporte a largo plazo.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset de entrenamiento no es posible evaluar riesgos de sesgo de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de factualidad para este checkpoint.
- La lista de idiomas soportados no esta disponible; la cobertura multilingue solo se infiere de los 7 idiomas del conjunto Aya.
- El offload de la tabla n-gram a SSD anade latencia dependiente del almacenamiento y reduce el throughput frente a mantenerla en memoria.
- La cuantizacion a 3,756 bits/peso introduce degradacion respecto a BF16, cuantificada en las metricas KL pero no en tareas finales.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
