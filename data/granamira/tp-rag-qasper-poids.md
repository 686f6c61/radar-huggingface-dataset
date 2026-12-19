# granamira/tp-rag-qasper-poids

## Resumen

`granamira/tp-rag-qasper-poids` es un repositorio de pesos publicado por el usuario granamira (equipo Kaggle "team1") que agrupa los modelos reentrenados utilizados en un trabajo práctico de RAG (generación aumentada por recuperación) sobre el conjunto de datos QASPER. No es un modelo base nuevo, sino un paquete de artefactos derivados: un reranker `bge-reranker-large` ajustado, un LoRA sobre `Qwen2.5-3B-Instruct` y un caché de generaciones (7 por pregunta) para los splits de desarrollo y test.

El repositorio está pensado para ser descargado automáticamente por el notebook del equipo, de modo que la evaluación y la generación de la entrega final sean reproducibles. Incluye dos variantes por modelo: `rr_train`/`lora_train`, entrenadas solo con el split de entrenamiento y evaluadas en dev, y `rr_full`/`lora_full`, entrenadas con train + dev para la entrega final de la competición.

Su interés es acotado pero claro: sirve como ejemplo reproducible de un pipeline RAG completo (recuperación con reranker y generación con un LLM de 3B ajustado mediante LoRA) sobre un corpus científico de preguntas y respuestas, y permite a otros equipos inspeccionar los pesos y el caché sin reejecutar el entrenamiento. El tamaño total del repositorio es de 4,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo único: paquete con reranker `bge-reranker-large` (encoder tipo BERT) y LoRA sobre `Qwen2.5-3B-Instruct` (transformer decoder-only) |
| Parametros totales | No disponible (el LoRA se aplica sobre Qwen2.5-3B-Instruct, ~3.000 millones; el reranker `bge-reranker-large` es del orden de cientos de millones, cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponible (la model card está en francés; el modelo base Qwen2.5 cubre múltiples idiomas, pero el repo no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo monolítico, sino dos componentes entrenados de forma independiente para una tarea de RAG sobre QASPER. El primero es un reranker basado en `bge-reranker-large`, ajustado para reordenar los pasajes recuperados antes de la generación. El segundo es un adaptador LoRA entrenado sobre `Qwen2.5-3B-Instruct`, que actúa como generador de respuestas condicionado al contexto recuperado.

Cada componente se ha entrenado en dos configuraciones: `rr_train` y `lora_train` usan únicamente el split de entrenamiento y se evalúan en el split de desarrollo; `rr_full` y `lora_full` usan train + dev y se destinan a la entrega final. El repositorio incluye además un directorio `cache` con las generaciones (7 por pregunta) de los splits de dev y test, que el notebook lee directamente. No se especifican hiperparámetros de entrenamiento, número de épocas, composición del dataset ni si hubo ajuste adicional por RLHF o DPO.

## Capacidades

- Generación de respuestas condicionadas a contexto recuperado (RAG) sobre preguntas del corpus QASPER.
- Reordenación de pasajes candidatos mediante el reranker `bge-reranker-large` ajustado.
- Generación de múltiples candidatos por pregunta (7 por pregunta según el caché incluido), útil para votación o selección posterior.
- Ajuste eficiente en parámetros mediante LoRA sobre un modelo de 3B, lo que reduce los requisitos de entrenamiento.
- Reproducibilidad del pipeline completo a través del notebook que descarga el repositorio.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de un pipeline RAG académico: el repositorio permite cargar el reranker y el LoRA ya entrenados y ejecutar la evaluación sobre dev sin reentrenar, útil para comparar configuraciones de recuperación.
- Evaluación de sistemas de pregunta-respuesta sobre artículos científicos: el ajuste sobre QASPER está orientado a responder preguntas sobre papers, un escenario realista en herramientas de búsqueda académica.
- Estudio de LoRA sobre modelos de 3B: los adaptadores `lora_train` y `lora_full` sirven para analizar el efecto de incluir el split de desarrollo en el entrenamiento final frente a una validación honesta.
- Construcción de un caché de generaciones: el directorio `cache` con 7 generaciones por pregunta puede reutilizarse para analizar variabilidad de salidas, aplicar votación mayoritaria o comparar métricas de evaluación sin volver a inferir.
- Punto de partida para equipos en competiciones tipo Kaggle: la estructura train/dev/full y el notebook de descarga automática son un esqueleto reutilizable para tareas de QA sobre documentos.
- Auditoría de artefactos de competición: al estar todo en safetensors y separado por componentes, otro equipo puede inspeccionar los pesos, verificar el pipeline y detectar posibles fugas de datos entre splits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El componente generador es un LoRA sobre Qwen2.5-3B-Instruct; en fp16 requiere del orden de 6-7 GB de VRAM solo para pesos, más overhead de contexto y caché KV.
- El reranker `bge-reranker-large` añade una carga menor (cientos de millones de parámetros), pero conviene reservar al menos 1-2 GB adicionales si se ejecuta en la misma GPU.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 con cuantización o en fp16 ajustado; en GPUs de 8 GB puede requerir cuantización a 8 o 4 bits del modelo base.
- Para entrenamiento o evaluación a gran escala son preferibles A100, H100 o L40S, especialmente si se procesan las 7 generaciones por pregunta del caché.
- Opciones de despliegue: vLLM o TGI para el generador (con el LoRA fusionado o cargado como adaptador), y llama.cpp/Ollama si se convierte el modelo base a GGUF; el reranker puede servirse con sentence-transformers o infraestructura similar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granamira/tp-rag-qasper-poids | LoRA sobre Qwen2.5-3B-Instruct + bge-reranker-large | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | ~3.000 millones | 32K (según model card oficial) | Benchmarks públicos del modelo base | Apache 2.0 (según model card oficial) | Hugging Face |
| bge-reranker-large | Cientos de millones (encoder) | No aplica (reranker) | MTEB/MS MARCO públicos del modelo base | MIT (según model card oficial) | Hugging Face |

La comparativa directa no es estricta, porque este repositorio es un paquete de artefactos ajustados y no un modelo base publicado con benchmarks propios. Los modelos de referencia son los originales sobre los que se construye.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; antes de cualquier uso comercial o redistribución debe verificarse la licencia de los modelos base (Qwen2.5-3B-Instruct y bge-reranker-large) y la del propio repositorio.
- No hay model card técnica detallada: se desconocen hiperparámetros, datos exactos de entrenamiento y métricas de evaluación.
- El ajuste está especializado en QASPER; el rendimiento fuera de ese dominio no está caracterizado y probablemente sea inferior.
- El caché de generaciones incluido puede contener sesgos o errores del modelo base y no debe tratarse como verdad de referencia.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad; conviene auditar los pesos antes de integrarlos en producción.
- No se declaran idiomas soportados; aunque Qwen2.5 es multilingüe, el ajuste se hizo sobre un corpus en inglés (QASPER) y la model card está en francés, lo que puede afectar al comportamiento en otros idiomas.
- Riesgo de alucinación inherente a un generador de 3B condicionado a contexto recuperado; el reranker mitiga pero no elimina pasajes irrelevantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/granamira/tp-rag-qasper-poids
- Modelo base del generador (referencia): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base del reranker (referencia): https://huggingface.co/BAAI/bge-reranker-large
- Dataset QASPER (referencia): https://huggingface.co/datasets/allenai/qasper
