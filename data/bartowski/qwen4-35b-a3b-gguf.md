# bartowski/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo chat desarrollado por el equipo Qwen (Alibaba). Se construye sobre la arquitectura Qwen4, que combina atención lineal e híbrida con un backbone de lenguaje de tipo mixture-of-experts (MoE). El checkpoint fuente declara 57B parámetros totales, con 35B activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama alta de modelos abiertos con activación eficiente.

La ficha que nos ocupa no es el modelo original, sino la colección de cuantizaciones GGUF publicada por bartowski, un referente habitual en la comunidad de llama.cpp. Emplea la release b12969 de llama.cpp y calibración imatrix, e incluye decodificación especulativa mediante MTP (multi-token prediction). El repositorio ocupa 965 GB e incluye desde bf16 hasta IQ1_M, con Q4_K_M (37,31 GB) como opción equilibrada recomendada.

Es relevante porque permite ejecutar un modelo de 57B parámetros con capacidades multimodales y agenticas en hardware de consumo o en servidores modestos, gracias a la combinación de cuantización agresiva y activación dispersa. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + sparse attention) con backbone MoE; modelo vision-language |
| Parametros totales | 56.376.690.560 (≈57B en checkpoint fuente; el nombre comercial indica 35B) |
| Parametros activos | 3B por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, IQ4_XS, Q4_0, IQ3_M, Q3_K_L, Q3_K_M, IQ3_XS, Q3_K_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4, descrita en la model card como un híbrido de atención lineal y sparse attention con un backbone de lenguaje MoE. Esta combinación busca reducir el coste computacional del mecanismo de atención en secuencias largas mientras mantiene capacidad expresiva. El checkpoint fuente declara 57B parámetros totales con 3B activos por token, lo que implica un ratio de activación muy bajo y, en teoría, un throughput alto en inferencia.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí se confirma el soporte de decodificación especulativa mediante MTP (multi-token prediction), una innovación que permite generar varios tokens por paso y acelerar la inferencia. Las cuantizaciones de bartowski emplean calibración imatrix y publican métricas de perplejidad y KLD por fichero, lo que permite elegir el compromiso tamaño/calidad con datos objetivos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (modelo vision-language), aunque la model card del GGUF indica entrada de texto; conviene verificar el soporte multimodal efectivo en la página del modelo base.
- Razonamiento paso a paso opcional (modo de razonamiento activable).
- Trabajo agentico de largo horizonte (long-horizon agentic work) según la model card.
- Decodificación especulativa vía MTP para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistentes conversacionales de atención al cliente: el modelo puede mantener diálogos multi-turno y, gracias a su naturaleza MoE con solo 3B parámetros activos, responder con latencia contenida en servidores con una sola GPU.
- Agentes autónomos de largo horizonte: la model card menciona explícitamente el trabajo agentico prolongado, por lo que encaja en pipelines que encadenan varias herramientas y pasos de razonamiento.
- Análisis de documentos con imágenes: al ser vision-language, puede extraer información de capturas, gráficos o formularios combinándolos con texto.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (37,31 GB) permite ejecutarlo en una RTX 4090 de 24 GB solo si se reparte entre GPU y CPU, o en GPUs de 48 GB en adelante.
- Prototipado e investigación en local: la colección GGUF con métricas de KLD y perplejidad facilita comparar calidades entre cuantizaciones antes de fijar una para producción.
- Generación de código y razonamiento técnico: aunque no se detalla en la información, un modelo de esta escala con modo de razonamiento es adecuado para tareas de programación y matemáticas; conviene validarlo con benchmarks propios.
- Servicio de inferencia autoalojado con llama.cpp u Ollama: la disponibilidad de cuantizaciones desde IQ1_M hasta bf16 permite ajustar el coste de memoria al presupuesto de cada equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del GGUF solo incluye métricas de calidad de cuantización (perplejidad y KLD), que se resumen a continuación para las variantes más relevantes:

| Cuantizacion | Tamano | bpw | PPL | KLD medio | Same top-p |
|---|---|---|---|---|---|
| Q8_0 | 60,00 GB | 8,51 | 7,54 | 0,0287 | 93,2% |
| Q6_K | 53,34 GB | 7,57 | 7,53 | 0,0310 | 93,0% |
| Q5_K_M | 43,15 GB | 6,12 | 7,53 | 0,0381 | 92,3% |
| Q4_K_M | 37,31 GB | 5,29 | 7,52 | 0,0586 | 90,4% |
| IQ4_XS | 32,23 GB | 4,57 | 7,58 | 0,0661 | 89,8% |
| Q3_K_M | 29,72 GB | 4,22 | 7,68 | 0,1291 | 85,9% |
| Q2_K | 26,32 GB | 3,74 | 7,97 | 0,2840 | 79,3% |
| IQ1_M | 21,80 GB | 3,09 | 10,27 | 0,6980 | 68,0% |

## Requisitos de hardware

- VRAM estimada: desde ~22 GB con IQ1_M hasta ~113 GB con bf16. Para Q4_K_M se necesitan ~37 GB de memoria total (GPU + RAM si se hace offload).
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; A6000/L40S de 48 GB para Q4_K_M y Q5; RTX 4090 (24 GB) solo para cuantizaciones de 2-3 bits o con offload parcial a CPU.
- GPU de consumo: sí es viable en RTX 4090, RTX 3090 y GPUs de 24 GB con cuantizaciones IQ2/IQ3, a costa de pérdida de calidad (KLD entre 0,14 y 0,40).
- Opciones de despliegue: llama.cpp (release b12969 o superior), Ollama, y servidores compatibles con endpoints (el repo está marcado como endpoints_compatible). vLLM y TGI requerirían los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada. El bajo número de parámetros activos (3B) y el soporte de MTP sugieren un throughput superior al de un modelo denso de 57B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | ~57B | 3B | no disponible | Apache 2.0 | GGUF / safetensors |
| Alternativas de la misma categoría MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del GGUF indica entrada de texto, mientras que la descripción del modelo base habla de vision-language; conviene verificar el soporte multimodal real antes de usarlo con imágenes.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Las cuantizaciones por debajo de Q3 muestran un aumento notable de KLD (0,13 en Q3_K_M, 0,28 en Q2_K, 0,70 en IQ1_M); bartowski marca Q3_K_S e IQ1_M como no recomendadas.
- El repositorio ocupa 965 GB; descargar la colección completa no es práctico, hay que seleccionar ficheros concretos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener términos adicionales que conviene revisar en su página.
- No se dispone de información sobre longitud de contexto, tool calling ni rendimiento en producción, lo que exige validación propia antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release de llama.cpp utilizada: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
