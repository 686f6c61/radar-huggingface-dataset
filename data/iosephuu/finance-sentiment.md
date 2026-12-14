# iosephuu/finance-sentiment

## Resumen

`iosephuu/finance-sentiment` es un clasificador de sentimiento financiero de tres clases (`bearish`, `bullish`, `neutral`) obtenido mediante fine-tuning de `FacebookAI/roberta-large`. Lo publica el usuario iosephuu en Hugging Face como parte del proyecto `finance-mlops`, y su objetivo es etiquetar titulares y frases de noticias financieras en ingles segun su polaridad de mercado.

El modelo parte de la arquitectura RoBERTa-large (transformer encoder-only con 355.362.819 parametros) y se ha ajustado sobre el dataset Financial PhraseBank, con una division estricta para evitar fugas de datos: el conjunto `Sentences_AllAgree.txt` (2264 frases) se reserva integramente para evaluacion. El autor declara metricas muy altas en ese conjunto (Macro F1 de 0,9825 y accuracy de 0,985), aunque marcadas como no verificadas en el model-index.

Es relevante porque cubre una tarea concreta y muy demandada en pipelines de analisis de noticias y senales de mercado, con un modelo pequeno (1,4 GB en el repositorio), licencia MIT y uso directo mediante la pipeline `text-classification` de Transformers. No obstante, su alcance es limitado: solo ingles, contexto de 128 tokens y una unica tarea de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-large (transformer encoder-only) |
| Parametros totales | 355.362.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/roberta-large` (commit `722cf37b1afa9454edce342e7895e588b6ff1d59`), un transformer encoder-only con 24 capas y atencion bidireccional, adaptado a una cabeza de clasificacion de tres clases. La longitud maxima de secuencia es de 128 tokens, con padding dinamico por lotes.

El entrenamiento se realizo sobre Financial PhraseBank con una particion sin fugas: se entreno con `Sentences_66Agree \ Sentences_AllAgree` (1773 filas) y se uso una validacion estratificada extraida de `Sentences_75Agree \ Sentences_AllAgree` (179 filas), dejando `Sentences_AllAgree.txt` (2264 frases) exclusivamente para evaluacion. Se empleo el optimizador AdamW con `lr=1e-05`, `weight_decay=0.01`, planificador coseno, `warmup_ratio=0.15` y `max_grad_norm=1.0`; la perdida fue entropia cruzada con `label_smoothing=0.05`. El entrenamiento uso batch size 16, hasta 6 epocas y precision bf16, seleccionando el mejor checkpoint por macro-F1 de validacion. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de texto en tres clases: `bearish`, `bullish` y `neutral`.
- Analisis de sentimiento sobre titulares y frases de noticias financieras en ingles.
- Salida compatible con la pipeline `text-classification` de Hugging Face Transformers (`top_k=None` para obtener las tres probabilidades).
- No soporta generacion de texto, razonamiento generativo ni matematicas.
- No dispone de tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No incluye modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Clasificacion de titulares de noticias financieras en tiempo real: el modelo puede etiquetar cada titular como bajista, alcista o neutral en una pipeline de ingestion de noticias, con latencia baja gracias a sus 355 millones de parametros y a una ventana de 128 tokens suficiente para titulares.
- Senales de sentimiento para estrategias cuantitativas: agregar las predicciones por ticker y ventana temporal para construir un indice de sentimiento que alimente modelos de trading o alertas.
- Monitorizacion de riesgo reputacional y de mercado: procesar comunicados y notas de prensa de empresas cotizadas y detectar cambios de tono que requieran revision humana.
- Enriquecimiento de bases de datos de noticias: etiquetar retroactivamente articulos historicos para entrenar o validar otros modelos o para construir dashboards de analitica.
- Filtrado previo en pipelines de analisis mas complejos: usar el clasificador como primera etapa para descartar noticias neutrales y reservar modelos generativos mas costosos para las alcistas y bajistas.
- Analisis de sentimiento en foros y redes sociales financieras: aplicar el modelo a mensajes cortos en ingles (por debajo de 128 tokens) para medir el animo del mercado en torno a un activo.
- Evaluacion comparativa de modelos de sentimiento financiero: servir como referencia rapida en experimentos internos gracias a su licencia MIT y a su integracion directa con Transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en Financial PhraseBank `AllAgree` (n=2264). Todas las metricas figuran como no verificadas en el model-index.

| Metrica | Valor |
|---|---|
| Macro F1 | 0,9825 |
| Accuracy | 0,9850 |
| Bearish F1 | 0,9787 |
| Bullish F1 | 0,9809 |
| Neutral F1 | 0,9881 |

Desglose por clase declarado en la model card:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| bearish | 0,974 | 0,983 | 0,979 | 303 |
| bullish | 0,971 | 0,991 | 0,981 | 570 |
| neutral | 0,993 | 0,983 | 0,988 | 1391 |
| accuracy | - | - | 0,985 | 2264 |
| macro avg | 0,979 | 0,986 | 0,983 | 2264 |
| weighted avg | 0,985 | 0,985 | 0,985 | 2264 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,4 GB solo para pesos, mas overhead de activaciones y runtime; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,7-1 GB para pesos, con un total de 1,5-2 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 y tambien en CPU para cargas por lotes pequenas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: pipeline de Hugging Face Transformers, vLLM (soporte limitado para modelos encoder-only), TGI, ONNX Runtime y TorchScript; llama.cpp y Ollama no aplican de forma nativa porque no es un modelo generativo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la secuencia de 128 tokens, se espera inferencia en milisegundos por frase en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iosephuu/finance-sentiment | 355 M | 128 tokens | Clasificacion de sentimiento financiero (3 clases) | MIT | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M | 512 tokens | Clasificacion de sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| FinBERT (yiyanghkust/finbert-tone) | ~110 M | 512 tokens | Clasificacion de sentimiento financiero (3 clases) | no disponible | Hugging Face |
| FacebookAI/roberta-large (base) | 355 M | 512 tokens | Modelo base sin fine-tuning especifico | MIT | Hugging Face |

El modelo de iosephuu parte de una base mas grande (roberta-large) que los FinBERT clasicos basados en BERT-base, pero limita la longitud de secuencia a 128 tokens y declara metricas muy altas en AllAgree sin verificacion independiente. No se dispone de comparativas directas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre Financial PhraseBank, hereda los sesgos de ese corpus (noticias en ingles, principalmente de empresas europeas y estadounidenses).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en frases ambiguas, ironicas o fuera del dominio financiero.
- Limitaciones de contexto: ventana maxima de 128 tokens; frases o parrafos mas largos se truncan, lo que puede degradar la prediccion.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: MIT, lo que permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- Caveats para produccion: las metricas declaradas (Macro F1 0,9825, accuracy 0,985) no estan verificadas por terceros y provienen de un unico conjunto de evaluacion; conviene validar el modelo con datos propios antes de desplegarlo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El modelo no realiza generacion ni razonamiento; cualquier tarea que requiera explicaciones o cadenas de razonamiento debe combinarse con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iosephuu/finance-sentiment
- Modelo base: https://huggingface.co/FacebookAI/roberta-large
- Dataset Financial PhraseBank (referencia): https://huggingface.co/datasets/takala/financial_phrasebank
