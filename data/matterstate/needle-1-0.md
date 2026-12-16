# matterstate/needle-1.0

## Resumen

Needle-1.0 es un modelo de decisión discriminativo de 4B parámetros desarrollado por Matterstate a partir de Qwen/Qwen3.5-4B. En lugar de generar texto libre, recibe un estado (contexto) y un esquema de preguntas tipadas con opciones cerradas, y devuelve probabilidades calibradas para cada opción permitida en un único forward pass, sin necesidad de parsear la salida.

Técnicamente incorpora adaptadores LoRA de rango 16 fusionados en los pesos del backbone y una cabeza de refinamiento de slots de 3 ciclos con pesos compartidos (`reasoning.safetensors`). El modelo base Qwen3.5-4B tiene 32 capas, de las cuales 24 usan Gated DeltaNet (atención lineal) y 8 usan atención causal densa completa.

Su relevancia radica en que elimina la fragilidad típica de los LLM en tareas de enrutamiento y clasificación: al restringir la salida a un conjunto finito de opciones y devolver distribuciones de probabilidad directamente, facilita la integración con reglas deterministas y comprobaciones de permisos en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5-4B: 24 capas Gated DeltaNet de atención lineal + 8 capas de atención causal densa) con LoRA rango 16 fusionado y cabeza de refinamiento de slots de 3 ciclos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 8.192 tokens en JevBench Hard y hasta 64K en WorkflowEvals |
| Tipos de cuantizacion | BF16 (safetensors), GGUF BF16 (7,9 GB), GGUF Q8_0 (4,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16 y Q8_0) |

## Arquitectura y entrenamiento

Needle-1.0 parte de Qwen/Qwen3.5-4B, un transformer híbrido de 32 capas que combina 24 capas de Gated DeltaNet (atención lineal eficiente) con 8 capas de atención causal densa. Sobre ese backbone se han fusionado adaptadores LoRA de rango 16 y se ha añadido una cabeza de lectura denominada "3-cycle shared-weight slot refinement readout", almacenada en `reasoning.safetensors`. El resultado es un modelo discriminativo que asigna probabilidades a opciones cerradas mediante un único forward pass, sin decodificación autoregresiva.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo se evaluó en BF16 sobre una única GPU AMD gfx1100 con cobertura del 100 % (0 errores). El repositorio incluye un cargador autocontenido (`needle_model.py`) con una API `decide()` que acepta un estado textual y un diccionario de preguntas tipadas con criterios y opciones.

## Capacidades

- Clasificación zero-shot con opciones cerradas y probabilidades calibradas por opción.
- Decisión tipada (typed decisions): preguntas con tipo `choice` y criterios definidos por el usuario.
- Scoring de ítems frente a rúbricas.
- Enrutamiento de herramientas (tool routing) en agentes.
- Triaje de solicitudes de soporte.
- Evaluación de contenido y revisión frente a criterios explícitos.
- Procesamiento de contexto largo (evaluado hasta 64K tokens en WorkflowEvals).
- No genera texto libre: la salida es una distribución de probabilidad sobre opciones predefinidas.
- Soporte multilingüe parcial: evaluado en Global-MMLU-Lite no inglés con 58,09 % de accuracy.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el estado de la conversación y un esquema de herramientas disponibles, Needle devuelve la probabilidad de cada herramienta candidata en un solo forward pass, lo que permite combinarlo con reglas deterministas y comprobaciones de permisos antes de ejecutar la acción.
- Triaje de atención al cliente: clasificar tickets entrantes en categorías cerradas (reembolso, incidencia técnica, consulta comercial) con probabilidades calibradas que alimentan umbrales de escalado automático.
- Procesamiento de facturas: extraer la acción primaria y las acciones exactas a partir del estado del documento, evaluado en WorkflowEvals Invoice Processing (150 casos, 55,78 % de acción primaria correcta).
- Observabilidad de trazas de agentes: clasificar la acción primaria de una traza de agente para detectar desviaciones o fallos en pipelines multi-paso (WorkflowEvals Agent Trace Observability, 111 casos, 55,41 % de acción primaria).
- Gestión de incidentes de seguridad: determinar acciones exactas ante alertas con opciones cerradas (WorkflowEvals Security Incidents, 240 casos, 44,58 % de acciones exactas).
- Evaluación con rúbricas: puntuar respuestas o contenidos frente a criterios explícitos definidos en el esquema de preguntas, útil en pipelines de evaluación de calidad.
- Clasificación zero-shot de documentos: aprovechar la pipeline `zero-shot-classification` para etiquetar textos con categorías arbitrarias sin entrenamiento adicional.

