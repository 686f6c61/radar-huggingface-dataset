# Aneurologic/aneuro-juri-150m-preview

## Resumen

Aneuro Juri 150M (preview) es un modelo de decisión desarrollado por Aneurologic, un proyecto que publica su primer modelo abierto. No es un modelo generativo: recibe un contexto y una o varias preguntas cerradas (sí/no o elección entre opciones) y devuelve probabilidades calibradas en un único forward pass. Está afinado a partir de `cross-encoder/ettin-reranker-150m-v1`, un encoder ModernBERT de 150M parámetros, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve un problema concreto: sustituir llamadas a LLM generativos en puntos de decisión de agentes y pipelines, donde solo se necesita clasificar intención, elegir herramienta o responder una pregunta binaria con una probabilidad fiable. Con 149,6 millones de parámetros y un peso de repositorio de 0,6 GB, puede ejecutarse en CPU, GPU Apple o CUDA, incluidos dispositivos de borde como una Jetson Orin Nano.

Es relevante ahora porque la calibración de probabilidades en modelos pequeños suele ser deficiente, y esta versión 1.1 introduce calibración por defecto para tareas no vistas: el error de calibración esperado baja de 0,13 a 0,04 en familias de tareas fuera del entrenamiento. El autor advierte explícitamente de que no es líder en rankings: su índice público es 20,70, por debajo de alternativas del mismo tamaño como Crivo-150M (34,39).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base: cross-encoder/ettin-reranker-150m-v1) |
| Parametros totales | 149.609.473 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 2.048 tokens en entrenamiento; la ruta CUDA graph admite hasta 512 tokens por llamada |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el autor; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de un encoder ModernBERT de 150M parámetros (`cross-encoder/ettin-reranker-150m-v1`, derivado de `jhu-clsp/ettin-encoder-150m`). Sobre esa base se realizó un fine-tuning de dos épocas (23.556 pasos) con unas 429.000 muestras de decisión, secuencias de hasta 2.048 tokens y una función de pérdida que combina entropía cruzada con el objetivo Brier, lo que favorece probabilidades mejor calibradas que una entropía cruzada pura.

Los datos de entrenamiento se componen de tres familias: tareas de decisión tipadas procedentes de datasets públicos recopilados por tasksource (filtrados por licencia permisiva en su dataset card), datos de decisión generados por el propio autor, y datasets de uso de herramientas convertidos a formato de decisión (ToolACE, Hermes function calling, glaive-function-calling-v2 y el conjunto de entrenamiento When2Call, CC BY 4.0). Cada registro se cribó contra el conjunto de evaluación para evitar contaminación.

La innovación técnica principal es la calibración por defecto: una temperatura por tipo de pregunta, ajustada sobre familias de tareas nunca vistas en entrenamiento y validada con esquema cross-fitted (ajuste sobre la mitad de las familias, medición sobre la otra mitad). La calibración no altera el ranking de opciones, solo las probabilidades. Además, la versión 1.1 incorpora una ruta rápida con CUDA graphs (`graph=True`) que elimina la mayor parte del overhead de lanzamiento en GPUs pequeñas, con soporte de hasta 8 preguntas, 512 tokens y 32 opciones por llamada.

## Capacidades

- Clasificación de decisión con preguntas de tipo sí/no (`yes_no`) y elección entre opciones (`choice`), devolviendo probabilidades por opción.
- Calibración automática de probabilidades para tareas nuevas, con opción de desactivarla (`calibration="none"`) para obtener probabilidades crudas.
- Evaluación por lotes: todas las preguntas de una llamada se ejecutan en un único forward pass batcheado, aunque cada pregunta se puntúa como secuencia independiente.
- Contexto de entrada como cadena de texto o diccionario plano (renderizado como líneas `key: value`).
- Soporte específico para decisiones de tool use: determinar si una petición requiere herramienta y cuál debe llamarse primero.
- Inferencia en CPU, GPU Apple (MPS) y CUDA, con ruta optimizada mediante CUDA graphs en GPUs pequeñas.
- No genera texto libre; su salida son distribuciones de probabilidad sobre opciones predefinidas.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de peticiones en agentes: dado el mensaje del usuario y la lista de herramientas disponibles, decidir si hace falta llamar a una herramienta y cuál primero, con una probabilidad que permite fijar umbrales de escalado a un LLM mayor.
- Puerta de decisión antes de un LLM generativo: clasificar consultas de soporte como "requiere intervención humana" o "resoluble con documentación", reduciendo coste y latencia frente a generar una respuesta completa.
- Moderación y filtrado binario: aplicar preguntas de tipo sí/no sobre contenido de entrada (por ejemplo, "¿es una solicitud de reembolso?") con probabilidades calibradas que permiten ajustar el punto de corte según la tolerancia a falsos positivos.
- Selección de herramienta en pipelines de automatización: elegir entre APIs de calendario, correo o búsqueda web en un solo forward pass de unos 22-31 ms en Jetson Orin Nano, adecuado para despliegues en borde.
- Clasificación de intención en asistentes de voz o chat en dispositivos con recursos limitados: el modelo cabe en CPU de portátil (unos 115 ms por pregunta de 256 tokens en un M1) y no requiere GPU dedicada.
- Etiquetado y triaje de datos: usar las probabilidades calibradas para priorizar revisiones humanas en colas de anotación, aprovechando el error de calibración de 0,04 en tareas no vistas.
- Validación de decisiones en pipelines de CI/CD o sistemas de agentes: comprobar de forma determinista (misma entrada, misma salida) si una condición se cumple antes de ejecutar una acción automatizada.

