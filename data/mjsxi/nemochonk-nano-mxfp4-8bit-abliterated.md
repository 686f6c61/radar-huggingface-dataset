# mjsxi/NemoChonk-Nano-MXFP4-8bit-Abliterated

## Resumen

NemoChonk-Nano-MXFP4-8bit-Abliterated es una conversion de precisión mixta del checkpoint comunitario Spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored, derivado a su vez de la preview de Mistral (NemoChonk Nano). El autor, mjsxi, publica el modelo en formato MLX-Serve para su ejecución en Apple Silicon, con el objetivo de ofrecer una versión ejecutable localmente de un MoE de gran tamaño con cuantización agresiva.

El modelo es un Mixture of Experts de aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, con 512 expertos enrutados por capa y 10 seleccionados por token. Mantiene los pesos originales de los expertos enrutados en MXFP4 nativo (grupo 32), cuantiza a 8-bit afino (grupo 64) los expertos compartidos, embeddings y cabeza de salida, y conserva la cabeza de predicción multi-token (MTP) y el codificador de visión en BF16.

Su relevancia radica en que permite ejecutar un MoE de escala ~95B con una ventana de contexto verificada de hasta 262.024 tokens en hardware Apple mediante MLX, con soporte de visión, tool calling y modo thinking opcional (etiquetas think si el formato de entrada lo requiere). Es una conversión de comunidad sin entrenamiento adicional: el contenido y el comportamiento difieren de la versión oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk (`mistral_large5`), Mixture of Experts con capa de predicción multi-token (MTP) |
| Parametros totales | ~95B |
| Parametros activos | ~7B por token |
| Longitud de contexto | Verificada hasta 262.024 tokens de prompt |
| Tipos de cuantizacion | Expertos enrutados: MXFP4 nativo (grupo 32); expertos compartidos, embeddings y cabeza de salida: 8-bit affine (grupo 64); atención y parámetros recurrentes: precisión de origen; encoder de visión: BF16 |
| Idiomas soportados | no disponible (la model card no detalla la lista) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | Safetensors (4 shards, 60.981 tensores indexados, 61,10 GB decimales) |
| Biblioteca / runtime | mlx-serve (probado con MLX-Serve 26.12.6 y MLX 0.33.0) |
| Pipeline | image-text-to-text |
| Revisión de origen | `6a7173d26acc2840eaf01b717ba646338c8257c7` (Spellbreak) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia NemoChonk / `mistral_large5`: un transformer Mixture of Experts con 512 expertos enrutados por capa y 10 seleccionados por token, además de expertos compartidos. El modelo incorpora una cabeza nativa de predicción multi-token (MTP) con sus propios expertos enrutados incluidos en los shards principales, lo que habilita decodificación especulativa cuando se activa el modo MTP en el servidor. También incluye un encoder de visión de origen en BF16 para entrada multimodal (texto e imágenes).

Esta publicación es una conversión de cuantización, no un modelo entrenado desde cero: no se aplicó entrenamiento adicional ni ediciones de rechazo durante la conversión. La cuantización conserva los pesos de los expertos enrutados y de la cabeza MTP byte a byte (59.392 tensores idénticos) y solo recuantiza a 8-bit affine las matrices no-expertas. Las comprobaciones numéricas reportadas incluyen un error de reconstrucción RMS relativo mediano del 0,696% y máximo del 0,792% en 60 matrices convertidas, una concordancia top-1 en modo teacher-forced de 54/55 posiciones (98,18%), una superposición media top-5 del 97,09% y una perplejidad de 32,51 (origen) frente a 32,79 (conversión) en una muestra corta. Los autores advierten que estas cifras son limitadas y que no se midieron la divergencia KL de vocabulario completo ni la concordancia de selección de expertos del router.

## Capacidades

- Generación de texto y razonamiento de dominio general, con ventana de contexto de hasta 262.024 tokens.
- Codificación de software: la prueba funcional corta de ocho casos incluyó éxito en tareas de programación, lógica, matemáticas, seguimiento de instrucciones, prosa, traducción y recuperación corta.
- Tool calling / function calling: el modelo emite llamadas estructuradas (p. ej. `get_weather`) y devuelve texto o llamadas a herramientas; se observó un fallo en una llamada con argumentos vacíos `{}` en lugar de `{"city":"Paris"}`.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con un encoder de visión BF16; la prueba de humo de imagen describió correctamente un círculo rojo sobre fondo blanco, sin que esto permita inferir calidad de razonamiento visual.
- Decodificación especulativa mediante la cabeza MTP nativa, activable/desactivable con `--mtp` / `--no-mtp`.
- Comportamiento "abliterated" (sin ediciones de rechazo adicionales), heredado del checkpoint de origen.
- Idiomas concretos no disponibles: la model card no detalla la cobertura multilingüe.

## Casos de uso

