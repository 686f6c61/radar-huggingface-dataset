# Martinagg/toxic-distilbert-jigsaw

## Resumen

Toxic-distilbert-jigsaw es un clasificador de toxicidad en texto en ingles obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el corpus Jigsaw Unintended Bias. Lo desarrolla Martinagg como proyecto final del curso ECE 4424 / CS 4824 («Trust in Automated Moderation of Toxic Comments») y se publica con licencia MIT. Resuelve una tarea acotada: asignar a un comentario una probabilidad de ser toxico, entrenando con etiquetas suaves (la proporcion de anotadores que marcaron el comentario como toxico) en lugar de etiquetas binarias.

El modelo es deliberadamente pequeno: 66.955.010 parametros en formato safetensors, arquitectura DistilBERT (transformer encoder de 6 capas), ventana de 128 tokens y un unico idioma (ingles). Su interes practico no esta en competir con clasificadores de ultima generacion, sino en servir como referencia reproducible y ligera para experimentos de moderacion automatica, con metricas publicadas y un analisis explicito de sus fallos (contra-discurso, negacion, odio ofuscado).

Es relevante ahora por dos motivos: la licencia MIT permite reutilizacion sin friccion y el modelo cabe en cualquier GPU de consumo, incluso en CPU, lo que lo hace util como linea base en pipelines de moderacion y como componente de filtrado previo en sistemas mas grandes. No obstante, el propio autor lo etiqueta como demo de investigacion y recomienda revision humana en la franja de probabilidad 0,3-0,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base. Sobre esa base se anade una cabeza de clasificacion binaria para la tarea de toxicidad. El fine-tuning se realizo sobre 1,4 millones de comentarios del dataset `google/jigsaw_unintended_bias`, utilizando etiquetas suaves (la fraccion de anotadores que considero toxico cada comentario) y sin pesos de identidad, lo que evita el sesgo explicito hacia grupos demograficos que introducen las metricas de sesgo no intencionado de Jigsaw.

La configuracion de entrenamiento es de 2 epocas, learning rate 2e-5 y longitud maxima de 128 tokens, seleccionando la mejor epoca por PR-AUC sobre el conjunto de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado convencional. Tampoco se detalla la composicion exacta del split ni el numero total de tokens vistos, mas alla de los 1,4 millones de comentarios y las 2 epocas.

## Capacidades

- Clasificacion binaria de toxicidad en texto en ingles, con salida de probabilidad calibrada implicitamente por el uso de etiquetas suaves.
- Deteccion de lenguaje toxico en comentarios de plataformas tipo foro o red social, el dominio de entrenamiento.
- Puntuacion por lotes de grandes volumenes de texto gracias a su tamano reducido (66 M de parametros).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (sin vision ni audio).
- Multilingue: no, solo ingles.
- Capacidad especial: ninguna mas alla de la clasificacion; el autor documenta sus limitaciones en contra-discurso, negacion y odio ofuscado mediante pruebas con HateCheck.

## Casos de uso

- Moderacion de comentarios en foros y comunidades en ingles: el modelo puntua cada comentario con P(toxico) y permite priorizar la cola de revision humana; su ventana de 128 tokens encaja con comentarios cortos, el formato dominante en estos entornos.
- Filtrado previo en pipelines de moderacion mas complejos: al ser un modelo de 66 M de parametros, puede actuar como primera etapa de bajo coste que descarte la mayoria de comentarios no toxicos antes de invocar un modelo mayor o un revisor humano.
- Investigacion sobre sesgo en moderacion automatica: el entrenamiento con etiquetas suaves y sin pesos de identidad lo convierte en una linea base reproducible para estudiar el efecto de distintas estrategias de etiquetado sobre falsos positivos por identidad.
- Docencia y proyectos academicos: su tamano, licencia MIT y metricas publicadas lo hacen adecuado como ejemplo completo de fine-tuning de un transformer para clasificacion de texto.
- Analisis de toxicidad en datasets historicos: permite reetiquetar o auditar corpus de comentarios en ingles con una probabilidad continua, util para estudiar la evolucion del lenguaje toxico.
- Prototipado rapido de sistemas de Trust & Safety: al caber en CPU y en GPU de consumo, permite montar un servicio de inferencia en minutos con `transformers` o `text-embeddings-inference` sin infraestructura dedicada.
- Componente de ensemble: puede combinarse con clasificadores basados en modelos mayores para mejorar recall en la franja de probabilidad intermedia, donde el autor recomienda revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de Jigsaw:

| Metrica | Valor |
|---|---|
| Precision | 0,806 |
| Recall | 0,576 |
| F1 | 0,672 |
| PR-AUC | 0,783 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El autor menciona pruebas con HateCheck en el repositorio, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,3 GB en fp32, menos de 0,15 GB en fp16; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, T4, L4, A10G o superiores. En A100/H100 el cuello de botella sera la CPU y el preprocesado, no el modelo.
- GPU de consumo: si, funciona en GTX 1050, RTX 2060, RTX 3060, RTX 4090 y cualquier integrada con suficiente memoria compartida; tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (el repo esta marcado como compatible con endpoints), ONNX Runtime y cuantizacion dinamica de PyTorch. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput de miles de documentos por segundo en GPU moderna con batching, pero es una estimacion, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martinagg/toxic-distilbert-jigsaw | 66,9 M | 128 tokens | Clasificacion de toxicidad (en) | MIT | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de clasificadores de toxicidad comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas especificas de la misma tarea.

## Limitaciones y advertencias

- Solo ingles: no funciona con texto en castellano ni en otros idiomas.
- Ventana de 128 tokens: comentarios largos se truncan, lo que puede perder la parte toxica del texto.
- Recall bajo (0,576): deja pasar aproximadamente el 42 % de los casos positivos del test, por lo que no es adecuado como unico filtro en produccion.
- Fallos documentados por el autor en contra-discurso, negacion y odio ofuscado (variantes ortograficas, sustituciones de caracteres); las pruebas con HateCheck del repositorio lo confirman.
- Riesgo de sesgo: aunque se eliminan los pesos de identidad, el corpus Jigsaw tiene sesgos conocidos de anotacion y de dominio que el modelo hereda.
- El autor recomienda revision humana para P(toxico) entre 0,3 y 0,6, franja de incertidumbre donde el modelo no es fiable.
- Uso previsto limitado a demo de investigacion; no hay garantias de calibracion en dominios distintos de los comentarios de Jigsaw.
- Licencia MIT: permite uso comercial, pero la responsabilidad legal y etica del uso en moderacion recae en el integrador.
- Sin mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Martinagg/toxic-distilbert-jigsaw
- Codigo y memoria del proyecto: https://github.com/martinagg7/ML-ToxicModeration
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/google/jigsaw_unintended_bias
