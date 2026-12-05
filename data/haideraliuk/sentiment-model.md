# haideraliuk/sentiment-model

## Resumen

`sentiment-model` es un modelo de clasificación de texto desarrollado por el usuario de Hugging Face haideraliuk. Se trata de un fine-tuning de `distilbert-base-uncased`, la versión destilada de BERT con 6 capas y 66,9 millones de parámetros, orientado a análisis de sentimiento. El modelo se ha entrenado con la librería Transformers y la clase `Trainer`, y se distribuye con licencia Apache 2.0.

El modelo resuelve la tarea de clasificación de sentimiento sobre texto en inglés, aunque la model card no especifica el número de clases ni el dataset utilizado. Su relevancia es limitada: se trata de un experimento de fine-tuning con resultados modestos (accuracy de 0,6598 y F1 macro de 0,6493 en el conjunto de evaluación), sin documentación sobre los datos de entrenamiento ni sobre los usos previstos.

Por su tamaño reducido y su arquitectura DistilBERT, es un candidato razonable para prototipado rápido en CPU o GPU de gama baja, pero sus métricas no lo sitúan como una opción de producción frente a alternativas mejor documentadas y con mayor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización dinámica posible vía PyTorch/ONNX) |
| Idiomas soportados | no disponible (el modelo base es `uncased` en inglés, pero el autor no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `distilbert-base-uncased`, un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención, destilado de BERT-base. Sobre la cabeza de clasificación se aplica una capa lineal para la tarea de clasificación de sentimiento. El número de etiquetas de salida no se especifica en la model card.

El entrenamiento se realizó durante 3 épocas con un learning rate de 2e-5, batch size de 32, optimizador AdamW (variante fused) con betas (0,9; 0,999), scheduler lineal y semilla 42. El dataset de entrenamiento no se documenta ("unknown dataset" según la model card). No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional. Las versiones de framework declaradas son Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 4.8.5 y Tokenizers 0.23.1.

## Capacidades

- Clasificación de texto para análisis de sentimiento (número de clases no especificado).
- Generación de etiquetas de sentimiento con puntuaciones de confianza vía `pipeline("text-classification")`.
- Compatible con la API `endpoints_compatible` de Hugging Face Inference Endpoints.
- Procesamiento de secuencias de hasta 512 tokens (límite del modelo base).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe no declarada; el tokenizador `uncased` del modelo base está orientado a inglés.

## Casos de uso

- Análisis de opiniones de clientes: clasificar reseñas o tickets de soporte en categorías de sentimiento para priorizar la atención. Adecuado por su bajo coste de inferencia, aunque la precisión de ~0,66 limita su uso a triaje preliminar.
- Monitorización de redes sociales: procesar grandes volúmenes de menciones en tiempo casi real en CPU gracias a sus 67M de parámetros.
- Enrutamiento de correos o formularios: etiquetar mensajes entrantes como positivos, neutros o negativos para dirigirlos al equipo adecuado.
- Filtrado de comentarios en foros o comunidades: detectar contenido negativo para revisión humana.
- Análisis de encuestas NPS: clasificar respuestas abiertas de forma automática antes de un análisis cualitativo más profundo.
- Prototipado y experimentación académica: servir como baseline rápido para comparar con modelos de sentimiento mejor entrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas; datos extraídos de la tabla de entrenamiento de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluación final) | 0,7470 |
| Accuracy | 0,6598 |
| F1 weighted | 0,6493 |
| F1 macro | 0,6493 |

Evolución por época:

| Epoca | Validation loss | Accuracy | F1 weighted | F1 macro |
|---|---|---|---|---|
| 1 | 0,8737 | 0,6080 | 0,5529 | 0,5529 |
| 2 | 0,7226 | 0,6975 | 0,6881 | 0,6881 |
| 3 | 0,7117 | 0,6821 | 0,6736 | 0,6736 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9M × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y también en CPU.
- GPU recomendadas: ninguna en particular; para alto throughput, una T4 o L4 es suficiente.
- Opciones de despliegue: `transformers` pipeline, Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime, TorchScript, o exportación a GGUF para llama.cpp (no verificada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| haideraliuk/sentiment-model | 66,9M | 512 | Apache 2.0 | Accuracy 0,6598 (eval propia) | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9M | 512 | Apache 2.0 | ~0,91 accuracy en SST-2 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125M | 512 | MIT | Métricas publicadas en su model card | Hugging Face |
| finiteautomata/bertweet-base-sentiment-analysis | ~135M | 128 | MIT | Métricas publicadas en su model card | Hugging Face |

La comparación de rendimiento con las alternativas no es directa porque los conjuntos de evaluación difieren; los valores de las alternativas corresponden a sus benchmarks publicados, no a una evaluación común.

## Limitaciones y advertencias

- Métricas modestas: accuracy de 0,6598 y F1 macro de 0,6493, insuficientes para muchos escenarios de producción.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos de dominio, calidad de etiquetas o cobertura.
- Número de clases de salida no especificado en la model card; hay que inspeccionar `config.json` para conocerlo.
- Idiomas no declarados; el modelo base está orientado a inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas con confianza alta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset impide verificar el cumplimiento de derechos de terceros.
- Model card generada automáticamente y sin revisar: faltan secciones de usos previstos, limitaciones y datos de entrenamiento.
- Sin likes ni validación comunitaria; 209 descargas en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haideraliuk/sentiment-model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