- Análisis de repositorios extensos y codebases completas: con hasta 262.024 tokens de contexto, el modelo puede ingerir varios archivos y documentación en una sola petición para tareas de revisión, refactorización o búsqueda semántica de código en entornos macOS de desarrollo.
- Asistentes de desarrollo locales en portátiles Apple Silicon: al ejecutarse con MLX-Serve en Apple Silicon, permite integrar generación de código y llamadas a herramientas sin depender de servidores remotos.
- Agentes con uso de herramientas: el soporte de tool calling y la ventana larga lo hacen adecuado para flujos multi-paso donde el agente debe encadenar llamadas (consulta de APIs, extracción de datos, planificación) manteniendo el historial en contexto.
- Procesamiento multimodal ligero: extracción de información de capturas o documentos escaneados mediante el encoder de visión BF16, junto con la generación de texto de salida.
- Generación especulativa de alto throughput: activando MTP (`--mtp`) el servidor acelera la generación en entornos MLX donde la memoria de pesos domina la latencia.
- Despliegue en entornos con presupuesto de memoria reducido: la precisión mixta (MXFP4 en expertos + 8-bit en el resto) rebaja el peso a ~61 GB, lo que permite servir el modelo en máquinas Apple con 64 GB+ de memoria unificada.
- Tareas de redacción y traducción en entornos sin censura aplicada, dado el carácter "abliterated" del checkpoint, para casos donde la política del proveedor restringe el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las únicas métricas publicadas son las de verificación numérica de la conversión:

| Comprobacion | Resultado |
|---|---|
| Tensores de origen preservados | 60.801 idénticos byte a byte |
| Expertos enrutados y MTP (pesos y escalas) | 59.392 idénticos byte a byte |
| Error de reconstrucción 8-bit (60 matrices) | 0,696% mediana / 0,792% máximo RMS relativo |
| Concordancia top-1 (teacher-forced) | 54/55 posiciones (98,18%) |
| Superposición media top-5 | 97,09% |
| Perplejidad (muestra corta) | 32,51 origen / 32,79 conversión |
| Suite funcional de 8 casos | 7 aciertos / 1 fallo en argumentos de herramienta |

No se midieron divergencia KL de vocabulario completo ni concordancia en la selección de expertos del router.

## Requisitos de hardware

- Tamaño de pesos: 61,10 GB decimales en cuatro shards safetensors; el repositorio completo ocupa 61,2 GB.
- Memoria recomendada: equipos Apple Silicon con memoria unificada de 64 GB o superior; el aviso de la ficha del autor no incluye cifras de VRAM medidas.
- GPU compatibles: todo el runtime está orientado a Apple Silicon (MLX). No se han verificado GPU NVIDIA/AMD ni compatibilidad con otros runtimes MLX o con Transformers.
- Despliegue: MLX-Serve (probado con 26.12.6 + MLX 0.33.0), con opciones `--ctx-size` y `--mtp`/`--no-mtp`; el modelo se descarga con `hf download` y se lanza con `mlx-serve --model <dir> --serve`.
- Latencia y throughput: no se han publicado datos medidos de tokens/s ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-MXFP4-8bit-Abliterated (este) | ~95B totales / ~7B activos | 262.024 tokens verificados | mistral-5-ecosystem-open-weight-license | Hugging Face (mjsxi), 54 descargas |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | ~95B / ~7B | no disponible | no disponible | Hugging Face (modelo base) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B / ~7B | no disponible | licencia de Mistral | Hugging Face (oficial) |
| ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit | ~95B / ~7B | no disponible | no disponible | Hugging Face (conversión de referencia) |

La comparativa de rendimiento entre variantes no está disponible: no se publicaron benchmarks comparativos.

## Limitaciones y advertencias

- Es una conversión comunitaria de un checkpoint ya editado ("abliterated"/uncensored): el comportamiento puede diferir del modelo oficial de Mistral, sin garantías de alineación ni de filtrado de contenido.
- Riesgo de alucinación no medido; solo se dispone de una suite funcional de 8 casos y una prueba de humo multimodal.
- El fallo observado en tool calling (argumentos vacíos `{}` en lugar de `{"city":"Paris"}`) indica que la fiabilidad de las llamadas a función no es completa.
- Los idiomas soportados no están documentados; conviene validar el caso de uso concreto antes de producción.
- La licencia es `mistral-5-ecosystem-open-weight-license` con etiqueta `other`: revisar el archivo LICENSE.md para usos comerciales y restricciones antes de desplegar.
- Compatibilidad no verificada con otros runtimes MLX ni con Transformers; el autor solo lo ha probado con MLX-Serve 26.12.6 y MLX 0.33.0.
- El uso de MTP está disponible pero no se han publicado cifras de ganancia de velocidad.
- La verificación numérica se hizo sobre muestras pequeñas (ocho textos cortos y ocho expertos representativos), no sobre enumeración completa de valores decodificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mjsxi/NemoChonk-Nano-MXFP4-8bit-Abliterated
- Modelo base (Spellbreak): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- MLX-Serve (repositorio): https://github.com/ddalcu/mlx-serve
- Conversión de referencia de ddalcu: https://huggingface.co/ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