## Benchmarks y rendimiento

Índice de decisión 0.3 sobre suite pública de 37 benchmarks (corregido por azar, 0 = aleatorio), ejecutado con el pipeline propio del autor:

| Modelo | Índice público | Licencia |
|---|---:|---|
| d1-2B | 51,22 | LFM Open License |
| Crivo-1B | 47,77 | CC BY-NC 4.0 |
| Amber-68M | 37,87 | CC BY-NC 4.0 |
| Crivo-150M | 34,39 | CC BY-NC 4.0 |
| Aneuro Juri 150M (preview) | 20,70 | Apache-2.0 |

Desglose por áreas (skill): conocimiento 0,05; lenguaje 0,14; recuperación 0,42; herramientas 0,36; artes 0,08. La dispersión entre semillas de entrenamiento es de aproximadamente 1 a 1,4 puntos de índice.

En familias de tareas retenidas (36 fuentes nunca usadas en entrenamiento, 6.176 preguntas): precisión 0,57, Brier 0,54, error de calibración esperado 0,13 en crudo y 0,04 con la calibración por defecto (cross-fitted).

Rendimiento medido:

| Hardware | Configuración | Tiempo por pregunta |
|---|---|---|
| NVIDIA Jetson Orin Nano Super | fp16, `graph=True`, pregunta de 4 opciones de 142/270 tokens | 22/31 ms (ruta por defecto: 51 ms) |
| NVIDIA GH200 | harness de evaluación, mediana | unos 17 ms |
| Apple M1 (2020), GPU Apple | PyTorch fp32, 256 tokens | unos 70 ms |
| Apple M1 (2020), CPU | PyTorch fp32, 256 tokens | unos 115 ms |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB en safetensors; en fp16 la inferencia requiere del orden de 0,3-0,5 GB de memoria, y en fp32 alrededor de 0,6-0,8 GB. Cifra exacta no disponible.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor valida NVIDIA GH200 y Jetson Orin Nano Super. No se documentan requisitos para A100, H100 o RTX 4090, aunque por tamaño caben holgadamente.
- Cabe en GPU de consumo: sí, por tamaño (0,6 GB) cabría en cualquier GPU de consumo con al menos 1 GB de VRAM; no se han publicado pruebas específicas en RTX 4090 o similares.
- Ejecución en CPU y Apple Silicon: soportada de serie vía PyTorch (MPS y CPU), con latencias de 70-115 ms por pregunta en un M1.
- Opciones de despliegue: transformers con el wrapper propio `juri` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que no es un modelo generativo.
- Latencia y throughput: 17 ms por pregunta en GH200 (mediana), 22-31 ms en Jetson Orin Nano con CUDA graph y 70-115 ms en M1. El tiempo crece con el número de preguntas, ya que cada una se puntúa como secuencia independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Índice público | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Aneuro Juri 150M (preview) | 150M | 20,70 | Apache-2.0 | Hugging Face |
| Crivo-150M | 150M | 34,39 | CC BY-NC 4.0 | Hugging Face |
| Crivo-1B | 1B (no confirmado) | 47,77 | CC BY-NC 4.0 | Hugging Face |
| Amber-68M | 68M | 37,87 | CC BY-NC 4.0 | Hugging Face |
| d1-2B | 2B | 51,22 | LFM Open License | Hugging Face |

La ventaja diferencial de Aneuro Juri 150M frente a sus comparables directos es la licencia Apache-2.0, que permite uso comercial sin las restricciones no comerciales de Crivo y Amber, junto con la calibración por defecto para tareas nuevas. En precisión queda por debajo de Crivo-150M, del mismo tamaño, y muy lejos de los modelos de 1B-2B. El autor indica además que su propio modelo de 1B (`Aneurologic/aneuro-juri-1b-preview`) alcanza un índice de 31,89.

## Limitaciones y advertencias

- Estado preview (v1.1): el autor lo describe como su primer modelo público y no como líder de rankings; los pesos son idénticos a los de v1.0.
- Precisión limitada: índice público de 20,70, con áreas de conocimiento (0,05) y artes (0,08) muy débiles; recuperación (0,42) y herramientas (0,36) son sus puntos fuertes relativos.
- Sensibilidad al orden de opciones: al barajar las opciones, la respuesta principal cambió en aproximadamente el 11% de las preguntas (4% con dos opciones, más con muchas), aunque el índice global solo varió 0,3 puntos.
- Solo inglés: no se documenta soporte de otros idiomas.
- No genera texto: no sirve para tareas generativas, resumen, traducción ni diálogo abierto; solo clasifica entre opciones predefinidas.
- Riesgo de calibración excesiva o insuficiente según la tarea: en tareas parecidas a las de entrenamiento el modelo queda ligeramente infraconfiado (error 0,06 frente a 0,02 en crudo), por lo que conviene validar la calibración con datos propios.
- Contexto limitado a 2.048 tokens en entrenamiento y a 512 tokens por llamada en la ruta CUDA graph; llamadas más largas usan la ruta por defecto.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación; deben conservarse los avisos de licencia y atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aneurologic/aneuro-juri-150m-preview
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Encoder original Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Modelo hermano de 1B: https://huggingface.co/Aneurologic/aneuro-juri-1b-preview
- Repositorio tasksource (datos de decisión tipados): https://huggingface.co/tasksource
- Dataset ToolACE: no disponible enlace directo en la información proporcionada
- Dataset When2Call (CC BY 4.0): no disponible enlace directo en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
