# FinText/Synthetic_FinBERT_Emotion

## Resumen

FinText/Synthetic_FinBERT_Emotion (también denominado FinBERTsyn-Emotion) es un clasificador BERT de emociones a nivel de frase especializado en texto financiero en inglés. Lo desarrolla el equipo FinText y se inicializa desde `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre comunicaciones financieras. El modelo se afina sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso en ocho categorías emocionales: Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust.

La propuesta es relevante porque aborda la escasez de etiquetas en análisis de texto financiero mediante supervisión sintética generada con el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). En lugar de depender de anotación humana costosa, el modelo se entrena con etiquetas consensuadas sobre datos sintéticos, lo que permite cubrir ocho emociones de forma equilibrada.

Con arquitectura BERT base (encoder transformer de ~110 millones de parámetros, 12 capas), ventana de contexto típica de 512 tokens y pesos en formato safetensors/PyTorch, es una pieza ligera y desplegable en infraestructura modesta para tareas de clasificación de emociones en noticias, informes y comunicados financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), inicializado desde yiyanghkust/finbert-pretrain |
| Parametros totales | ~110 millones (BERT base; no confirmado explícitamente en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (BERT estándar: 512 tokens) |
| Tipos de cuantizacion | no disponible explícitamente; compatible con cuantización estándar de transformers (fp16, int8, GGUF vía conversión) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch/safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base afinado para clasificación de texto (text-classification) con 8 clases de salida. Parte de `yiyanghkust/finbert-pretrain`, un BERT preentrenado específicamente sobre texto financiero (comunicados, informes, noticias), lo que le aporta vocabulario y representaciones del dominio. El ajuste fino se realiza sobre una muestra equilibrada de frases financieras sintéticas etiquetadas mediante consenso, generadas con el marco generate–tag–consensus del artículo citado.

La innovación principal no está en la arquitectura (BERT estándar) sino en el procedimiento de supervisión: se generan frases financieras sintéticas, se etiquetan con múltiples anotadores y se retiene la etiqueta consensuada, lo que permite construir un conjunto de entrenamiento balanceado en ocho emociones sin anotación humana directa. No se detallan en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF/DPO (no aplica en un modelo de clasificación).

## Capacidades

- Clasificación de emociones a nivel de frase en texto financiero en inglés, con 8 categorías: Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust.
- Procesamiento de texto financiero: noticias, comunicados de resultados, informes de analistas, transcripciones de llamadas de resultados.
- Salida de etiqueta única con probabilidades por clase (pipeline `text-classification` de transformers).
- Compatible con `text-embeddings-inference` y endpoints compatibles (según los tags del repo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada: solo inglés (`en`).

## Casos de uso

- Análisis de sentimiento y emoción en noticias financieras: clasificar titulares y párrafos de prensa económica en las ocho emociones para alimentar indicadores de sentimiento de mercado o alertas tempranas de riesgo.
- Monitorización de comunicados de resultados: procesar transcripciones de earnings calls y comunicados para detectar cambios en el tono emocional de la dirección (por ejemplo, Fear o Anticipation) entre trimestres.
- Señales para estrategias cuantitativas: incorporar la distribución de emociones como features en modelos de predicción de volatilidad o volumen, gracias a la granularidad de ocho categorías frente al sentimiento binario clásico.
- Investigación en finanzas conductuales: analizar grandes corpus de informes de analistas o prensa para estudiar cómo determinadas emociones (Trust, Fear, Surprise) correlacionan con movimientos de precios.
- Enriquecimiento de bases de conocimiento financieras: etiquetar automáticamente documentos internos o históricos con emociones para búsqueda semántica y filtrado temático.
- Detección de riesgo reputacional: escanear comunicaciones públicas de empresas en busca de emociones negativas (Anger, Disgust, Fear) que puedan indicar problemas de gobernanza o crisis.
- Evaluación de modelos de generación financiera: usar el clasificador como juez auxiliar para medir el tono emocional de textos generados por LLM en tareas de resumen o generación de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en fp16 para un BERT base (~110 M parámetros); ~0,25 GB en int8. El repo ocupa 1,3 GB por incluir pesos en varios formatos.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso GTX 1060 o superior) y en Apple Silicon.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference`, ONNX Runtime, conversión a GGUF para llama.cpp, y servidores de inferencia estándar (TorchServe, Triton).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un BERT base en GPU moderna se espera del orden de milisegundos por frase en batch, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinBERT_Emotion | ~110 M (BERT base) | no disponible (512 típico) | Clasificación de 8 emociones financieras | no disponible | Hugging Face |
| yiyanghkust/finbert-pretrain | ~110 M (BERT base) | 512 | Preentrenamiento financiero (base) | no disponible | Hugging Face |
| ProsusAI/finbert | ~110 M (BERT base) | 512 | Sentimiento financiero (3 clases) | no disponible | Hugging Face |
| FinBERT-tone (yiyanghkust) | ~110 M (BERT base) | 512 | Tono financiero (positivo/negativo/neutro) | no disponible | Hugging Face |

La diferencia clave frente a los FinBERT clásicos es la granularidad: mientras ProsusAI/finbert y FinBERT-tone predicen sentimiento o tono en 3 clases, este modelo predice 8 emociones (modelo de Plutchik/Ekman ampliado) y se entrena con supervisión sintética consensuada.

## Limitaciones y advertencias

- Entrenado exclusivamente con frases sintéticas etiquetadas por consenso: puede presentar sesgos hacia los patrones del generador sintético y no reflejar completamente la distribución real de texto financiero.
- Solo inglés: no está validado para otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de etiquetas erróneas en frases ambiguas o con emociones mixtas, dado que el modelo asigna una única clase.
- La model card no documenta métricas de evaluación, matrices de confusión ni comparación con anotación humana, por lo que el rendimiento real en datos reales es desconocido.
- Longitud de contexto no especificada en la model card; se asume la ventana estándar de BERT (512 tokens), lo que limita el análisis a frases o párrafos cortos.
- El mapeo de etiquetas (LABEL_0 a LABEL_7) debe respetarse tal como se indica en la model card; un cambio de orden rompería la interpretación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Emotion
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Artículo: Rahimikia, E., Zhang, K., & Poon, S.-H. (2026). *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
