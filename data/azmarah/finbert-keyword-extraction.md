# Azmarah/finbert-keyword-extraction

## Resumen

FinBERT Keyword Extraction es un modelo de clasificación de tokens (token classification) desarrollado por Azmarah en el marco del proyecto de investigación BrandPulseAI (SLIIT, 2025). Se trata de un FinBERT afinado para extraer palabras clave de dominó financiero a partir de comentarios de clientes bancarios en inglés. El modelo se concibió como un componente dentro de un pipeline híbrido de extracción de palabras clave, no como un sistema autónomo.

Arquitectónicamente es un transformer BERT (FinBERT, variante de BERT preentrenada en texto financiero) con 108,9 millones de parámetros totales y una ventana de contexto heredada de BERT, limitada a 512 tokens. El modelo se distribuye en formato safetensors y está etiquetado para el pipeline de token-classification de Hugging Face.

Su relevancia es limitada y de carácter investigador: se publica como prototipo asociado a un artículo aceptado en ICCCNT 2025, con un número muy reducido de descargas y sin licencia declarada. No está pensado para uso en producción según la propia model card, y su utilidad práctica se circunscribe a la experimentación académica sobre extracción de términos financieros en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (FinBERT), encoder-only |
| Parámetros totales | 108.893.186 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FinBERT, un encoder transformer basado en BERT preentrenado sobre corpus financieros, y se afina mediante token classification (etiquetado BIO de palabras clave). La tarea consiste en identificar tokens o secuencias que corresponden a términos financieros relevantes dentro de comentarios bancarios en inglés. Al ser un encoder-only, no genera texto: produce etiquetas por token.

La model card indica que el entrenamiento se realizó sobre un conjunto de datos pequeño y específico del dominio bancario, y remite al artículo de Rizvi et al. (2025) para los detalles de entrenamiento y resultados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en token classification). Tampoco se detalla ninguna innovación arquitectónica más allá del afinado estándar de FinBERT.

## Capacidades

- Extracción de palabras clave financieras mediante etiquetado de tokens en texto en inglés.
- Identificación de términos del dominio bancario dentro de comentarios de clientes.
- Clasificación a nivel de token (pipeline token-classification).
- Integración como componente de un pipeline híbrido de extracción de palabras clave.
- Procesamiento de texto en inglés exclusivamente.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Investigación académica en extracción de palabras clave: el modelo sirve como baseline o componente en experimentos sobre procesamiento de lenguaje natural financiero, dado su carácter de prototipo documentado en un artículo.
- Análisis de encuestas de satisfacción bancaria: se puede emplear para etiquetar términos recurrentes en comentarios de clientes y alimentar análisis cualitativos, siempre en fase de experimentación.
- Enriquecimiento de pipelines híbridos de NLP: actúa como extractor de candidatos a palabra clave que luego otro componente (reglas, modelos generativos) filtra o clasifica.
- Detección de aspectos en feedback financiero: permite localizar menciones a productos, comisiones o servicios dentro de textos de clientes para estudios de aspecto.
- Prototipado rápido en investigación: al ser un modelo pequeño (108,9 M de parámetros) y en safetensors, es ligero de cargar para pruebas en entornos académicos.
- Evaluación comparativa de enfoques de extracción: útil para contrastar token classification frente a métodos generativos o basados en reglas en el dominio bancario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo de Rizvi et al. (2025) para los resultados, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB para los pesos (108,9 M de parámetros); en fp16, alrededor de 0,22 GB. El consumo real añade overhead de activaciones y tokenizador, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050 en adelante, RTX 20/30/40, etc.).
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), ONNX Runtime, TGI si se convierte a formato compatible; llama.cpp y Ollama no aplican a un encoder BERT de token classification.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Azmarah/finbert-keyword-extraction | 108,9 M | No disponible (BERT, ~512) | Token classification financiera | No disponible | Hugging Face |
| ProsusAI/finbert | ~110 M | ~512 | Clasificación de sentimiento financiero | No disponible (habitualmente MIT) | Hugging Face |
| yiyanghkust/finbert-tone | ~110 M | ~512 | Clasificación de tono financiero | No disponible | Hugging Face |
| BERT-base (Google) | 110 M | 512 | Modelo base encoder | Apache 2.0 | Hugging Face |

La comparación se limita a modelos de tamaño y familia similares; no se dispone de datos de rendimiento comparativo para este modelo concreto. Las alternativas citadas realizan tareas distintas (sentimiento o tono) y no son directamente intercambiables con la extracción de palabras clave.

## Limitaciones y advertencias

- Prototipo de investigación: la propia model card indica que no está destinado a uso en producción.
- Entrenado sobre un conjunto de datos pequeño y específico del dominio bancario; puede no generalizar fuera de ese contexto.
- Solo soporta inglés; no cubre otros idiomas ni contenido code-mixed.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en el etiquetado de tokens.
- Sesgos potenciales derivados del corpus financiero de preentrenamiento de FinBERT y del dataset de afinado, no documentados.
- Licencia no declarada: existe incertidumbre sobre las restricciones de uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Ventana de contexto limitada (heredada de BERT), no adecuada para documentos largos sin fragmentación.
- Sin métricas publicadas en la información disponible que permitan evaluar su calidad de forma independiente.
- Número de descargas y likes muy bajo, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Azmarah/finbert-keyword-extraction
- Artículo (arXiv): https://arxiv.org/abs/2504.10679
