# hanaM-19/afri-mt5-gedeo-e3-morfessor-k4000-tokenizer

## Resumen

Este repositorio contiene una extensión de vocabulario exclusivamente de tokenizer para el idioma gedeo, construida sobre el tokenizer de `masakhane/afri-mt5-base`. No incluye pesos del modelo AfriMT5 ni constituye un modelo de traducción afinado: es un artefacto de tokenización que añade 4.000 entradas al vocabulario original, pasando de 250.100 a 254.100 tokens. Lo desarrolla el usuario hanaM-19 y se publica bajo licencia Academic Free License v3.0.

El problema que aborda es la baja fertilidad de los tokenizers multilingües genéricos sobre lenguas de bajos recursos con morfología compleja como el gedeo. Para ello, el autor entrena un candidato SentencePiece Unigram sobre un corpus monolingüe de gedeo previamente segmentado con Morfessor, y selecciona las 4.000 superficies candidatas mejor clasificadas que no estaban ya en el vocabulario base.

La relevancia es metodológica: documenta de forma reproducible una estrategia de extensión de vocabulario morfología-consciente (segmentación Morfessor, generación de candidatos SentencePiece, selección E3) con evaluación intrínseca de fronteras morfológicas. El autor advierte explícitamente de que no se ha demostrado mejora en calidad de traducción downstream y de que el checkpoint AfriMT5 requiere redimensionado de embeddings y fine-tuning antes de poder usar este tokenizer.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer SentencePiece Unigram sobre extensión AddedToken (no es un modelo neuronal) |
| Parametros totales | no disponible (repositorio solo de tokenizer, sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del checkpoint AfriMT5 base) |
| Tipos de cuantizacion | no aplica (artefacto de tokenización) |
| Idiomas soportados | gedeo (extensión); vocabulario base multilingüe africano de AfriMT5 |
| Licencia | AFL-3.0 (Academic Free License v3.0) |
| Formato de pesos | ficheros de tokenizer de Hugging Face (no hay safetensors ni GGUF) |

Datos adicionales del tokenizer: longitud original 250.100, entradas añadidas 4.000, longitud final 254.100, primer ID añadido 250.100. SentencePiece Unigram versión 0.2.3, vocabulario solicitado 24.000, cobertura de caracteres 1.0, normalización identidad, semilla 42. Modelo Morfessor: `gedeo_semi_ones_F001_seed42.bin`. Política de matching de tokens añadidos: `single_word=False`, `normalized=False`, `lstrip=False`, `rstrip=False`.

## Arquitectura y entrenamiento

El artefacto no es una red neuronal sino un tokenizer. La construcción parte del tokenizer de `masakhane/afri-mt5-base` y añade 4.000 tokens mediante el mecanismo `AddedToken` de Hugging Face en modo append-only, sin modificar ni reentrenar el modelo SentencePiece nativo de AfriMT5. Los candidatos se generan entrenando un SentencePiece Unigram (vocabulario solicitado 24.000, cobertura 1.0, normalización identidad, semilla 42) sobre un corpus monolingüe de gedeo segmentado previamente con un modelo Morfessor semi-supervisado existente.

La segmentación Morfessor cubrió 39.557 frases, 552.865 ocurrencias de palabra y 127.663 tipos superficiales únicos; 55.767 tipos (43,68%) se dividieron en múltiples segmentos y todas las reconstrucciones superficiales pasaron la verificación. El pool de candidatos resultante fue de 23.100 superficies únicas, de las cuales 2.102 ya estaban en el vocabulario base, quedando 20.998 elegibles. La selección tomó las 4.000 candidatas E3 mejor clasificadas. El marcador `▁` de SentencePiece se eliminó de la superficie literal del token y se conservó solo como metadato del candidato. Los tokens añadidos pueden coincidir dentro de palabras, por lo que su comportamiento no es idéntico a la segmentación nativa de SentencePiece.

## Capacidades

- Extensión de vocabulario para gedeo: añade 4.000 superficies morfológicamente motivadas al vocabulario de AfriMT5.
- Segmentación morfológica aproximada: los tokens añadidos permiten coincidencias intra-palabra según la política de matching configurada.
- Compatibilidad con la librería `transformers` y con `endpoints_compatible`.
- Integración con el ecosistema AfriMT5 tras redimensionar la matriz de embeddings de entrada y, si procede, la proyección de salida.
- No incluye capacidades de generación, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un tokenizer, no un modelo.
- No se documentan capacidades multilingües propias más allá del vocabulario base heredado de AfriMT5.

## Casos de uso