## Benchmarks y rendimiento

Evaluación en BF16 sobre una GPU AMD gfx1100, cobertura del 100 % (0 errores):

| Benchmark | Métrica | Puntuación |
|---|---|---|
| JevBench hard (público, 111 ítems) | Accuracy | 77,48 % (86/111) |
| ESCI | Macro-F1 | 46,74 % |
| New Yorker Caption (solo texto) | Top-1 accuracy | 54,52 % |
| PubMedQA | Accuracy | 72,00 % |
| Global-MMLU-Lite (no inglés) | Accuracy | 58,09 % |
| When2Call | Top-1 accuracy | 71,63 % |
| Atlan | Accuracy | 84,03 % |
| Hanno | Accuracy | 75,93 % |
| Typed | Accuracy | 66,40 % |

WorkflowEvals (paneles completos fijados):

| Workflow | Casos | Métrica | Puntuación |
|---|---|---|---|
| Invoice Processing | 150 | Acción primaria / Acciones exactas | 55,78 % / 29,78 % |
| Customer Service | 204 | Acciones exactas | 54,25 % |
| Agent Trace Observability | 111 | Acción primaria | 55,41 % |
| Security Incidents | 240 | Acciones exactas | 44,58 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB en BF16 (4,2B parámetros más activaciones y cabeza de refinamiento); alrededor de 4,5-5 GB en GGUF Q8_0.
- GPU recomendadas: AMD gfx1100 (usada en la evaluación oficial), NVIDIA A100, H100, RTX 4090, RTX 3090.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en Q8_0 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 3080, RTX 4090) y en 12 GB o más en BF16.
- Opciones de despliegue: `transformers` con el cargador `needle_model.py` incluido en el repo; `llama.cpp` (rama `master`) para los GGUF BF16 y Q8_0. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Needle-1.0 | 4,2B | 8K evaluado / hasta 64K en WorkflowEvals | Decisión discriminativa con opciones cerradas | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generación de texto libre | No disponible |
| Modelos de clasificación zero-shot basados en LLM | Variable | Variable | Generación + parseo de etiquetas | Variable |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el modelo base Qwen/Qwen3.5-4B es el único referente directo documentado.

## Limitaciones y advertencias

- No genera texto libre: solo devuelve probabilidades sobre opciones predefinidas; no es adecuado para tareas generativas.
- Las predicciones son entradas para la lógica de la aplicación, no un sustituto de hechos, comprobaciones de permisos ni reglas deterministas.
- Es necesario validar la calibración de confianza y los umbrales de decisión en las tareas objetivo antes de usar en producción.
- Rendimiento moderado en WorkflowEvals (acciones exactas entre 29,78 % y 54,25 %), lo que sugiere que no debe usarse como única fuente de decisión en flujos críticos.
- Idiomas soportados no documentados; el rendimiento en Global-MMLU-Lite no inglés es del 58,09 %, inferior al de benchmarks en inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: reducido por diseño al restringir la salida a opciones cerradas, aunque la asignación de probabilidades puede ser incorrecta.
- Licencia Apache-2.0: permite uso comercial con atribución; consultar `LICENSE` y `NOTICE` para la atribución del modelo base Qwen/Qwen3.5-4B.
- El soporte GGUF requiere la rama `master` de `llama.cpp`, no una versión estable publicada.

## Enlaces

- Hugging Face: https://huggingface.co/matterstate/needle-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Familia del modelo: https://matterstateresearch.com/needle
- Nota de lanzamiento: https://matterstateresearch.com/news/needle-1.0
- Model card: https://matterstateresearch.com/model-card/needle-1.0
