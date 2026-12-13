# abynysf/finbert-stocktwits-sentiment

## Resumen

FinBERT fine-tuned for StockTwits sentiment es un modelo de clasificación de sentimiento financiero desarrollado por abynysf como parte de su tesis de grado en Ingeniería de Software en la Universitas Gadjah Mada (Indonesia). Parte del conocido ProsusAI/finbert, un BERT-base preentrenado en dominio financiero, y lo afina conjuntamente sobre noticias financieras del dataset Financial PhraseBank y sobre publicaciones de la red social StockTwits. El objetivo es resolver un problema concreto: los modelos FinBERT originales funcionan bien con lenguaje periodístico formal pero fracasan estrepitosamente con el registro coloquial, abreviaturas y jerga de las redes sociales financieras.

El modelo mantiene la arquitectura BERT-base (transformer encoder de 12 capas, 768 dimensiones ocultas, 109,5 millones de parámetros) y una ventana de contexto de 128 tokens, suficiente para publicaciones cortas de redes sociales. La innovación no está en la arquitectura sino en la estrategia de datos: el autor recopiló 160.873 publicaciones de StockTwits entre julio y diciembre de 2025 y las submuestreó para equilibrar clases, combinándolas con Financial PhraseBank para preservar el rendimiento en noticias.

