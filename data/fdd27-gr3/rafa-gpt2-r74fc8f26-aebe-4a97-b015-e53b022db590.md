# fdd27-gr3/rafa-gpt2-r74fc8f26-aebe-4a97-b015-e53b022db590

## Resumen

rafa-gpt2-r74fc8f26-aebe-4a97-b015-e53b022db590 es un clasificador binario de discurso de odio (hate speech) obtenido mediante fine-tuning de openai-community/gpt2. Lo ha desarrollado el grupo 3 de FDD (UDC, curso 2026/2027) y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea concreta de moderacion de contenido: dada una entrada de texto en ingles, devuelve una etiqueta binaria (0 = no hate speech, 1 = hate speech).

Se trata de un modelo pequeno, de 124.441.344 parametros, basado en la arquitectura GPT-2 (transformer decoder-only) y con un limite de entrada de 256 tokens. Su interes practico reside en que permite desplegar un filtro de moderacion ligero en CPU o en GPU de gama baja, con un rendimiento reportado de 0,8679 de accuracy y 0,8052 de F1 macro sobre un conjunto de test de 110.116 filas.

El modelo se distribuye en formato safetensors con la libreria transformers y es compatible con los endpoints de inferencia del Hub. No obstante, su alcance es limitado: solo ingles, solo clasificacion binaria y sin datos publicados sobre sesgos o evaluaciones externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.441.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado de entrada segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai-community/gpt2 (revision main) y se adapta a una cabeza de clasificacion de secuencia para text-classification. El ajuste se realizo con LoRA y posteriormente se fusionaron los pesos en el modelo base, de modo que el artefacto publicado es un unico checkpoint con pesos completos de 124,4 M de parametros. El entrenamiento uso 1 epoca, learning rate 2e-05 y el 80 % de las filas del dataset para entrenar.

El dataset empleado se identifica como "original", version v1, con 880.932 filas de entrenamiento. La evaluacion se hizo sobre un split de test de 110.116 filas que, segun la model card, no se uso ni para entrenar ni para seleccionar la mejor epoca. No se documentan en la informacion disponible la composicion del dataset, el proceso de anotacion ni si hubo tecnicas de balanceo o aumentacion de datos.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve 0 (no hate speech) o 1 (hate speech).
- Entrada truncada a 256 tokens, adecuada para comentarios y publicaciones cortas.
- Integracion directa con la libreria transformers mediante `pipeline("text-classification")`.
- Compatible con los endpoints de inferencia del Hub (tag `endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es exclusivamente un clasificador.
- No se documenta soporte de modo thinking ni capacidades de agente.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el modelo clasifica cada comentario en hate speech o no hate speech con una latencia baja al ser un transformer de 124 M de parametros, lo que permite filtrar en tiempo real antes de publicar.
- Pre-filtrado en pipelines de moderacion humana: se usa como primera capa para priorizar las entradas marcadas como clase 1 y reducir la carga de revision manual, con un recall de clase 1 de 0,7096.
- Analisis de toxicidad en datasets de investigacion: permite etiquetar grandes volumenes de texto en ingles (el modelo se entreno con 880.932 filas) para estudios sociologicos o de NLP.
- Filtrado de contenido en plataformas UGC: integrable como microservicio detras de una API que recibe texto y devuelve la etiqueta, aprovechando su tamano reducido para despliegue en contenedores.
- Clasificacion por lotes en CPU: al tratarse de un modelo de 124 M de parametros, es viable procesar lotes de comentarios en entornos sin GPU, por ejemplo en tareas de auditoria offline.
- Componente de un ensemble de moderacion: combinado con otros clasificadores especializados (toxicidad, insultos, racismo) para mejorar la cobertura, dado que su F1 de clase 1 es moderado (0,6947).
- Deteccion de discurso de odio en encuestas o formularios abiertos: analisis posterior de respuestas de texto libre en ingles para identificar contenido problematico.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de 110.116 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8679 |
| F1 (macro) | 0,8052 |
| F1 clase 1 | 0,6947 |
| Precision clase 1 | 0,6804 |
| Recall clase 1 | 0,7096 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (coincide con el tamano del repo, 0,5 GB); en fp16 o bf16 alrededor de 0,25 GB; en cuantizacion de 8 bits, unos 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Cabe holgadamente en GTX 1650, RTX 3050, RTX 3060 o superiores.
- Cabe en GPU consumer y tambien en CPU (inferencia en CPU es viable para lotes pequenos).
- Opciones de despliegue: transformers (pipeline de text-classification), endpoints de inferencia del Hub; vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano (124 M de parametros) y la entrada maxima de 256 tokens, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte base con openai-community/gpt2 (124 M de parametros, contexto de 1024 tokens, licencia modificada de OpenAI), pero este checkpoint esta especializado en clasificacion binaria de hate speech con contexto efectivo de 256 tokens y licencia Apache 2.0. No se conocen en la informacion disponible otros clasificadores comparables con los que contrastar metricas.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado ni documentado.
- La entrada se trunca a 256 tokens, por lo que textos mas largos pierden informacion y pueden clasificarse de forma incompleta.
- El F1 de clase 1 es 0,6947 y la precision 0,6804: existe un numero significativo de falsos positivos y falsos negativos, por lo que no es adecuado como unico mecanismo de moderacion en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas por sesgos del dataset de entrenamiento; no se documentan analisis de sesgo.
- No se documenta la composicion del dataset "original v1" ni su proceso de anotacion, lo que dificulta evaluar la calidad de las etiquetas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base GPT-2 de OpenAI tiene su propia licencia modificada; conviene revisar la compatibilidad antes de un despliegue comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- No se han publicado evaluaciones externas ni benchmarks estandar; las metricas proceden unicamente de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/rafa-gpt2-r74fc8f26-aebe-4a97-b015-e53b022db590
- Modelo base: https://huggingface.co/openai-community/gpt2
