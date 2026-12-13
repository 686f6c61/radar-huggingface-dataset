# bdubxdev/Gemma4-12B-GLM53-Flash-it-MCFT-GGUF

## Resumen

DeepGLM Gemma4 12B GLM53-Flash it MCFT es un fine-tune del modelo google/gemma-4-12B-it desarrollado por el usuario bdubxdev, distribuido en formato GGUF y orientado a inferencia local con llama.cpp, Ollama y LM Studio. Se trata de un ajuste mediante LoRA (r=32, alpha=64) fusionado en los pesos base, entrenado sobre un conjunto de destilación procedente del profesor GLM-5.3-Flash.

El modelo conserva la arquitectura multimodal del Gemma 4 base (11.907.350.576 parametros) y anade soporte de vision opcional mediante un proyector multimodal separado de 175 MB. El entrenamiento se realizo sobre 4324 filas durante 2 epocas con tasa de aprendizaje 2e-4, scheduler coseno y longitud de contexto de 4096 tokens, con un holdout de evaluacion de 50 filas.

Su relevancia practica reside en ofrecer una escalera de cuantizaciones completa (de F16 a Q2_K) que permite desplegar un modelo de casi 12 mil millones de parametros en hardware de consumo, con soporte de vision y salidas estructuradas heredadas del proceso de destilacion. El repositorio ocupa 73,1 GB e incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-12B-it) con LoRA fusionado |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (mas mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal de aproximadamente 11,9 mil millones de parametros. Sobre esa base se aplico un ajuste LoRA con rango 32 y alpha 64, posteriormente fusionado en los pesos, lo que produce un modelo denso sin adaptadores separados en tiempo de inferencia. El entrenamiento uso el dataset GLM-5.3-Flash-Distill-MCFT-Dataset, un conjunto de destilacion de 4324 filas generado con GLM-5.3-Flash como profesor, durante 2 epocas con tasa de aprendizaje 2e-4, scheduler coseno y contexto de 4096 tokens.

La innovacion principal es el proceso de destilacion (denominado MCFT por el autor) que transfiere capacidades de razonamiento estructurado desde un profesor mayor a un modelo de 12B, con una puerta de evaluacion de razonamiento que el autor reporta como superada con salidas estructuradas limpias. El soporte de vision se mantiene mediante un proyector multimodal independiente (gemma-4-12b-it.BF16-mmproj.gguf, 175 MB) que llama.cpp carga automaticamente junto al modelo principal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base instruct.
- Razonamiento estructurado y salidas con formato limpio, segun el autor del fine-tune.
- Capacidades de vision cuando se carga el proyector mmproj junto al modelo (sin el, el modelo es solo texto).
- Destilacion orientada a seguir instrucciones y producir respuestas estructuradas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la variante Q4_K_M (7,38 GB) el modelo cabe en GPUs de consumo de 16-24 GB y permite ejecutar un modelo de 12B con calidad razonable sin conexion a la nube.
- Procesamiento de documentos con vision: cargando el mmproj BF16 junto a una cuantizacion de 4 o 5 bits, el modelo puede describir imagenes y extraer informacion de capturas o diagramas en flujos locales.
- Generacion de respuestas estructuradas: el proceso de destilacion desde GLM-5.3-Flash esta orientado a producir salidas con formato limpio, util para pipelines que parsean JSON o secciones delimitadas.
- Prototipado rapido con Ollama o LM Studio: la disponibilidad de todas las cuantizaciones en un unico repositorio simplifica la prueba de distintos niveles de calidad y VRAM sin reentrenar.
- Asistente conversacional de contexto medio: con 4096 tokens de contexto de entrenamiento, encaja en tareas de atencion al cliente o Q&A sobre documentos cortos donde no se requiere ventana larga.
- Evaluacion de tecnicas de destilacion: sirve como referencia para investigadores que comparan recetas de destilacion (MCFT) frente a fine-tuning supervisado clasico sobre modelos de 12B.
- Despliegue en servidores con VRAM limitada: la variante Q2_K (4,83 GB) permite ejecutar el modelo en GPUs de 16 GB o incluso en CPU con llama.cpp, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que el modelo supero la puerta de evaluacion de razonamiento del autor con salidas estructuradas limpias, sin cifras numericas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (datos del autor): Q2_K ~16 GB con contexto corto, Q3_K_M ~16 GB, Q4_K_M ~16-24 GB, Q5_K_M ~24 GB, Q6_K ~32 GB, Q8_0 ~48 GB, F16 como referencia de precision completa.
- Vision: anadir 175 MB para el proyector mmproj BF16.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K, Q8_0 y F16.
- Cabe en GPU de consumo: si, desde Q2_K en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, etc.) hasta Q5_K_M en RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el repo indica compatibilidad con endpoints y libreria transformers para la version sin cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepGLM Gemma4 12B GLM53-Flash it MCFT | 11,9B | 4096 (entrenamiento) | GGUF (F16-Q2_K) | other | Fine-tune destilado de Gemma 4 12B con vision opcional |
| google/gemma-4-12B-it (base) | 11,9B | no disponible | safetensors | other (Gemma) | Modelo original sin destilacion; referencia de calidad |
| DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT | ~8B | no disponible | GGUF | other | Release hermano del mismo autor sobre Qwen3-8B, menor tamano |

La comparativa con alternativas de terceros (Llama 3.x 8B, Mistral 7B, Qwen2.5 14B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion de la comunidad ni evaluaciones independientes.
- No se han publicado benchmarks; el rendimiento real frente al base o a alternativas es desconocido.
- Contexto de entrenamiento limitado a 4096 tokens; tareas que requieran ventanas largas pueden degradarse.
- El proceso de destilacion desde GLM-5.3-Flash puede introducir sesgos o estilos del profesor no documentados.
- Riesgo de alucinacion inherente a los modelos de 12B, no cuantificado por el autor.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Licencia "other": es imprescindible revisar los terminos de la licencia de Gemma 4 base antes de cualquier uso comercial, ya que el fine-tune hereda las restricciones del modelo original.
- Sin el proyector mmproj, el modelo pierde la capacidad de vision y se comporta como texto unicamente.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad; el autor las situa en torno a 16 GB de VRAM pero sin datos de perplexity.
- Fecha de creacion del repositorio (2026-12-12) y nomenclatura de modelos base (Gemma 4, GLM-5.3) no verificables de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdubxdev/Gemma4-12B-GLM53-Flash-it-MCFT-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset
- Coleccion de fine-tunes del autor: https://huggingface.co/collections/bdubxdev/motorclaw-finetunes-6a6ecf03beba8a409455bdb3
- Release hermano (Qwen3-8B): https://huggingface.co/bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
