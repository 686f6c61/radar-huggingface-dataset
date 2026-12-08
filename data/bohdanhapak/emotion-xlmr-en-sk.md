# bohdanhapak/emotion-xlmr-en-sk

## Resumen

Emotion-xlmr-en-sk es un clasificador de emociones fine-tuneado a partir de `FacebookAI/xlm-roberta-base` por el autor bohdanhapak, en el marco de un proyecto de fin de grado de la FEI TUKE (Facultad de Ingeniería Eléctrica y Informática de la Universidad Técnica de Košice). El modelo clasifica texto en inglés y eslovaco en las seis emociones del dataset `dair-ai/emotion`: tristeza, alegría, amor, enfado, miedo y sorpresa. Resuelve una tarea acotada de clasificación multilingüe de emociones, útil como segundo nivel de un pipeline de detección de toxicidad en dos etapas.

Arquitectura XLM-RoBERTa base (transformer encoder) con 278 millones de parámetros y una cabeza de clasificación de 6 clases. El entrenamiento combina datos reales en inglés con eslovaco traducido automáticamente (estrategia translate-train), lo que permite cubrir eslovaco sin corpus anotados en ese idioma. El modelo es pequeño, ligero y desplegable en CPU, con licencia MIT.

Su relevancia es práctica: ofrece una alternativa abierta y de bajo coste para análisis de sentimiento fino y moderación de contenido en entornos bilingües inglés-eslovaco, aunque con un alcance limitado (solo dos idiomas, solo seis emociones y sin datos publicados de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de 6 clases |
| Parametros totales | 278.048.262 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | inglés (en), eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | safetensors (también compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre corpus multilingües. Sobre esa base se añade una cabeza de clasificación lineal que proyecta la representación del token `[CLS]` a 6 logits, uno por emoción. El fine-tuning se realizó sobre el dataset `dair-ai/emotion`, que contiene textos cortos en inglés anotados con las seis emociones citadas.

El entrenamiento usó una estrategia translate-train: los datos en inglés se complementaron con su traducción automática al eslovaco, de modo que el modelo aprende a mapear ambos idiomas al mismo espacio de emociones. Los hiperparámetros documentados son learning rate 2e-5, batch size 16, 3 épocas y semilla 42. No se documentan detalles sobre el volumen exacto de tokens de entrenamiento, la composición final del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador). Tampoco se describe ninguna innovación técnica adicional más allá del fine-tuning estándar.

## Capacidades

- Clasificación de texto en 6 emociones: `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`.
- Procesamiento bilingüe inglés-eslovaco en un único modelo.
- Entrada de texto corto y medio hasta 512 tokens.
- Uso directo mediante `pipeline("text-classification")` de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles (según tags del repo).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (es un clasificador, no un generador).
- No tiene modo thinking, visión ni audio.
- No genera texto: solo devuelve etiqueta y puntuación de confianza.

## Casos de uso

- Moderación de contenido en dos etapas: como segundo nivel de un pipeline de toxicidad, clasifica el tono emocional de mensajes ya marcados como sospechosos, permitiendo distinguir enfado de tristeza o miedo y priorizar revisiones humanas.
- Análisis de sentimiento fino en reseñas: en plataformas con usuarios ingleses y eslovacos, clasifica reseñas de producto o servicio en las seis emociones para agregar métricas de satisfacción más ricas que positivo/negativo.
- Monitorización de redes sociales: procesa comentarios y menciones en ambos idiomas para detectar picos de enfado o miedo asociados a incidentes o crisis reputacionales.
- Atención al cliente: etiqueta automáticamente tickets entrantes por emoción para enrutar casos de enfado o frustración a agentes senior o a colas prioritarias.
- Investigación en psicolingüística: permite anotar corpus bilingües con emociones de forma automática y reproducible, sirviendo como línea base en estudios comparativos inglés-eslovaco.
- Filtrado de feedback en encuestas: clasifica respuestas abiertas de empleados o clientes para detectar señales de malestar (tristeza, miedo) que no aparecen en escalas numéricas.
- Análisis de comunidades online: modera foros o chats detectando mensajes con carga emocional negativa elevada para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de accuracy, F1 ni comparaciones con otros modelos, y el repositorio no documenta una partición de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes).
- VRAM estimada en fp16: aproximadamente 0,6 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU de gama media.
- Despliegue posible con transformers, text-embeddings-inference, vLLM (soporte de modelos de clasificación limitado), ONNX Runtime y TorchServe.
- Latencia esperada en CPU: decenas de milisegundos por frase corta; en GPU, pocos milisegundos por muestra.
- Throughput estimado: no disponible de forma oficial; al ser un encoder de 278 M, permite miles de inferencias por segundo en GPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bohdanhapak/emotion-xlmr-en-sk | 278 M | 512 | en, sk | MIT | Fine-tune específico para 6 emociones, sin métricas publicadas |
| FacebookAI/xlm-roberta-base | 278 M | 512 | 100 idiomas | MIT | Modelo base sin cabeza de clasificación; requiere fine-tuning |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | MIT | Clasificador de 7 emociones solo en inglés, ampliamente usado |
| cardiffnlp/twitter-roberta-base-emotion | ~125 M | 512 | en | MIT | Clasificador de emociones en tweets, solo inglés |

La ventaja diferencial del modelo frente a los clasificadores solo en inglés es la cobertura de eslovaco, aunque a costa de no tener evaluación publicada y de un alcance lingüístico limitado a dos idiomas.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación; no hay evidencia cuantitativa de su precisión real.
- El eslovaco se entrena mediante traducción automática, lo que puede introducir artefactos y sesgos de traducción.
- Solo cubre seis emociones; no distingue matices como nostalgia, vergüenza o desprecio.
- Riesgo de alucinación no aplicable (no genera texto), pero sí de clasificaciones erróneas en textos ambiguos, irónicos o muy cortos.
- Límite de 512 tokens: textos más largos deben truncarse o dividirse, perdiendo contexto.
- No cubre otros idiomas, incluido el castellano.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia del dataset `dair-ai/emotion` para usos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación por parte de la comunidad.
- No apto como sistema único de moderación: debe combinarse con revisión humana y otras señales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdanhapak/emotion-xlmr-en-sk
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
