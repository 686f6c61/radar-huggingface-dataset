# EvilJoker01/memesense-hingroberta-vit

## Resumen

MemeSense es un clasificador multimodal de sentimiento y emociones para memes en hinglish (hindi transliterado con ingles) e ingles, desarrollado por el usuario EvilJoker01. Combina dos codificadores preentrenados: HingRoBERTa (l3cube-pune/hing-roberta), especializado en texto hinglish, y ViT-Base (google/vit-base-patch16-224) para la parte visual, fusionados mediante una unidad de compuerta multimodal (GMU). El modelo se entrena sobre los conjuntos Memotion 3.0 y Memotion 1.0 y resuelve dos tareas: analisis de sentimiento en tres clases (negativo, neutro, positivo) y clasificacion de cuatro emociones binarias (humor, sarcasmo, ofensivo, motivacional).

El repositorio no distribuye pesos en formato safetensors ni GGUF, sino checkpoints de PyTorch (`.pt`) en fp16, junto con informes de metricas, configuracion de entrenamiento y graficos de evaluacion. Incluye ademas dos variantes de ablacion (solo texto y solo imagen) para la tarea de sentimiento, lo que permite analizar la contribucion de cada modalidad.

Su relevancia es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, y su rendimiento en la tarea principal de sentimiento es bajo (32,67 % de accuracy en validacion), apenas por encima del azar en un problema de tres clases. Resulta util como referencia metodologica para fusion multimodal aplicada a memes hinglish, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion multimodal tardia/temprana mediante GMU sobre HingRoBERTa (texto) + ViT-Base patch16-224 (imagen) |
| Parametros totales | no disponible (suma de HingRoBERTa y ViT-Base; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en los checkpoints distribuidos; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) e hindi/hinglish (hi) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints fp16); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una fusion multimodal de dos torres: HingRoBERTa procesa el texto del meme y ViT-Base (patch16-224) procesa la imagen. Las representaciones de ambas torres se combinan mediante una GMU (gated multimodal unit), que aprende a ponderar la contribucion de cada modalidad antes de la capa de clasificacion. El repositorio contiene cuatro checkpoints: el multimodal para sentimiento, el multimodal para emociones, y dos ablaciones de la tarea de sentimiento (solo texto con HingRoBERTa y solo imagen con ViT-Base).

El entrenamiento se realiza sobre Memotion 3.0 y Memotion 1.0. La evaluacion reportada se hace sobre `updated_val.csv` con n = 1.500 ejemplos. El autor publica `training_config.json` con la configuracion de la tarea A y curvas de entrenamiento, pero no detalla en la model card el numero de tokens, la composicion exacta del dataset ni si hubo ajuste por RLHF o DPO. La innovacion destacable es el uso de un codificador especifico para hinglish (HingRoBERTa) en lugar de un modelo multilingue generico, junto con la fusion por compuerta y el desglose de ablaciones por modalidad.

## Capacidades

- Clasificacion de sentimiento de memes en tres clases: negativo, neutro y positivo (tarea A).
- Clasificacion de cuatro emociones binarias e independientes: humor, sarcasmo, ofensivo y motivacional (tarea B).
- Procesamiento conjunto de texto e imagen (multimodal), con variantes de ablacion solo texto y solo imagen.
- Manejo de texto hinglish (hindi transliterado en alfabeto latino) e ingles.
- Salidas de explicabilidad (tag xai) e informes de matrices de confusion normalizadas.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni modo thinking: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de comunidades de memes: el checkpoint de emociones puede marcar contenido ofensivo (clase binaria "offensive") en foros y grupos donde circulan memes en hinglish, como paso previo a revision humana.
- Analisis de sentimiento de campanas en redes sociales: clasificar lotes de memes de marca en positivo, neutro o negativo para medir percepcion, siempre con umbrales de confianza conservadores dado el bajo rendimiento en esta tarea.
- Investigacion sobre fusion multimodal: servir como linea base reproducible (con ablaciones solo texto y solo imagen) para comparar tecnicas de fusion en tareas de memotion.
- Deteccion de sarcasmo en contenido humoristico: usar la salida binaria de sarcasmo como senal auxiliar en sistemas de analisis de opinion que ya filtran texto.
- Etiquetado asistido de datasets: preanotar memes hinglish para acelerar la creacion de corpus y luego corregir manualmente las predicciones de baja confianza.
- Estudio de sesgos linguisticos: comparar el rendimiento del modelo en ingles frente a hinglish para documentar disparidades en el tratamiento de variedades del hindi.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `updated_val.csv` (n = 1.500):

| Tarea | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| A - Sentimiento (multimodal, 3 clases) | 32,67 % | 0,3238 (macro) | 0,3274 (macro) | 0,3174 (macro) |
| B - Emociones (multimodal, 4 binarias) | 81,67 % (media) | 0,7920 (weighted) | 0,8167 (weighted) | 0,7731 (weighted) |

No se publican en la informacion disponible resultados comparativos con otros modelos ni metricas de las ablaciones solo texto y solo imagen mas alla de los ficheros `comparison_table.txt` y `sentiment_metrics.json`, cuyo contenido no se detalla en la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,2 GB, lo que sugiere checkpoints fp16 de ViT-Base (unos 86 M de parametros) y HingRoBERTa (base, del orden de 125 M de parametros). La inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, sin problema, incluidas GPU de gama baja y portatiles.
- Opciones de despliegue: los checkpoints son `.pt` de PyTorch, por lo que requieren cargar los pesos con `torch.load` en un script propio; no hay conversion publicada a safetensors, GGUF, ONNX ni integracion directa con vLLM, llama.cpp, Ollama o TGI (estos ultimos estan orientados a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemeSense (HingRoBERTa + ViT) | Clasificador multimodal de memes | no disponible | no disponible | MIT | Hugging Face, 0 descargas |
| google/vit-base-patch16-224 | Clasificador de imagen (base) | ~86 M | no aplica | Apache 2.0 | Ampliamente usado como backbone |
| l3cube-pune/hing-roberta | Codificador de texto hinglish | ~125 M (base) | no disponible | no disponible | Hugging Face |
| Modelos de memotion de referencia (p. ej. ganadores de Memotion 3.0) | Clasificadores multimodales | no disponible | no disponible | no disponible | No comparados en la model card |

No se dispone de una comparativa directa de rendimiento con alternativas de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en la tarea principal: 32,67 % de accuracy en sentimiento de tres clases esta proximo al azar (33,3 %); no es apto para decisiones automatizadas sin revision humana.
- Las metricas de emociones (81,67 % de accuracy media) corresponden a cuatro tareas binarias independientes y no deben interpretarse como exactitud en una clasificacion unica de cuatro clases.
- Sesgos conocidos: no documentados por el autor; al entrenar sobre Memotion, puede heredar sesgos de anotacion del corpus y tratar de forma desigual el ingles y el hinglish.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y negativos en las clases ofensivo y sarcasmo.
- Limitaciones de idioma: solo cubre ingles e hindi/hinglish; no se ha validado en castellano ni en otras variedades del hindi.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo depende de pesos base (ViT-Base y HingRoBERTa) cuyas licencias deben verificarse por separado.
- Formato: los `.pt` requieren `torch.load`, lo que implica riesgos de deserializacion de pickles; conviene cargarlos solo desde fuentes de confianza.
- Madurez: repositorio con cero descargas y creado recientemente; sin pipeline declarado ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/EvilJoker01/memesense-hingroberta-vit
- Modelo base de texto: https://huggingface.co/l3cube-pune/hing-roberta
- Modelo base de imagen: https://huggingface.co/google/vit-base-patch16-224
