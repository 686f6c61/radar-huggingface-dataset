# 3p3r/aegis-firewall-generic-text-light

## Resumen

Aegis Firewall Generic Text Light es un clasificador de texto en inglés afinado a partir de `sentence-transformers/all-MiniLM-L6-v2`, publicado por el usuario 3p3r. Su propósito declarado, deducible del nombre y de la tarea (`text-classification`), es actuar como filtro ligero de contenido textual genérico, presumiblemente para detectar entradas no deseadas o peligrosas en pipelines de aplicaciones con LLM.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 0,1 GB, lo que sitúa su huella en el rango de los modelos basados en MiniLM (alrededor de 22 millones de parámetros en el backbone original). Está etiquetado con los datasets `google/boolq` y `tasksource/commonsense_qa_2.0`, lo que sugiere que el ajuste se realizó sobre tareas de razonamiento y comprensión en inglés.

Su relevancia práctica es limitada pero concreta: los filtros de texto pequeños y rápidos son útiles como primera capa de moderación o enrutamiento antes de invocar modelos generativos más costosos. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, y el acceso está restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | no disponible (el backbone MiniLM-L6 tiene aproximadamente 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MiniLM-L6 original: 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder transformer de 6 capas y dimensión oculta 384, originalmente entrenado para generar embeddings de frases mediante destilación de modelos mayores. Sobre esa base se ha realizado un ajuste supervisado para clasificación de texto, añadiendo presumiblemente una cabeza de clasificación sobre la representación pooled.

Los tags del repositorio indican el uso de `google/boolq` y `tasksource/commonsense_qa_2.0` como datasets de entrenamiento o evaluación. No se dispone de información sobre el número de tokens vistos, la composición exacta del dataset, el uso de técnicas de alineación (RLHF, DPO) ni hiperparámetros de ajuste. Tampoco se documenta ninguna innovación técnica destacable más allá del propio fine-tuning. La etiqueta `hailo` y `hailo-10h` sugiere compatibilidad o exportación orientada al acelerador Hailo-10H, aunque no se detalla el procedimiento.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Filtrado o moderación de contenido textual genérico, según el nombre del modelo.
- Inferencia ligera apta para entornos con recursos limitados (repo de 0,1 GB).
- Posible integración en pipelines de seguridad previos a modelos generativos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Moderación previa de prompts: el modelo puede actuar como primera capa que descarta entradas potencialmente problemáticas antes de enviarlas a un LLM mayor, reduciendo coste y latencia.
- Enrutamiento de consultas: clasificar la intención o categoría de un texto entrante para dirigirlo al modelo o flujo adecuado en una arquitectura multi-modelo.
- Filtrado de datos de entrenamiento: cribar grandes corpus en inglés para eliminar ejemplos no deseados antes de construir datasets de ajuste.
- Detección de contenido en formularios: validar entradas de usuario en aplicaciones web con un clasificador pequeño desplegable en CPU.
- Clasificación de preguntas y respuestas: aprovechando el ajuste sobre BoolQ y CommonsenseQA, puede usarse para etiquetar pares pregunta-respuesta en pipelines de evaluación.
- Despliegue en dispositivos periféricos: gracias a su tamaño reducido y a la etiqueta Hailo-10H, es candidato para inferencia en hardware de borde con aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (modelo de ~22 M de parámetros y repo de 0,1 GB); cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos de borde; la etiqueta `hailo-10h` apunta a despliegue en el acelerador Hailo-10H.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, posiblemente Hailo Runtime; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles; por tamaño, la inferencia en CPU debería ser de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis Firewall Generic Text Light | ~22 M (backbone MiniLM-L6) | no disponible (256 en base) | Clasificación de texto (en) | CC BY-NC-SA 4.0 | Gated en HF |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Abierto en HF |
| distilbert-base-uncased | ~66 M | 512 tokens | Clasificación / NLU | Apache 2.0 | Abierto en HF |
| roberta-base | ~125 M | 512 tokens | Clasificación / NLU | MIT | Abierto en HF |

Frente a sus alternativas, el modelo de 3p3r es más pequeño que DistilBERT y RoBERTa, pero su licencia no comercial y el acceso restringido lo hacen menos atractivo para producción comercial que los modelos base abiertos.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que complica la automatización de pipelines.
- Solo inglés: no apto para contenido en castellano u otros idiomas.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos en la moderación.
- No se documentan sesgos, métricas de evaluación ni umbrales recomendados; el uso en producción exigiría validación propia.
- El tamaño de contexto heredado de MiniLM-L6 (256 tokens) limita la clasificación de textos largos.
- Cero descargas y cero likes en el momento de la consulta: modelo sin validación comunitaria ni evidencia pública de rendimiento.
- La etiqueta `hailo-10h` sugiere un objetivo de despliegue específico; no se garantiza compatibilidad con otros runtimes sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-generic-text-light
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
- Dataset CommonsenseQA 2.0: https://huggingface.co/datasets/tasksource/commonsense_qa_2.0
