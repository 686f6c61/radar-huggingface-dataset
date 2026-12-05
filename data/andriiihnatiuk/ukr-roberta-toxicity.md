# AndriiIhnatiuk/ukr-roberta-toxicity

## Resumen

ukr-roberta-toxicity es un modelo de clasificación de texto en ucraniano que detecta si un comentario corto es tóxico o no tóxico. Lo desarrolla AndriiIhnatiuk mediante fine-tuning de youscan/ukr-roberta-base, un RoBERTa base adaptado al ucraniano, sobre el dataset ukr-detect/ukr-toxicity-dataset. El resultado es un clasificador binario de 125.979.650 parámetros (unos 126 millones) con licencia openrail y pesos en safetensors.

El modelo resuelve una tarea concreta: la moderación de contenido generado por usuarios en ucraniano, un idioma con menos recursos que el inglés y para el que escasean los clasificadores de toxicidad publicados. Su tamaño contenido (0,5 GB de repositorio) permite desplegarlo en CPU o en GPU de gama baja, lo que lo hace apto para filtros de comentarios en tiempo real.

La relevancia es doble: por un lado, aporta una herramienta específica para un idioma poco cubierto; por otro, su model card documenta con honestidad sus límites (se entrenó con tuits, reacciona sobre todo a insultos explícitos y falla ante agresiones sin palabrotas), lo que ayuda a decidir si encaja en un pipeline de moderación con revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base_model: youscan/ukr-roberta-base) |
| Parametros totales | 125.979.650 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (propia de RoBERTa base; consultar la model card del modelo base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | openrail |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación sobre youscan/ukr-roberta-base, un encoder RoBERTa entrenado para ucraniano. La cabeza de clasificación produce una etiqueta binaria (tóxico / no tóxico). No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO; se trata de un fine-tuning supervisado clásico de clasificación.

El dataset de entrenamiento es ukr-detect/ukr-toxicity-dataset. Según la model card, el corpus está compuesto principalmente por tuits, lo que condiciona el comportamiento del modelo: aprende a asociar toxicidad con lenguaje soez y tiene dificultades con agresiones sin palabrotas. El autor reporta una evaluación sobre 750 ejemplos de test con accuracy 0,915, macro F1 0,915, precision 0,906 y recall 0,925 para la clase tóxica.

## Capacidades

- Clasificación binaria de texto corto en ucraniano: tóxico o no tóxico.
- Detección de insultos y lenguaje soez en comentarios y publicaciones breves.
- Integración directa con el pipeline `text-classification` de transformers.
- Uso en CPU viable por el tamaño reducido del modelo (126 millones de parámetros).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al ucraniano; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderación de comentarios en foros y redes: el modelo clasifica cada comentario entrante y marca los que superan un umbral de toxicidad para revisión humana, aprovechando su bajo coste de inferencia en CPU.
- Filtro previo en plataformas de noticias ucranianas: se ejecuta sobre el flujo de comentarios para priorizar la cola de moderación, reduciendo el volumen que llega a los moderadores.
- Análisis de sentimiento social y monitorización de marca: agregar las predicciones sobre menciones públicas permite medir la proporción de contenido tóxico dirigido a una marca o figura pública.
- Investigación sociolingüística: clasificar corpus de tuits ucranianos para estudiar la prevalencia de toxicidad por región, tema o periodo temporal.
- Prefiltrado en pipelines de datasets: descartar automáticamente ejemplos tóxicos antes de entrenar otros modelos con datos de redes sociales en ucraniano.
- Avisos en comunidades online: integrar el clasificador en un bot que advierta al usuario antes de publicar un comentario detectado como tóxico, como paso previo a la publicación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test de 750 ejemplos:

| Metrica | Valor |
|---|---|
| Accuracy | 0,915 |
| Macro F1 | 0,915 |
| Precision (clase tóxica) | 0,906 |
| Recall (clase tóxica) | 0,925 |

No se han publicado comparaciones con otros modelos de toxicidad en ucraniano en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,5 GB en fp32 para los pesos (126 millones de parámetros); menos de 1 GB incluyendo activaciones en lotes pequeños.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y funciona en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o T4 para servir lotes grandes; para uso interactivo basta una GPU de gama media.
- Opciones de despliegue: transformers (pipeline `text-classification`), TorchServe, FastAPI con transformers, ONNX Runtime; también es exportable a formatos cuantizados estándar, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de toxicidad en ucraniano en la información proporcionada. Como referencia estructural, el modelo se apoya en youscan/ukr-roberta-base (mismo tamaño, unos 126 millones de parámetros, licencia y contexto del modelo base no detallados aquí). Para alternativas multilingües de clasificación de toxicidad habría que consultar el ecosistema de Hugging Face, pero no se aportan datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Idioma |
|---|---|---|---|---|
| AndriiIhnatiuk/ukr-roberta-toxicity | 125.979.650 | no disponible | openrail | ucraniano |
| youscan/ukr-roberta-base (modelo base) | no disponible | no disponible | no disponible | ucraniano |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre todo con tuits: el dominio de aplicación se limita a texto corto e informal; el rendimiento en textos formales o largos no está validado.
- Sesgo hacia el lenguaje soez: detecta bien insultos explícitos, pero pasa por alto agresiones sin palabrotas (el autor cita como ejemplo "Який же ти ідіот").
- Falsos positivos en frases neutras o positivas que contienen tacos, que el modelo etiqueta como tóxicas.
- Probabilidades demasiado confiadas: los scores no deben interpretarse como calibrados.
- El autor advierte explícitamente de que no se use para bloqueo automático sin revisión humana.
- Licencia openrail: conviene revisar sus condiciones antes de un uso comercial, aunque permite uso comercial con obligaciones de atribución y restricciones de uso.
- Sin datos publicados sobre sesgos por género, región o grupo social; riesgo de alucinación no aplica (es un clasificador), pero sí de clasificaciones erróneas con impacto en moderación.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AndriiIhnatiuk/ukr-roberta-toxicity
- Modelo base: https://huggingface.co/youscan/ukr-roberta-base
- Dataset: https://huggingface.co/datasets/ukr-detect/ukr-toxicity-dataset
- Licencia openrail: https://huggingface.co/docs/hub/models-licenses
