# glyphsmith/cb-sentilex-distilbert

## Resumen

CB-SentiLex DistilBERT es un modelo de clasificación de texto basado en `distilbert-base-uncased` afinado para etiquetar oraciones de comunicados de banca central como HAWKISH (inclinación hacia política monetaria restrictiva), DOVISH (inclinación hacia política expansiva) o NEUTRAL. Lo publica Glyphsmith, la práctica de investigación de Ann Naser Nabil, junto con el benchmark CB-SentiLex, construido sobre los Monetary Policy Statements del Bangladesh Bank entre 2006 y 2026.

El modelo resuelve la detección de postura (stance detection) en texto económico especializado, un dominio donde los clasificadores genéricos de sentimiento fallan porque el vocabulario técnico de política monetaria no coincide con el lenguaje coloquial. Con 66,9 millones de parámetros, una ventana de contexto de 512 tokens (heredada de DistilBERT) y un tamaño de repositorio de 0,6 GB, está pensado para inferencia ligera tanto en servidor como en navegador mediante transformers.js y pesos ONNX cuantizados.

Su relevancia radica en dos factores: la licencia MIT, que permite uso comercial sin restricciones, y la inclusión de un marco de supervisión débil auditable (un léxico de 75 términos) que hace trazable el proceso de etiquetado. Es un modelo de nicho, orientado a análisis macroeconómico y seguimiento de bancos centrales, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, base model `distilbert/distilbert-base-uncased`) |
| Parametros totales | 66.955.779 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT) |
| Tipos de cuantizacion | ONNX con cuantizacion int8 (dtype `q8` en transformers.js); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido mediante destilación de BERT-base. Sobre esa base se realizó un ajuste fino para clasificación de secuencias en tres clases (HAWKISH, DOVISH, NEUTRAL). No se especifica en la model card si se congelaron capas ni qué hiperparámetros de entrenamiento se emplearon.

