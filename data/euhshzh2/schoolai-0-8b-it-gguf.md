# Euhshzh2/SchoolAI-0.8B-it-GGUF

## Resumen

SchoolAI-0.8B-it-GGUF es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Euhshzh2 para tareas escolares en ruso, baskir y ingles. El modelo se presenta como una solucion multimodal compacta (texto e imagen) orientada a la educacion secundaria, con enfasis en matemáticas, ciencias naturales y humanidades del curriculo escolar ruso.

La version GGUF esta pensada para ejecucion local con llama.cpp y se combina con un modelo de reconocimiento de voz Whisper small (que no forma parte de este repositorio) para construir un stack completo de aproximadamente 1,12 mil millones de parametros, por debajo del limite de 2 mil millones que el autor se autoimpone.

La relevancia actual del proyecto radica en su enfoque en un nicho concreto: asistencia educativa multilingue (incluyendo baskir, una lengua minoritaria) con requisitos de hardware muy bajos. El entrenamiento se basa en 576 ejemplos, mayoritariamente sinteticos generados por Qwen/Qwen3-4B-Instruct-2507, por lo que debe considerarse un experimento academico mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5-0.8B con adaptador LoRA; proyeccion visual mediante el mmproj estandar del modelo base |
| Parametros totales | 873 436 784 (base) + adaptador LoRA (tamano del adaptador no disponible) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server; maximo oficial no disponible) |
| Tipos de cuantizacion | GGUF cuantizado; la model card menciona Q4_K_M de forma explicita, el resto de variantes no se detalla |
| Idiomas soportados | Ruso (ru), baskir (ba), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo Hugging Face con transformers + gguf); mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 873 millones de parametros, y se fine-tunea con LoRA sobre datos escolares. El codificador visual no se reentrena: las imagenes se procesan con el mmproj oficial del modelo base, de modo que las capacidades de vision dependen del checkpoint original de Qwen3.5-0.8B.

El conjunto de entrenamiento contiene 518 ejemplos de entrenamiento, 29 de validacion y 29 de prueba (576 en total). La mayoria (565) son sinteticos generados con Qwen/Qwen3-4B-Instruct-2507 y el resto provienen de ejemplos creados manualmente en el proyecto SchoolAI. Solo 10 ejemplos tienen verificacion humana, y los 21 ejemplos en baskir no han sido revisados por hablantes nativos. El modelo cubre algebra, geometria, lengua rusa, literatura, historia, geografia, biologia, quimica, fisica, ingles, baskir y literatura baskir, informatica y ciencias sociales. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto y respuestas conversacionales en ruso, baskir e ingles.
- Comprension de imagenes (image-text-to-text) mediante el mmproj del modelo base, apta para fotos de ejercicios o problemas.
- Resolucion de tareas escolares con explicaciones paso a paso en diversas asignaturas.
- Soporte de contenido curricular ruso y baskir.
- Integracion con llama.cpp (llama-server) mediante flag `--jinja` y alias.
- No se indica soporte explicito de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documentan capacidades de audio propias (Whisper small es un modelo separado).

## Casos de uso

- Asistencia a estudiantes en tareas escolares por texto: el modelo puede responder preguntas de algebra, fisica o historia con explicaciones paso a paso, aprovechando los 8192 tokens de contexto configurados para problemas largos.
- Resolucion de problemas a partir de fotos: mediante el mmproj, el usuario envia la foto de un ejercicio de matematicas o quimica y el modelo transcribe y propone solucion, util en entornos sin conexion.
- Apoyo a la ensenanza en comunidades baskir: material didactico bilingue ruso-baskir, con la advertencia de que la calidad en baskir no esta verificada por hablantes nativos.
- Despliegue offline en aulas con hardware modesto: al ser un GGUF cuantizado Q4_K_M de un modelo de 0,8B, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp.
- Generacion de borradores de ejercicios por parte de profesores: el modelo puede reformular o crear preguntas sobre temas del curriculo, aunque requieren revision humana.
- Prototipo de interfaz de voz en educacion: combinado con Whisper small (fuera del repo) y un frontend, permite interaccion por voz en un stack por debajo de 2 mil millones de parametros.
- Investigacion sobre adaptacion LoRA en lenguas minoritarias: ejemplo reproducible de fine-tuning de bajo coste para idiomas con pocos recursos.

## Benchmarks y rendimiento

El autor reporta evaluacion en un conjunto interno de 25 tareas escolares (`data/eval/school_bench.jsonl`) con metrica exact/contains:

| Modelo | Exact/contains | Evaluacion por juez |
|---|---|---|
| Qwen3.5-0.8B (base) | 11/25 (44,0%) | No ejecutada |
| SchoolAI-0.8B-it | 13/25 (52,0%) | No ejecutada |

El propio autor advierte de que se trata de un test de humo de 25 tareas, no de una evaluacion exhaustiva. No hay resultados publicados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 873 millones de parametros cuantizado en Q4_K_M, el peso del modelo se situa aproximadamente en 0,5-0,7 GB, mas el mmproj F16 (unos cientos de MB adicionales). Recomendado al menos 4 GB de VRAM o RAM.
- Cabe en GPUs de consumo: la cuantizacion Q4_K_M cabe holgadamente en GTX 1060 6GB, RTX 3060, RTX 4070, RTX 4090 y cualquier GPU con 4 GB o mas; tambien en CPU con llama.cpp.
- GPU recomendadas para produccion: no disponibles como referencia oficial; para un modelo de este tamano es poco probable que compense usar A100 o H100 salvo para procesamiento masivo en lote.
- Despliegue: llama.cpp (llama-server, llama-cli), llamafile; el formato GGUF no se indica compatible con vLLM o TGI de forma directa. Ollama no se menciona en la documentacion.
- Latencia y throughput: no disponibles cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SchoolAI-0.8B-it-GGUF | ~873M + LoRA | 8192 (configurado) | Apache 2.0 | GGUF | Fine-tune escolar en ruso/baskir/ingles |
| Qwen/Qwen3.5-0.8B (base) | 873M | No disponible en la informacion | Apache 2.0 | transformers (no GGUF en este repo) | Modelo base multimodal; referencia 11/25 |
| Otros modelos escolares equivalentes | No disponible | No disponible | No disponible | No disponible | No hay comparables directos documentados en la informacion |

No se dispone de informacion sobre modelos de tamano y proposito equivalentes (tutores escolares multilingues en formato GGUF) para ofrecer una comparativa amplia.

## Limitaciones y advertencias

- Tamano muy reducido: son esperables errores aritmeticos, invencion de hechos y citas incorrectas, especialmente en temas poco frecuentes y en baskir.
- No sustituye al docente: las respuestas no estan garantizadas como correctas y el autor recomienda revision humana.
- Datos de entrenamiento mayoritariamente sinteticos y sin revision experta completa; solo 10 ejemplos tienen verificacion humana.
- El baskir cuenta apenas con 21 ejemplos no revisados por hablantes nativos, por lo que la salida en esa lengua es de calidad incierta.
- No se ha realizado una evaluacion de seguridad especifica para menores.
- La longitud de contexto maxima no esta documentada oficialmente; 8192 es un parametro de ejemplo, no una confirmacion de capacidad maxima.
- El repo de GGUF tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B y cualquier dependencia visual deben cumplir tambien esa licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Euhshzh2/SchoolAI-0.8B-it-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repo citado en el BibTeX como version sin cuantizar: https://huggingface.co/Euhshzh2/SchoolAI-0.8B-it
- Whisper (ggml) referenciado: ggml-org/whisper.cpp (repositorio no enlazado explicitamente en la model card)
