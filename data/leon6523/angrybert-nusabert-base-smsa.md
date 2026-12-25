# leon6523/angrybert-nusabert-base-smsa

## Resumen

AngryBERT-NusaBERT-Base-SMSA es un modelo BERT base afinado para clasificación de texto, concretamente para la tarea de análisis de sentimiento en el dataset `smsa`. Lo publica el usuario `leon6523` en Hugging Face y parte del checkpoint `nusabert-base`, un modelo base orientado a lenguas de Indonesia. El ajuste se realizó con el framework AngryBERT, un pipeline orientado a entrenamiento y evaluación de clasificadores de texto.

El modelo resuelve una tarea de clasificación supervisada: asignar una etiqueta de sentimiento (probablemente en varias clases, dado que el autor reporta macro-F1 por clase) a textos cortos, con una longitud máxima de entrada de 128 tokens. Es relevante para desarrolladores que necesiten un clasificador de sentimiento ligero sobre textos en indonesio o malayo, o como referencia de un experimento reproducible con métricas detalladas de entrenamiento.

Tiene 110.644.227 parámetros según los metadatos del Hub, lo que corresponde a una arquitectura BERT base estándar (alrededor de 110 millones). El repositorio ocupa 5,3 GB, probablemente por incluir checkpoints intermedios y artefactos de entrenamiento además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) base, según el tag `bert` del Hub y el checkpoint `nusabert-base` |
| Parametros totales | 110.644.227 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base NusaBERT está orientado a lenguas de Indonesia, pero no se especifica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del Hub) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT en configuración base, con 110.644.227 parámetros. El punto de partida es `nusabert-base`, y el ajuste se hizo con el framework AngryBERT sobre el dataset `smsa`. No se proporcionan detalles sobre el corpus de preentrenamiento del modelo base ni sobre el tamaño o la composición del dataset `smsa`.

El entrenamiento se realizó hasta 20 épocas, con tamaño de lote 16, longitud máxima de secuencia 128 y tasa de aprendizaje inicial de 2e-05. El mejor checkpoint se seleccionó por macro-F1 de validación, alcanzando 0,9231 tras 3 épocas. El autor guarda métricas por época de entrenamiento y validación, brechas de sobreajuste, resultados por clase, matrices de confusión y diagnósticos de calibración en los archivos `metrics.json` y `metrics.csv`. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto para análisis de sentimiento sobre entradas de hasta 128 tokens.
- Clasificación multiclase: el autor reporta resultados por clase, lo que indica más de dos etiquetas.
- Salida de probabilidades por clase susceptible de análisis de calibración (el autor guarda diagnósticos de calibración).
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de comentarios en foros o redes: el modelo clasifica reseñas o comentarios cortos en sentimiento positivo, neutro o negativo para enrutar las publicaciones a revisión humana cuando la puntuación es baja.
- Análisis de opiniones de producto: procesamiento por lotes de reseñas de hasta 128 tokens para agregar sentimiento por producto y detectar tendencias negativas.
- Monitorización de menciones en redes sociales: clasificación de publicaciones cortas en indonesio o malayo para alertas de reputación, dado el origen NusaBERT del modelo base.
- Enrutamiento de tickets de soporte: clasificación automática del tono del mensaje del cliente para priorizar tickets con sentimiento claramente negativo.
- Análisis de encuestas abiertas: etiquetado de respuestas breves de encuestas NPS para segmentar clientes promotores, pasivos y detractores.
- Filtrado previo en pipelines de datos: clasificación automática de grandes volúmenes de texto corto antes de un análisis más costoso, aprovechando su tamaño reducido de 110 millones de parámetros.
- Referencia para experimentos reproducibles: el repositorio incluye métricas, matrices de confusión y calibración, útil como punto de partida para comparar técnicas de ajuste en clasificación de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la métrica de validación reportada por el autor:

| Metrica | Valor |
|---|---|
| Macro-F1 de validación (mejor checkpoint) | 0,9231 |
| Epoca del mejor checkpoint | 3 (de hasta 20) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 440 MB para los pesos (110,6 M × 4 bytes) más el coste de activaciones, aproximadamente 1 GB en total con lotes pequeños.
- VRAM estimada en fp16/bf16: alrededor de 220 MB para los pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; para lotes grandes en servidor, A100 o H100 no son necesarias.
- CPU: la inferencia en CPU es viable para lotes pequeños, dado el tamaño del modelo.
- Opciones de despliegue: transformers de Hugging Face (pesos safetensors), exportación a ONNX o TorchScript mediante las herramientas estándar; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AngryBERT-NusaBERT-Base-SMSA | 110,6 M | 128 | 0,9231 (validación, dataset propio) | no disponible | Hugging Face |
| BERT base estándar | 110 M | 512 | no disponible | Apache 2.0 (BERT original) | Hugging Face |
| Indobert / NusaBERT base sin ajustar | aproximadamente 110 M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se especifica la licencia del modelo ni la del checkpoint base `nusabert-base`; no se puede asumir uso comercial permitido sin verificarlo.
- El modelo es un clasificador de sentimiento específico para el dataset `smsa`; fuera de ese dominio, la precisión puede degradarse significativamente.
- Longitud máxima de 128 tokens: no apto para documentos largos o conversaciones multi-turno sin truncado previo.
- No se detallan sesgos conocidos, composición del dataset ni idiomas soportados; la evaluación en idiomas distintos del original no está garantizada.
- Riesgo de alucinación no aplicable en sentido estricto porque la salida es una etiqueta de clasificación, pero las predicciones pueden ser erróneas en textos ambiguos, irónicos o fuera de dominio.
- El repositorio ocupa 5,3 GB por checkpoints intermedios; conviene descargar solo los archivos safetensors necesarios.
- El modelo tiene 87 descargas y 0 likes: disponibilidad y mantenimiento comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/leon6523/angrybert-nusabert-base-smsa
