# exa-quants/Gemma-4-31B-IT-Uncensored-oQ8e

## Resumen

Gemma-4-31B-IT-Uncensored-oQ8e es una cuantizacion de 8 bits en formato oQ (oMLX) del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de Gemma 4 31B IT de Google con los rechazos eliminados mediante la tecnica Arbitrary-Rank Ablation de Heretic. El modelo base es un transformer denso de 31B parametros con ventana de contexto de 256K y torre de vision, orientado a tareas de image-text-to-text y conversacion multimodal.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo artefacto: cuantizacion mixta calibrada con imatrix (formato oQ8e) para reducir el peso en disco a 33,8 GB, soporte de vision y plantilla de chat preservados, y un ajuste "uncensored" que reduce los rechazos de 98/100 a 5/100 en el modelo BF16 original. Esta pensado para ejecutarse en el stack oMLX sobre Apple Silicon, con soporte de decodificacion especulativa mediante drafter DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + torre de vision), base Gemma 4 |
| Parametros totales | 31,27B (segun tabla de cuantizacion del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun model card) |
| Tipos de cuantizacion | oQ8e (8-bit affine, grupo 64, mixta calibrada con imatrix); variantes oQ6e y oQ4e disponibles en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a licencia de Google en la model card) |
| Formato de pesos | safetensors (libreria mlx); 33,8 GB en disco (31,4 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31,27B parametros con dos componentes principales: un modelo de lenguaje (MLP de 20,81B, atencion de 8,48B y embeddings de 1,41B con cabeza de salida atada) y una torre de vision de 0,58B parametros. La cuantizacion oQ8e aplica 8 bits affine con grupo 64 a todos los pesos del modelo de lenguaje (8,50 bits por peso), mientras que la torre de vision se mantiene en BF16 (15,92 bits por peso) salvo la proyeccion, que va a 8 bits. El calibrado imatrix se realizo sobre el dataset `oqe_code_multilingual` con 128 muestras de 512 tokens, usando oMLX v0.8.6rc1.

El ajuste "uncensored" proviene del modelo upstream trohrbaugh/gemma-4-31b-it-heretic-ara, generado con Heretic v1.2.0+custom mediante Arbitrary-Rank Ablation aplicada a las capas 2 a 60. Segun la model card del upstream, esto reduce los rechazos de 98/100 a 5/100 en un conjunto de 100 prompts daninos, con una divergencia KL de 0,012 respecto al modelo original. No se han publicado datos sobre el numero de tokens de entrenamiento ni la composicion del dataset original de Gemma 4 en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo "thinking" opcional: desactivado por defecto, se activa anteponiendo la etiqueta think al system prompt.
- Vision-language: procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (el calibrado imatrix se hizo sobre un dataset multilingue de codigo).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa con drafter DFlash (hasta 2,85x de aceleracion en decodificacion).
- Comportamiento "uncensored": rechazos reducidos a 5/100 en el modelo BF16 upstream.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el modelo puede procesar imagenes y texto en una misma conversacion gracias a la torre de vision preservada, ejecutandose via oMLX en equipos con memoria unificada suficiente (33,8 GB en disco).
- Generacion de codigo asistida: el calibrado imatrix sobre `oqe_code_multilingual` y el contexto de 256K permiten trabajar con repositorios grandes en una sola ventana, aunque no hay datos publicados de tool calling.
- Analisis de documentos largos con imagenes: la combinacion de 256K de contexto y vision permite resumir o extraer informacion de PDFs escaneados y documentos extensos.
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de Arbitrary-Rank Ablation comparando respuestas con el Gemma 4 31B IT original, con una divergencia KL documentada de 0,012.
- Despliegue con decodificacion especulativa: emparejado con el drafter DFlash (BF16, 3,1 GB) alcanza 50 tok/s en M3 Ultra frente a 18 tok/s sin especulacion, lo que lo hace viable para aplicaciones interactivas.
- Evaluacion de cuantizaciones: las variantes oQ8e, oQ6e y oQ4e permiten comparar el impacto de la precision en calidad y velocidad en un mismo modelo base.
- Prototipado de chat multimodal sin restricciones de contenido: util en entornos de investigacion donde los rechazos del modelo alineado interfieren con la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens):

