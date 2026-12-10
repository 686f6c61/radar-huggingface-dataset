# Heroine2/lingala-news-topic-classifier

## Resumen

El Lingala News Topic Classifier es un modelo de clasificación de texto especializado en noticias en lingala, una lengua bantú hablada principalmente en la República Democrática del Congo y la República del Congo. Lo desarrolla Heroine2 como proyecto académico para la asignatura ALU NLP and Language Technologies, y se construye mediante ajuste fino del modelo base Davlan/afro-xlmr-base (Alabi et al., 2022) sobre la partición en lingala del corpus MasakhaNEWS (Adelani et al., 2023).

El modelo resuelve una tarea concreta: asignar un artículo de noticias en lingala a una de cuatro categorías temáticas (política, salud, deportes y economía). Su relevancia radica en que cubre una lengua africana de bajos recursos para la que existen pocos sistemas de procesamiento del lenguaje natural, y lo hace con un rendimiento claramente superior a las líneas base clásicas (TF-IDF con SVM, BiLSTM con atención) y a un transformer entrenado desde cero.

Arquitectura transformer encoder tipo XLM-R con 278 millones de parámetros, ventana de contexto de 512 tokens y licencia Apache 2.0. El modelo se distribuye en formato safetensors y ONNX, y está pensado para inferencia ligera en tareas de clasificación, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R, afro-xlmr-base ajustado) |
| Parametros totales | 278.046.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de subpalabra |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; no se documentan variantes GGUF) |
| Idiomas soportados | lingala (ln) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Davlan/afro-xlmr-base, un XLM-R base adaptado a lenguas africanas mediante ajuste fino adaptativo multilingüe (Alabi et al., 2022). Sobre esa base se añade una cabeza de clasificación de cuatro clases y se ajusta sobre la partición de lingala de MasakhaNEWS: 608 artículos de entrenamiento y 87 de validación, procedentes de VOA Lingala. El formato de entrada usado en entrenamiento es el titular concatenado con el cuerpo del artículo (`headline + ". " + article text`), truncado a los primeros 512 tokens de subpalabra.

El entrenamiento emplea AdamW con tasa de aprendizaje 2e-5, weight decay 0.01, calentamiento lineal del 10 %, tamaño de lote 16 y hasta 10 épocas con parada temprana (paciencia 3) sobre macro-F1 de validación. Se usa entropía cruzada ponderada por clase y precisión fp16 en una GPU Colab T4. No se documenta uso de RLHF, DPO ni decodificación especulativa; es un ajuste supervisado estándar de clasificación.

## Capacidades

- Clasificación de texto multietiqueta única en cuatro categorías: política, salud, deportes y economía.
- Procesamiento de artículos de noticias completos (titular más cuerpo) hasta 512 tokens de subpalabra.
- Especialización monolingüe en lingala, con vocabulario y representaciones adaptadas a lenguas africanas gracias al modelo base afro-xlmr.
- Salida de probabilidades por clase mediante la pipeline `text-classification` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints según los tags del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Agregación de noticias en lingala: clasificar automáticamente los artículos de un medio digital en las cuatro secciones temáticas para alimentar portadas y sistemas de recomendación, aprovechando la ventana de 512 tokens que cubre titular y cuerpo.
- Monitorización de medios para ONG y organismos internacionales: detectar y agrupar noticias sobre salud pública o política en la República Democrática del Congo y la República del Congo para informes periódicos.
- Investigación en PLN para lenguas africanas: usar el modelo como línea base fuerte (macro-F1 0.911) en experimentos de clasificación de noticias en lenguas de bajos recursos.
- Moderación y enrutamiento de contenidos: etiquetar temáticamente grandes volúmenes de texto en lingala antes de pasarlos a revisores humanos o a otros sistemas.
- Análisis de tendencias temáticas: procesar lotes históricos de noticias para medir la proporción de cobertura sobre salud, economía o deportes a lo largo del tiempo.
- Docencia y proyectos académicos: servir de ejemplo reproducible de ajuste fino de un modelo multilingüe para una lengua concreta, con código y experimentos publicados en el repositorio del autor.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de MasakhaNEWS en lingala (175 artículos), media ± desviación estándar sobre 3 semillas de entrenamiento:

| Modelo | Macro-F1 | Weighted-F1 | Accuracy |
|---|---|---|---|
| Clase mayoritaria | 0.182 | 0.416 | 0.571 |
| TF-IDF (palabra + carácter) + SVM lineal | 0.822 | 0.852 | 0.857 |
| BiLSTM + atención (inicialización Word2Vec) | 0.859 ± 0.026 | 0.888 | 0.893 |
| Transformer entrenado desde cero | 0.824 ± 0.041 | 0.876 | 0.880 |
| Este modelo (AfroXLMR ajustado) | 0.911 ± 0.014 | 0.929 | 0.930 |

F1 por clase: política 0.94, salud 0.93, deportes 0.98, economía 0.79.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0.6 GB para los pesos (278 M de parámetros); en fp32, aproximadamente 1.1 GB. Con overhead de activaciones y lote pequeño, cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también A100 o H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer y en CPU para volúmenes moderados; el modelo es pequeño para los estándares actuales.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime (hay pesos ONNX en el repo), text-embeddings-inference y endpoints compatibles según los tags. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (MasakhaNEWS ln) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AfroXLMR ajustado) | 278 M | 512 | 0.911 | Apache 2.0 | Hugging Face |
| Transformer desde cero (misma tarea) | no disponible | 512 | 0.824 | no disponible | resultados en model card |
| BiLSTM + atención (misma tarea) | no disponible | no disponible | 0.859 | no disponible | resultados en model card |
| TF-IDF + SVM lineal (misma tarea) | no aplica | no disponible | 0.822 | no disponible | resultados en model card |

No se dispone de comparación con otros modelos publicados específicos para clasificación de noticias en lingala en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro temas: artículos de cultura, religión o tecnología se fuerzan a una de las cuatro clases.
- Entrenado con una única fuente (VOA Lingala) y noticias mayoritariamente de 2018-2023 (ébola, COVID-19, política de la RDC); estilos de redes sociales o la ortografía de Brazzaville pueden clasificarse con menos fiabilidad.
- La mayoría de errores se producen en artículos que mezclan política con economía o salud, como un voto parlamentario sobre una emergencia sanitaria.
- El modelo es sobreconfiado: asigna probabilidades altas incluso a muchos de sus errores, por lo que no conviene usar el umbral de confianza sin calibración previa.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios distintos al de entrenamiento.
- Es un modelo de clasificación: no genera texto ni admite instrucciones, por lo que no debe emplearse en tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Heroine2/lingala-news-topic-classifier
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Heroine2/lingala-news-topic-classifier
- Código, experimentos e informe: https://github.com/h-mutumwinka/Lingala_News_Classification
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-base
- Dataset MasakhaNEWS: https://huggingface.co/datasets/masakhane/masakhanews
- Referencia: Adelani, D. I., et al. (2023). MasakhaNEWS: News Topic Classification for African languages. IJCNLP-AACL 2023.
- Referencia: Alabi, J. O., Adelani, D. I., Mosbach, M., & Klakow, D. (2022). Adapting Pre-trained Language Models to African Languages via Multilingual Adaptive Fine-Tuning. COLING 2022.
