# curieous/penpaper-v01-modernbert-rubric

## Resumen

PenPaper v0.1 (M3 Dual-User Simulation Rubric Regressor) es un modelo de regresión de rúbricas presentado por el usuario curieous en Hugging Face. Se trata de un ajuste fino de `distilbert/distilroberta-base` orientado a predecir puntuaciones en ocho dimensiones a partir de trazas de simulación de dos usuarios. Su propósito es sustituir o complementar una heurística de evaluación en un pipeline de simulación, ofreciendo una correlación mucho más alta con las etiquetas de referencia.

El modelo se distribuye como artefacto ONNX cuantizado a INT8 de 78,71 MB, lo que facilita su despliegue en entornos con recursos limitados. Su entrenamiento se realizó sobre un conjunto de 1920 ejemplos de entrenamiento, 320 de validación y 320 de test reservado, procedentes de `D5_sim_traces.jsonl`. Es relevante ahora porque demuestra que un encoder pequeño puede aproximar de forma razonable una tarea de evaluación subjetiva multi-dimensiones con baja latencia (34,98 ms por traza en un Apple M4 en modo batched), aunque la ficha del repositorio carece de información sobre licencia, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de `distilbert/distilroberta-base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ONNX |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, un encoder tipo RoBERTa destilado, sobre el que se ha realizado un ajuste fino supervisado para predecir un vector de ocho dimensiones (las rúbricas) a partir de cada traza. Los pesos distribuidos corresponden a la versión cuantizada a INT8 en formato ONNX, con un tamaño de 78,71 MB. La diferencia media absoluta entre la salida PyTorch de referencia y la versión INT8 ONNX es de 0,0058, lo que indica una degradación numérica mínima por cuantización.

El conjunto de entrenamiento es `D5_sim_traces.jsonl`, con 1920 ejemplos de entrenamiento, 320 de validación y 320 de test reservado. No se ha publicado información sobre número de tokens totales, composición del dataset, uso de técnicas como RLHF o DPO, ni hiperparámetros de entrenamiento.

## Capacidades

- Regresión multi-dimensional: predice ocho valores de rúbrica para cada traza de simulación.
- Evaluación automática de trazas de simulación de dos usuarios (dual-user simulation).
- Inferencia de baja latencia en CPU o aceleradores modestos gracias a la cuantización INT8 (34,98 ms por traza en Apple M4 batched).
- Integración en pipelines ONNX sin dependencia de PyTorch en producción.
- No se ha documentado soporte de tool calling, agentes, generación de texto libre, visión ni capacidades multilingües.

## Casos de uso

- Evaluación automática de simulaciones multi-agente: el modelo puntúa cada traza en ocho dimensiones, sustituyendo una heurística manual (baseline con Spearman 0,0447) por un regresor con Spearman 0,7863.
- Control de calidad en pipelines de generación de datos sintéticos: permite filtrar trazas con rúbricas bajas antes de incorporarlas al entrenamiento de otros modelos.
- Investigación en interacción entre usuarios simulados: cuantifica la calidad de diálogos generados entre dos usuarios sintéticos sin coste elevado por inferencia.
- Despliegue en entornos con recursos limitados: el artefacto INT8 de 78,71 MB cabe en CPU y dispositivos edge, lo que permite evaluar en tiempo real sin GPU.
- Servicio de scoring via ONNX Runtime en un microservicio HTTP: la baja latencia (35 ms por traza) permite procesar lotes grandes por segundo.
- Detección de regresiones en modelos de simulación: al entrenar o actualizar el generador de trazas, se re-evalúa con PenPaper y se comparan las rúbricas medias frente a versiones previas.
- Investigación en evaluación con encoders: como referencia reproducible para diseñar regresores de rúbricas sobre RoBERTa destilado.

## Benchmarks y rendimiento

| Metrica | PenPaper v0.1 | Baseline heuristico |
|---|---|---|
| Held-out Test 8-Dim Mean MAE | 0,0316 | 0,2648 |
| Held-out Test 8-Dim Mean Spearman rho | 0,7863 | 0,0447 |
| PyTorch vs INT8 ONNX Mean Abs Diff | 0,0058 | no disponible |
| Latencia local Apple M4 (batched) | 34,98 ms / traza | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ONNX INT8 ocupa 78,71 MB, por lo que la huella en memoria es muy reducida (del orden de cientos de MB contando el runtime).
- GPU recomendadas: no disponible; el perfil de latencia publicado corresponde a Apple M4 en CPU/NPU.
- Cabe en cualquier GPU consumer (incluso iGPU) y en CPU convencional, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), `optimum` de Hugging Face, o cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: 34,98 ms por traza en Apple M4 batched; no se han publicado cifras para GPU o CUDA.
- No se incluye la versión PyTorch original en el repositorio, lo que dificulta el despliegue con vLLM, llama.cpp o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenPaper v0.1 | no disponible (base destilado, INT8 78,71 MB) | no disponible | MAE 0,0316 / Spearman 0,7863 en su test | no disponible | HF (`curieous/penpaper-v01-modernbert-rubric`) |
| `distilbert/distilroberta-base` | no disponible | no disponible | no disponible | no disponible | HF público |
| Baseline heuristico (referência del autor) | n/a | n/a | MAE 0,2648 / Spearman 0,0447 | n/a | definido en la model card |

No hay otros modelos comparables publicados en la información disponible.

## Limitaciones y advertencias

- La licencia no está especificada: no se puede asumir uso comercial sin contactar con el autor.
- No se declaran los idiomas soportados; el vocabulario depende del modelo base y no hay documentación al respecto.
- No se indica la longitud máxima de contexto aceptada; trazas más largas requieren truncado.
- Riesgo de sobreajuste al dataset propio (`D5_sim_traces.jsonl` de 1920 ejemplos); se desconoce su generalización fuera del dominio.
- La etiqueta "rubric" y el protocolo de puntuación de las ocho dimensiones no se describen en la model card, lo que dificulta replicar o interpretar las salidas.
- El repo (0,1 GB) no incluye la versión PyTorch, lo que impide verificar de forma independiente la discrepancia reportada de 0,0058.
- El nombre del modelo menciona "modernbert", pero la model card declara ajuste sobre `distilbert/distilroberta-base`; conviene verificar la base real antes de usarlo en producción.
- La puntuación se limita a regresión numérica: no genera explicaciones ni justifica las rúbricas, por lo que no sirve como evaluador interpretable por sí solo.
- No hay evidencia publicada de comportamiento en dominios distintos (atención al cliente, código, matemáticas, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/curieous/penpaper-v01-modernbert-rubric
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- No se han encontrado más enlaces (paper, blog, repositorio o demo) en la informacion disponible.
