# khalid2847/mindscan-bert-dreaddit

## Resumen

MindScan BERT es un modelo de clasificación de texto obtenido mediante fine-tuning de `google-bert/bert-base-uncased` sobre el dataset Dreaddit, un corpus de publicaciones de Reddit etiquetadas por trabajadores humanos segun la presencia de estres psicologico. Lo desarrolla khalid2847 en el marco del proyecto estudiantil MindScan (asignatura CSE 445, North South University) y resuelve una tarea binaria: determinar si un texto en ingles expresa estres (etiqueta 1) o no (etiqueta 0).

Se trata de un BERT base clasico, con 109.483.778 parametros totales y encoder transformer de 12 capas, sin modificaciones arquitectonicas respecto al modelo original de Google. Su interes practico esta en el dominio: aplica un modelo pequeno y desplegable en CPU a una tarea de salud mental con metricas reportadas sobre el split oficial de test de Dreaddit (715 publicaciones), alcanzando un F1 de 0,801 y un ROC-AUC de 0,880.

Es relevante ahora por su caracter didactico y su enfoque en IA explicable, pero conviene subrayar que sus propios autores lo declaran no apto para diagnostico ni para monitorizacion de personas. La ventana de contexto efectiva es de solo 128 tokens, lo que limita el analisis a fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (formato safetensors en FP32/FP16; compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (estres / no estres) |
| Dataset de entrenamiento | Dreaddit |
| Modelo base | google-bert/bert-base-uncased |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estandar: encoder transformer bidireccional con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, sobre el que se anade una cabeza de clasificacion lineal para la tarea binaria. El modelo parte de los pesos preentrenados de `google-bert/bert-base-uncased` y se ajusta de forma supervisada sobre el dataset Dreaddit, compuesto por publicaciones de Reddit anotadas por trabajadores humanos con juicios de estres.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se detalla la configuracion de hiperparametros del fine-tuning, el numero de epocas ni la estrategia de validacion. La innovacion tecnica declarada es el enfasis en IA explicable dentro del proyecto MindScan, aunque la model card no documenta mecanismos concretos de explicabilidad implementados en el modelo.

## Capacidades

- Clasificacion binaria de texto en ingles: distingue entre publicaciones que expresan estres psicologico (etiqueta 1) y las que no (etiqueta 0).
- Analisis de textos cortos de hasta 128 tokens, adecuado para publicaciones y comentarios de redes sociales.
- Salida de probabilidad calibrada implicitamente, con umbral de decision documentado en 0,5 y metricas ROC-AUC y PR-AUC reportadas.
- Enfoque en explicabilidad: el modelo se enmarca en un proyecto de NLP explicable, aunque no se documentan tecnicas especificas de atribucion en la model card.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion academica en NLP aplicado a salud mental: sirve como linea base reproducible para experimentos de deteccion de estres sobre Dreaddit, con metricas publicadas sobre el split oficial de test.
- Prototipado de sistemas de triaje de bienestar en comunidades online: el modelo puede preclasificar publicaciones de foros y derivar las de mayor probabilidad de estres a revision humana, gracias a su bajo coste computacional.
- Educacion en IA explicable: util como ejemplo docente de fine-tuning de BERT y de evaluacion con ROC-AUC y PR-AUC en una tarea sensible.
- Analisis agregado de corpus de redes sociales: permite etiquetar grandes volumenes de textos cortos en ingles para estudios poblacionales, sin identificar individuos.
- Comparacion de tecnicas de explicabilidad: al ser un BERT base pequeno, es adecuado para probar metodos de atribucion como attention rollout o SHAP sobre una tarea real.
- Filtrado previo en pipelines de moderacion: puede actuar como primer filtro barato en CPU antes de modelos mayores, dado su tamano de 0,4 GB y su ventana de 128 tokens.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split oficial de test de Dreaddit (715 publicaciones, umbral 0,5):

| Metrica | Valor |
|---|---|
| Accuracy | 0,779 |
| Precision | 0,749 |
| Recall | 0,859 |
| F1 | 0,801 |
| ROC-AUC | 0,880 |
| PR-AUC | 0,890 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (109 millones de parametros, aproximadamente 0,44 GB de pesos), y en torno a 0,25 GB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para la tarea.
- Cabe en GPU consumer y en CPU: la inferencia en CPU es viable para volumenes moderados gracias al tamano reducido.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indican compatibilidad con endpoints de Hugging Face), ONNX Runtime y TorchScript para optimizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindScan BERT (este modelo) | 109,5 M | 128 tokens | Clasificacion de estres en Reddit | MIT | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base general (MLM) | Apache 2.0 | Hugging Face |
| DistilBERT base uncased | 66 M | 512 tokens | Modelo base destilado | Apache 2.0 | Hugging Face |

La comparacion con alternativas especificas de deteccion de estres sobre Dreaddit no esta disponible en la informacion proporcionada. Frente al BERT base original, este modelo reduce la ventana de contexto a 128 tokens pero especializa la salida en la tarea binaria de estres.

## Limitaciones y advertencias

- No es una herramienta diagnostica ni clinica: las etiquetas reflejan juicios de trabajadores humanos sobre estres, no condiciones medicas.
- No debe usarse para monitorizar individuos; el autor lo restringe explicitamente a educacion e investigacion.
- Solo procesa texto en ingles y esta limitado a 128 tokens, por lo que pierde contexto en textos largos.
- La precision varia segun la comunidad de Reddit, con el peor rendimiento en r/relationships segun la model card.
- Sesgos derivados de las etiquetas obtenidas por crowdsourcing y de la demografia de Reddit.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion; el recall alto (0,859) frente a la precision (0,749) implica una tasa notable de falsos positivos.
- Licencia MIT: permite uso comercial, pero el uso en contextos de salud requiere evaluacion etica y legal adicional.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/khalid2847/mindscan-bert-dreaddit
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset Dreaddit: no disponible enlace directo en la informacion proporcionada