| Configuracion | Decode tok/s |
|---|---:|
| Sin especulacion | 18 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) |
| DFlash, drafter BF16 | 50 (2,85x) |
| DFlash, drafter 8-bit | 48 (2,75x) |
| DFlash, drafter 6-bit | 49 (2,75x) |
| DFlash, drafter 4-bit | 48 (2,7x) |

Ademas, la model card del upstream reporta la tasa de rechazos (98/100 en Gemma 4 31B IT frente a 5/100 en Heretic ARA) y la divergencia KL (0 frente a 0,012), medidas sobre los pesos BF16. Los rechazos no se han vuelto a medir en esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: 33,8 GB en disco (31,4 GiB de pesos); en inferencia se necesita al menos esa cantidad de memoria unificada o VRAM, mas el overhead de KV cache (cuantizable a 8-bit affine en oMLX).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (la model card reporta mediciones en M3 Ultra); no hay datos de rendimiento en GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no en GPUs consumer de 24 GB; requiere equipos con 32 GB o mas de memoria unificada o VRAM.
- Opciones de despliegue: oMLX (libreria mlx, unico stack documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18 tok/s sin especulacion y hasta 50 tok/s con drafter DFlash BF16 en M3 Ultra, segun las mediciones del autor.
- Decodificacion especulativa: requiere el drafter z-lab/gemma-4-31B-it-DFlash (BF16, 3,1 GB) o Gemma-4-31B-IT-DFlash-MLX-8bit (mas pequeno, ligeramente mas lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Uncensored-oQ8e (este) | 31,27B | 256K | Si | Apache 2.0 | safetensors (mlx, oQ8e) | 33,8 GB; rechazos 5/100 en BF16 upstream |
| trohrbaugh/gemma-4-31b-it-heretic-ara | No disponible | No disponible | Si | No disponible | BF16 | Modelo base sin cuantizar; rechazos 5/100, KL 0,012 |
| exa-quants/Gemma-4-31B-IT-Uncensored-oQ6e | No disponible | No disponible | Si | Apache 2.0 | safetensors (mlx, oQ6e) | Variante de menor precision del mismo modelo |
| exa-quants/Gemma-4-31B-IT-Uncensored-oQ4e | No disponible | No disponible | Si | Apache 2.0 | safetensors (mlx, oQ4e) | Variante de menor precision del mismo modelo |
| google/gemma-4-31B-it | 31B (dense) | 256K | Si | Gemma 4 license | No disponible | Modelo original alineado; rechazos 98/100 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina la mayoria de los rechazos (5/100 frente a 98/100), lo que implica riesgo de generar contenido danino o inapropiado; debe evaluarse antes de cualquier uso en produccion.
- La tasa de rechazos y la divergencia KL se midieron sobre los pesos BF16 del upstream, no sobre esta cuantizacion oQ8e.
- La cuantizacion a 8 bits puede degradar ligeramente la calidad respecto al BF16 original, aunque no se han publicado mediciones al respecto.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible; es un riesgo general de los modelos de lenguaje.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- Solo se documenta despliegue en oMLX (Apple Silicon); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 se hereda de Gemma 4, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial de esa licencia.
- El modelo tiene 0 likes y 112 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El recuento de parametros no esta verificado por la plataforma; los datos de tamano provienen de la tabla de cuantizacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ8e
- Modelo base (uncensored): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ6e
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 8-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-8bit
- oMLX (herramienta de cuantizacion y ejecucion): https://github.com/jundot/omlx
- Heretic (ablacion de rechazos): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
