# hanaM-19/afri-mt5-gedeo-e2-k1000-tokenizer

## Resumen

Este repositorio contiene exclusivamente los ficheros de un tokenizer para gedeo (idioma cushítico de Etiopía, también llamado deresa), construido como extensión de vocabulario sobre el tokenizer de `masakhane/afri-mt5-base`. No incluye pesos de modelo ni un sistema de traducción entrenado: es un artefacto de investigación que documenta una condición experimental concreta, denominada `E2_hybrid_K1000`. El tokenizer base tiene 250.100 entradas y se le añaden 1.000 tokens, alcanzando 251.100.

La relevancia del artefacto es metodológica: muestra cómo abordar la extensión de vocabulario para lenguas de bajos recursos combinando candidatos anotados por expertos con candidatos generados por Unigram, y detalla los problemas de alineación entre el tamaño del vocabulario del tokenizer y las matrices de embeddings del checkpoint subyacente. El repositorio publica además los manifiestos de selección y el mapeo de identificadores de los tokens añadidos, lo que permite reproducir el proceso.

El modelo se distribuye bajo licencia Academic Free License v3.0 (AFL-3.0), la misma del modelo base, y está pensado para integrarse en un pipeline de fine-tuning de traducción automática tras redimensionar e inicializar los embeddings correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer SentencePiece Unigram (base) con extensión AddedToken de Hugging Face; no incluye pesos de modelo |
| Parametros totales | no disponible (el repositorio no contiene pesos; el modelo base AfriMT5 es un encoder-decoder tipo mT5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto de tokenizer, sin pesos que cuantizar) |
| Idiomas soportados | gedeo (objetivo de la extensión); el tokenizer base AfriMT5 cubre lenguas africanas, sin listado explícito en la información disponible |
| Licencia | AFL-3.0 (Academic Free License v3.0) |
| Formato de pesos | no aplica; ficheros de tokenizer de Hugging Face (tokenizer.json, tokenizer_config.json, etc.) más CSV/JSON de manifiesto |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario de `masakhane/afri-mt5-base`, un modelo mT5 adaptado a lenguas africanas, con 250.100 entradas. Sobre esa base se añaden 1.000 tokens mediante el mecanismo AddedToken de Hugging Face, en una política de coincidencia literal con `single_word=False` y `normalized=False`. Los candidatos provienen de una fuente híbrida: unidades multisegmento de gedeo anotadas por expertos, priorizadas, seguidas de candidatos generados por Unigram. El marcador de inicio de palabra de SentencePiece (`▁`) se elimina de las cadenas de los tokens añadidos, de modo que estos no conservan el comportamiento sensible al contexto nativo de SentencePiece.

Se trata de una extensión puramente aditiva (append-only), no de un reentrenamiento del modelo Unigram. La model card advierte de que los tokens añadidos pueden coincidir en el interior de palabras, lo que puede diferir de la segmentación original. El artefacto se copió directamente del directorio `E2_hybrid_K1000/tokenizer` del experimento de evaluación de desarrollo, sin reconstrucción durante el empaquetado, y se verificaron los mapeos token-a-ID originales y los nuevos identificadores.

## Capacidades

- Tokenización de texto en gedeo con un vocabulario extendido de 1.000 entradas específicas.
- Segmentación basada en el vocabulario Unigram de AfriMT5 para el resto del texto.
- Coincidencia literal de los tokens añadidos, sin normalización y permitiendo coincidencia intra-palabra.
- Carga directa mediante `AutoTokenizer` con `use_fast=True`.
- Trazabilidad de la selección de vocabulario mediante `new_token_id_mapping.csv`, `vocabulary_selection_manifest.csv` y `experiment_manifest.json`.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales: es un tokenizer, no un modelo.

## Casos de uso