La relevancia práctica es notable: el FinBERT original cae a un 13,50% de accuracy sobre StockTwits, mientras que este modelo alcanza un 77,76%, manteniendo e incluso mejorando ligeramente el rendimiento sobre noticias (87,63% frente a 87,22%). Es un modelo de clasificación de tres clases (positivo, negativo, neutro) diseñado para pipelines de análisis de sentimiento en tiempo real sobre texto financiero informal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, 768 dimensiones ocultas |
| Parametros totales | 109.484.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (compatible con cuantizacion estandar de transformers: int8, fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | positive (0), negative (1), neutral (2) |
| Modelo base | ProsusAI/finbert |
| Dataset de entrenamiento | takala/financial_phrasebank + StockTwits (recopilacion propia) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (transformer encoder bidireccional con 12 capas, 12 cabezas de atención y 768 dimensiones ocultas) heredado de ProsusAI/finbert, que a su vez se preentrenó sobre corpus financieros (Reuters TRC2 y Financial PhraseBank). Sobre esa base, el autor aplicó un fine-tuning supervisado de clasificación con una cabeza lineal de tres salidas. No hay innovaciones arquitectónicas: el valor está en la composición del dataset y en el ajuste de hiperparámetros.

El conjunto de entrenamiento suma 15.876 muestras divididas 90/10 en entrenamiento y validación. La composición es 7.090 ejemplos positivos (6.000 de StockTwits, 1.090 de PhraseBank), 6.483 negativos (6.000 de StockTwits, 483 de PhraseBank) y 2.303 neutros (todos de PhraseBank, ya que StockTwits solo etiqueta Bullish/Bearish). Las publicaciones de StockTwits se submuestrearon desde 160.873 recogidas entre julio y diciembre de 2025. Los hiperparámetros son learning rate 2e-5, batch size 16, 3 épocas, max length 128, warmup de 300 pasos, weight decay 0,01 y optimizador AdamW. No se menciona RLHF ni DPO (no aplica a clasificación).

## Capacidades

- Clasificación de sentimiento financiero en tres clases: positivo, negativo y neutro.
- Procesamiento de lenguaje informal de redes sociales financieras (StockTwits): jerga, abreviaturas, emojis y cashtags (previa limpieza recomendada).
- Mantenimiento del rendimiento en noticias financieras formales gracias al entrenamiento conjunto con Financial PhraseBank.
- Manejo de textos cortos de hasta 128 tokens, adecuado para publicaciones y titulares.
- Inferencia rápida en CPU y GPU por su tamano reducido (109M parámetros).
- Compatible con la librería transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento en tiempo real de redes sociales financieras: el modelo clasifica publicaciones de StockTwits (o Twitter/X con limpieza previa) en positivo/negativo/neutro, permitiendo construir indicadores de sentimiento de mercado con una accuracy del 77,76% sobre ese dominio, frente al 13,50% del FinBERT original.
- Monitorización de opinión pública sobre una acción o sector: agregando las predicciones por ticker (extraído del cashtag) se puede calcular un índice de sentimiento diario que alimente dashboards de trading o research.
- Filtrado y priorización de noticias financieras: clasificar titulares y resúmenes de prensa económica para enrutar noticias negativas a equipos de riesgo o alertas automáticas.
- Enriquecimiento de datasets para investigación: etiquetar automáticamente grandes volúmenes de texto financiero informal como paso previo a estudios cuantitativos o entrenamiento de modelos mayores.
- Detección temprana de pánico o euforia en foros de inversión: el modelo identifica mensajes negativos ("selling everything", "dumping hard") que pueden señalar movimientos de capitulación, útil en sistemas de alerta para gestores.
- Clasificación batch de históricos de foros y redes: procesar millones de publicaciones retroactivas para análisis de eventos (earnings, anuncios regulatorios) correlacionando sentimiento con movimientos de precio.
- Módulo de preprocesado en pipelines NLP financieros: como primer filtro de sentimiento antes de modelos generativos o de resumen, reduciendo coste computacional al no requerir LLMs para una tarea de clasificación simple.

## Benchmarks y rendimiento

| Modelo | Datos de test | Accuracy | F1 (weighted) |
|---|---|---|---|
| FinBERT original | Financial PhraseBank | 87,22% | 0,8737 |
| FinBERT original | StockTwits | 13,50% | 0,2222 |
| Este modelo | Financial PhraseBank | 87,63% | 0,8769 |
| Este modelo | StockTwits | 77,76% | 0,7858 |

Nota: las publicaciones de StockTwits solo tienen etiquetas Bullish y Bearish (mapeadas a positivo y negativo), por lo que una predicción neutra sobre ellas cuenta como error. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32, ~0,25 GB en fp16, ~0,15 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona bien en RTX 3060, RTX 4090, T4, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- CPU: inferencia viable en CPU para lotes pequenos (decenas de milisegundos por muestra); adecuado para despliegues de bajo volumen.
- Opciones de despliegue: transformers pipeline, text-embeddings-inference (el repo lo marca como compatible con endpoints), ONNX Runtime, TorchScript, y potencialmente llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput estimados: no se han publicado mediciones oficiales; por el tamano (BERT-base) se espera un throughput de cientos a miles de muestras por segundo en GPU moderna con batch, y decenas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento StockTwits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abynysf/finbert-stocktwits-sentiment | 109M | 128 tokens | 77,76% accuracy | No disponible | Hugging Face |
| ProsusAI/finbert | 109M | 512 tokens | 13,50% accuracy | No disponible (uso academico/comercial segun repo original) | Hugging Face |
| yiyanghkust/finbert-tone | 109M | 512 tokens | No disponible en esta informacion | No disponible | Hugging Face |
| FinBERT (variantes en HF) | ~110M | 512 tokens | No disponible en esta informacion | Variable | Hugging Face |

La comparativa directa más relevante es con el modelo base ProsusAI/finbert: misma arquitectura y tamano, pero una diferencia abismal en dominio social (77,76% frente a 13,50%). Frente a otras variantes FinBERT (yiyanghkust/finbert-tone, etc.) no hay datos de rendimiento sobre StockTwits en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa. En cuanto a contexto, el modelo base soporta 512 tokens mientras que este se entrenó con 128, lo que limita su uso a textos cortos.

## Limitaciones y advertencias

- La clase neutra se aprendió exclusivamente de noticias (Financial PhraseBank), porque StockTwits no tiene etiquetas neutras; esto puede sesgar las predicciones neutras hacia el registro periodístico.
- El modelo se evaluó sobre publicaciones en inglés de StockTwits de un único periodo de seis meses (julio-diciembre 2025); su generalización a otros periodos, plataformas o jerga emergente no está validada.
- Solo soporta inglés; no hay capacidades multilingües.
- Ventana de contexto de 128 tokens: textos más largos se truncan, lo que puede perder información en publicaciones extensas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificar antes de desplegarlo en producción. El modelo base ProsusAI/finbert tiene sus propias condiciones que podrían heredarse.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o con jerga no vista en entrenamiento.
- Es un modelo de investigación (tesis de grado), no asesoramiento financiero; no debe usarse como única señal para decisiones de inversión.
- El dataset de StockTwits se submuestreó desde 160.873 publicaciones, pero no se detalla el criterio de etiquetado ni la calidad de las anotaciones originales de la plataforma.
- Requiere preprocesado específico (eliminar cashtags, @menciones y URLs, conservar emojis) para obtener el rendimiento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/abynysf/finbert-stocktwits-sentiment
- Modelo base: https://huggingface.co/ProsusAI/finbert
- Dataset Financial PhraseBank: https://huggingface.co/datasets/takala/financial_phrasebank
- Tesis (repositorio UGM, en indonesio): https://etd.repository.ugm.ac.id/penelitian/detail/278443
- Código del dashboard: https://github.com/abynysf/ta_code
