# Ahm-d18/distilbert-emotion

## Resumen

DistilBERT Emotion es un modelo de clasificación de texto en inglés especializado en la detección de emociones, desarrollado por el usuario Ahm-d18 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del modelo base `distilbert-base-uncased` sobre el conjunto de datos `dair-ai/emotion`, con el objetivo declarado de servir como herramienta de detección emocional en contextos de orientación estudiantil y de inspección de mecanismos de atención.

El modelo resuelve una tarea acotada: clasificar un texto corto en una de seis categorías emocionales (tristeza, alegría, amor, enfado, miedo y sorpresa). Con 66.958.086 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a inferencia ligera, no a generación de texto. No es un modelo generativo ni conversacional: no produce texto libre, sino una etiqueta con su distribución de probabilidad asociada.

Su relevancia actual es limitada pero concreta: sirve como componente de bajo coste computacional para pipelines de análisis de sentimiento emocional, filtrado de contenido o investigación sobre interpretabilidad de transformers pequeños. La model card no documenta innovaciones técnicas destacables ni comparativas con el estado del arte, y el número de descargas (25) y likes (0) indica una adopción muy reducida en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento); límite arquitectónico de DistilBERT: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar a int8/fp16 mediante herramientas externas, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT con 6 capas de encoder, dimensión oculta de 768 y 12 cabezas de atención, que conserva aproximadamente el 97 % del rendimiento de BERT con un 40 % menos de parámetros y una velocidad de inferencia superior. Sobre esta base se añade una cabeza de clasificación de secuencia con 6 etiquetas de salida.

El ajuste fino se realizó sobre `dair-ai/emotion` con una partición de 4.000 ejemplos de entrenamiento y 1.000 de validación. Los hiperparámetros documentados son: tasa de aprendizaje 2e-5, tamaño de lote 16, 2 épocas y longitud máxima de secuencia 128 tokens. La precisión de validación reportada por el autor es de 0,8760 (87,60 %). No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, lo cual es coherente con una tarea de clasificación supervisada. Tampoco se especifica la composición detallada del dataset ni si se aplicaron técnicas de aumento de datos o balanceo de clases.

## Capacidades

- Clasificación de texto en 6 emociones: `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`.
- Salida de distribución de probabilidad sobre las 6 clases (apta para umbralización y análisis de confianza).
- Procesamiento de textos cortos en inglés, con truncado a 128 tokens.
- Inspección de pesos de atención (el autor declara el modelo orientado a "attention inspection").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto.
- No soporta visión, audio ni modalidades adicionales.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Detección emocional en mensajes de orientación estudiantil: el modelo clasifica textos cortos de alumnos en una de seis emociones, permitiendo al orientador priorizar casos de tristeza, miedo o enfado. Es adecuado por su bajo coste y su entrenamiento declarado en este dominio.
- Moderación de contenido en foros: clasificar comentarios en tiempo real para detectar enfado o tristeza y activar protocolos de revisión humana, aprovechando la baja latencia de DistilBERT.
- Análisis de sentimiento emocional en encuestas: procesar respuestas abiertas cortas en inglés y agregar la distribución emocional por cohorte o pregunta.
- Etiquetado automático de datasets: pre-anotar grandes volúmenes de texto corto con las seis emociones para su posterior revisión humana, reduciendo el coste de anotación manual.
- Investigación en interpretabilidad: analizar los mapas de atención del modelo para estudiar qué tokens influyen en la clasificación emocional, dado el interés explícito del autor en la inspección de atención.
- Filtrado previo en pipelines de atención al cliente: clasificar tickets o mensajes entrantes por carga emocional y enrutarlos a agentes especializados o a colas prioritarias.
- Componente en sistemas de recomendación de contenido sensible: ajustar la recomendación según el estado emocional detectado en el texto del usuario.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión de validación | 0,8760 (87,60 %) | `dair-ai/emotion` (1.000 ejemplos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento documentado es la precisión de validación reportada por el autor. No se aportan métricas por clase (precisión, recall, F1), matriz de confusión ni comparación con líneas base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (tamaño del repo); en torno a 0,15 GB en fp16 y menos de 0,1 GB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1 GB de VRAM; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma nativa para clasificación, pero es desplegable con Text Embeddings Inference (TEI), ONNX Runtime, o mediante un endpoint de Hugging Face Inference API. llama.cpp no aplica directamente al ser un modelo de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU para lotes pequeños, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ahm-d18/distilbert-emotion | 66,9 M | 128 tokens (entrenamiento) | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |

La comparativa se basa en modelos de la misma categoría (clasificación de emociones en inglés con arquitecturas destiladas). No se dispone de datos de rendimiento comparativo publicados en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no soporta otros idiomas.
- Ventana de contexto efectiva de 128 tokens: los textos más largos se truncan, lo que puede perder información emocional relevante.
- Entrenado con solo 4.000 ejemplos y 2 épocas: riesgo elevado de sobreajuste y de baja generalización a dominios distintos del de orientación estudiantil.
- No se documentan análisis de sesgos; al ser un modelo entrenado sobre un dataset concreto, puede reflejar sesgos demográficos, culturales o de género presentes en `dair-ai/emotion`.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o irónicos.
- No se aportan métricas por clase ni matriz de confusión, por lo que se desconoce el rendimiento en clases minoritarias como `surprise` o `fear`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la adopción es muy baja (25 descargas, 0 likes), lo que reduce la validación comunitaria.
- No recomendado para producción crítica sin una evaluación previa sobre datos propios y sin revisión humana en decisiones sensibles.
- El modelo no es generativo: no debe emplearse para tareas de generación de texto, resumen o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/Ahm-d18/distilbert-emotion
- Dataset `dair-ai/emotion`: https://huggingface.co/datasets/dair-ai/emotion
- Modelo base `distilbert-base-uncased`: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
