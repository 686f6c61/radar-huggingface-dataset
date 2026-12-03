# mradermacher/Gemma-4-26B-A4B-Arabic-It-i1-GGUF

## Resumen

Gemma-4-26B-A4B-Arabic-It-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo noman-asif/Gemma-4-26B-A4B-Arabic-It, un ajuste fino de la familia Gemma 4 orientado al árabe y al dialecto saudí. El modelo base parte de una arquitectura Mixture-of-Experts (MoE) con 25.233.142.046 parámetros totales y 4B parámetros activos por token (de ahí el sufijo A4B), y ha sido especializado mediante QLoRA y DPO sobre datasets de razonamiento e instrucciones en árabe.

El propósito del ajuste es mejorar el razonamiento en cadena (chain-of-thought) y la calidad conversacional en árabe, incluyendo variantes dialectales saudíes, manteniendo capacidades bilingües árabe-inglés. El repositorio cuantizado ofrece versiones con y sin imatrix (i1) en rangos desde IQ1_S (8,4 GB) hasta Q6_K (22,7 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales.

La relevancia actual radica en la escasez de modelos abiertos con buen rendimiento en árabe y, especialmente, en dialectos regionales, combinada con la eficiencia de una arquitectura MoE que activa solo 4B parámetros. La licencia Apache 2.0 facilita su uso comercial, y el formato GGUF lo hace compatible con llama.cpp, Ollama y otros runners de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | 4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también quants estáticos en repositorio separado |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix opcional de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de la familia Gemma 4 con 25,2B parámetros totales y 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El ajuste fino se realizó mediante QLoRA sobre el dataset noman-asif/Arabic-Reasoning-Instruct-30k, orientado a instrucciones y razonamiento en árabe, seguido de una fase de DPO con noman-asif/Arabic-Preference-DPO-6k para alinear las preferencias de respuesta. Los tags del repositorio confirman soporte para vLLM y transformers.

Las cuantizaciones de este repositorio usan imatrix (importance matrix) generada a partir de datos de calibración, lo que según el autor mejora la calidad frente a cuantizaciones estáticas equivalentes en tamaño, especialmente en los rangos bajos (IQ1-IQ3). El modelo base es multimodal (el autor indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático), aunque el foco del ajuste es texto y razonamiento en árabe. No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset más allá de sus nombres y tamaños.

## Capacidades

- Generación de texto conversacional en árabe estándar y dialecto saudí, además de inglés.
- Razonamiento en cadena (chain-of-thought) reforzado mediante el ajuste con datos de razonamiento en árabe.
- Capacidades multimodales heredadas del modelo base Gemma 4 (visión), con ficheros mmproj en el repositorio estático si están disponibles.
- Soporte de tool calling / function calling heredado del modelo base (no verificado explícitamente en la model card del cuantizador).
- Compatibilidad con vLLM y transformers para despliegue en servidor, y con llama.cpp/Ollama vía GGUF.
- Alineación de preferencias mediante DPO para respuestas más útiles y seguras en árabe.
- Capacidad de ejecución en hardware de consumo gracias a las cuantizaciones de 1 a 6 bits.

## Casos de uso

- **Atención al cliente en árabe y dialecto saudí**: el ajuste específico en dialecto saudí permite gestionar conversaciones multi-turno con usuarios de la región del Golfo, donde los modelos genéricos suelen degradar hacia árabe estándar o mezclar idiomas.
- **Asistentes de razonamiento en árabe**: el entrenamiento con Arabic-Reasoning-Instruct-30k lo hace adecuado para tareas de resolución de problemas paso a paso, explicaciones matemáticas y análisis lógico en árabe, con la traza de razonamiento visible.
- **Despliegue en local con llama.cpp u Ollama**: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,6 GB) permiten ejecutar el modelo en una RTX 4090 de 24 GB o en dos GPUs de 12 GB, útil para prototipado y entornos sin conexión.
- **Procesamiento de documentos y OCR asistido en árabe**: al heredar capacidades de visión del modelo base, puede emplearse para extraer y razonar sobre texto en imágenes o PDFs escaneados en árabe, usando los ficheros mmproj del repositorio estático.
- **Generación de contenido y traducción árabe-inglés**: el bilingüismo del ajuste permite tareas de traducción, resumen y reescritura con registro dialectal, útil para medios de comunicación o marketing regional.
- **Investigación en ajuste fino multilingüe**: el repositorio documenta la receta QLoRA + DPO sobre un MoE, lo que sirve como referencia reproducible para experimentos de adaptación a idiomas de bajos recursos.
- **Servicio de inferencia con vLLM**: para cargas concurrentes en servidor, vLLM con cuantización FP16/BF16 del modelo base (no las GGUF) ofrece mayor throughput; las GGUF son más adecuadas para llama.cpp y despliegues de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización. IQ1_S ≈ 8,4 GB; IQ2_M ≈ 10,5 GB; IQ3_M ≈ 12,5 GB; IQ4_XS ≈ 14,0 GB; Q4_K_S ≈ 15,6 GB; Q4_K_M ≈ 16,9 GB; Q5_K_M ≈ 19,2 GB; Q6_K ≈ 22,7 GB. Hay que sumar overhead de contexto KV cache.
- **GPU recomendadas**: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para FP16/BF16 del modelo base y alta concurrencia con vLLM.
- **Cabe en GPU de consumo**: sí, en RTX 4090/3090 con Q4-Q5; en GPUs de 12 GB con IQ2-IQ3; en GPUs de 8 GB solo con IQ1, con calidad degradada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio (GGUF); vLLM y transformers para el modelo base en FP16/BF16.
- **Latencia y throughput**: no disponibles en la información proporcionada. Al ser MoE con 4B activos, el throughput esperado es superior al de un denso de 25B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-It (este) | 25,2B totales / 4B activos | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste árabe + dialecto saudí, QLoRA + DPO |
| Gemma 4 base (26B-A4B) | 25,2B totales / 4B activos | no disponible | Apache 2.0 | safetensors | Multilingüe general, sin especialización árabe |
| Modelos árabes densos de ~7B (p. ej. variantes de la familia Jais/AceGPT) | ~7B | variable | variable | safetensors, GGUF | Menor tamaño, sin MoE; rendimiento en dialecto saudí no verificado |
| Modelos MoE abiertos de ~20-30B (p. ej. Mixtral 8x7B) | ~47B totales / ~13B activos | 32k típico | Apache 2.0 | safetensors, GGUF | Más parámetros activos, menor especialización en árabe |

