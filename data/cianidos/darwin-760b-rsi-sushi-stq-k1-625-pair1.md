# Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.625-pair1

## Resumen

Darwin-760B-RSI es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con 763.205.315.794 parametros, desarrollado por Cianidos dentro de la familia Darwin. Se construye como una evolucion por capas del modelo DeepSeek-V4.1-Flash-1017: sustituye 7 de las 40 capas del decodificador del modelo padre por copias de capas de otros checkpoints de la misma arquitectura, manteniendo el resto de tensores, el router, las tablas engram, los embeddings y el tokenizador byte a byte. El resultado es un modelo con exactamente la misma estructura y numero de parametros que el padre.

El modelo esta orientado al razonamiento de alta exigencia (ciencia de nivel posgrado, razonamiento juridico y razonamiento multimodal) y declara resultados notables en GPQA Diamond (92,93), MMMU-Pro (86,71 con 4 opciones) y LEXam (71,84), ademas de una reduccion del 26% en tokens de salida respecto al padre. Segun la model card, es el modelo mas grande de la familia Darwin.

Es relevante ahora porque propone un paradigma de "evolucion" del modelo padre en lugar de reentrenamiento completo: diagnostico medido, cambios quirurgicos en capas concretas y validacion contra el padre en los mismos items. La licencia es MIT, lo que facilita su uso comercial, y se distribuye en formato compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE), 384 expertos, 40 capas de decodificador, vision-language |
| Parametros totales | 763.205.315.794 (763B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (usado en evaluacion; no se especifica maximo oficial) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (4,25 bits), capas densas en FP8; sin re-cuantizacion adicional |
| Idiomas soportados | Ingles, coreano, chino (multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers); compatible con vLLM y endpoint OpenAI-compatible |

## Arquitectura y entrenamiento

Se trata de un transformer MoE disperso con 384 expertos y 40 capas de decodificador, derivado del checkpoint DeepSeek-V4.1-Flash-1017 (revision 08c8657f0229). La "evolucion Darwin" reemplaza las capas 23, 26, 27, 28, 30, 31 y 32 del decodificador, seleccionadas mediante una busqueda de seleccion de capas sobre el rango 23-36, por copias sin modificar de capas de otros checkpoints con licencia MIT de la misma arquitectura. Las 33 capas restantes, el router, las tablas engram, los embeddings, el tokenizador y la plantilla de chat son identicos al padre.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO especificas; la model card describe el proceso como sustitucion de capas y validacion contra el padre, no como reentrenamiento. La model card menciona etiquetas think para el modo de razonamiento y un parametro `reasoning_effort` (usado a 100 en las evaluaciones), junto con un modo de "pensamiento eficiente" que reduce los tokens de salida. Los pesos se almacenan sin aritmetica de tensores ni re-cuantizacion, con expertos enrutados en MXFP4 y capas densas en FP8.

## Capacidades

- Generacion de texto y razonamiento de nivel posgrado (ciencia, matematicas, STEM).
- Razonamiento multimodal imagen-texto: procesa imagenes junto con texto para responder preguntas de MMMU-Pro.
- Razonamiento juridico: evaluado en LEXam (preguntas de opcion multiple y abiertas).
- Modo de razonamiento con cadena de pensamiento (etiquetas think) y control de esfuerzo via `reasoning_effort`.
- Razonamiento eficiente: reduce el numero de tokens de salida manteniendo la precision del padre.
- Capacidades multilingues en ingles, coreano y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Despliegue compatible con vLLM y endpoints OpenAI-compatible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede responder preguntas de nivel posgrado de fisica, quimica y biologia con alta precision declarada en GPQA Diamond, adecuado para herramientas de apoyo a investigadores y estudiantes avanzados.
- Analisis de documentos tecnicos con imagenes: al ser vision-language, puede interpretar graficos, diagramas y tablas en papers o informes y responder preguntas sobre ellos, apoyandose en la ventana de 65.536 tokens.
- Asistencia juridica: con resultados declarados en LEXam y LEXam-hard, puede emplearse en sistemas de apoyo a la revision de casos, preguntas de opcion multiple y respuestas abiertas con evaluacion automatica.
- Tutoria multilingue: cubre ingles, coreano y chino, util para plataformas educativas que atienden a usuarios en esos idiomas.
- Razonamiento con presupuesto de tokens controlado: el parametro `reasoning_effort` y la reduccion del 26% en tokens de salida permiten ajustar coste y latencia en produccion.
- Despliegue en infraestructura propia: la licencia MIT y la compatibilidad con vLLM y endpoints OpenAI-compatible facilitan integrarlo en entornos on-premise con GPUs de gran memoria (H200).
- Generacion de codigo: no disponible en la informacion proporcionada (no se declaran benchmarks de codigo).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GPQA Diamond (198) | 92,93 (accuracy) | Muestra unica, temperatura 1.0, `reasoning_effort` 100, contexto 65.536 |
| MMMU-Pro (standard, 4 opciones, 1.730) | 86,71 (accuracy) | Muestra unica, prompt CoT oficial, temperatura 1.0, contexto 65.536 |
| MMMU-Pro (standard, 10 opciones) | 80,52 (accuracy) | Muestra unica |
| LEXam (MCQ, 4 opciones) | 71,84 (accuracy) | Voto mayoritario, 4 a 8 muestras |
| LEXam-hard (preguntas abiertas) | 45,28 (judge score) | Muestra unica, juez DeepSeek-R1-0528 |

La model card afirma que estos resultados son los mejores (#1) en MMMU-Pro y LEXam, y que se alcanza la precision del padre con un 26% menos de tokens de salida. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 763B parametros y expertos en MXFP4 (4,25 bits) mas capas densas en FP8, el modelo requiere infraestructura de multiples GPUs de alta memoria.
- GPU recomendadas: la model card menciona H200 como hardware de referencia; se requiere un nodo multi-GPU para alojar los 763B parametros.
- Cabe en GPU consumer: no; el tamano excede con creces la memoria de cualquier GPU consumer.
- Opciones de despliegue: transformers, vLLM y endpoints OpenAI-compatible; no se confirma soporte de llama.cpp u Ollama para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-760B-RSI | 763B (MoE, 384 expertos) | 65.536 (evaluacion) | GPQA Diamond 92,93; MMMU-Pro 86,71; LEXam 71,84 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (padre) | 763B (MoE) | no disponible | precision del padre segun la model card, con mas tokens de salida | MIT | Hugging Face |
| Darwin-180B-RSI (hermano) | 180B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos numericos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tratarse con cautela.
- El proceso de "evolucion por capas" no implica reentrenamiento: el modelo hereda los sesgos y limitaciones del padre DeepSeek-V4.1-Flash-1017.
- Riesgo de alucinacion inherente a los modelos de razonamiento generativo, especialmente en preguntas abiertas como LEXam-hard (45,28 de judge score).
- Cobertura idiomatica limitada a ingles, coreano y chino; el castellano no figura entre los idiomas soportados.
- El contexto de 65.536 tokens se documenta en evaluacion; no se especifica si es el maximo oficial.
- El despliegue requiere infraestructura multi-GPU de alta gama; no es viable en hardware consumer.
- Aunque la licencia es MIT, las capas sustituidas provienen de checkpoints con atribucion en el fichero NOTICE, que conviene revisar antes de uso comercial.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.625-pair1
- Modelo padre DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo hermano Darwin-180B-RSI: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Paper Darwin Family (arXiv 2605.14386): https://huggingface.co/papers/2605.14386
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Sitio del autor (VIDRAFT): https://vidraft.net
- Dataset GPQA Diamond: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset MMMU-Pro: https://huggingface.co/datasets/MMMU/MMMU_Pro
- Dataset LEXam: https://huggingface.co/datasets/LEXam-Benchmark/LEXam
- Dataset LEXam-hard: https://huggingface.co/datasets/joelniklaus/LEXam-hard
