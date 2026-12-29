# MaheshGonugunta/sentiment-analyzer

## Resumen
`MaheshGonugunta/sentiment-analyzer` es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base Google Gemma-2B, orientado a la clasificación de sentimiento en textos como reseñas de clientes, feedback de producto y opiniones en redes sociales. Lo desarrolla Mahesh Gonugunta, un autor individual interesado en ciencia de datos y procesamiento de lenguaje natural, y se publica en Hugging Face Hub como repositorio de pesos en formato safetensors con adaptadores PEFT.

El proyecto combina un pipeline clásico de NLP (limpieza de texto, extracción de características TF-IDF y análisis con TextBlob y VADER) con el ajuste fino de un modelo generativo de 2 000 millones de parámetros mediante PEFT y LoRA. El objetivo es convertir una tarea de clasificación de sentimiento en una tarea de generación condicionada por prompt, de modo que el modelo responda con la etiqueta de sentimiento tras recibir el texto a analizar.

Su relevancia es limitada: el repositorio no tiene descargas ni likes, el tamaño declarado es de 0,0 GB y la model card no aporta resultados de evaluación, licencia explícita ni idiomas soportados. Es un proyecto de carácter demostrativo o educativo más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Google Gemma-2B) con adaptadores LoRA/PEFT |
| Parametros totales | 2 000 millones en el modelo base; numero de parametros entrenables del adaptador: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la del modelo base Gemma-2B no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa float16 en GPU y float32 en CPU) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; se carga con `AutoPeftModelForCausalLM`) |

## Arquitectura y entrenamiento
El modelo parte de Google Gemma-2B, un transformer decoder-only de 2 000 millones de parámetros, y se ajusta mediante PEFT con LoRA (Low-Rank Adaptation), lo que implica que solo se entrenan matrices de bajo rango insertadas en las capas del modelo base mientras los pesos originales permanecen congelados. La carga se realiza con `AutoPeftModelForCausalLM.from_pretrained`, lo que confirma que el repositorio contiene adaptadores LoRA y no un checkpoint completo.

El pipeline del proyecto incluye preprocesado y limpieza de texto, extracción de características TF-IDF y análisis de sentimiento con TextBlob y VADER, además del ajuste fino del modelo generativo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni hiperparámetros del ajuste LoRA. Tampoco se documenta la plantilla exacta de prompt empleada durante el entrenamiento; la propia model card advierte de que el prompt de ejemplo puede necesitar ajustes para coincidir con el formato de entrenamiento.

## Capacidades
- Generación de texto condicionada por prompt para clasificar el sentimiento de un texto de entrada.
- Clasificación de polaridad (positivo, negativo, neutro) en reseñas de clientes, feedback de producto y opiniones en redes sociales, según los casos de uso declarados por el autor.
- Procesamiento de texto en inglés presumiblemente, aunque el idioma no se declara explícitamente en la información disponible.
- Integración con el ecosistema Transformers y PEFT mediante `AutoTokenizer` y `AutoPeftModelForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso
- Análisis de reseñas de productos: el modelo recibe el texto de una reseña y devuelve la etiqueta de sentimiento, lo que permite agregar la polaridad de miles de opiniones en un panel de control de calidad.
- Monitorización de feedback de clientes: se puede procesar tickets o encuestas abiertas para detectar clientes insatisfechos y priorizar su atención, siempre que se valide el formato de prompt con datos propios.
- Análisis de sentimiento en redes sociales: clasificación de menciones y comentarios para medir la percepción de una marca o campaña, con revisión humana de los casos ambiguos.
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de texto no anotado para entrenar después clasificadores supervisados más ligeros (por ejemplo, con TF-IDF y scikit-learn).
- Prototipado educativo de NLP: el repositorio sirve como ejemplo reproducible de ajuste LoRA sobre Gemma-2B y de publicación de adaptadores en Hugging Face Hub.
- Filtrado previo en pipelines de atención al cliente: clasificar rápidamente el tono de un mensaje entrante para enrutarlo a un equipo humano o a una cola de prioridad, dado el bajo coste de un modelo de 2B parámetros.
- Comparación de enfoques clásicos y generativos: el proyecto permite contrastar las salidas de TextBlob y VADER con las del modelo ajustado para decidir qué técnica conviene en cada caso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, F1, exactitud ni comparaciones con otros modelos, y recomienda evaluar el modelo con un conjunto de test independiente antes de usarlo.

## Requisitos de hardware
- VRAM estimada para inferencia: en float16, aproximadamente 4-5 GB para los pesos del modelo base de 2B más los adaptadores LoRA y el overhead de activaciones; en float32, en torno a 8-9 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para lotes grandes o mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en float16; en CPU es posible con float32, aunque con latencia alta.
- Opciones de despliegue: el ejemplo oficial usa Transformers con PEFT y `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de adaptadores LoRA requiere fusionarlos con el modelo base antes de usar algunos motores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaheshGonugunta/sentiment-analyzer | 2 000 M (Gemma-2B + LoRA) | no disponible | Generativo ajustado para sentimiento | no disponible | Hugging Face, 0 descargas |
| Modelos de sentimiento basados en BERT (por ejemplo, variantes de distilbert-base-uncased fine-tuned en SST-2) | 66-110 M | 512 tokens | Clasificador discriminativo | habitualmente Apache 2.0 o MIT | Amplia en Hugging Face |
| VADER / TextBlob | Basados en reglas y léxicos | No aplica | Análisis léxico | MIT / Apache 2.0 | Librerías Python |

La comparación cuantitativa de rendimiento no está disponible porque este modelo no publica métricas. Frente a clasificadores BERT pequeños, el modelo aquí descrito es mucho más pesado (2 000 M frente a 66-110 M parámetros) sin evidencia de mejor precisión, y frente a enfoques léxicos como VADER ofrece una salida generativa más flexible pero con mayor coste computacional y riesgo de alucinación en la etiqueta.

## Limitaciones y advertencias
- La model card advierte de que las predicciones pueden variar según el contexto del texto y que el sarcasmo y las expresiones ambiguas son difíciles de interpretar.
- No hay métricas de evaluación publicadas; el rendimiento real es desconocido y debe validarse con un conjunto de test independiente.
- No se especifica la licencia del repositorio, lo que impide confirmar si el uso comercial está permitido; además, el modelo base Gemma-2B tiene sus propios términos de uso que deben respetarse.
- El formato de prompt usado en el entrenamiento no está documentado, por lo que las salidas pueden ser inconsistentes si no se replica exactamente.
- Al ser un modelo generativo, existe riesgo de que produzca etiquetas fuera del conjunto esperado o texto adicional en lugar de una clasificación limpia.
- El repositorio tiene 0 descargas y 0 likes y un tamaño declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar completos o que el proyecto no ha sido validado por la comunidad.
- No se declaran idiomas soportados; el uso en castellano no está garantizado.
- El autor recomienda revisar las predicciones antes de tomar decisiones importantes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MaheshGonugunta/sentiment-analyzer
- Perfil del autor en Hugging Face: https://huggingface.co/MaheshGonugunta
- Modelo base Google Gemma-2B: no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponible
