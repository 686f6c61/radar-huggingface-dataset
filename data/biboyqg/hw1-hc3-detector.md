# BiboyQG/hw1-hc3-detector

## Resumen

El modelo `BiboyQG/hw1-hc3-detector` es un clasificador binario de texto en ingles desarrollado por el usuario BiboyQG como parte de la asignatura CS546. Se trata de un fine-tuning del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2` sobre el corpus HC3 (Hello-SimpleAI/HC3), con el objetivo de distinguir respuestas escritas por humanos de respuestas generadas por ChatGPT. La tarea es, por tanto, deteccion de texto generado por IA en un dominio acotado: pares pregunta-respuesta en ingles.

Arquitectonicamente es un transformer encoder de tipo BERT con 22,7 millones de parametros, una longitud maxima de entrada de 256 tokens y una cabeza de clasificacion de dos clases (0 = humano, 1 = ChatGPT). No es un modelo generativo: solo emite una etiqueta y su probabilidad asociada. Su relevancia es fundamentalmente educativa y metodologica, ya que documenta de forma reproducible el proceso de fine-tuning, la particion de datos y las metricas obtenidas, pero no esta validado frente a modelos de lenguaje actuales ni en otros idiomas o dominios.

El modelo acumula 101 descargas y no tiene likes en el momento de la consulta. Su licencia Apache 2.0 permite uso comercial, aunque el propio autor advierte de que se trata de un clasificador educativo evaluado sobre un benchmark historico y equilibrado, y que no debe usarse como evidencia fiable de que un estudiante haya empleado IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM), con cabeza de clasificacion binaria |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2` (revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`), un encoder MiniLM de 6 capas y 22,7 millones de parametros disenado originalmente para generar embeddings de frases. Sobre esa base se anade una cabeza de clasificacion y se ajustan todos los parametros del transformer, no solo la cabeza. La entrada es unicamente el texto de la respuesta, truncado a 256 tokens, sin incluir la pregunta.

El entrenamiento se realizo sobre la revision `4d0ff18143b5a7e1b1e79beb540c04549d1e59d3` del dataset HC3 en ingles, tomando la primera respuesta no vacia de cada clase por pregunta. El preprocesado excluye preguntas vacias, pares de respuesta identicos o ausentes y preguntas repetidas; las preguntas normalizadas se dividen 80/10/10 con semilla 42 antes de aplanar las respuestas, garantizando que ninguna pregunta aparece en mas de un split. Los tamanos resultantes son 37.334 ejemplos de entrenamiento, 4.666 de validacion y 4.668 de test. Se uso AdamW con learning rate 2e-05, weight decay 0.01, batch size 32, longitud maxima 256 y 5 epocas completas con semilla 42. La perdida media de entrenamiento por batch fue 0.022800. El entorno fue PyTorch 2.8.0, Transformers 4.57.1, SentenceTransformers 5.1.2, Datasets 4.1.1 y scikit-learn 1.7.2 sobre dispositivo MPS. El checkpoint subido corresponde a la quinta epoca; el conjunto de test no se uso para seleccionar checkpoints ni hiperparametros.

## Capacidades

- Clasificacion binaria de texto en ingles: distingue respuestas humanas (etiqueta 0) de respuestas generadas por ChatGPT (etiqueta 1).
- Deteccion de texto generado por IA en el dominio de pares pregunta-respuesta de HC3.
- Salida de probabilidad asociada a cada clase, util para umbralizar decisiones.
- Entrada limitada a 256 tokens; el texto mas largo se trunca.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Analisis forense de respuestas en ingles: dado un par pregunta-respuesta de un corpus tipo HC3, el modelo devuelve la probabilidad de que la respuesta proceda de ChatGPT, lo que permite priorizar revisiones manuales en estudios de deteccion.
- Investigacion academica sobre deteccion de texto generado: sirve como linea base reproducible (fine-tuning completo frente a embeddings congelados mas regresion logistica) para comparar estrategias de clasificacion en el mismo dataset.
- Docencia y practicas de NLP: el modelo documenta de forma completa el pipeline de preparacion, particion y evaluacion, por lo que es util como ejemplo de referencia en asignaturas de aprendizaje automatico.
- Filtrado de datos sinteticos en ingles: en un pipeline de curacion de corpus, puede usarse como primer filtro para marcar respuestas sospechosas de ser generadas por ChatGPT antes de una revision mas costosa.
- Auditoria de calidad de datasets: permite estimar la proporcion de respuestas con estilo de ChatGPT en un subconjunto de HC3 o en corpus con distribucion similar, siempre con validacion humana posterior.
- Experimentos de calibracion y umbralizacion: al devolver probabilidades, es adecuado para estudiar el efecto del umbral de decision sobre falsos positivos y falsos negativos en tareas de deteccion binaria.
- Evaluacion comparativa de encoders pequenos: con 22,7 millones de parametros y 0,2 GB de repositorio, sirve para medir cuanto rendimiento se obtiene con un encoder MiniLM frente a modelos mayores en clasificacion de texto.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el conjunto de test (4.668 ejemplos):

| Modelo | Test accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| Embeddings congelados + regresion logistica | 0,844901 | 0,845073 | 0,844901 | 0,844882 |
| Clasificador fine-tuned | 0,991003 | 0,991162 | 0,991003 | 0,991002 |

Matrices de confusion (filas = etiqueta real, columnas = etiqueta predicha; humano, ChatGPT):

| Modelo | Matriz |
|---|---|
| Baseline | `[[1946, 388], [336, 1998]]` |
| Fine-tuned | `[[2292, 42], [0, 2334]]` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,7 millones de parametros; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en dispositivo MPS (Apple Silicon). No se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, Text Embeddings Inference (el modelo esta marcado como compatible con endpoints), y servidores de inferencia basados en transformers. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiboyQG/hw1-hc3-detector | 22,7 M | 256 tokens | Clasificacion binaria humano/ChatGPT en HC3 | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 (base) | 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| Clasificador de referencia del paper HC3 (Guo et al., 2023) | no disponible | no disponible | Deteccion de texto generado | no disponible | Paper |

No se dispone de datos comparativos de rendimiento frente a otros detectores en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un clasificador educativo evaluado sobre un benchmark historico y equilibrado (HC3), y que puede aprender senales de estilo, fuente o longitud especificas del dataset.
- No esta validado frente a modelos de lenguaje actuales, otros idiomas ni otros dominios; su generalizacion fuera de HC3 en ingles es incierta.
- Puede producir falsos positivos y no debe usarse como evidencia fiable de que un estudiante haya utilizado IA.
- La matriz de confusion muestra 42 falsos positivos (humanos clasificados como ChatGPT) y 0 falsos negativos en el test, lo que sugiere un comportamiento muy ajustado al dataset y posible sobreajuste a sus caracteristicas.
- Entrada truncada a 256 tokens: respuestas mas largas pierden informacion.
- Solo admite ingles.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y la falta de validacion desaconsejan su uso en produccion sin evaluacion propia.
- No se documentan sesgos especificos mas alla de los derivados del corpus HC3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BiboyQG/hw1-hc3-detector
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Paper de referencia (Guo et al., 2023): https://arxiv.org/abs/2301.07597
