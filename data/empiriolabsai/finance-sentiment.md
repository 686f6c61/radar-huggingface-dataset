# empiriolabsai/finance-sentiment

## Resumen

Finance Sentiment es un modelo de clasificación de sentimiento financiero multilingüe desarrollado por EmpirioLabs AI. Recibe una frase de contenido financiero (titular, línea de un informe, transcripción de una llamada de resultados o publicación de mercado) y la etiqueta como `positive`, `negative` o `neutral` desde el punto de vista del inversor. Está afinado a partir de `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe, y cuenta con 307,5 millones de parámetros.

Su relevancia práctica radica en tres puntos: cubre 15 idiomas (frente al casi exclusivo enfoque en inglés de los clasificadores financieros clásicos), emplea exactamente las mismas etiquetas que `ProsusAI/finbert` —por lo que es un reemplazo directo cambiando el identificador del modelo— y publica pesos ONNX en precisión completa e int8 que permiten inferencia en CPU y en el navegador vía transformers.js. La licencia Apache 2.0 elimina fricción para uso comercial.

El modelo está pensado para clasificación a nivel de frase o pasaje corto, no para analizar documentos completos ni para razonamiento multi-paso. Es una pieza de infraestructura para pipelines de monitorización de noticias, paneles de screening y enriquecimiento de datos financieros, no un asesor de inversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parámetros totales | 307.532.547 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | ONNX int8 (`model_quantized.onnx`, 369 MB) y precisión completa |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, tr, ru, zh, ja, ko, ar, hi (15) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js, ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-base` y afinado como clasificador de tres clases (`positive`, `negative`, `neutral`). ModernBERT incorpora mejoras sobre el BERT original como atención con rotación posicional (RoPE), alternancia de capas de atención local y global, y un preentrenamiento más eficiente, lo que permite manejar secuencias más largas con menor coste computacional que un encoder clásico. Al ser un encoder bidireccional, no genera texto: produce una distribución de probabilidad sobre las tres etiquetas para cada entrada.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). Sí indica que las puntuaciones en los 14 idiomas distintos del inglés provienen de frases financieras traducidas, lo que sugiere un proceso de aumento de datos mediante traducción. La evaluación se realizó el 20 de noviembre de 2026 por EmpirioLabs, con macro-F1 sobre las tres etiquetas como métrica principal.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (`positive`, `negative`, `neutral`) a nivel de frase o pasaje corto.
- Multilingüe real en 15 idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, turco, ruso, chino, japonés, coreano, árabe e hindi.
- Compatibilidad directa con el pipeline `text-classification` de `transformers`, sin código personalizado.
- Etiquetas idénticas a `ProsusAI/finbert`, lo que permite migrar cambiando solo el identificador del modelo.
- Inferencia en navegador y edge mediante ONNX y transformers.js, con variante int8 de 369 MB.
- Compatible con Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso (es un clasificador, no un modelo generativo).

## Casos de uso

- Monitorización de titulares en tiempo real: clasificar flujos de noticias financieras en varios idiomas y agregar el sentimiento por activo o sector; el soporte multilingüe permite un único pipeline para prensa en 15 lenguas.
- Paneles de screening cuantitativo: enriquecer datasets de precios con una señal de sentimiento por noticia para análisis de correlación o factor investing, aprovechando la licencia Apache 2.0 para uso comercial.
- Análisis de transcripciones de llamadas de resultados: dividir la transcripción en frases y clasificar cada una para medir el tono de la dirección frente a las preguntas de analistas.
- Procesamiento de redes sociales y foros de inversión: clasificar publicaciones de mercado (el modelo obtiene 0,852 de macro-F1 en tweets financieros, muy por encima de los comparadores), útil para detectar cambios de ánimo en comunidades.
- Clasificación en el navegador sin backend: integrar la variante ONNX int8 con transformers.js en una extensión o web para etiquetar noticias en el cliente, sin enviar datos a un servidor.
- Migración desde FinBERT: sustituir `ProsusAI/finbert` por este modelo en un pipeline existente sin cambiar el código de post-procesado, ganando cobertura multilingüe y despliegue en CPU.
- Enriquecimiento de bases de datos de research: etiquetar automáticamente archivos históricos de comunicados y filings frase a frase para construir índices de sentimiento por empresa y periodo.

