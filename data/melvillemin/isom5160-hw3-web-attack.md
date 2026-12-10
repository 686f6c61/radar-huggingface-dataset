# MelvilleMin/isom5160-hw3-web-attack

## Resumen

MelvilleMin/isom5160-hw3-web-attack es un modelo de clasificación de texto publicado en Hugging Face por el usuario MelvilleMin, aparentemente como parte de un trabajo académico (el identificador sugiere la asignatura ISOM5160 y una tarea de clasificación de ataques web). Está construido sobre la arquitectura RoBERTa, con 124.647.170 parámetros totales, lo que corresponde a la configuración base de dicha familia (RoBERTa-base). El pipeline declarado es text-classification y los pesos se distribuyen en formato safetensors.

La model card es la plantilla automática de Hugging Face sin rellenar: todos los campos relevantes (desarrollador, licencia, idiomas, datos de entrenamiento, evaluación) figuran como "More Information Needed". No hay métricas, ni descripción de la tarea concreta, ni documentación del conjunto de datos empleado. El repositorio ocupa aproximadamente 0,5 GB y no registra descargas ni likes en el momento de la consulta.

Por su tamaño y arquitectura, el modelo es ligero y apto para inferencia en CPU o GPU de consumo, pero su utilidad práctica queda condicionada a la ausencia casi total de documentación. Se desconoce qué etiquetas produce, con qué datos se ajustó y cuál es su rendimiento real; cualquier uso en producción exigiría una validación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, base) |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens de entrada, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización dinámica posible vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RoBERTa, un transformer encoder basado en BERT con pretraining mejorado (dynamic masking, eliminación de la tarea NSP, batches mayores). El recuento de 124,6 millones de parámetros coincide con RoBERTa-base, por lo que lo más probable es que se trate de un ajuste fino de dicho checkpoint sobre una tarea de clasificación binaria o multiclase relacionada con ataques web.

No se dispone de información sobre el conjunto de datos de ajuste, el número de épocas, la función de pérdida, la composición del corpus ni si hubo aumentación de datos. Tampoco hay constancia de técnicas de alineación (RLHF/DPO), que en un modelo encoder de clasificación no serían de aplicación habitual. La model card no documenta hiperparámetros ni infraestructura de entrenamiento.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado presumiblemente a detectar peticiones o patrones de ataque web.
- Codificación de secuencias: al ser un encoder RoBERTa, genera representaciones contextuales utilizables para tareas derivadas (extracción de características, similitud semántica).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de ataques web en logs: el modelo podría clasificar cadenas de peticiones HTTP o payloads como benignos o maliciosos, integrándose en un WAF o en un pipeline de análisis de logs. Requiere validar previamente las etiquetas reales del modelo.
- Filtrado de formularios y entradas de usuario: clasificar contenido sospechoso (XSS, SQLi) antes de procesarlo en el backend, aprovechando la baja latencia de un encoder de 124M de parámetros.
- Moderación de contenido textual: si las etiquetas lo permiten, clasificar mensajes de usuario en categorías de riesgo; no obstante, la falta de documentación obliga a inspeccionar la configuración de etiquetas del checkpoint.
- Prototipado académico: servir como línea base en experimentos de clasificación de seguridad web, comparando su rendimiento con reglas heurísticas o modelos mayores.
- Extracción de embeddings para búsqueda: usar las representaciones del encoder para indexar y recuperar muestras similares en un corpus de tráfico web etiquetado.
- Pipeline de enriquecimiento de alertas: etiquetar automáticamente alertas de IDS/IPS con una categoría de ataque, reduciendo la carga de triaje manual, siempre que se valide la calidad del clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en fp32 (124,6M de parámetros × 4 bytes), y en torno a 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden servirlo con holgura, aunque el modelo está claramente sobredimensionado para estas GPUs.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: transformers (Pipeline de text-classification), Text Embeddings Inference (el tag text-embeddings-inference está presente), ONNX Runtime y TorchScript mediante exportación; llama.cpp y Ollama no son adecuados para un encoder de clasificación.
- Latencia y throughput: no disponibles; en CPU se espera un throughput de decenas a cientos de secuencias por segundo para entradas cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MelvilleMin/isom5160-hw3-web-attack | 124,6M | no disponible | Clasificación de texto | no disponible | Hugging Face, 0 descargas |
| roberta-base | 125M | 512 tokens | Masked LM / base para fine-tuning | MIT | Hugging Face, ampliamente usado |
| distilbert-base-uncased | 66M | 512 tokens | Masked LM / clasificación | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110M | 512 tokens | Masked LM / clasificación | Apache 2.0 | Hugging Face |

La comparación directa con los checkpoints base es limitada porque este modelo es un ajuste fino del que no se conocen ni la tarea exacta ni el rendimiento. Frente a distilbert-base-uncased ofrece el doble de parámetros y presumiblemente mayor capacidad, a costa de más cómputo; frente a roberta-base, comparte arquitectura pero carece de la documentación y la licencia clara de este último.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card es la plantilla automática, sin información sobre etiquetas, datos ni evaluación.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución; conviene contactar con el autor antes de cualquier despliegue.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos lingüísticos, de dominio ni de representación.
- Riesgo de alucinación: aunque es un modelo de clasificación y no generativo, puede producir falsos positivos y falsos negativos con una calibración desconocida.
- Idiomas no declarados: se desconoce si el ajuste se realizó sobre textos en inglés, castellano u otros idiomas.
- Contexto máximo no confirmado: si se hereda de RoBERTa-base, sería de 512 tokens, insuficiente para documentos largos.
- Sin métricas ni validación publicadas: cualquier uso en producción requiere una evaluación propia sobre un conjunto de test representativo.
- Procedencia académica: el identificador sugiere un trabajo de curso, sin garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MelvilleMin/isom5160-hw3-web-attack
- Paper de RoBERTa (referencia de arquitectura): https://arxiv.org/abs/1907.11692
- Paper de BERT (referencia de la familia): https://arxiv.org/abs/1810.04805
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