Los datos de entrenamiento consisten en 7.432 oraciones en inglés extraídas de 39 Monetary Policy Statements del Bangladesh Bank (2006-2026). Las etiquetas no son anotaciones humanas, sino etiquetas débiles generadas por el léxico CB-SentiLex de 75 términos (34 hawkish y 41 dovish). Aproximadamente el 89% de las oraciones son NEUTRAL, lo que implica un fuerte desbalance de clases. El resultado reportado es de aproximadamente 0,87 de macro-F1 sobre el split de test fijo, medido contra esas mismas etiquetas débiles. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de oraciones individuales en tres etiquetas: HAWKISH, DOVISH y NEUTRAL, con puntuaciones de probabilidad por clase (`top_k=None`).
- Detección de postura en texto de política monetaria en inglés.
- Inferencia en navegador o Node.js mediante transformers.js con pesos ONNX cuantizados a 8 bits, que coinciden con el modelo completo en el 99,6% de una muestra de 1.000 oraciones.
- Compatibilidad con el pipeline `text-classification` de Hugging Face y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Seguimiento de comunicación de bancos centrales: procesar comunicados del Bangladesh Bank y agregar las predicciones por documento o por mes para obtener un indicador de tono hawkish/dovish, aprovechando que el propio autor recomienda promediar sobre muchas oraciones.
- Investigación macroeconómica reproducible: usar el modelo junto al léxico CB-SentiLex para construir series temporales de postura monetaria entre 2006 y 2026 con un pipeline auditable y licencia MIT.
- Análisis de sentimiento en pipelines de noticias financieras: clasificar oraciones de artículos que citen comunicados de banca central y filtrar las señales hawkish o dovish antes de alimentar modelos de forecasting.
- Despliegue en el navegador para herramientas interactivas: integrar el modelo con transformers.js (dtype `q8`) en una web de análisis económico sin backend, ya que el repositorio pesa 0,6 GB y la versión cuantizada es ligera.
- Clasificación por lotes en servidores modestos: con 66,9 millones de parámetros y contexto de 512 tokens, cabe en CPU o en GPUs consumer para procesar miles de oraciones de archivos históricos.
- Filtrado previo en sistemas de alertas: marcar oraciones con alta probabilidad de DOVISH o HAWKISH para revisión humana en mesas de análisis de renta fija o divisas.
- Docencia y validación de métodos de supervisión débil: el modelo sirve como ejemplo reproducible de cómo un léxico puede generar etiquetas y entrenar un clasificador, con métricas y limitaciones documentadas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (split de test fijo) | ~0,87 | Medido contra etiquetas débiles del léxico CB-SentiLex, no contra anotaciones humanas |
| Concordancia ONNX q8 vs modelo completo | 99,6% | Sobre una muestra de 1.000 oraciones |
| Acuerdo entre anotadores humanos (Fleiss' κ) | 0,231 | Conjunto de calibración de 300 oraciones del benchmark; indica dificultad intrínseca de la tarea |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la información disponible. El único dato de rendimiento es el macro-F1 frente a etiquetas débiles, que debe interpretarse con cautela porque el modelo aprende a reproducir el léxico, no el juicio humano.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 66,9 millones de parámetros (aproximadamente 268 MB de pesos más activaciones); menos de 100 MB en la versión ONNX int8.
- GPU recomendadas: cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060 o RTX 4090; también funciona en CPU sin problema para lotes pequeños.
- Cabe holgadamente en GPU consumer y en entornos sin GPU (CPU, Raspberry Pi, navegador).
- Opciones de despliegue: pipeline de transformers, transformers.js con ONNX (`dtype: "q8"`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un encoder de clasificación de este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por oración en GPU y decenas de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glyphsmith/cb-sentilex-distilbert | 66,9 M | 512 tokens | Clasificación de postura hawkish/dovish/neutral en banca central | MIT | Hugging Face, ONNX, transformers.js |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens | Modelo base sin ajuste para clasificación | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M (BERT-base) | 512 tokens | Sentimiento financiero (positivo/negativo/neutro) | Apache 2.0 | Hugging Face |
| Modelos de sentimiento financiero basados en RoBERTa | ~125 M | 512 tokens | Sentimiento financiero genérico | Variable | Hugging Face |

La comparación con FinBERT es la más directa: ambos clasifican texto financiero en inglés, pero FinBERT cubre sentimiento genérico de noticias financieras mientras que CB-SentiLex se especializa en postura de política monetaria con un esquema hawkish/dovish/neutral. No se dispone de comparativas publicadas entre ambos en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- El modelo reproduce las etiquetas del léxico CB-SentiLex y hereda sus huecos: una oración que exprese postura con palabras ausentes del léxico suele clasificarse como NEUTRAL. El ejemplo documentado es "BB has decided to reduce the policy rate by 50 basis points", que un lector humano identificaría como dovish pero el modelo etiqueta como NEUTRAL.
- El acuerdo entre anotadores humanos en esta tarea es bajo (Fleiss' κ = 0,231 en 300 oraciones de calibración), por lo que las predicciones individuales son ruidosas; se recomienda promediar sobre muchas oraciones (documento o mes).
- Fuerte desbalance de clases: aproximadamente el 89% de las oraciones de entrenamiento son NEUTRAL, lo que puede sesgar las predicciones hacia esa clase.
- Entrenado exclusivamente con texto del Bangladesh Bank y no probado en otros bancos centrales; la transferencia a la Reserva Federal, el BCE o el Banco de Inglaterra no está validada.
- Solo inglés; no hay soporte para otros idiomas.
- El macro-F1 de ~0,87 se mide contra etiquetas débiles, no contra anotaciones humanas, por lo que no debe compararse directamente con métricas de modelos entrenados con supervisión humana.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre la precisión en producción.
- Al ser un clasificador de oraciones con contexto de 512 tokens, no puede procesar documentos completos de una sola pasada; requiere troceado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyphsmith/cb-sentilex-distilbert
- Demo Space: https://huggingface.co/spaces/glyphsmith/cb-sentilex
- Página del proyecto: https://research.glyphsmith.dev/cb-sentilex
- Benchmark completo (Zenodo, DOI 10.5281/zenodo.21337423): https://doi.org/10.5281/zenodo.21337423
- Código en GitHub: https://github.com/Nabil0x/CB-SentiLex-Bengali
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Publicador: https://glyphsmith.dev/