- Investigación en tokenización de lenguas de bajos recursos: sirve como artefacto reproducible para comparar estrategias de extensión de vocabulario (híbrida experta + Unigram frente a alternativas puramente estadísticas) en gedeo.
- Preprocesado para fine-tuning de traducción automática: el tokenizer se integra en un pipeline de entrenamiento de AfriMT5 tras redimensionar los embeddings de entrada y salida a 251.100 filas e inicializar las nuevas filas.
- Experimentos de evaluación intrínseca de tokenizers: permite medir métricas como fertilidad o cobertura de vocabulario sobre corpus de gedeo antes de abordar el coste del entrenamiento completo.
- Reproducción de resultados académicos: los manifiestos y el mapeo de IDs permiten replicar exactamente la condición `E2_hybrid_K1000` en un estudio comparativo.
- Análisis de alineación tokenizer-checkpoint: útil para estudiar los desajustes entre `vocab_size=250112` del checkpoint y los 250.100/251.100 del tokenizer, y definir estrategias de inicialización de embeddings.
- Construcción de corpus anotados: la lista de unidades expertas seleccionadas puede reutilizarse para anotación lingüística o para ampliar léxicos de gedeo en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el tokenizer ha pasado una evaluación intrínseca a nivel de tokenizer, sin cifras publicadas, y que el rendimiento en traducción debe medirse por separado tras adaptar los embeddings y hacer fine-tuning.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizer; el consumo depende del modelo AfriMT5 con el que se combine (no disponible en la información proporcionada).
- GPU recomendadas: no disponible para el tokenizer; para el modelo base AfriMT5 dependerá del tamaño final del checkpoint tras el redimensionado de embeddings.
- Compatibilidad con GPU de consumo: el tokenizer en sí se ejecuta en CPU sin requisitos relevantes.
- Opciones de despliegue: carga mediante la librería `transformers` (`AutoTokenizer`); compatible con endpoints de Hugging Face según las etiquetas del repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afri-mt5-gedeo-e2-k1000-tokenizer | Tokenizer extendido (AddedToken) | 251.100 | Gedeo (objetivo) | AFL-3.0 | Hugging Face |
| masakhane/afri-mt5-base | Modelo completo + tokenizer | 250.100 (tokenizer) / 250.112 (config) | Lenguas africanas | AFL-3.0 | Hugging Face |
| Tokenizers nativos de mT5 | Tokenizer SentencePiece | 250.100 | Multilingüe (101 idiomas) | Apache 2.0 (mT5 original) | Hugging Face |

La comparación con otros tokenizers específicos de gedeo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: no es un sistema de traducción utilizable por sí solo.
- Los embeddings del checkpoint AfriMT5 deben redimensionarse e inicializarse explícitamente para `len(tokenizer) == 251100`; ignorar este paso produce desalineación de IDs y fallos en la inferencia.
- Existe una discrepancia documentada entre `vocab_size=250112` del checkpoint y las 250.100 entradas del tokenizer base; es necesario inspeccionar las matrices de embeddings antes de redimensionar.
- Los tokens añadidos pueden coincidir dentro de palabras (`single_word=False`), lo que puede generar segmentaciones distintas a las de SentencePiece nativo.
- Al eliminar el marcador `▁`, los tokens añadidos pierden el comportamiento sensible al contexto de inicio de palabra de SentencePiece.
- No se ha medido el rendimiento en traducción downstream; la evaluación intrínseca del tokenizer no garantiza mejoras en la tarea final.
- La licencia AFL-3.0 exige atribución y revisión de los términos upstream antes de redistribuir o publicar; conviene verificar las obligaciones para uso comercial.
- Riesgo de sesgos y alucinaciones: no aplica directamente al tokenizer, pero el modelo AfriMT5 subyacente puede heredar sesgos de sus datos de entrenamiento, no documentados aquí.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanaM-19/afri-mt5-gedeo-e2-k1000-tokenizer
- Modelo base AfriMT5: https://huggingface.co/masakhane/afri-mt5-base
