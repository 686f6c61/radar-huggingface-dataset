# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ8e es una cuantizacion de 8 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, a su vez derivado de Gemma 4 31B IT de Google. El autor de la cuantizacion es exalandru, que emplea la herramienta oMLX (oQ) para generar pesos de precision mixta calibrados con imatrix. El modelo conserva la torre de vision y la plantilla de chat originales, por lo que sigue siendo un modelo vision-lenguaje capaz de procesar imagenes y texto.

El modelo base incorpora la tecnica Arbitrary-Rank Ablation de Heretic (v1.2.0+custom) aplicada sobre las capas 2 a 60 de Gemma 4 31B IT, con el objetivo de eliminar los rechazos del modelo original. Segun la model card, los rechazos ante 100 peticiones daninas pasan de 98/100 en el modelo original a 5/100 en la version Heretic, con una divergencia KL de 0,012 respecto al original. Esta cuantizacion oQ8e mantiene ese comportamiento, aunque el autor no ha vuelto a medir los rechazos sobre los pesos cuantizados.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo denso de 31.270 millones de parametros con contexto de 256K y vision, una modificacion de alineacion para reducir negativas, y una cuantizacion de 8 bits orientada a ejecucion local en Apple Silicon mediante MLX. El repositorio ocupa 33,8 GB y esta pensado para cargarse en la aplicacion oMLX, no para despliegues estandar tipo vLLM o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con torre de vision |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ8e (8 bits, precision mixta, imatrix-calibrated); existen variantes oQ6e y oQ4e del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a la licencia de Google en la model card) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31.270 millones de parametros con una torre de vision de 0,58B parametros. La cuantizacion reparte los pesos del siguiente modo: MLP del modelo de lenguaje 20,81B en 8 bits afines con grupo 64 (8,50 bits por peso), atencion 8,48B en el mismo formato, embeddings de tokens (cabeza de salida atada) 1,41B en 8 bits, torre de vision 0,58B en BF16 con proyeccion en 8 bits, y normas en BF16. El total almacenado es de 31,4 GiB con una media de 8,64 bits por peso.

