# leon6523/angrybert-nusabert-base-emot

## Resumen

AngryBERT NusaBERT Base Emot es un modelo de clasificación de emociones derivado de NusaBERT Base y ajustado mediante el framework AngryBERT sobre el conjunto de datos `emot`. Lo publica el usuario leon6523 en Hugging Face y cuenta con 110.645.765 parámetros, lo que corresponde a una arquitectura BERT base estándar con cabeza de clasificación. El objetivo del ajuste es etiquetar textos con categorías emocionales, aprovechando el preentrenamiento de NusaBERT, orientado al idioma indonesio y a sus variantes locales.

El modelo se entrenó hasta 20 épocas con tamaño de lote 16, longitud máxima de secuencia 128 y tasa de aprendizaje inicial de 2e-05. El mejor checkpoint se seleccionó por macro-F1 de validación, que alcanzó 0,7384 tras 6 épocas. La relevancia actual reside en su especialización en emociones sobre textos en indonesio, un nicho con menos alternativas open source que los modelos anglosajones, y en que el autor publica métricas detalladas por época, matrices de confusión y diagnósticos de calibración.

El despliegue es sencillo: al ser un BERT base con 110,6 millones de parámetros y pesos en safetensors, cabe en cualquier GPU de consumo con cuantización o incluso en CPU para inferencia por lotes. No obstante, la model card no documenta la licencia, los idiomas oficiales ni el pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (NusaBERT Base) con cabeza de clasificacion de emociones |
| Parametros totales | 110.645.765 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el backbone NusaBERT esta orientado a indonesio, pero la ficha no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NusaBERT Base, un transformer encoder tipo BERT con 12 capas y 110,6 millones de parámetros, sobre el que se añade una cabeza de clasificación para etiquetas emocionales del conjunto `emot`. El ajuste se realizó con el framework AngryBERT, que según la model card aplica un protocolo de entrenamiento con hasta 20 épocas, lote de 16, longitud máxima de 128 tokens y learning rate inicial de 2e-05. La selección del checkpoint se basó en macro-F1 de validación, métrica apropiada cuando las clases emocionales están desbalanceadas, y el mejor resultado fue 0,7384 en la época 6.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset `emot`, si hubo ajuste adicional con RLHF o DPO ni innovaciones técnicas específicas más allá del propio framework AngryBERT. El autor indica que el repositorio incluye `metrics.json` y `metrics.csv` con métricas por época, brechas de sobreajuste, resultados por clase, matrices de confusión y diagnósticos de calibración, lo que permite auditar el proceso de ajuste.

## Capacidades

- Clasificación de emociones en textos: el modelo está ajustado para asignar etiquetas emocionales del conjunto `emot` a secuencias de hasta 128 tokens.
- Clasificación por lotes: el formato BERT permite procesar grandes volúmenes de textos cortos con alta eficiencia.
- Procesamiento de textos en indonesio: el backbone NusaBERT está orientado a ese idioma y sus variantes, aunque la ficha no declara oficialmente la lista de idiomas.
- Integración con pipelines de Hugging Face: al ser un modelo safetensors compatible con `transformers`, se puede cargar con `AutoModelForSequenceClassification` y usar en scripts existentes.
- Diagnóstico de calibración: las métricas publicadas por el autor permiten ajustar umbrales de decisión según la confianza del modelo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Moderación de comunidades en indonesio: clasificar comentarios y publicaciones por carga emocional para priorizar revisiones de moderadores, aprovechando la ventana de 128 tokens suficiente para mensajes cortos de redes sociales.
- Análisis de sentimiento y emociones en reseñas de producto: etiquetar automáticamente reseñas en indonesio para agregar métricas de satisfacción por categoría, con umbrales de confianza ajustados mediante las métricas de calibración publicadas.
- Monitorización de atención al cliente: procesar transcripciones o mensajes de chat por turnos para detectar clientes con emociones negativas y escalar a agentes humanos de forma proactiva.
- Investigación en procesamiento de lenguaje indonesio: usar el modelo como línea base reproducible en experimentos de clasificación emocional, con métricas detalladas por época disponibles para comparar.
- Etiquetado asistido en anotación de datos: preetiquetar corpus con emociones para que los anotadores humanos solo revisen y corrijan, reduciendo el coste de creación de nuevos datasets.
- Filtrado de contenido en pipelines de ingesta: clasificar grandes volúmenes de texto durante la fase de recogida para separar documentos por tono emocional antes de otros procesos de análisis.
- Análisis de encuestas abiertas: procesar respuestas cortas de encuestas y agruparlas por emoción predominante, con despliegue en CPU para volúmenes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica documentada es la puntuación de validación del mejor checkpoint: macro-F1 de 0,7384 tras 6 épocas. No se proporcionan resultados en MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 440 MB para los pesos (110,6 millones de parámetros), más overhead de activaciones para secuencias de 128 tokens, lo que permite inferencia holgada en GPUs de 4 GB o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 funcionan sin problema, pero las GPU de gama alta solo aportan throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, y también en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con PyTorch es la vía directa; también es compatible con ONNX Runtime, TorchScript, vLLM (con soporte de modelos encoder) y FastAPI/Triton para servicio. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son viables sin conversión propia.
- Latencia y throughput estimados: no disponibles en la documentación; con 110,6 millones de parámetros y secuencias de 128 tokens se espera latencia de milisegundos por lote en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leon6523/angrybert-nusabert-base-emot | 110,6 M | 128 tokens | macro-F1 validacion 0,7384 | no disponible | Hugging Face |
| Indobert-base-p1 (IndoBERT) | 124,5 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |
| NusaBERT Base original | 110,6 M | 512 tokens | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

La comparación es limitada porque no hay benchmarks públicos del modelo en la información disponible. Frente a NusaBERT Base, el modelo aquí descrito añade una cabeza de clasificación emocional ajustada, pero reduce la longitud de secuencia práctica a 128 tokens. Frente a IndoBERT y XLM-RoBERTa, ofrece menor tamaño que XLM-RoBERTa y una especialización concreta en emociones, aunque con contexto más corto y licencia no declarada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si se permite uso comercial o modificación.
- Idiomas no declarados: aunque el backbone NusaBERT está orientado a indonesio, la ficha no confirma oficialmente los idiomas soportados ni su calidad fuera de ese dominio.
- Contexto limitado a 128 tokens: secuencias más largas deben truncarse o dividirse, lo que puede perder información emocional en documentos extensos.
- Riesgo de alucinación en etiquetado: como clasificador, puede asignar emociones con alta confianza a textos ambiguos o fuera de dominio; se recomienda calibrar umbrales con `metrics.json`.
- Sesgos no documentados: no se publican análisis de sesgo por subgrupo, dominio ni variante dialectal del indonesio.
- Sobreajuste: el mejor checkpoint se alcanzó en la época 6 de 20, lo que sugiere que épocas posteriores degradaron la validación; conviene usar el checkpoint publicado y no reentrenar sin control.
- Métrica de rendimiento única: solo se documenta macro-F1 de validación; no hay evaluación en test independiente ni comparación con líneas base.
- Pipeline no declarado: el Hub no indica una tarea específica, por lo que el usuario debe configurar manualmente el pipeline de clasificación.
- Tamaño del repositorio de 8,4 GB: incluye artefactos de entrenamiento (métricas, posiblemente checkpoints intermedios) que deben revisarse antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/leon6523/angrybert-nusabert-base-emot
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
