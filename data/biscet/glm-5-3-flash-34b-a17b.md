# biscet/GLM-5.3-Flash-34B-A17B

## Resumen

GLM-5.3-Flash-34B-A17B es una compilación comunitaria y experimental del modelo GLM-5.3-Flash de Z.ai, publicada por el usuario biscet. Se trata de un modelo de lenguaje de solo texto con arquitectura de mezcla de expertos (MoE) dispersa que ha sido sometido a una poda estructurada de expertos mediante la técnica REAP: de los 288 expertos enrutados originales por capa se conservan únicamente 24 en cada una de las 42 capas MoE, manteniendo 8 expertos seleccionados por token. El resultado es un modelo de 34.242.727.918 parámetros totales con aproximadamente 17.330 millones de parámetros activos, empaquetado en formato GGUF con cuantización Q5_K_M (23,36 GiB).

Sobre esa base podada se han fusionado varios LoRA comunitarios (AZ con α=1, Geo3K con c=1 y RCO con c=1) y se distribuyen además adaptadores de recuperación en GGUF (N5 y N7) entrenados con LoRA de rango 8 sobre `output.weight`. El objetivo declarado del autor es recuperar capacidades de razonamiento lógico, matemáticas, Python y comprensión en ruso e inglés tras la poda agresiva de expertos, que degradó severamente el modelo original.

