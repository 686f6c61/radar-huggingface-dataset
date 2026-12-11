# hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-8bit es una cuantizacion en formato MLX de 8 bits del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante sin censura del modelo Kanana 2 de 1.300 millones de parametros desarrollado originalmente por Kakao (Korea). El modelo base emplea la arquitectura step3p5 y esta orientado a generacion de texto conversacional en coreano e ingles. Esta version concreta la publica el usuario hletrd y esta pensada para ejecutarse directamente en Apple Silicon mediante la libreria mlx-lm.

El interes de esta ficha reside en que es una cuantizacion de alta fidelidad: mantiene las 224 proyecciones lineales del decodificador a 8 bits con group_size=64 y conserva los embeddings y la cabeza de salida (lm_head) tambien a 8 bits. Segun la model card, aplica una tecnica de cuantizacion basada en Full-Hessian de dos pasadas con OBS y un refit acoplado de escala y sesgo mediante Gauss-Seidel de 4 barridos, lo que reduce el error de la matriz Hessiana un 85,2 % frente a la cuantizacion RTN (round-to-nearest). El resultado es un artefacto de 1,55 GB que conserva una fidelidad muy alta respecto a la referencia BF16.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional bilingue coreano-ingles en equipos Apple sin GPU dedicada, con una perdida de calidad medida muy baja (KL media de 0,001771 y top-1 superior al 97 % en los tres conjuntos de evaluacion). No obstante, conviene tener en cuenta que se trata de un modelo pequeno (1.455 millones de parametros), sin vision ni audio (los encoders correspondientes se omiten en esta cuantizacion) y con una licencia propia que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer decoder-only, segun la model card) |
| Parametros totales | 1.455.663.872 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (group_size=64); existen variantes 6-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX, libreria mlx-lm >= 0.31.3) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1.455 millones de parametros con arquitectura step3p5, orientado a generacion de texto y conversacion. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia al modelo base original y no esta disponible en la informacion proporcionada.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion. Las 224 proyecciones lineales del decodificador se cuantizan a 8 bits con group_size=64 aplicando Full-Hessian de dos pasadas con OBS (Optimal Brain Surgeon) y un refit acoplado de escala y sesgo mediante Gauss-Seidel de 4 barridos, lo que segun el autor reduce el error de la matriz Hessiana un 85,2 % frente a RTN. Los tensores model.embed_tokens y lm_head se mantienen tambien a 8 bits con group_size=64. Los encoders de vision y audio del modelo base se omiten en esta cuantizacion, por lo que el artefacto es exclusivamente de texto.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento basico y respuesta a preguntas (la model card incluye un ejemplo de pregunta sobre la capital de Corea del Sur).
- Generacion de codigo y matematicas: no se documenta de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles segun los metadatos del modelo.
- Capacidad de "uncensored": el modelo base ha sido modificado para reducir rechazos en contenido sensible, segun el nombre del modelo base.
- Vision y audio: no soportados en esta cuantizacion (encoders omitidos).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm en Apple Silicon y ocupa 1,55 GB, lo que permite tener un chatbot bilingue coreano-ingles en memoria sin GPU dedicada.
- Prototipado rapido de aplicaciones de texto en equipos de desarrollo: al caber en cualquier Mac con Apple Silicon, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Traduccion y asistencia de escritura coreano-ingles: el modelo esta entrenado en ambos idiomas y puede usarse para reescritura, resumen o generacion de borradores en esos dos idiomas.
- Generacion de contenido creativo sin filtros: la variante uncensored permite explorar narrativa o guiones con menos restricciones de rechazo, siempre que se cumplan los terminos de la licencia.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica variantes de 8, 6, 4 y 3 bits con metricas KL y top-1, lo que lo convierte en un caso de estudio util para investigar el impacto de la cuantizacion en modelos pequenos.
- Despliegue en entornos con memoria limitada: la variante de 8 bits es la de mayor fidelidad, pero las de 4 y 3 bits (0,98 GB y 0,84 GB) permiten ejecutar el modelo en dispositivos con menos RAM a costa de una perdida de calidad medible.
- Educacion e investigacion: sirve como ejemplo reproducible de pipeline de cuantizacion MLX con evaluacion de fidelidad (KL, top-1) sobre WikiText-2, Chat y un conjunto bilingue held-out.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto a la referencia MLX BF16, medidas sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue held-out (39x512). No se aportan resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Tier | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 | 97,51 % | 0,001334 | 98,17 % | 0,001827 | 97,69 % | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 | 95,83 % | 0,004215 | 96,86 % | 0,005333 | 96,11 % | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 | 88,96 % | 0,039666 | 90,67 % | 0,052364 | 88,43 % | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 | 75,38 % | 0,226546 | 77,77 % | 0,296489 | 74,37 % | 0,250833 | 7/7 |

La referencia BF16 obtiene un control de auto-KL de 0,000000 y 6 de 7 respuestas correctas. La variante de 8 bits mantiene un top-1 superior al 97 % en los tres conjuntos, mientras que la de 3 bits cae por debajo del 78 %.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,55 GB de pesos en 8 bits, mas overhead de activaciones y contexto (estimacion no publicada en la model card).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm; no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA requeriria conversion a otro formato (no incluida en este repo).
- Opciones de despliegue: mlx-lm >= 0.31.3 (comando python -m mlx_lm generate); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.455 M | no disponible | MLX safetensors 8-bit | kanana-open-license | Hugging Face (0 descargas) |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.455 M | no disponible | MLX safetensors 4-bit | kanana-open-license | Hugging Face |
| kanana-2-o-1.3b-Uncensored (base) | 1.455 M | no disponible | safetensors | kanana-open-license | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar con modelos de otros autores de tamano similar (por ejemplo, Qwen, Llama o Gemma de ~1-2B). La comparativa se limita a las variantes del mismo autor publicadas en la model card.

## Limitaciones y advertencias

- Modelo de solo 1.455 millones de parametros: su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano; no se han publicado benchmarks de capacidad que lo confirmen.
- Sesgos conocidos: no documentados en la informacion disponible; al ser una variante uncensored, puede generar contenido sensible u ofensivo sin los filtros habituales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje pequenos; no se aportan evaluaciones de factualidad.
- Limitaciones de contexto e idioma: solo coreano e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la Kanana Open License Agreement puede imponer condiciones al uso comercial; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de desplegar en produccion.
- Exclusivo para Apple Silicon: el formato MLX no es portable directamente a CUDA ni a CPU generica sin conversion.
- Sin vision ni audio: los encoders correspondientes se omiten en esta cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- Fecha de creacion en los metadatos (2026-12-11) posterior a la fecha habitual de publicacion de modelos; conviene verificar la autenticidad y procedencia del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Modelo base (sin cuantizar): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md (en el repositorio del modelo): ./BENCHMARKS.md
- accuracy-by-size.csv (en el repositorio del modelo): ./accuracy-by-size.csv
- LICENSE (en el repositorio del modelo): ./LICENSE
- AIHUB_DATASETS.md (en el repositorio del modelo): ./AIHUB_DATASETS.md
- NOTICE (en el repositorio del modelo): ./NOTICE
