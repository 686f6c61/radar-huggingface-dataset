# mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1, un ajuste fino de la familia Gemma 4 de Google orientado a roleplay, escritura creativa y contenido sin censura (NSFW). El modelo ha sido destilado de una LoRA fusionada sobre la base Gemma 4 de 31B, con un enfoque declarado en la model card hacia roleplay conversacional y escritura creativa sin restricciones. La cuantizacion la firma mradermacher, un publicador habitual de quants GGUF en Hugging Face.

El modelo cuenta con 30.697.345.596 parametros reales en safetensors (aproximadamente 30,7B) y se distribuye bajo licencia Apache 2.0. La model card lo etiqueta como modelo de vision (menciona ficheros mmproj en el repositorio estatico), aunque no se detallan las capacidades multimodales ni la arquitectura interna mas alla de la referencia a la familia Gemma 4.

La relevancia de esta ficha radica en su caracter practico: es un ejemplo de modelo comunitario especializado en roleplay sin censura, distribuido en un amplio abanico de cuantizaciones GGUF (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB) pensadas para ejecucion local con llama.cpp y frontends como SillyTavern. No obstante, la informacion tecnica publicada es muy limitada: no hay datos de entrenamiento, benchmarks ni especificaciones de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags); detalles no disponibles |
| Parametros totales | 30.697.345.596 (aprox. 30,7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix/weighted) |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en bfloat16 |
| Tamano del repo | 334,8 GB |
| Modelo base | applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Gemma 4 (transformer denso de aproximadamente 30,7B parametros). El modelo base es un ajuste fino de Gemma 4 mediante una LoRA fusionada, segun el tag lora-merged, orientada a roleplay, escritura creativa y contenido sin censura. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La model card del cuantizador no aporta detalles adicionales sobre el entrenamiento del modelo base. Se indica que las cuantizaciones son de tipo imatrix/weighted, generadas con un fichero imatrix propio, lo que sugiere un proceso de calibracion para preservar la calidad en cuantizaciones agresivas. Tambien se menciona que el modelo es de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico de cuantizaciones, aunque no se confirma su presencia ni sus caracteristicas.

## Capacidades

- Generacion de texto conversacional orientada a roleplay multi-turno.
- Escritura creativa y narrativa, incluyendo ficcion sin restricciones de contenido.
- Contenido NSFW y sin censura, segun los tags del modelo (nsfw, uncensored).
- Integracion con frontends de rol como SillyTavern (tag sillytavern).
- Capacidad multimodal potencial (vision) segun la model card, aunque sin confirmacion de ficheros mmproj ni detalles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado en la model card; resto no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo esta disenado para mantener personajes y conversaciones multi-turno en frontends como SillyTavern, con cuantizaciones desde 7,3 GB que permiten ejecucion en hardware modesto.
- Escritura creativa de ficcion: util para generar narrativa larga, dialogos y escenas descriptivas sin las restricciones de contenido de los modelos alineados convencionales.
- Prototipado de experiencias interactivas: desarrolladores que construyen juegos de texto o narrativa interactiva pueden usar el modelo para generar respuestas de personajes no jugadores con cuantizaciones Q4_K_M de 18,8 GB.
- Investigacion sobre alineamiento y censura: util como caso de estudio de modelos "uncensored" y de los compromisos entre alineamiento y utilidad creativa.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones IQ4_XS (16,8 GB) y Q4_K_S (17,9 GB) caben en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local sin dependencia de la nube.
- Evaluacion de tecnicas de cuantizacion: el amplio catalogo de quants (desde IQ1 hasta Q6_K) permite comparar la degradacion de calidad segun el nivel de compresion en tareas de generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Valores orientativos: IQ1_S ~7,3 GB, IQ2_M ~11,0 GB, IQ3_M ~14,5 GB, IQ4_XS ~16,8 GB, Q4_K_M ~18,8 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q5_K_M; A100/H100 para Q6_K o para servir el modelo base en bfloat16 (aprox. 61 GB en pesos).
- Cabe en GPU consumer: si, en GPUs de 16-24 GB con cuantizaciones IQ3/IQ4; en GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2 de baja calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y frontends compatibles con GGUF como SillyTavern. No hay confirmacion de soporte en vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1 (este) | 30,7B | No disponible | Apache 2.0 | Roleplay NSFW sin censura |
| Gemma 4 base (31B) | ~31B | No disponible | Gemma license (no Apache) | Modelo generalista alineado |
| Otros roleplay GGUF de la comunidad | Variable | Variable | Variable | Roleplay sin censura |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal frente al Gemma 4 base es el ajuste fino para roleplay sin censura y la licencia Apache 2.0 declarada, frente a la licencia Gemma del modelo original.

## Limitaciones y advertencias

- Contenido NSFW y sin censura: el modelo esta disenado para generar contenido adulto y sin filtros; no es apto para entornos productivos generalistas ni para usuarios menores.
- Riesgo de alucinacion: al ser un modelo de roleplay sin datos de evaluacion publicados, no hay garantias sobre la fidelidad factual.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita la planificacion de despliegues con conversaciones largas.
- Licencia: Apache 2.0 declarada, pero conviene verificar la compatibilidad con la licencia del Gemma 4 base, que puede imponer restricciones adicionales.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate".
- Vision: la model card menciona capacidades de vision pero no se confirma la disponibilidad de ficheros mmproj ni su calidad.
- Sin benchmarks: no hay datos objetivos de rendimiento para comparar con alternativas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
