# Helsinki-NLP/opus-mt-bi-es

## Resumen

opus-mt-bi-es es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Traduce del idioma bi (bislama, lengua criolla de Vanuatu) al espanol.

Forma parte de la coleccion OPUS-MT, un conjunto de modelos de traduccion entrenados sobre el corpus paralelo OPUS y publicados con licencia Apache 2.0. El modelo emplea una arquitectura transformer-align con preprocesamiento de normalizacion y tokenizacion SentencePiece, y se distribuye en formato compatible con la libreria transformers de Hugging Face y con PyTorch/TensorFlow.

Su relevancia es practica: cubre un par de idiomas de bajos recursos (bislama-espanol) para el que existen muy pocos recursos de traduccion automatica disponibles, y lo hace con un modelo ligero (repo de 0,9 GB) y licencia permisiva que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (transformer-align, MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bi (bislama) como origen, es (espanol) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch/TensorFlow (compatible con transformers); pesos originales en opus-2020-01-20.zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT de transformer-align, un transformer seq2seq encoder-decoder disenado para traduccion automatica. El preprocesamiento combina normalizacion de texto y tokenizacion SentencePiece. El entrenamiento se realizo sobre el corpus paralelo OPUS, en concreto el conjunto JW300 para el par bi-es, con pesos originales publicados el 20 de enero de 2020.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo se enmarca en el trabajo "Democratizing neural machine translation with OPUS-MT" (Tiedemann et al., 2024), que documenta el proyecto global.

## Capacidades

- Traduccion de texto de bislama a espanol.
- Generacion de texto seq2seq (pipeline text2text-generation).
- Compatible con la libreria transformers y con endpoints de Hugging Face (endpoints_compatible).
- Soporte de ejecucion en PyTorch y TensorFlow segun los tags del repositorio.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion y materiales comunitarios de Vanuatu al espanol: el modelo permite convertir textos en bislama a espanol para organismos internacionales o ONG que operan en la region.
- Localizacion de contenido web: integracion via pipeline de transformers para traducir paginas o articulos en bislama a espanol de forma automatizada.
- Investigacion en traduccion de bajos recursos: punto de partida o linea base para estudios sobre pares de idiomas con escasos datos paralelos.
- Procesamiento de corpus paralelos: generacion de traducciones de referencia para ampliar datasets bi-es.
- Sistemas de atencion ciudadana multilingue: traduccion de consultas o formularios en bislama a espanol para su posterior procesamiento.
- Pipelines de analisis documental: normalizacion de textos en bislama a espanol antes de aplicar tecnicas de NLP que no cubren ese idioma.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bi.es | 21,1 | 0,388 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El repositorio ocupa 0,9 GB, por lo que el modelo cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4090, etc.) y puede ejecutarse incluso en CPU con latencias mayores.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo, es inferior a 1 GB en precision completa.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), servidores de inferencia compatibles con MarianMT; no se documenta soporte especifico de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Par de idiomas | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bi-es | bi -> es | Transformer (MarianMT) | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT | multiples pares -> es | Transformer (MarianMT) | Apache 2.0 | Hugging Face |
| Modelos NLLB de Meta | multilingue | Transformer | CC-BY-NC (no comercial) | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con alternativas concretas para el par bi-es.

## Limitaciones y advertencias

- El BLEU de 21,1 sobre JW300.bi.es indica una calidad de traduccion moderada, propia de un par de bajos recursos; se recomienda revision humana en usos sensibles.
- Riesgo de alucinacion y errores de traduccion en textos fuera del dominio del corpus de entrenamiento.
- La longitud de contexto no esta documentada; los modelos MarianMT suelen tener ventanas limitadas, lo que puede truncar textos largos.
- El bislama es una lengua criolla de bajos recursos, por lo que la cobertura lexica y la fluidez pueden ser desiguales.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de calidad para produccion sin evaluacion previa.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bi-es
- README del modelo en OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bi-es/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bi-es/opus-2020-01-20.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-es/opus-2020-01-20.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-es/opus-2020-01-20.eval.txt
- Articulo de referencia: https://doi.org/10.1007/s10579-023-09704-w