- Investigación en tokenización de lenguas de bajos recursos: sirve como artefacto reproducible para estudiar el efecto de extensiones de vocabulario morfología-conscientes sobre la fertilidad en gedeo, con manifiestos y sumas de verificación incluidos.
- Adaptación de AfriMT5 a gedeo: punto de partida para experimentos de fine-tuning de traducción tras redimensionar embeddings e inicializar las 4.000 filas añadidas de forma deliberada.
- Análisis de fertilidad y compresión: permite medir piezas por palabra (fertilidad reportada de 2,6663 en el corpus de entrenamiento) y comparar con el tokenizer base en corpus propios.
- Evaluación de fronteras morfológicas: útil para reproducir métricas de F1 de frontera (micro-F1 0,2082, macro-F1 0,3491 en test) y comparar estrategias de selección de vocabulario.
- Pipeline de preprocesado para NLP de gedeo: puede integrarse en flujos de tokenización previos a tareas downstream (POS, NER, traducción) siempre que el modelo asociado se adapte.
- Estudio de metodologías Morfessor + SentencePiece: referencia práctica para replicar la cadena de segmentación semi-supervisada, generación de candidatos y selección top-K en otras lenguas africanas.
- Auditoría de compatibilidad de checkpoints: los ficheros de manifiesto y checksums permiten verificar dimensiones de embeddings y evitar desajustes de `vocab_size` en producción.

## Benchmarks y rendimiento

Evaluación intrínseca de tokenizer publicada por el autor (no son benchmarks de modelo):

| Metrica | Desarrollo | Test held-out |
|---|---|---|
| Micro-F1 de frontera | 0,1684 | 0,2082 |
| Macro-F1 de frontera | 0,2997 | 0,3491 |
| Precisión exacta de segmentación primaria | no disponible | 0,2347 |
| Fertilidad (piezas por ocurrencia de palabra, corpus de entrenamiento) | 2,6663 | no disponible |

Notas: la medida de alineamiento de fronteras se basa en offsets de caracteres del fast tokenizer, excluye offsets del marcador `▁` aislado y no es la métrica oficial MorphScore. El conjunto de test contenía 98 tipos de palabra. No se han publicado resultados de benchmarks downstream (traducción, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el tokenizer: insignificante (artefacto de tokenización, no requiere GPU).
- VRAM para uso downstream: depende del checkpoint AfriMT5 que se adapte; no disponible en este repositorio.
- GPU recomendadas: no aplica al tokenizer; para el modelo base AfriMT5, no disponible en la información proporcionada.
- Cabe en GPU de consumo: el tokenizer sí; el modelo adaptado depende del checkpoint y de la cuantización elegida.
- Opciones de despliegue: carga mediante `transformers` (AutoTokenizer); el modelo adaptado podría servirse con vLLM, TGI o llama.cpp si se convierte, pero no se documenta en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Base | Tokens añadidos | Vocabulario final | Licencia | Evaluación |
|---|---|---|---|---|---|
| afri-mt5-gedeo-e3-morfessor-k4000-tokenizer | afri-mt5-base | 4.000 | 254.100 | AFL-3.0 | Intrínseca (F1 de frontera, fertilidad) |
| Tokenizer original afri-mt5-base | SentencePiece nativo | 0 | 250.100 | AFL-3.0 | No documentada aquí |
| Otros tokenizers Morfessor para lenguas africanas | Variable | Variable | Variable | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento downstream frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no traduce y no tiene pesos; cualquier uso requiere un checkpoint AfriMT5 adaptado.
- Advertencia de compatibilidad: el primer ID añadido es 250.100, mientras que la configuración pública de AfriMT5 ha reportado `vocab_size=250112`; hay que verificar las filas reales de embeddings de entrada y salida del checkpoint concreto y redimensionar antes de entrenar.
- Las 4.000 filas añadidas requieren una estrategia de inicialización explícita y fine-tuning posterior; no se asume compatibilidad inmediata.
- Los tokens añadidos pueden coincidir dentro de palabras y su comportamiento no equivale a la segmentación nativa de SentencePiece.
- Dependencia de datos de desarrollo: el modelo Morfessor semi-supervisado usó anotaciones de entrenamiento y desarrollo (opción `-D`) para ajustar pesos de corpus; las anotaciones de test no se usaron en entrenamiento, generación de candidatos, selección ni configuración.
- Las métricas de fertilidad y utilización de tokens añadidos son estadísticas del corpus de entrenamiento, no estimaciones independientes en held-out.
- Algunas formas superficiales del test pueden aparecer también en el corpus monolingüe sin etiquetar; los resultados representan etiquetas morfológicas held-out, no necesariamente formas superficiales no vistas.
- La medida de frontera no es MorphScore oficial; la comparación con otros trabajos debe hacerse con cautela.
- No se ha demostrado mejora en calidad de traducción downstream; cualquier afirmación de este tipo requiere adaptación controlada y evaluación de traducción.
- Sesgos y riesgo de alucinación: no aplica al tokenizer; para el modelo base, no disponible en la información proporcionada.
- Licencia AFL-3.0: revisar la licencia upstream y las licencias del corpus gedeo y de los recursos de anotación antes de redistribuir; mantener atribución a los autores de AfriMT5.
- El corpus monolingüe completo, el corpus segmentado, el binario Morfessor y los ficheros de anotación gold no se incluyen en el repositorio, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/hanaM-19/afri-mt5-gedeo-e3-morfessor-k4000-tokenizer
- Modelo base: https://huggingface.co/masakhane/afri-mt5-base
- Ficheros del repositorio: `new_token_id_mapping.csv`, `vocabulary_selection_manifest.csv`, `experiment_manifest.json`, `evaluation_summary.json`, `provenance/`, `SHA256SUMS.json`
