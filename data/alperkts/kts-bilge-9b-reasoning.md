# AlperKTS/KTS-Bilge-9B-Reasoning

## Resumen

KTS-Bilge-9B-Reasoning es un modelo de lenguaje de 9.031 millones de parametros desarrollado por el usuario independiente AlperKTS como un ajuste fino (finetune) del modelo base BILGEM-AI/Bilge-9B-base. Se trata de una version comunitaria experimental, no oficial, orientada al razonamiento en turco e ingles. El modelo anade cuatro modos de pensamiento configurables (off, low, medium y high) sobre una unica plantilla de chat, lo que permite al usuario ajustar el esfuerzo de razonamiento segun la tarea.

El modelo resuelve el problema de disponer de un modelo de razonamiento especificamente optimizado para turco, un idioma con menor representacion en los grandes modelos abiertos. Su relevancia radica en que combina una base de 9B con datasets de instruccion, CoT (cadena de pensamiento) y DPO especificamente turcos, incluyendo datos de examenes de acceso a la universidad, STEM y pares de preferencia.

La arquitectura subyacente es de tipo transformer denso (etiquetado como qwen3 en los metadatos), distribuida en formato BF16 con safetensors. El modelo esta pensado para despliegue local mediante llama.cpp, Ollama, LM Studio, vLLM y Transformers, y dispone de versiones GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado qwen3) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de despliegue usan 8192 tokens) |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF (Q4_K_M, Q5_K_M mencionados) en el repo GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base y se ajusta como finetune para dotarlo de capacidades de razonamiento e instruccion. La arquitectura es un transformer denso de aproximadamente 9B parametros, coherente con la familia Qwen3 segun las etiquetas del repositorio. No se detalla en la informacion disponible el numero exacto de capas, dimensiones ocultas ni la longitud de contexto nativa del modelo base.

El entrenamiento combina multiples datasets turcos de instruccion, conversacion, CoT y preferencias: Marul-SFT-TR, turkish-chat-max-25k, turkish-chat-sft-v3, Turkce-Atlas-Instruct, Turkish-SFT-Dataset-v1.0, Turkish-CoT-Instruct-Dataset, ThinkingData-200K-Turkish, preguntas de examenes de acceso a la universidad, tquad2 (QA extractivo), y varios conjuntos de DPO (constraint-following, intel-orca-dpo-pairs-tr, Turkish-STEM-DPO, orca_dpo_pairs-tr). La presencia de datasets DPO indica una fase de alineacion por preferencias. La innovacion principal es el control de esfuerzo de razonamiento mediante los parametros `reasoning_effort` (low, medium, high) y `enable_thinking` (off), integrados en la plantilla de chat Jinja.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Razonamiento con cuatro modos de pensamiento: off, low (general), medium (matematicas y codigo) y high (problemas complejos, experimental).
- Razonamiento matematico y resolucion de problemas de varios pasos (entrenado con datos STEM y de examenes).
- Generacion de codigo y algoritmia (modo medium recomendado).
- Cadena de pensamiento (CoT) expuesta mediante etiquetas think, separada del contenido final en vLLM (`reasoning_content`).
- Ajuste de esfuerzo de razonamiento por peticion mediante `reasoning_effort` y `enable_thinking`.
- Soporte de plantilla de chat Jinja compatible con llama.cpp, Ollama, LM Studio, vLLM y Transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Tutoria academica en turco: el modelo puede resolver y explicar problemas de matematicas y ciencias, aprovechando el entrenamiento con preguntas de examenes de acceso a la universidad y datasets STEM, con el modo medium para pasos detallados.
- Asistencia tecnica y soporte en turco: conversaciones multi-turno con modo low para respuestas agiles en preguntas tecnicas cotidianas, reduciendo el coste de tokens de razonamiento.
- Generacion y revision de codigo: en modo medium el modelo aborda algoritmos y logica de varios pasos, integrable en entornos de desarrollo mediante vLLM con API compatible con OpenAI.
- Despliegue local en hardware de consumo: las versiones GGUF (Q4_K_M para ~8 GB de VRAM, Q5_K_M) permiten ejecucion en GPU consumer mediante llama.cpp, Ollama o LM Studio para prototipos y uso personal.
- Investigacion en NLP turco: el modelo sirve como base para experimentar con control de esfuerzo de razonamiento y evaluar el impacto de los modos en tareas turcas.
- Procesamiento de QA sobre textos: el entrenamiento con tquad2 permite usar el modelo para preguntas y respuestas extractivas en documentos en turco.
- Generacion de contenido educativo: redaccion de explicaciones paso a paso para materiales didacticos en turco e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos (el tamano del repo es de 18,1 GB), mas memoria para el contexto y el estado de inferencia; se recomienda al menos 24 GB para comodidad.
- Cuantizacion GGUF Q5_K_M: en torno a 6-7 GB de pesos, apta para GPU con 8-12 GB.
- Cuantizacion GGUF Q4_K_M: recomendada por el autor para 8 GB de VRAM.
- GPU recomendadas: A100 o H100 para BF16 a plena velocidad; RTX 4090 (24 GB) para BF16 ajustado o GGUF; RTX 3060/4060 Ti (8-16 GB) para GGUF Q4_K_M/Q5_K_M.
- Cabe en GPU consumer mediante cuantizacion GGUF (Q4_K_M en 8 GB, Q5_K_M en 8-12 GB).
- Opciones de despliegue: llama.cpp / llama-server, Ollama, LM Studio, vLLM (con `--reasoning-parser qwen3` y `--max-model-len 8192`) y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning | ~9B | no disponible (ejemplos a 8192) | tr, en | bilge-community-1.0 | Finetune comunitario con 4 modos de razonamiento |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | tr (principalmente) | no disponible | Modelo base sobre el que se construye |
| Qwen3 (familia, segun etiqueta) | variable (incluye ~8B) | no disponible | multilingue | Apache 2.0 (familia Qwen) | Referencia arquitectonica; el modelo hereda su plantilla de razonamiento |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y version comunitaria independiente: no es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM, y no cuenta con su aprobacion ni certificacion.
- No debe usarse para decisiones criticas (medicas, legales o financieras), segun advierte el propio autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Cobertura limitada a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- La longitud de contexto nativa no se especifica; los ejemplos de despliegue usan 8192 tokens, por lo que contextos mayores no estan validados.
- El modo high es experimental y requiere ajustes adicionales (`--dry-multiplier 0.8`).
- Licencia bilge-community-1.0 (license: other): es necesario revisar los terminos del archivo LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial; las restricciones concretas no se detallan en la informacion disponible.
- Modelo con pocas descargas y likes (0 descargas, 2 likes en el momento de la consulta), lo que implica escasa validacion por parte de la comunidad.
- No se documentan capacidades de tool calling ni de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Version GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
