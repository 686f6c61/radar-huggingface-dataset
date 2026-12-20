# Hooshaai/svd-linear-attention-distilbert-agnews-full-roast

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-roast` es un punto de control derivado de DistilBERT (`distilbert-base-uncased`) publicado por Hooshaai, orientado a clasificación de texto en inglés y etiquetado como experimento de compresión y factorización de atención. El modelo aplica SVD (descomposición en valores singulares) sobre las proyecciones lineales de atención (Q, K, V, O) con una etapa de posentrenamiento denominada "roast", y se presenta como validado sobre el conjunto de evaluación GLUE.

La arquitectura de partida es un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa. El repositorio declara licencia MIT, idioma inglés y pipeline `text-classification`, pero la propia model card deja sin publicar las métricas finales tras la factorización (accuracy, F1, parámetros resultantes, VRAM y throughput figuran como "N/A"), por lo que no es posible verificar el impacto real de la compresión.

Su relevancia es metodológica más que de rendimiento: documenta una receta de factorización SVD con asignación simétrica de valores singulares ($\sqrt{\Sigma}$) para mantener estabilidad numérica en FP16, un enfoque reutilizable para reducir el coste de almacenamiento e inferencia de modelos encoder pequeños en tareas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas mediante SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (la model card menciona estabilidad numérica en FP16, no cuantización) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargable vía `huggingface_hub`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder de 6 capas con 12 cabezas de atención y 768 dimensiones ocultas, destilado del BERT base. Sobre ese backbone se aplica una etapa de posentrenamiento ("roast") y una factorización SVD de las proyecciones lineales de atención Q, K, V y O, con rango adaptativo ("adaptive") en lugar de rango completo 768. La asignación simétrica de valores singulares ($\sqrt{\Sigma}$) se introduce para preservar el rango de representación y evitar inestabilidad numérica en FP16.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card declara GLUE como dataset de referencia y accuracy/F1 como métricas, pero no especifica qué subconjunto de GLUE se usó para la evaluación ni publica los valores obtenidos. El identificador del repositorio menciona "agnews", lo que sugiere evaluación o ajuste sobre AG News, aunque esto no se confirma en la documentación.

## Capacidades

- Clasificación de texto en inglés (`pipeline_tag: text-classification`).
- Codificación de secuencias mediante representaciones de encoder; no es un modelo generativo.
- Inferencia con proyecciones de atención factorizadas por SVD, orientada a reducir huella de parámetros.
- Compatible con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`) y con `text-embeddings-inference` según los tags del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de titulares y noticias por categoría (AG News): el modelo puede asignar etiquetas temáticas a titulares y resúmenes en inglés; su tamaño reducido permite procesar lotes grandes en CPU o GPU de gama baja.
- Moderación de contenido en inglés: clasificación binaria o multiclase de comentarios y publicaciones en pipelines de preprocesado, con latencia baja por ser un encoder de 6 capas.
- Enrutamiento de tickets de soporte: etiquetado automático de incidencias por departamento o prioridad antes de pasarlas a un sistema de gestión, aprovechando la salida de `AutoModelForSequenceClassification`.
- Filtrado de reseñas y detección de sentimiento: análisis de polaridad en reseñas de producto o comentarios, como componente previo a un sistema de analítica.
- Clasificación de documentos cortos en pipelines de búsqueda: etiquetado de fragmentos para indexación o filtrado por categoría en motores de búsqueda internos.
- Investigación sobre compresión de modelos: banco de pruebas para medir el efecto de la factorización SVD con rango adaptativo en la precisión de clasificación frente al DistilBERT denso.
- Prototipado en entornos con recursos limitados: al ser un encoder pequeño, es adecuado para experimentos en portátiles o instancias CPU sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos, pero todos los campos relevantes figuran como "N/A". Los únicos datos numéricos son los de la línea base densa.

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecoaste de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la información disponible. El ratio de compresión declarado (1,00x) no refleja reducción efectiva alguna, y el estado "Verification: PASS" no viene acompañado de métricas reproducibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible tras la factorización; la línea base densa declara 420,0 MB de pico.
- GPU recomendadas: no disponibles de forma específica; por el tamaño del backbone (66,9 M de parámetros) cabe holgadamente en cualquier GPU consumer.
- GPU consumer: sí, cabe en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), `text-embeddings-inference` según los tags del repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card marca throughput como "N/A tok/s".
- Nota de carga: el ejemplo de la model card descarga `weights.pt` y lo carga con `torch.load`, no con `from_pretrained` estándar, lo que puede requerir adaptación manual del `state_dict` al modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-roast | 66,9 M (antes de factorizar); después no disponible | no disponible (base: 512 tokens) | Clasificación de texto (inglés) | MIT | Hugging Face, 0 descargas, 0 likes |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | 125 M | 512 tokens | Encoder base, ajustable a clasificación | MIT | Hugging Face, ampliamente usado |

El modelo no aporta mejoras verificadas frente a `distilbert-base-uncased` en precisión ni en número de parámetros efectivos: el ratio de compresión declarado es 1,00x y las métricas posteriores a la factorización no se publican.

## Limitaciones y advertencias

- Métricas no publicadas: accuracy, F1, parámetros resultantes, VRAM y throughput figuran como "N/A"; no hay evidencia reproducible de que la factorización preserve el rendimiento.
- Ratio de compresión de 1,00x: no se demuestra reducción real de tamaño ni de coste de inferencia.
- Sesgos: hereda los sesgos de `distilbert-base-uncased` y de los datos de ajuste, no documentados.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí riesgo de clasificaciones erróneas en dominios alejados del entrenamiento.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: no se especifica la longitud máxima efectiva tras la factorización; la base admite 512 tokens.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de evaluación (GLUE) tienen sus propias condiciones que conviene revisar.
- Repositorio sin tracción: 0 descargas y 0 likes; tamaño del repo de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o estar vacíos.
- Carga no estándar: el ejemplo usa `torch.load` sobre `weights.pt` en lugar de `from_pretrained`, lo que complica la integración directa en producción.
- Estado "Verification: PASS" sin metodología publicada; no debe interpretarse como validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-roast
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Cita de referencia (arXiv preprint, 2026, no verificable): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team.
