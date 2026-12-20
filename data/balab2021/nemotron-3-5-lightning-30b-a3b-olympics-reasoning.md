# Balab2021/Nemotron-3.5-Lightning-30B-A3B-Olympics-Reasoning

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Olympics-Reasoning es un ajuste fino de parámetros completos (SFT) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario Balab2021 sobre la arquitectura Nemotron de NVIDIA. El modelo está especializado en razonamiento paso a paso sobre tablas de datos de atletas y eventos de los Juegos Olímpicos, con trazas de razonamiento destiladas del propio modelo base mediante muestreo por rechazo. El objetivo es responder preguntas analíticas sobre tablas olímpicas con alta precisión y cadenas de razonamiento verificadas.

El modelo conserva la arquitectura MoE (Mixture of Experts) del base, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación 30B-A3B), y se distribuye en formato safetensors compatible con transformers. Su relevancia radica en que demuestra un flujo completo de auto-destilación y SFT a gran escala sobre hardware NVIDIA GB200 NVL72, con mejoras medibles en precisión (pass@1) y reducción del número medio de tokens en el benchmark de filas.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (MoE, según tag `nemotron_h`) |
| Parametros totales | 30B (según denominación 30B-A3B; recuento no verificado) |
| Parametros activos | 3B (según denominación A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repo base) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (campo `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo Mixture of Experts con 30B parámetros totales y 3B activos. El ajuste fino se realizó con Megatron-Bridge (NeMo 26.08.01) sobre nodos NVIDIA GB200 NVL72, empleando el despachador HybridEP MoE. El turno del asistente se entrena en el formato nativo de razonamiento de Nemotron: etiquetas think seguidas de la respuesta final con el prefijo "Final answer:".

Los datos de entrenamiento provienen del dataset Balab2021/Olympics-Reasoning-Nemotron-3.5-Lightning (split de entrenamiento: 227.051 filas, cobertura del 99,575 % de las filas fuente, 1 época). Las trazas de razonamiento se destilaron del propio modelo base servido con NVIDIA Dynamo (backend SGLang), seleccionando la traza más corta cuya respuesta coincidía exactamente con la respuesta gold (auto-destilación por muestreo por rechazo). El prompt de sistema de entrenamiento instruye al modelo a actuar como analista de datos deportivos, usar solo la tabla proporcionada y dar la respuesta final en su propia línea.

## Capacidades

- Generación de texto con razonamiento paso a paso (modo thinking activable con `enable_thinking=True`).
- Razonamiento analítico sobre tablas de datos estructurados, en particular datos olímpicos de atletas y eventos.
- Resolución de preguntas cuantitativas con respuesta final en formato "Final answer: <answer>".
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints de inferencia estándar (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: el razonamiento paso a paso está soportado; el soporte de agentes no está documentado.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de tablas olímpicas: responder preguntas como recuentos de medallas, comparativas entre atletas o ediciones y récords a partir de una tabla dada, usando el razonamiento paso a paso entrenado específicamente para este dominio.
- Extracción y agregación de estadísticas deportivas: calcular totales, medias y rankings sobre filas de eventos-atleta, aprovechando la cobertura del 99,575 % de las filas fuente del dataset de entrenamiento.
- Generación de informes deportivos estructurados: producir explicaciones trazables con la respuesta final separada, útil para auditoría de resultados.
- Evaluación de modelos de razonamiento tabular: servir como referencia para comparar estrategias de auto-destilación y SFT en tareas de razonamiento sobre tablas.
- Asistente de consulta para periodistas o analistas deportivos: conversaciones multi-turno sobre datos olímpicos con cadenas de razonamiento explícitas.
- Investigación en destilación por muestreo por rechazo: el modelo y su dataset asociado sirven como caso reproducible de auto-destilación con selección de la traza más corta correcta.
- Integración en pipelines de inferencia con vLLM, SGLang o Dynamo: despliegue con `enable_thinking=True`, temperatura 1.0 y top_p 0.95, según la model card.

## Benchmarks y rendimiento

| Benchmark | Base | Ajustado | Variación |
|---|---|---|---|
| Row benchmark (23.861 preguntas, atletas held-out), pass@1 | 92,0 % | 92,35 % | +0,35 pp |
| Row benchmark, tokens medios | 2.209 | 1.951 | -258 tokens |
| Row benchmark, truncados | 3,02 % | 2,23 % | -0,79 pp |
| Table benchmark (550 preguntas), pass@1 | 93,98 % | 93,05 % | -0,93 pp |
| Table benchmark, tokens medios | 2.467 | 2.529 | +62 tokens |
| Table benchmark, truncados | 4,59 % | 5,32 % | +0,73 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 65,8 GB en safetensors BF16.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA GB200 NVL72; no se especifican GPU de inferencia recomendadas.
- Cabe en consumer GPU: no disponible; con 30B parámetros totales en BF16 no cabría en GPUs de consumo sin cuantización, pero no hay datos de cuantizaciones publicadas.
- Opciones de despliegue: vLLM, SGLang, NVIDIA Dynamo y Transformers (según la model card).
- Latencia y throughput estimados: no disponible; la model card reporta tokens medios por respuesta (1.951 en row benchmark, 2.529 en table benchmark), no throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Olympics-Reasoning | 30B totales / 3B activos | no disponible | nvidia-open-model-license | Hugging Face (19 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B totales / 3B activos | no disponible | nvidia-open-model-license | Hugging Face |
| Otros modelos de razonamiento tabular de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste SFT está orientado a tablas olímpicas; el rendimiento fuera de ese dominio no está documentado.
- El table benchmark muestra un retroceso leve tras el ajuste (pass@1 de 93,98 % a 93,05 % y más truncamientos), lo que indica posibles regresiones en algunos tipos de consulta.
- Riesgo de alucinación: aunque el prompt de entrenamiento instruye a usar solo la tabla dada, no hay garantía de cumplimiento en producción.
- Idiomas soportados no documentados; no se puede asumir multilingüismo.
- Licencia nvidia-open-model-license: es necesario revisar sus términos antes de uso comercial; no es una licencia permisiva estándar.
- Longitud de contexto no disponible, lo que limita la planificación de despliegues con tablas grandes.
- Modelo con muy baja adopción (19 descargas, 0 likes) y sin verificación independiente de los resultados reportados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Balab2021/Nemotron-3.5-Lightning-30B-A3B-Olympics-Reasoning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Balab2021/Olympics-Reasoning-Nemotron-3.5-Lightning
