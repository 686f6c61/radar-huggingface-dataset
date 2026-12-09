# ExclusiveMoviesOfficial/xlm-roberta-base

## Resumen

XLM-RoBERTa base es un modelo de representación lingüística multilingüe desarrollado originalmente por el equipo de Facebook AI Research (FAIR) y descrito en el artículo "Unsupervised Cross-lingual Representation Learning at Scale" (Conneau et al., 2019). Se trata de un transformer encoder bidireccional basado en la arquitectura RoBERTa, preentrenado con el objetivo de modelado de lenguaje enmascarado (MLM) sobre 2,5 TB de datos de CommonCrawl filtrados que cubren 100 idiomas. Con 278.885.778 parámetros, produce representaciones contextuales de alta calidad que se emplean como base para ajuste fino en tareas de comprensión del lenguaje.

El repositorio aquí documentado, `ExclusiveMoviesOfficial/xlm-roberta-base`, es una republicación de los pesos originales de `FacebookAI/xlm-roberta-base` en la revisión `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`, realizada por EXCLUSIVE MOVIES LTD. Según la propia model card, los ficheros compartidos con el origen son idénticos byte a byte (verificados por sha256), y no se ha entrenado, ajustado ni evaluado nada por parte de esta organización. Es relevante como espejo de referencia, pero el modelo canónico y mantenido sigue siendo el del repositorio de FacebookAI.

No es un modelo generativo: no produce texto libre ni mantiene conversaciones. Su valor reside en la extracción de características y en servir de punto de partida para clasificación de secuencias, etiquetado de tokens, question answering extractivo y búsqueda semántica multilingüe, especialmente cuando se necesita cubrir decenas de idiomas con un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (RoBERTa, tipo BERT) |
| Parametros totales | 278.885.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (posición máxima de la arquitectura; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en fp32; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | 100 idiomas, incluidos es, en, de, fr, it, pt, nl, ru, ar, zh, ja, ko, hi, entre otros |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX, ONNX |

## Arquitectura y entrenamiento

XLM-RoBERTa base replica la arquitectura RoBERTa: 12 capas de transformer encoder, 12 cabezas de atención, dimensión oculta de 768 y vocabulario SentencePiece de 250.002 tokens. El preentrenamiento emplea únicamente modelado de lenguaje enmascarado (MLM), enmascarando el 15 % de los tokens de entrada, lo que permite aprender representaciones bidireccionales del contexto. No hay decodificación autorregresiva, ni RLHF, ni DPO: es un modelo puramente de representación.

Los datos de entrenamiento consisten en 2,5 TB de CommonCrawl filtrado en 100 idiomas, con un muestreo equilibrado por idioma y una tokenización SentencePiece entrenada sobre el corpus multilingüe. La innovación principal del trabajo original fue demostrar que el preentrenamiento multilingüe a gran escala supera a los modelos monolingües en muchos idiomas de bajos recursos y reduce la brecha con los modelos ingleses, además de mostrar transferencia cross-lingual efectiva en tareas downstream. La model card no detalla hiperparámetros de entrenamiento, número exacto de tokens vistos ni composición fina del dataset más allá de la cifra de 2,5 TB.

## Capacidades

- Extracción de representaciones contextuales multilingües (embeddings por token y por secuencia).
- Modelado de lenguaje enmascarado (fill-mask) para predicción de tokens ocultos.
- Clasificación de secuencias (sentimiento, tópico, intención, detección de toxicidad) tras ajuste fino.
- Etiquetado de tokens (NER, POS, chunking) tras ajuste fino.
- Question answering extractivo (SQuAD-style) tras ajuste fino.
- Búsqueda semántica y similitud entre frases mediante pooling de embeddings.
- Transferencia cross-lingual: ajuste en un idioma y aplicación a otros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de modo thinking, visión, audio ni otras modalidades.

## Casos de uso

- Clasificación multilingüe de tickets de soporte: se ajusta una cabeza de clasificación sobre los embeddings del encoder para asignar categoría y prioridad a tickets en decenas de idiomas con un único modelo, evitando mantener un clasificador por idioma.
- Detección de toxicidad y moderación de contenido: ajuste fino sobre el encoder para clasificar comentarios en múltiples idiomas, aprovechando la representación compartida entre lenguas para cubrir idiomas con pocos datos etiquetados.
- Extracción de entidades nombradas en documentos multilingües: etiquetado de tokens sobre contratos, facturas o noticias en varios idiomas, con la ventaja de que el modelo ya ha visto vocabulario y morfología de 100 lenguas.
- Búsqueda semántica y recuperación de documentos: generación de embeddings de frases (mediante mean pooling o CLS) para indexar y recuperar pasajes en un corpus multilingüe, con similitud coseno como métrica.
- Question answering extractivo sobre bases documentales: ajuste fino estilo SQuAD para localizar la respuesta dentro de un pasaje, útil en asistentes de documentación técnica o legal multilingüe.
- Análisis de sentimiento en redes sociales y reseñas: clasificación de polaridad en múltiples idiomas con un solo modelo, reduciendo el coste de mantenimiento frente a soluciones monolingües.
- Detección de duplicados y near-duplicates: comparación de embeddings de frases para agrupar textos equivalentes entre idiomas o variantes dialectales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de evaluación propias; las cifras del artículo original (XNLI, XQuAD, MLQA, Tatoeba, etc.) corresponden al trabajo de Conneau et al. y no se reproducen aquí al no estar incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278,9 M parámetros × 4 bytes), más activaciones; en la práctica, 2-3 GB para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,6 GB para pesos; 1-2 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; A100, H100 o RTX 4090 para ajuste fino con lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores; también en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchScript, vLLM (soporte limitado para encoders), FastAPI + Transformers para servicios personalizados.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, la longitud de secuencia y el lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLM-RoBERTa base (este repo) | 278,9 M | 512 | 100 | MIT | Hugging Face (espejo) |
| XLM-RoBERTa large | 559,9 M | 512 | 100 | MIT | Hugging Face (FacebookAI) |
| mBERT (bert-base-multilingual) | 177,9 M | 512 | 104 | Apache 2.0 | Hugging Face (google-bert) |
| mDeBERTa-v3-base | 278,8 M | 512 | 100 | MIT | Hugging Face (microsoft) |

