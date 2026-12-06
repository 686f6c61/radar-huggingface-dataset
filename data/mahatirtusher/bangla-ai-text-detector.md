# MahatirTusher/bangla-ai-text-detector

## Resumen

BanglaTuring es un modelo de clasificación de secuencias diseñado para detectar texto generado por IA en bengalí (bangla). Lo desarrolla MahatirTusher y se distribuye bajo licencia MIT. Parte de BanglaBERT (`csebuetnlp/banglabert`), un modelo ELECTRA preentrenado de forma nativa en bengalí por el equipo de BUET, y se afina con aprendizaje contrastivo supervisado (SupCon) para separar representaciones de texto sintético y texto humano. Cuenta con 110,6 millones de parámetros y está pensado para tareas de moderación de contenido, verificación de autoría y detección de noticias falsas en entornos de habla bengalí.

El problema que aborda es concreto: los modelos multilingües genéricos (mBERT, XLM-RoBERTa) fragmentan el bengalí en subtokens arbitrarios y tienden a sobreajustarse a plantillas de formato superficiales de cada generador. Este modelo emplea un vocabulario bengalí específico de 32.000 tokens que preserva raíces morfológicas y flexiones gramaticales, lo que mejora la sensibilidad ante variaciones estilísticas reales.

Su relevancia actual radica en la resistencia al cambio de generador: el entrenamiento con SupCon agrupa las representaciones de texto sintético de varios modelos frontera (ChatGPT, Claude, DeepSeek, Gemini, Grok) en una misma región del espacio latente, de modo que conserva capacidad de detección ante modelos no vistos durante el entrenamiento. Además, aplica escalado de temperatura (T = 1,8816) para calibrar las probabilidades y evitar falsas certezas del 99,9 % que perjudican a escritores humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (BanglaBERT), clasificador de secuencias |
| Parametros totales | 110.618.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en los ejemplos de inferencia se trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | text-classification (2 clases: Human / AI) |
| Tamano del repositorio | 0,9 GB |
| Calibracion | Temperature Scaling (T = 1,8816) |
| Descargas / likes | 79 / 2 |

## Arquitectura y entrenamiento

La base es BanglaBERT, un transformer encoder con arquitectura ELECTRA preentrenado en corpus bengalíes y con un vocabulario dedicado de 32.000 tokens. Sobre ese encoder se añade una cabeza de clasificación de dos clases (humano frente a IA). El ajuste fino emplea aprendizaje contrastivo supervisado (SupCon), que en lugar de optimizar únicamente la entropía cruzada empuja las representaciones de texto sintético hacia un "manifiesto universal de IA" y aleja las de prosa humana, mejorando la generalización a generadores no vistos.

Los datos de entrenamiento combinan texto humano bengalí con texto generado por cinco familias de modelos frontera: ChatGPT (GPT-5.6 Luna), Claude (Sonnet 4), DeepSeek (DeepSeek-V4), Gemini (Gemini 3.1 Pro) y Grok (Grok 4.1). La validación se realizó con el esquema Leave-One-Generator-Out (LOGO), reteniendo por completo un generador en cada iteración para medir la transferencia cruzada. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del corpus. Como innovación destacable, el escalado de temperatura posterior al entrenamiento calibra las probabilidades de salida para que reflejen verosimilitudes empíricas.

## Capacidades