La comparación con modelos árabes específicos no puede cuantificarse sin benchmarks publicados; los datos de la tabla reflejan únicamente parámetros, licencia y formato.

## Limitaciones y advertencias

- **Sesgos**: no se documentan evaluaciones de sesgo; el ajuste sobre un dataset árabe concreto puede introducir sesgos regionales (dialecto saudí) y de dominio.
- **Alucinación**: como todo LLM, puede generar contenido factualmente incorrecto, especialmente en razonamiento largo en cadena; no hay evaluaciones de fidelidad publicadas.
- **Contexto e idioma**: la longitud de contexto no está documentada en la información disponible; el ajuste está centrado en árabe e inglés, por lo que el rendimiento en otros idiomas puede degradarse.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Gemma 4 y de los datasets de ajuste antes de producción.
- **Cuantizaciones de baja precisión**: IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para producción se recomienda Q4_K_M o superior.
- **Visión**: los ficheros mmproj están en el repositorio estático, no en este; el soporte multimodal debe verificarse empíricamente.
- **Datos de entrenamiento**: no se detalla la composición exacta ni el número de tokens, lo que dificulta reproducir el ajuste o evaluar cobertura.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-It-i1-GGUF
- Repositorio de quants estáticos: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-It-GGUF
- Modelo base: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Dataset de razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-26B-A4B-Arabic-It-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