El cuantizador empleado es oMLX v0.8.6rc1 con el esquema oQ8e, calibrado con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). La model card no detalla el proceso de entrenamiento original de Gemma 4 31B IT (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable del modelo base es la ablacion de rangos arbitrarios de Heretic sobre las capas 2 a 60, que reduce las negativas preservando la distribucion original con una divergencia KL de 0,012.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas, con modo de pensamiento opcional que se activa escribiendo la etiqueta think al inicio del system prompt (desactivado por defecto).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada en la cuantizacion.
- Generacion de codigo, con calibracion imatrix realizada sobre un dataset especifico de codigo multilingue.
- Decodificacion especulativa mediante DFlash con drafters de 4, 6, 8 bits o BF16, que acelera la generacion hasta 2,85x segun la model card.
- Comportamiento menos restrictivo que el Gemma 4 31B IT original: 5 rechazos frente a 98 en una bateria de 100 prompts daninos, segun mediciones del modelo base en BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se carga en la aplicacion oMLX desde una carpeta local y permite conversaciones multi-turno con contexto de 256K tokens, adecuado para usuarios que quieren privacidad sin depender de APIs en la nube.
- Analisis de documentos e imagenes combinados: al conservar la torre de vision, puede recibir capturas, diagramas o fotografias junto a instrucciones de texto, util para extraer informacion de documentos escaneados o interfaces.
- Generacion de codigo en local: la calibracion imatrix sobre `oqe_code_multilingual` y el soporte de contexto largo permiten procesar repositorios o archivos extensos y generar parches o explicaciones sin salir del equipo.
- Investigacion sobre alineacion y seguridad: la version Heretic reduce las negativas de 98/100 a 5/100 con divergencia KL de 0,012, lo que la convierte en un caso de estudio para medir el efecto de la ablacion sobre el comportamiento del modelo.
- Prototipado rapido de aplicaciones vision-lenguaje: el formato MLX y el tamano de 33,8 GB permiten iterar en un Mac Studio o MacBook de gama alta sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes oQ6e y oQ4e, de modo que un investigador puede medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Despliegue con decodificacion especulativa: combinado con el drafter DFlash, alcanza 50 tok/s en un M3 Ultra (frente a 18 tok/s sin especulacion), lo que lo hace viable para asistentes interactivos con latencia baja.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento publicados son mediciones de velocidad y de comportamiento de rechazo.

| Metrica | Valor |
|---|---|
| Rechazos en 100 prompts daninos (modelo base BF16) | 5/100 (frente a 98/100 en Gemma 4 31B IT) |
| Divergencia KL respecto al original | 0,012 |
| Decode tok/s sin especulacion (M3 Ultra, greedy, 448 tokens) | 18 (1,0x) |
| Decode tok/s con drafter DFlash BF16 | 50 (2,85x) |
| Decode tok/s con drafter DFlash 8 bits | 48 (2,75x) |
| Decode tok/s con drafter DFlash 6 bits | 49 (2,75x) |
| Decode tok/s con drafter DFlash 4 bits | 48 (2,7x) |
| Decode tok/s con drafter asistente de Google (VLM MTP) | 45 (2,35x) |

Los rechazos no se han vuelto a medir sobre esta cuantizacion de 8 bits.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 33,8 GB (31,4 GiB) en disco; la carga en memoria requiere al menos esa cantidad, mas el espacio de la cache KV.
- Memoria unificada recomendada: al menos 48 GB para cargar el modelo con margen; 64 GB o mas si se usa contexto largo o el drafter DFlash adicional.
- GPU compatibles: la libreria es MLX, por lo que esta disenada para Apple Silicon (series M1, M2, M3, M4). No esta pensada para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: aplicacion oMLX (unica via documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18 tok/s sin especulacion y hasta 50 tok/s con DFlash BF16 en un M3 Ultra, medidos en oMLX 0.8.6rc1 con cache KV cuantizada a 8 bits afines.
- Decodificacion especulativa: requiere el drafter z-lab/gemma-4-31B-it-DFlash (BF16, 3,1 GB) o exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ8e (este) | 31,27B | 256K | MLX, oQ8e | Apache 2.0 | Vision, sin censura, 33,8 GB |
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | MLX, oQ6e | Apache 2.0 | Menor precision, menor tamano |
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B | 256K | MLX, oQ4e | Apache 2.0 | Menor precision, menor tamano |
| trohrbaugh/gemma-4-31b-it-heretic-ara (base) | 31,27B | 256K | safetensors BF16 | Apache 2.0 | Sin cuantizar, mayor consumo de memoria |
| google/gemma-4-31B-it (original) | 31B | 256K | safetensors | Licencia Gemma 4 | Vision, con rechazos (98/100) |

## Limitaciones y advertencias

- El modelo ha sido modificado para reducir negativas mediante ablacion, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado en produccion. Los 5 rechazos sobre 100 prompts daninos lo evidencian.
- Los rechazos no se han vuelto a medir sobre esta cuantizacion de 8 bits; el dato de 5/100 corresponde al modelo base en BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion de 8 bits puede introducir degradaciones adicionales no cuantificadas en la model card.
- La cuantizacion esta disenada exclusivamente para MLX y Apple Silicon; no es portable a CUDA, ROCm ni a despliegues con vLLM o TGI.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar los terminos aplicables antes de un uso comercial.
- No se detallan los idiomas soportados ni el rendimiento multilingue de esta cuantizacion.
- No hay informacion sobre sesgos especificos del modelo base ni sobre evaluaciones de seguridad posteriores a la ablacion.
- El modo de pensamiento esta desactivado por defecto y requiere anteponer la etiqueta think al system prompt; un uso incorrecto puede degradar la calidad de las respuestas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Modelo base (Heretic ARA): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ6e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Variante oQ4e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 8 bits: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