XLM-RoBERTa base ofrece un equilibrio entre tamaño y cobertura idiomática, con licencia MIT permisiva. Frente a mBERT, su preentrenamiento sobre más datos y con SentencePiece suele dar mejores resultados en idiomas de bajos recursos, aunque la comparación cuantitativa no está disponible en esta ficha. mDeBERTa-v3-base es una alternativa más reciente con mejoras en eficiencia de entrenamiento, pero no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para completar texto libre, chat ni razonamiento; la model card remite a GPT-2 para generación.
- Riesgo de sesgos: al entrenarse sobre CommonCrawl sin filtrado semántico, puede reproducir estereotipos y sesgos presentes en la web; requiere auditoría antes de uso en producción.
- Riesgo de alucinación en sentido estricto bajo (no genera texto), pero puede producir predicciones MLM plausibles y erróneas si se usa como oráculo de conocimiento.
- Cobertura idiomática desigual: los 100 idiomas no están representados con la misma cantidad de datos; el rendimiento en lenguas de bajos recursos es inferior.
- Longitud de contexto limitada a 512 tokens; documentos más largos requieren truncado o segmentación.
- Licencia MIT permite uso comercial, pero el repositorio es un espejo no mantenido por los autores originales; para producción conviene referenciar `FacebookAI/xlm-roberta-base` y verificar la integridad de los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa adopción y ausencia de validación comunitaria.
- No se han publicado evaluaciones propias por parte del publicador del espejo; las afirmaciones de rendimiento son las de los autores originales.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/ExclusiveMoviesOfficial/xlm-roberta-base
- Repositorio original: https://huggingface.co/FacebookAI/xlm-roberta-base
- Artículo: https://arxiv.org/abs/1911.02116
- Repositorio de código original: https://github.com/pytorch/fairseq/tree/master/examples/xlmr
- Búsqueda de modelos ajustados: https://huggingface.co/models?search=xlm-roberta
