# gfzhou-fdu/distilbert-emotion-hw2

## Resumen

DistilBERT fine-tuned on Emotion Classification es un modelo de clasificación de emociones en inglés desarrollado por el usuario gfzhou-fdu. Se trata de un ajuste fino de `distilbert-base-uncased`, la versión destilada de BERT con 6 capas y 66,9 millones de parámetros, sobre el dataset English Twitter Emotion (`dair-ai/emotion`) para clasificar textos en seis categorías: sadness, joy, love, anger, fear y surprise.

El modelo resuelve una tarea acotada de clasificación de texto (text-classification) sobre enunciados cortos en inglés, típicamente tuits. Su relevancia es práctica y limitada: sirve como componente ligero para análisis de sentimiento a nivel de emoción en pipelines de moderación, monitorización de opinión o investigación académica, con un coste computacional muy bajo gracias a su tamaño reducido y a su ventana de contexto corta heredada de DistilBERT.

No es un modelo generativo ni conversacional: no produce texto, no soporta tool calling ni razonamiento multi-paso. Es un clasificador discriminativo que devuelve una distribución de probabilidad sobre seis etiquetas. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esta base se aplicó un ajuste fino supervisado para clasificación multietiqueta de seis clases, sustituyendo la cabeza original por una capa de clasificación de 6 salidas.

El entrenamiento se realizó sobre la configuración `split` del dataset `dair-ai/emotion` (16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test), con optimizador AdamW (`weight_decay=0.01`), decaimiento lineal del learning rate, `learning_rate=1e-4`, batch de entrenamiento de 32, batch de evaluación de 64 y 2 épocas. La configuración final se seleccionó por F1 ponderado de validación entre 12 ejecuciones con semilla fija de 42. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador.

## Capacidades

- Clasificación de texto en seis emociones: sadness (0), joy (1), love (2), anger (3), fear (4) y surprise (5).
- Salida de distribución de probabilidad por clase mediante `pipeline("text-classification", top_k=None)`.
- Procesamiento de enunciados cortos en inglés, orientado a texto tipo Twitter.
- Inferencia muy rápida y de bajo coste por su tamaño reducido (66,9 M de parámetros).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre.
- Sin capacidades de visión, audio ni modo thinking.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Moderación de comentarios en redes sociales: clasificar respuestas de usuarios en emociones negativas (anger, sadness, fear) para priorizar revisiones humanas o activar respuestas automáticas de contención.
- Monitorización de opinión sobre productos o marcas: agregar la distribución de emociones en tuits o reseñas cortas para detectar picos de anger o surprise tras un lanzamiento.
- Enrutamiento en atención al cliente: etiquetar mensajes entrantes por emoción para derivar los casos de anger o fear a agentes especializados con mayor rapidez.
- Investigación en psicología computacional o ciencias sociales: anotar corpus de texto corto en inglés con etiquetas emocionales de forma reproducible y a bajo coste.
- Filtrado previo en pipelines de análisis de sentimiento: usar la emoción detectada como señal auxiliar junto a un clasificador de polaridad para enriquecer el análisis.
- Detección de contenido potencialmente dañino: identificar mensajes con alta probabilidad de anger como primera capa de un sistema de escalado, combinándolo con reglas o modelos mayores.
- Etiquetado de datasets para entrenamiento: preanotar grandes volúmenes de texto corto en inglés y reservar la revisión humana para los casos de baja confianza.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el dataset `dair-ai/emotion` (configuración `split`):

| Split | Accuracy | Weighted F1 | Macro F1 | Loss |
|---|---|---|---|---|
| Validación (n=2.000) | 94,50 % | 94,46 % | 92,03 % | 0,1214 |
| Test oficial (n=2.000) | 93,10 % | 92,99 % | 88,37 % | 0,1362 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros, ~268 MB de pesos); menos de 150 MB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problema en T4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` pipeline, ONNX Runtime, TorchScript, vLLM (soporte limitado para encoders), TGI, o inferencia en CPU con `optimum`. No se distribuyen pesos GGUF en el repo, pero es convertible a llama.cpp/ggml si se necesita.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gfzhou-fdu/distilbert-emotion-hw2 | 66,9 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | Modelo base, sin cabeza de clasificación | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento con otros clasificadores de emoción en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con textos cortos en inglés de Twitter; el rendimiento puede degradarse en textos largos o fuera de dominio.
- Las clases minoritarias generalizan peor: el recall de surprise cayó del 81,5 % (66/81) en validación al 68,2 % (45/66) en el test oficial.
- Sensible al sarcasmo, a la inversión de sentimiento entre cláusulas y a expresiones emocionales implícitas sin palabras clave explícitas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos.
- Solo inglés: no cubre otros idiomas.
- Ventana de contexto de 512 tokens; textos más largos requieren truncado o segmentación.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la procedencia del dataset de entrenamiento (`dair-ai/emotion`) para cumplir sus términos.
- Para producción, calibrar umbrales por clase y monitorizar el rendimiento en el dominio concreto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfzhou-fdu/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