- Clasificación binaria de texto bengalí en las etiquetas Human y AI.
- Detección de texto generado por modelos frontera actuales (ChatGPT, Claude, DeepSeek, Gemini, Grok).
- Resistencia al cambio de generador: mantiene sensibilidad ante modelos de IA no incluidos en el entrenamiento (validación LOGO).
- Probabilidades calibradas mediante temperature scaling, con umbral de decisión ajustable según el modo de operación.
- Evaluación de certeza basada en el margen respecto al umbral (Very High, High, Moderate).
- Integración directa con la pipeline `text-classification` de Hugging Face Transformers.
- Soporte de inferencia en PyTorch con `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Endpoints compatibles (tag `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido en foros y redes bengalíes: clasificar publicaciones sospechosas de ser generadas por IA para aplicar revisiones humanas o etiquetas de transparencia, usando el umbral ajustable para equilibrar falsos positivos y falsos negativos.
- Verificación de autoría en medios académicos y periodísticos: detectar si un artículo o ensayo en bengalí ha sido producido por un LLM antes de su publicación, con probabilidades calibradas que respaldan la decisión editorial.
- Detección de noticias falsas: el tag `fake-news-detection` indica su uso previsto en pipelines que combinan señales de autoría sintética con verificación factual; el modelo aporta la componente de "texto generado por máquina".
- Filtrado de spam y contenido automatizado: integrar el clasificador en un servicio de ingesta que marque cuentas o mensajes con alta probabilidad de IA para limitar campañas de spam a escala.
- Investigación sobre presencia de IA en corpus bengalíes: analizar grandes colecciones de texto (por ejemplo, artículos de Wikipedia en bengalí o tuits) y cuantificar la proporción de contenido sintético.
- Plataformas educativas: detectar entregas de trabajos generados por IA en bengalí, con umbral conservador para minimizar acusaciones injustas a estudiantes humanos.
- Auditoría de datasets de entrenamiento: filtrar ejemplos sintéticos en corpus recopilados para entrenar otros modelos bengalíes y evitar contaminación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en distribucion (in-distribution) | 98,50 % |
| Recall en IA de generador no visto (cross-generator) | 95,04 % |
| Especificidad sobre texto humano | 95,99 % |
| Transferencia zero-shot externa | 98,03 % de precision |

Los resultados proceden de validación cruzada Leave-One-Generator-Out y de conjuntos externos independientes. No se proporcionan comparaciones numéricas con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 para los 110,6 millones de parámetros, más el overhead de activaciones; muy por debajo de 2 GB en la práctica.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 ejecutan el modelo con holgura. También funciona en CPU para volúmenes moderados.
- Cabe en cualquier GPU de consumo, incluidas las integradas y las de portátiles con poca memoria.
- Opciones de despliegue: Hugging Face Transformers (pipeline `text-classification`), TorchScript/ONNX para producción, y endpoints compatibles de Hugging Face. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 256 tokens de entrada y 110 millones de parámetros, la inferencia por muestra es del orden de milisegundos en GPU, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BanglaTuring (este modelo) | 110,6 M | no disponible | Deteccion de texto IA en bengalí | MIT | Hugging Face |
| BanglaBERT (`csebuetnlp/banglabert`) | ~110 M | 512 | Modelo base bengalí (NLU) | MIT | Hugging Face |
| mBERT | ~178 M | 512 | Multilingüe generico | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 | Multilingüe generico | MIT | Hugging Face |

La comparación con mBERT y XLM-RoBERTa es relevante porque son las alternativas habituales para clasificación multilingüe, pero ninguno está especializado en detección de texto IA ni en bengalí. BanglaBERT es el modelo base del que deriva este clasificador y no incluye la cabeza de detección. No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre bengalí; no es aplicable a otros idiomas.
- Es un clasificador binario, no un generador: no produce texto, no razona y no soporta herramientas ni agentes.
- La detección de texto IA es intrínsecamente probabilística; el modelo puede fallar ante texto humano muy formal o ante texto sintético editado manualmente.
- Riesgo de falsos positivos sobre escritores humanos, especialmente en registros académicos o creativos; el umbral de decisión debe calibrarse según el coste del error.
- Aunque el entrenamiento con SupCon busca resistencia al cambio de generador, los generadores futuros pueden evadir la detección; la validación LOGO solo cubre los modelos conocidos.
- No se documentan sesgos específicos del corpus de entrenamiento; la información disponible no detalla la composición demográfica o temática de los datos.
- La longitud máxima de entrada no se especifica; los ejemplos truncan a 256 tokens, por lo que textos más largos requieren segmentación.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes de BanglaBERT.
- El modelo tiene pocas descargas (79) y likes (2), lo que indica adopción limitada y escasa validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahatirTusher/bangla-ai-text-detector
- Modelo base BanglaBERT: https://huggingface.co/csebuetnlp/banglabert
- Documentación de la tarea text-classification: https://huggingface.co/tasks/text-classification