El modelo es relevante como experimento de compresión extrema de MoE y de inferencia local, pero sus propios resultados son modestos: en una evaluación de 50 tareas, el checkpoint N7 solo logra 1/50 aciertos estrictos (2%), con al menos 5/50 correctos bajo revisión manual. Se distribuye con licencia MIT y está pensado para ejecución local con llama.cpp, no para producción crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa, arquitectura GGUF `glm5-next` |
| Parametros totales | 34.242.727.918 |
| Parametros activos | Aproximadamente 17.330 millones (top-8 routing, incluye pesos no enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (5 bits); adaptadores LoRA en GGUF |
| Idiomas soportados | Ruso, inglés |
| Licencia | MIT |
| Formato de pesos | GGUF (base Q5_K_M de 25.081.554.496 bytes / 23,36 GiB; adaptadores de 2,54 MB y 5,09 MB) |

## Arquitectura y entrenamiento

El modelo parte de GLM-5.3-Flash de Z.ai, un transformer de mezcla de expertos con 288 expertos enrutados por capa en 42 capas MoE. La modificación principal es una poda estructurada tipo REAP basada en las estadísticas de saliencia de expertos publicadas para el modelo FP8 completo: se retienen 24 de los 288 expertos por capa y el router selecciona 8 por token. El mapa de expertos conserva los IDs originales en el orden exacto de slots del GGUF. Sobre la base podada se fusionaron los LoRA AZ (α=1), Geo3K (c=1) y RCO (c=1).

La recuperación se realizó con LoRA de rango 8 sobre `output.weight`, alpha 8 y escala 1, entrenado en lógica, matemáticas, Python y ruso/inglés. Se publican dos checkpoints: N5 (acumulado hasta la ronda 5) y N7 (acumulado, tercera y última iteración de la ronda 7), además de un incremento N5→N7 y un script `merge_n7.py` para fusionar los adaptadores en CPU y generar un GGUF autónomo. El autor indica que la evaluación completa del GGUF fusionado sigue pendiente.

## Capacidades

- Generación de texto en ruso e inglés, con soporte limitado de razonamiento lógico y matemático.
- Generación y evaluación de expresiones Python sencillas, aunque con tendencia a envolver las respuestas en funciones no solicitadas.
- Conversación multi-turno mediante plantilla de chat incluida en el GGUF.
- Inferencia local con llama.cpp y ecosistema GGML.
- Aplicación de adaptadores LoRA en formato GGUF sobre la base cuantizada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe más allá de ruso e inglés.

## Casos de uso

- Experimentación con compresión de MoE: permite estudiar el impacto de la poda REAP (288→24 expertos) sobre la calidad en un modelo de 34B, comparando la base 0.1.0 con los adaptadores N5 y N7 en las mismas tareas.
- Inferencia local en hardware de gama alta de consumo: el GGUF Q5_K_M de 23,36 GiB puede cargarse con llama.cpp en equipos con suficiente memoria unificada o VRAM, sin dependencia de servicios en la nube.
- Investigación sobre recuperación post-poda: los adaptadores LoRA de rango 8 y el script de fusión sirven como banco de pruebas para técnicas de recuperación de capacidades tras pruning agresivo.
- Evaluación comparativa de LoRA comunitarios: la fusión de AZ, Geo3K y RCO sobre una misma base permite analizar la interacción entre adaptadores de distintos autores.
- Generación de texto asistida en ruso: para tareas de redacción o resumen no críticas donde se tolere cierta tasa de error y se requiera ejecución local.
- Docencia y divulgación sobre MoE y cuantización: el modelo ilustra de forma práctica el trade-off entre tamaño, expertos activos y calidad resultante.

## Benchmarks y rendimiento

Resultados publicados por el autor en 50 tareas (10 por materia: lógica, matemáticas, Python, inglés y ruso), con decodificación greedy, límite de 512 tokens y evaluador estricto:

| Modelo y método de evaluación | Correctas sobre 50 | Respuestas con bucles | Alcanzó el límite de tokens | Respuestas vacías |
|---|---:|---:|---:|---:|
| 0.1.0 antes del entrenamiento de recuperación, estricto | 0/50 (0%) | 30 | 30 | 0 |
| Ronda 5, estricto | 1/50 (2%) | 9 | 10 | 2 |
| N7 fase 3, estricto | 1/50 (2%) | 7 | 9 | 0 |
| N7 fase 3, revisión manual de las mismas respuestas | Al menos 5/50 (≥10%) | 7 | 9 | 0 |

Desglose de la revisión manual de N7:

| Materia | Aciertos estrictos | Soluciones correctas identificadas | Evidencia |
|---|---:|---:|---|
| Lógica | 0/10 | 2/10 | Nombró el libro central con palabras extra; respondió «On Tuesday» donde se esperaba «Tuesday». |
| Python | 0/10 | 2/10 | Envolvió la expresión en una función; las expresiones pasaron 5/5 y 4/4 tests. |
| Inglés | 1/10 | 1/10 | Eligió `affect`. |
| Matemáticas | 0/10 | 0/10 | Sin solución numérica correcta. |
| Ruso | 0/10 | 0/10 | Sin respuesta correcta adicional. |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q5_K_M ocupa 23,36 GiB, por lo que se necesita al menos esa cantidad de memoria más overhead de contexto; se recomienda 24-32 GiB de VRAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB; en consumer, RTX 3090/4090 24 GB queda al límite y puede requerir offload parcial a CPU.
- Cabe en consumer GPU solo con offload parcial o en equipos con memoria unificada amplia (por ejemplo, Apple Silicon de 32 GB o más).
- Opciones de despliegue: llama.cpp y frontends compatibles con GGUF (Ollama, LM Studio, llama-cpp-python); no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash-34B-A17B (biscet) | 34,24B | ~17,33B | No disponible | MIT | GGUF Q5_K_M | Poda REAP 288→24 expertos, experimental |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo base original de Z.ai |
| azampatti/GLM-5.3-Flash-AZ | No disponible | No disponible | No disponible | No disponible | No disponible | LoRA comunitario fusionado en esta build |
| HollowMan6/GLM-5.3-Flash-Geo3K-RL-LoRA-step20 | No disponible | No disponible | No disponible | No disponible | No disponible | LoRA de RL fusionado en esta build |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy baja: solo 1/50 aciertos estrictos (2%) y como máximo 5/50 bajo revisión manual en la evaluación del autor.
- Alta tasa de bucles degenerados (7 de 50 respuestas en N7) y de respuestas que agotan el límite de tokens (9 de 50).
- La poda de 288 a 24 expertos por capa degrada severamente las capacidades del modelo original; los adaptadores de recuperación solo mitigan parcialmente el daño.
- La evaluación completa del GGUF fusionado con N7 está pendiente según el propio autor.
- Solo soporta ruso e inglés de forma documentada.
- No se documenta contexto máximo, tool calling ni capacidades de agente.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación elevado dado el bajo rendimiento medido.
- Licencia MIT permite uso comercial, pero el estado experimental y la baja precisión desaconsejan su uso en producción crítica.
- Modelo marcado explícitamente como experimental y comunitario, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- LoRA AZ: https://huggingface.co/azampatti/GLM-5.3-Flash-AZ
- LoRA Geo3K RL: https://huggingface.co/HollowMan6/GLM-5.3-Flash-Geo3K-RL-LoRA-step20
- LoRA Coder RCO: https://huggingface.co/lapadatbogdan/GLM-5.3-Flash-Coder-RCO-152E-GGUF
- Estadísticas de saliencia de expertos: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes#expert-saliency-and-masks-v4-calibration-pass
