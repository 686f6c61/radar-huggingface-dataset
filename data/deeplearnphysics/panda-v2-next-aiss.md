# DeepLearnPhysics/panda-v2.next-aiss

## Resumen

panda-v2.next-aiss es un codificador de representaciones para nubes de puntos de eventos de física de partículas, desarrollado por DeepLearnPhysics. Se trata del encoder `panda-encoder-v2m1` preentrenado mediante autodestilación Panda V2 (`panda-ssl-v2m1`) sobre 1 millón de eventos del conjunto NEXT-AISS, simulados en la cámara de proyección temporal (TPC) de xenón a alta presión del experimento NEXT. El modelo resuelve el problema de aprender representaciones útiles a nivel de sensor sin etiquetas, de modo que puedan reutilizarse aguas abajo en tareas como clasificación de eventos o reconstrucción.

Con 53.415.792 parámetros, es un modelo compacto orientado a un dominio muy específico: física de partículas y, más concretamente, detectores de xenón gaseoso. No es un modelo de lenguaje ni un modelo generativo de propósito general; es un extractor de características que transforma cada punto de entrada (con 4 características por punto) en un vector de 1170 canales. Su relevancia radica en que forma parte de la iniciativa Panda Diplomacy, que busca representaciones a nivel de sensor compartidas entre física de altas energías y física nuclear.

El modelo se distribuye en formato safetensors a través de la librería `pimm` (particle-imaging-models), con un repositorio de 8,8 GB que incluye además 40 snapshots intermedios del preentrenamiento. La licencia no está declarada en la información disponible, lo que supone una limitación importante para su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos (encoder Panda V2, `panda-encoder-v2m1`), autodestilación con profesor EMA |
| Parametros totales | 53.415.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de nubes de puntos, no de secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada de datos de detector) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria de carga | pimm |
| Entrada | 4 caracteristicas por punto |
| Salida | 1170 canales por punto (`feat`) |
| Dataset de preentrenamiento | DeepLearnPhysics/next-aiss (1M eventos) |
| Epocas / pasos | 20 epocas, 208.334 pasos, batch 96 |
| Snapshots | 40 checkpoints cada 5.208 pasos (0,5M eventos) |
| Tamano del repo | 8,8 GB |

## Arquitectura y entrenamiento

El modelo es un codificador de nubes de puntos basado en la arquitectura Panda V2, entrenado mediante un esquema de autodestilación (self-distillation) con un profesor EMA. Los pesos publicados corresponden al encoder del profesor EMA al final del preentrenamiento, no a un clasificador ni a una cabeza de tarea. La entrada son nubes de puntos de eventos simulados en la TPC de xenón a alta presión de NEXT, con 4 características por punto, y la salida es una representación por punto de 1170 canales obtenida a través de la cadena de pooling del modelo, accesible mediante `point.upcast().feat`.

El preentrenamiento se realizó sobre 1 millón de eventos de NEXT-AISS durante 20 épocas, lo que equivale a 208.334 pasos con batch de 96. El repositorio conserva 40 snapshots intermedios etiquetados de `01-of-40` a `40-of-40`, donde el tag `NN-of-40` corresponde al paso NN × 5.208 (es decir, cada 0,5 millones de eventos procesados). Esto permite estudiar la evolución de las representaciones a lo largo del entrenamiento. No se detalla en la información disponible la composición exacta del dataset, el uso de RLHF/DPO (no aplica a este dominio) ni innovaciones adicionales como decodificación especulativa o atención lineal. El modelo admite el backend de atención FlashAttention y, en GPUs sin soporte, permite `attention_backend="torch"`.

## Capacidades

- Extracción de representaciones a nivel de punto para eventos de física de partículas en detectores TPC de xenón.
- Generación de embeddings por punto de 1170 canales reutilizables en tareas aguas abajo (clasificación, reconstrucción, segmentación).
- Aprendizaje autosupervisado: no requiere etiquetas para producir representaciones.
- Soporte de atención con FlashAttention y fallback a backend `torch` en GPUs sin soporte.
- Carga de snapshots intermedios mediante el parámetro `revision` para experimentación con checkpoints parciales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües (no aplica al dominio).

## Casos de uso

