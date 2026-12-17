# elizaos/pii-models-gguf

## Resumen

`elizaos/pii-models-gguf` es un repositorio de conversiones a formato GGUF de modelos ligeros de deteccion de informacion personal identificable (PII) y enrutamiento de texto, pensados para ejecucion local nativa dentro del runtime `elizaOS/llama.cpp` (ABI `libelizainference` v22/v23). No es un modelo generativo: agrupa clasificadores encoder-only de tipo BERT/ModernBERT que realizan extraccion de caracteristicas y etiquetado por token o clasificacion multietiqueta de secuencia.

El repositorio contiene dos familias: por un lado, cuatro cuantizaciones del modelo `Wismut/nym-pii-multilingual-small` (ModernBERT `ForTokenClassification` con 81 etiquetas BIO para NER de PII, licencia MIT); por otro, una cuantizacion del enrutador `pinialt/bert-tiny-pii-router` (BERT `ForSequenceClassification` con 4 puntuaciones sigmoideas: `REGEX`, `ADDRESS`, `NER`, `TEMPORAL`, licencia Apache-2.0). El total de parametros de pesos reportado por el Hub es de 11.171.588 y el repositorio ocupa aproximadamente 0,5 GB.

Su relevancia practica radica en que permite redactar o enmascarar PII en local, sin enviar texto a servicios externos, con modelos de entre 12 y 155 MB por fichero GGUF, adecuados para CPU, movil y GPU de consumo. La ficha se centra en el paquete tal como se distribuye; los datos de contexto, idiomas y benchmarks no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer: ModernBERT (`ForTokenClassification`, 81 etiquetas BIO) y BERT (`ForSequenceClassification`, 4 etiquetas sigmoideas) |
| Parametros totales | 11.171.588 (metadatos del Hub para el conjunto de pesos del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (embeddings) + F16 (cuerpo/cabeza); Q4_0 (embeddings) + Q8_0 (cuerpo/cabeza); Q8_0 (embeddings) + F16 (cuerpo/cabeza); Q8_0 completo; Q8_0 para el enrutador BERT |
| Idiomas soportados | No disponible (el nombre del modelo fuente indica "multilingual", sin lista explicita) |
| Licencia | MIT para los ficheros derivados de `Wismut/nym-pii-multilingual-small`; Apache-2.0 para `bert-tiny-pii-router-q8_0.gguf`; la licencia del repo en el Hub figura como no disponible |
| Formato de pesos | GGUF (llama.cpp), con tensores de cabeza de clasificacion (`cls.weight`/`cls.bias`, `pooler.dense`) y metadatos de etiquetas |

Tamano de cada fichero GGUF:

| Fichero | Cuantizacion | Tamano (bytes) |
|---|---|---:|
| `nym-pii-multilingual-small-q4_0-emb-f16-body.gguf` | Q4_0 emb + F16 cuerpo | 116.666.464 |
| `nym-pii-multilingual-small-q4_0-emb-q8_0-body.gguf` | Q4_0 emb + Q8_0 cuerpo | 87.745.152 |
| `nym-pii-multilingual-small-q8_0-emb-f16-body.gguf` | Q8_0 emb + F16 cuerpo | 154.836.832 |
| `nym-pii-multilingual-small-q8_0.gguf` | Q8_0 completo | 125.915.520 |
| `bert-tiny-pii-router-q8_0.gguf` | Q8_0 | 12.933.824 |

## Arquitectura y entrenamiento

Los modelos son encoder transformers de dos cabezas distintas. El detector principal es un ModernBERT configurado como `ForTokenClassification` con 81 etiquetas en esquema BIO, lo que implica clasificacion token a token para delimitar entidades de PII. El enrutador es un BERT diminuto con `ForSequenceClassification` y cuatro salidas sigmoideas independientes (`REGEX`, `ADDRESS`, `NER`, `TEMPORAL`), es decir, clasificacion multietiqueta a nivel de secuencia que decide que estrategia de deteccion aplicar a un texto.

Las conversiones GGUF preservan las cabezas de clasificacion y los metadatos de etiquetas (`modernbert.classifier.output_labels` y `bert.classifier.output_labels`) que el runtime `elizaOS/llama.cpp` necesita para la ABI v22/v23 (`eliza_inference_pii_*`). La estrategia de cuantizacion es mixta: se cuantizan los embeddings de forma agresiva (Q4_0 o Q8_0) mientras se mantiene el cuerpo y la cabeza en F16 o Q8_0, lo que reduce el uso de RAM sin degradar demasiado la precision de la clasificacion. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO; al tratarse de clasificadores encoder, estos procedimientos no aplican del mismo modo que en modelos generativos.

## Capacidades

- Deteccion de PII por token (NER) con 81 etiquetas BIO mediante el modelo ModernBERT.
- Clasificacion multietiqueta de secuencia para enrutamiento entre estrategias `REGEX`, `ADDRESS`, `NER` y `TEMPORAL`.
- Extraccion de caracteristicas (feature extraction) y etiquetado, no generacion de texto.
- Ejecucion local nativa en `elizaOS/llama.cpp` mediante la ABI `libelizainference` v22/v23 (`eliza-inference-host`).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte multilingue atribuido por el nombre del modelo fuente, sin lista de idiomas publicada.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: no es un modelo generativo.

## Casos de uso

- Redaccion de PII en pipelines de agentes conversacionales: antes de almacenar o reenviar un mensaje, se ejecuta el detector NER y se sustituyen nombres, direcciones o identificadores por marcadores, manteniendo el dato fuera de servicios externos.
- Enrutamiento previo de texto en una aplicacion de privacidad: el `bert-tiny-pii-router` decide si el texto contiene patrones que conviene tratar con regex, con NER o con deteccion temporal, evitando ejecutar el modelo pesado en todos los casos.
- Cumplimiento en entornos con requisitos de residencia de datos: al ejecutarse en local con ficheros de 12 a 155 MB, encaja en despliegues on-premise o en dispositivos donde no se permite salida a la nube.
- Ejecucion en movil o Android: la variante `q4_0-emb-q8_0-body` (87,7 MB) esta pensada explicitamente como opcion compacta para CPU y dispositivos moviles.
- Aceleracion en GPU de consumo con Metal: las variantes con cuerpo en F16 (116,7 MB y 154,8 MB) son la opcion recomendada por el autor para GPU/Metal con bajo consumo de RAM.
- Preprocesado de datasets para entrenamiento o analisis: el modelo puede etiquetar corpus y generar columnas de entidades PII para auditoria o anonimizacion posterior.
- Filtrado en tiempo real de registros de aplicacion: el enrutador BERT puede aplicarse a alto throughput por su tamano minimo antes de invocar el detector NER completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 13 MB (enrutador Q8_0) y 155 MB (variante Q8_0 emb + F16 cuerpo) por fichero; el modelo completo cabe holgadamente en memoria de cualquier GPU de consumo y en la mayoria de dispositivos moviles.
- GPU recomendadas: no se especifican; el autor menciona Metal/GPU como destino de las variantes con cuerpo F16 y CPU/Android/movil para las variantes Q8_0/Q4_0.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~0,2 GB de VRAM libre (RTX 4090, RTX 3060, integradas, etc.).
- Opciones de despliegue: `elizaOS/llama.cpp` (runtime nativo con ABI `libelizainference` v22/v23 y `eliza-inference-host`); al ser GGUF, es compatible con el ecosistema llama.cpp en general, aunque las cabezas de clasificacion y metadatos de etiquetas estan pensados para el runtime de elizaOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elizaos/pii-models-gguf` (este repo) | 11,17 M (total de pesos del repo) | No disponible | NER de PII + enrutamiento | MIT / Apache-2.0 segun fichero | GGUF en Hugging Face |
| `Wismut/nym-pii-multilingual-small` | No disponible | No disponible | NER de PII (ModernBERT, 81 BIO) | MIT | Hugging Face (modelo fuente) |
| `pinialt/bert-tiny-pii-router` | No disponible | No disponible | Enrutamiento multietiqueta (4 clases) | Apache-2.0 | Hugging Face (modelo fuente) |
| Otros detectores PII tipo Presidio/spaCy | No disponible | No disponible | NER de PII | Variable | Pipelines Python |

La comparativa se limita a los modelos fuente citados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo etiquetas; cualquier caso de uso que requiera redaccion debe combinarse con otro componente.
- No hay benchmarks publicados que permitan estimar precision, recall o F1 en deteccion de PII.
- La lista de idiomas no esta publicada; el nombre del modelo fuente sugiere multilingue, pero no se garantiza cobertura.
- La longitud de contexto no esta disponible, lo que impide planificar el troceado de documentos largos con datos fiables.
- La licencia del repositorio en el Hub figura como no disponible; las licencias MIT y Apache-2.0 se aplican a los ficheros derivados segun la model card, por lo que conviene verificar terminos antes de uso comercial.
- Las cuantizaciones Q4_0 en embeddings pueden degradar la precision de clasificacion en entidades raras; para produccion sensible se recomienda Q8_0 o F16.
- El repositorio esta orientado al runtime `elizaOS/llama.cpp`; usarlo fuera de ese ecosistema requiere cargar manualmente las cabezas de clasificacion y los metadatos de etiquetas.
- Riesgo de falsos positivos y negativos en PII: al no haber metricas publicadas, debe validarse con un conjunto propio antes de desplegar en cumplimiento normativo.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elizaos/pii-models-gguf
- Modelo fuente NER: https://huggingface.co/Wismut/nym-pii-multilingual-small
- Modelo fuente enrutador: https://huggingface.co/pinialt/bert-tiny-pii-router
- Runtime llama.cpp de elizaOS: https://github.com/elizaOS/llama.cpp