## Benchmarks y rendimiento

Resultados publicados por EmpirioLabs (macro-F1 sobre tres etiquetas, medidos el 20-11-2026; todos los modelos respondieron a los mismos ítems):

| Conjunto de prueba | Finance Sentiment | mrm8488 financial-news | soleimanian financial-roberta-large |
|---|---:|---:|---:|
| Financial PhraseBank, todos los anotadores de acuerdo (2.264) | 0,948 | **0,996** | 0,912 |
| Financial PhraseBank, mayoría de acuerdo (4.846) | 0,812 | **0,841** | 0,787 |
| Tweets financieros, validación twitter-financial-news (2.388) | **0,852** | 0,706 | 0,645 |
| 14 idiomas distintos del inglés, 399 frases cada uno | **0,893** | 0,177 | 0,402 |

Rendimiento por idioma (macro-F1, 399 frases financieras traducidas por idioma):

| de | fr | es | it | pt | nl | pl | tr | ru | zh | ja | ko | ar | hi |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,885 | 0,898 | 0,880 | 0,918 | 0,902 | 0,877 | 0,913 | 0,891 | 0,900 | 0,928 | 0,901 | 0,881 | 0,851 | 0,882 |

El archivo ONNX int8 queda dentro de 0,005 de la precisión completa en todos los conjuntos anteriores. Cabe señalar que los dos modelos de comparación se entrenaron con Financial PhraseBank, por lo que sus puntuaciones en ese conjunto son en dominio y no directamente comparables.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo está diseñado para ejecutarse en CPU, según la model card.
- VRAM estimada: no disponible de forma explícita; con 307,5 millones de parámetros, la precisión completa en FP32 ronda los 1,2 GB y la variante ONNX int8 ocupa 369 MB en disco.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer (RTX 3060 en adelante) puede servirlo con holgura, y también CPU.
- Cabe en GPU consumer: sí, con amplio margen, e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime, transformers.js (navegador y Node.js), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Macro-F1 (tweets) | Macro-F1 (14 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Finance Sentiment (EmpirioLabs) | 307,5 M | 15 | no disponible | 0,852 | 0,893 | Apache 2.0 | HF, ONNX, transformers.js |
| mrm8488 financial-news (DistilRoBERTa) | no disponible | inglés | no disponible | 0,706 | 0,177 | no disponible | HF |
| soleimanian financial-roberta-large | no disponible | inglés | no disponible | 0,645 | 0,402 | no disponible | HF |
| ProsusAI/finbert | no disponible | inglés | no disponible | no disponible | no disponible | no disponible | HF |

Finance Sentiment destaca en texto tipo red social y en cobertura multilingüe, mientras que mrm8488 mantiene ventaja en Financial PhraseBank (conjunto en el que fue entrenado). FinBERT se incluye como referencia por compartir esquema de etiquetas, aunque no se han publicado sus cifras en esta información.

## Limitaciones y advertencias

- Solo clasifica a nivel de frase: no pondera un informe completo ni capta sarcasmo, rumores o razonamiento multi-paso; es necesario dividir documentos largos en frases antes de clasificar.
- En texto corto tipo publicación tiende a etiquetar como `neutral` anuncios rutinarios (acuerdos, lanzamientos, dividendos), lo que puede infraestimar señales positivas.
- Las puntuaciones en idiomas distintos del inglés provienen de frases traducidas; el texto nativo en esos idiomas puede obtener resultados inferiores.
- Los idiomas fuera de los 15 listados no están evaluados.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto libre), pero sí existe riesgo de clasificación errónea en dominios alejados del financiero.
- No es asesoramiento financiero: la model card recomienda mantener una persona en el bucle antes de cualquier decisión de trading o crédito.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar los términos del modelo base `jhu-clsp/mmBERT-base`.
- No se han publicado detalles sobre sesgos demográficos o geográficos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/finance-sentiment
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Demo en el navegador (clasificadores de voz y texto): https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers
- Modelo de comparación mrm8488: https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis
- Modelo de comparación soleimanian: https://huggingface.co/soleimanian/financial-roberta-large-sentiment