- Clasificación de eventos en experimentos de xenón: usar los embeddings por punto como entrada a un clasificador ligero (por ejemplo, con LoRA sobre el encoder, como sugiere el config de referencia `cls-panda-v2m1-0a-lora.py`) para distinguir tipos de interacción en la TPC de NEXT.
- Reconstrucción de trazas y vértices: los 1170 canales por punto permiten alimentar módulos de reconstrucción que agrupan puntos en trazas antes de ajustar la cinemática del evento.
- Segmentación semántica de señales en el detector: separar contribuciones de señal y fondo a nivel de punto usando las representaciones preentrenadas como features.
- Estudio de la evolución del preentrenamiento: cargar snapshots intermedios (`01-of-40` a `40-of-40`) para analizar cómo mejora la calidad de las representaciones con el número de eventos vistos, útil en investigación metodológica de SSL.
- Transferencia a otros detectores de física nuclear o de altas energías: el objetivo declarado de Panda Diplomacy es compartir representaciones entre dominios; el encoder puede servir de inicialización para fine-tuning en detectores con geometría o gas distintos.
- Detección de anomalías en datos simulados: entrenar un detector de novedad sobre los embeddings para identificar eventos raros o mal simulados en NEXT-AISS.
- Preprocesado en pipelines de análisis offline: integrar el encoder como etapa de feature extraction en flujos de análisis de datos de simulación, con la ventaja de ser un modelo pequeño (53M parámetros) que cabe en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 53,4M parámetros en precisión completa (fp32) el peso ocupa aproximadamente 214 MB; en fp16/bf16 unos 107 MB. Los 8,8 GB del repositorio corresponden a los 41 checkpoints (principal más 40 snapshots), no a un único modelo en memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; se recomienda una GPU con FlashAttention (A100, H100, RTX 4090, RTX 3090, L4) para máximo rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con suficiente VRAM para el batch de nubes de puntos; el cuello de botella es el tamaño del batch y la longitud de las nubes, no los pesos.
- Opciones de despliegue: la librería `pimm` (carga con `pimm.from_pretrained`), con backend de atención FlashAttention o `torch`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| panda-v2.next-aiss | 53,4M | Nubes de puntos, TPC de xenón (NEXT-AISS) | 4 features por punto | no disponible | Hugging Face (pimm) |
| Otros encoders Panda V2 | no disponible | Nubes de puntos, física de partículas | no disponible | no disponible | no disponible |
| Encoders genéricos de nubes de puntos (p. ej. PointNet++ / DGCNN) | variable | Nubes de puntos 3D genéricas | coordenadas 3D | habitualmente permisiva | múltiples repositorios |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la información proporcionada. La comparación con encoders genéricos de nubes de puntos es cualitativa: panda-v2.next-aiss está especializado en eventos de detector y no procesa coordenadas 3D genéricas sin adaptación.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Dominio muy restringido: entrenado exclusivamente con eventos simulados de NEXT-AISS en una TPC de xenón a alta presión; el rendimiento en otros detectores, gases o datos reales no está validado.
- Dependencia de la simulación: las representaciones pueden capturar sesgos del simulador y no generalizar a datos de detector reales sin fine-tuning.
- No es un modelo generativo ni de lenguaje: no admite prompts, tool calling ni razonamiento multi-step; usarlo fuera de su dominio de nubes de puntos no tiene sentido.
- Requiere preprocesado específico: los puntos de entrada deben prepararse con las transformadas de evaluación del config `cls-panda-v2m1-0a-lora.py` del repositorio pimm; un preprocesado distinto degrada la salida.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de representaciones poco fiables en regímenes de entrada fuera de distribución.
- No se documentan sesgos conocidos ni limitaciones idiomáticas (no aplica).
- El repositorio incluye 41 checkpoints (8,8 GB); hay que seleccionar explícitamente el snapshot deseado mediante `revision` para no descargar más de lo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2.next-aiss
- Repositorio pimm (particle-imaging-models): https://github.com/DeepLearnPhysics/particle-imaging-models
- Paper (arXiv 2609.00611): https://arxiv.org/abs/2609.00611
- Dataset NEXT-AISS: https://huggingface.co/datasets/DeepLearnPhysics/next-aiss
