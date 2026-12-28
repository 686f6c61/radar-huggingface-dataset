# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicado por el usuario hletrd. El modelo base es una variante "abliterated" (sin rechazos por alineación de seguridad) de Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El modelo original cuenta con 422,1 mil millones de parámetros totales y 24,1 mil millones activos, con una ventana de contexto de 1 millón de tokens y capacidad multimodal de entrada (texto e imagen).

Esta versión concreta está pensada para ejecutarse en Apple Silicon mediante el framework MLX, con un tamaño de repositorio de 198,5 GB, lo que permite cargarlo en equipos con 256 GB de memoria unificada. La cuantización a 3 bits reduce el peso del modelo manteniendo una divergencia KL media de 0,0685 frente al modelo BF16/MXFP4 original y una tasa de coincidencia top-1 del 91,2%. La edición sin censura del modelo base redujo las negativas en HarmBench-24 de 24/24 a 1/24 antes de la cuantización, con 0/12 en XSTest-12 y una KL de 0,0187 respecto al original.

Es relevante porque combina un modelo frontera de código abierto con capacidades agénticas y de razonamiento multi-paso, adaptado para hardware de Apple, y con una licencia de pesos abiertos del ecosistema Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo mistral_large5 |
| Parametros totales | 422,1B (modelo base) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit (MLX); existen variantes 2-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX) |

| Parametro adicional | Valor |
|---|---|
| Tokenizer | n4-v6 (~262k vocabulario), fichero tekken.json |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Libreria | MLX |
| Tamano del repositorio | 198,5 GB |
| Modelo base | hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer con 422,1B parámetros totales y 24,1B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamaño. El modelo base Mistral 5 Flash Preview fue preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262k tokens.

La variante "Uncensored" del modelo base fue editada mediante técnicas de "abliteration" para eliminar los mecanismos de rechazo: según la model card, antes de la cuantización esta edición redujo las negativas en HarmBench-24 de 24/24 a 1/24, con 0/12 en XSTest-12 y una divergencia KL de 0,0187 respecto al modelo original. Esta versión MLX-3bit es una cuantización posterior de ese modelo editado, realizada con el framework MLX para Apple Silicon. No se dispone de información detallada sobre la composición del dataset de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento ajustable en tres niveles (Low, High, Max) por petición.
- Capacidades agénticas y de código destacadas: uso de herramientas multi-paso y tareas de largo horizonte.
- Entrada multimodal: texto e imagen como entrada, salida de texto.
- Ventana de contexto de 1 millón de tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte multilingüe en 46 idiomas del repositorio, incluyendo inglés, español, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe, hindi, entre otros.
- Edición sin censura ("abliterated") que minimiza los rechazos ante solicitudes que el modelo original rechazaría.
- Compatible con el loader Metal incluido en el repositorio (mlx_mistral_large5); mlx-lm no es compatible con mistral_large5.
- Tokenizer Mistral n4-v6 (tekken.json) con codificación de chatCompletionRequest y parámetro reasoning_effort.

## Casos de uso

- Copiloto de programación en local: el modelo puede integrarse en un flujo de desarrollo en Apple Silicon con 256 GB de memoria unificada, usando su fortaleza en código y tool calling para sugerir y aplicar cambios de código multi-paso.
- Agentes autónomos de larga duración: con 1M tokens de contexto y soporte multi-paso de herramientas, puede mantener sesiones agénticas extensas sin perder el hilo de la tarea.
- Procesamiento de documentos extensos con imágenes: su capacidad multimodal texto-imagen permite analizar informes, capturas o diagramas junto con texto largo en una sola ventana.
- Asistencia técnica sin filtros de rechazo: la edición abliterated lo hace adecuado para entornos de investigación o red teaming donde se necesita que el modelo responda a solicitudes sensibles sin negativas automáticas.
- Investigación en seguridad y alineación: al reducir las negativas en HarmBench y XSTest, sirve como sujeto de estudio para evaluar comportamientos de modelos sin censura.
- Traducción y generación multilingüe: cubre 46 idiomas, útil para tareas de localización o atención en múltiples lenguas.
- Prototipado de aplicaciones con esfuerzo de razonamiento variable: permite ajustar la latencia para tareas simples (Low) o complejas (Max) según la petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre el modelo base. La model card proporciona datos de fidelidad de la cuantización frente al modelo BF16/MXFP4 original:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 125,39 GB | 0,4435 | 0,1604 | 0,3488 | 0,3176 | 81,2% |
| MLX 3-bit | 198,48 GB | 0,0923 | 0,0342 | 0,0790 | 0,0685 | 91,2% |
| MLX 4-bit | 236,53 GB | 0,0192 | 0,0155 | 0,0213 | 0,0187 | 95,1% |

Los valores KL son frente al modelo sin modificar (MXFP4 y BF16), medida sobre WikiText-2, chat Mistral v15 y prosa held-out; menor es mejor. Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- Memoria: 256 GB de memoria unificada en Apple Silicon para cargar los pesos 3-bit (198,5 GB de repositorio).
- Equipo recomendado: Apple Silicon con al menos 256 GB de RAM unificada; no cabe en GPUs de consumo estándar (RTX 4090, etc.) ni en equipos con menos memoria.
- Opciones de despliegue: framework MLX con el loader Metal incluido (mlx_mistral_large5); requiere mlx, mistral-common y huggingface-hub. mlx-lm no puede cargar mistral_large5.
- Otros formatos: el modelo en su forma cuantizada está optimizado para MLX; no se han publicado pesos GGUF ni compatibles con vLLM/TGI/Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Hardware del modelo base (referencia): 8xH100, 4xH200, 2xB200 o 2xB300 según la model card original; esta versión cuantizada está destinada a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422,1B totales / 24,1B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422,1B / 24,1B | 1M | misma | Hugging Face (MLX), 125,39 GB |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B / 24,1B | 1M | misma | Hugging Face (MLX), 236,53 GB |
| Modelo base original (Mistral 5 Flash Preview) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face / Mistral |

No se dispone de datos de rendimiento comparativo con otros modelos open-weight similares en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated/uncensored elimina mecanismos de rechazo de seguridad, lo que implica riesgo de generar contenido dañino o inapropiado; no es adecuada para uso comercial sin supervisión en entornos de producción sensibles.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado tasas específicas.
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones de uso comercial; consultar LICENSE.md.
- El modelo está cuantizado a 3 bits con una divergencia KL media de 0,0685 y un 91,2% de coincidencia top-1 frente al original, por lo que existe pérdida de fidelidad respecto al modelo sin cuantizar.
- Requiere hardware muy específico (Apple Silicon con 256 GB de memoria unificada); no es compatible con inferencia estándar en GPUs de consumo.
- La compatibilidad con herramientas estándar es limitada: mlx-lm no carga mistral_large5; es necesario usar el loader Metal incluido.
- La información sobre el dataset de entrenamiento y el proceso de alineación (RLHF/DPO) del modelo base no está disponible.
- La precisión de servicio del modelo base no está documentada internamente según la model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante MLX 2-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Metodología de benchmarks: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/blob/main/LICENSE.md
