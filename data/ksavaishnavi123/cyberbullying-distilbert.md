# KSAVaishnavi123/cyberbullying-distilbert

## Resumen

El modelo `KSAVaishnavi123/cyberbullying-distilbert` es un clasificador de texto en ingles afinado a partir de DistilBERT para detectar y categorizar contenido de acoso escolar digital (cyberbullying). Lo desarrolla Sri Aditya Vaishnavi Kurre como parte de un proyecto academico y practico de machine learning, y resuelve una tarea de clasificacion multiclase de seis etiquetas: `age`, `ethnicity`, `gender`, `religion`, `other_cyberbullying` y `not_cyberbullying`.

Arquitectonicamente es un transformer encoder ligero de la familia DistilBERT, con 66.958.086 parametros totales (aproximadamente 67 millones) y una longitud maxima de entrada de 128 tokens en el pipeline de prediccion. El modelo se distribuye en formato safetensors con pesos en precision completa y un tamano de repositorio de 0,3 GB, lo que lo hace muy ligero para despliegue en CPU o GPU de consumo.

Su relevancia practica reside en que ofrece un punto de partida rapido y de bajo coste computacional para tareas de moderacion de contenido y analisis de toxicidad en entornos educativos y comunidades online, con una licencia MIT permisiva. No obstante, se trata de un modelo experimental con solo 38 descargas y sin likes en el momento de la consulta, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (maximo usado por el pipeline de prediccion) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DistilBERT, una version destilada de BERT que reduce el numero de capas y parametros manteniendo la mayor parte de la capacidad representacional. Sobre esta base se anade una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con seis clases de salida. La entrada se trunca y rellena a un maximo de 128 tokens, lo que limita el analisis a fragmentos cortos de texto.

El entrenamiento se realizo sobre el dataset publico de Kaggle "Andrew MVD Cyberbullying Classification Dataset", que contaba con 47.692 registros originales, reducidos a 44.378 tras la limpieza. La particion resultante fue de 35.502 muestras de entrenamiento y 8.876 de test. No se documenta en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF, DPO o aumento de datos; esa informacion no esta disponible. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que se trata de un fine-tuning estandar de clasificacion.

## Capacidades

- Clasificacion de texto multiclase en seis categorias de cyberbullying y no-cyberbullying.
- Deteccion de acoso por edad, etnia, genero y religion.
- Distincion entre contenido no abusivo (`not_cyberbullying`) y otras formas de acoso (`other_cyberbullying`).
- Procesamiento de texto en ingles con truncamiento a 128 tokens.
- Salida de logits y probabilidades softmax por clase (no calibradas).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de comentarios en plataformas educativas: el modelo puede clasificar mensajes de foros o aulas virtuales en las seis categorias para priorizar la revision humana de los casos mas graves, gracias a su bajo coste de inferencia y su tamano reducido.
- Filtrado previo en redes sociales y comunidades online: se puede integrar como primera capa de un pipeline de moderacion que marque mensajes sospechosos antes de un analisis mas profundo con modelos mayores.
- Analisis de toxicidad en encuestas y formularios abiertos: clasificar respuestas de texto libre para detectar ataques por genero, etnia o religion en estudios academicos.
- Investigacion en NLP social: servir como baseline reproducible para experimentos de deteccion de acoso, dado que la licencia MIT permite reutilizacion y comparacion.
- Prototipado rapido en aplicaciones Streamlit o dashboards: el modelo cabe en CPU y permite desplegar una demo funcional sin GPU, como demuestra la aplicacion en vivo del autor.
- Sistemas de alerta temprana en plataformas de mensajeria escolar: clasificar mensajes en tiempo casi real y generar avisos a moderadores cuando la clase predicha no sea `not_cyberbullying`.
- Etiquetado asistido de datasets: usar las predicciones como pre-etiquetado para acelerar la anotacion manual de corpus de toxicidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test retenido (8.876 muestras):

| Metrica | Valor |
|---|---:|
| Accuracy | 90,04% |
| Macro precision | 89,19% |
| Macro recall | 89,07% |
| Macro F1 | 89,11% |
| Weighted F1 | 90,12% |

No se han publicado comparaciones con otros modelos en la informacion disponible, ni resultados desagregados por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (67 M de parametros, aproximadamente 270 MB de pesos); en FP16 alrededor de 135 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en GPU de consumo y en CPU: es viable en portatiles sin GPU dedicada para lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, Hugging Face Inference Endpoints (tag `endpoints_compatible`), Text Embeddings Inference (tag `text-embeddings-inference`), y exportacion manual a ONNX para optimizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KSAVaishnavi123/cyberbullying-distilbert | 67 M | 128 tokens | Clasificacion de cyberbullying (6 clases) | MIT | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base generico (requiere fine-tuning) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico (requiere fine-tuning) | Apache 2.0 | Hugging Face |
| Modelos de toxicidad tipo unitary/toxic-bert | ~110 M | 512 tokens | Clasificacion binaria/multietiqueta de toxicidad | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos base de la misma familia, ya que no se dispone de datos de rendimiento de alternativas especificas de deteccion de cyberbullying en la informacion proporcionada. El modelo destaca por su licencia MIT y su tarea especializada, pero su ventana de 128 tokens es inferior a la de los modelos base (512 tokens).

## Limitaciones y advertencias

- Modelo experimental y educativo: el propio autor advierte que no debe usarse como unica base para decisiones de moderacion, disciplinarias o de alto impacto.
- Riesgo de alucinacion y error en textos ambiguos, sarcasticos, dependientes de contexto o con jerga.
- Las puntuaciones softmax no estan calibradas como probabilidades; no deben interpretarse directamente como niveles de confianza.
- Dificultad documentada para distinguir `not_cyberbullying` de `other_cyberbullying`.
- Ventana de contexto limitada a 128 tokens, insuficiente para mensajes largos o hilos de conversacion.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Entrenado sobre un unico dataset de Kaggle, con posible sesgo de dominio y de composicion; no se documentan analisis de sesgo por subgrupo.
- Popularidad muy baja (38 descargas, 0 likes) y sin validacion externa conocida.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y la falta de calibracion desaconsejan su uso directo en produccion sin evaluacion adicional y revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KSAVaishnavi123/cyberbullying-distilbert
- Repositorio GitHub del proyecto: https://github.com/SriAdityaVaishnaviKurre/CYBERBULLYING_DETECTION
- Aplicacion en vivo (Streamlit): https://cyberbullyingdetection-4pnncpqdcxpcxlbx4uybaf.streamlit.app/
- Dataset de Kaggle (Andrew MVD Cyberbullying Classification Dataset): no se proporciona URL directa en la model card.
