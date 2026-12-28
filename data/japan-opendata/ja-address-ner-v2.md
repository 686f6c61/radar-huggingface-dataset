# japan-opendata/ja-address-ner-v2

## Resumen

`ja-address-ner-v2` es un modelo de reconocimiento de entidades con nombre (NER) especializado en direcciones japonesas, desarrollado por Japan Open Data Lab y publicado bajo el identificador `japan-opendata/ja-address-ner-v2`. Se construye como un ajuste fino de `tohoku-nlp/bert-base-japanese-v3` (arquitectura BERT base de 12 capas, 110.625.035 parámetros) para la tarea de etiquetado de tokens con 11 etiquetas BIO, orientada a extraer componentes de direcciones (prefectura, municipio, barrio, bloque, etc.) de texto libre en japonés.

Su relevancia radica en que combina la etapa de NER con un enlazador determinista de Stage-2 (`geo_norm_v2.py`, `linker_v2.py`) que resuelve los spans extraídos a códigos municipales JIS X 0401/0402 de cinco dígitos sin entrenamiento adicional. Incluye artefactos ONNX listos para inferencia con ONNX Runtime sin dependencia de PyTorch (`zero-pytorch`), lo que facilita el despliegue en entornos con restricciones de dependencias.

El modelo se publica con licencia Apache-2.0, soporta únicamente japonés y su pipeline en el Hub es `token-classification`. El repositorio ocupa 1,0 GB e incluye dos variantes ONNX: una de referencia en FP32 (422,19 MiB) y una de precisión mixta selectiva INT8/FP32 (134,72 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas) |
| Parametros totales | 110.625.035 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `max_len=256`) |
| Tipos de cuantizacion | FP32 (referencia) y precisión mixta selectiva INT8/FP32 (`model_selective_mp.onnx`) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_selective_mp.onnx`), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de `tohoku-nlp/bert-base-japanese-v3`, un transformer encoder BERT base de 12 capas con 110.625.035 parámetros, ajustado para etiquetado de tokens con 11 etiquetas BIO orientadas a componentes de direcciones japonesas. La tokenización emplea vocabulario WordPiece con preprocesamiento mediante `fugashi` y `unidic-lite` y normalización NFKC del texto de entrada.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; en su lugar documenta la evaluación sobre un conjunto held-out oficial de 5.000 documentos y sobre 100 registros reales de refugios de emergencia de la GSI (Geospatial Information Authority of Japan). Como innovación operativa, el modelo se distribuye en ONNX con precisión mixta selectiva (INT8/FP32) y con un enlazador determinista de Stage-2 que aplica reglas verificadas: numerales kanji bidireccionales del 1 al 99, eliminación de ruido de bloque y katakana final, tablas de micro-barrios direccionales de Kioto y 11 distritos, verificación explícita de prefijos `大字`/`小字` y división de concatenaciones prefectura-ciudad con rechazo de conflictos.

## Capacidades

- Extracción de entidades de dirección en japonés con 11 etiquetas BIO (NER de tokens).
- Resolución de spans a códigos municipales JIS X 0401/0402 mediante el enlazador determinista de Stage-2 (`linker_v2.AddressLinkerV2`).
- Normalización de numerales kanji del 1 al 99 en ambos sentidos.
- Eliminación de ruido final de bloque y katakana sin sangrado entre entidades.
- Manejo de micro-barrios direccionales de Kioto y tabla de 11 distritos.
- Verificación explícita de prefijos `大字`/`小字`.
- División de concatenaciones prefectura-ciudad con rechazo de conflictos.
- Abstención segura (`null`) ante municipios recién fusionados no registrados, nombres de lugar ambiguos sin prefectura o denominaciones coloquiales.
- Inferencia sin PyTorch mediante ONNX Runtime en CPU.
- Soporte exclusivo de japonés; no se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Enriquecimiento de bases de datos de direcciones: extraer componentes de direcciones de campos de texto libre y resolverlos a códigos JIS X 0401/0402 con el enlazador de Stage-2 para normalizar registros de clientes o envíos.
- Geocodificación previa a la consulta a servicios de mapas: obtener prefectura, municipio y barrio estructurados antes de llamar a una API de geocodificación, reduciendo ambigüedad en la consulta.
- Procesamiento de formularios y documentos administrativos escaneados: aplicar el NER sobre el texto OCR para extraer direcciones de solicitudes, certificados o expedientes y validarlas contra el maestro municipal.
- Atención al cliente en japonés: detectar direcciones en conversaciones o correos de usuarios para enrutar incidencias por municipio o verificar cobertura de servicio.
- Validación de datos de refugios y equipamientos públicos: el modelo reporta 95,00 % de acierto sobre 100 registros reales de refugios de emergencia de la GSI, lo que lo hace adecuado para auditar inventarios de instalaciones con nombres de variantes.
- Limpieza de catálogos inmobiliarios o logísticos: separar prefectura, ciudad, barrio y bloque dentro de descripciones heterogéneas, con abstención segura cuando la dirección no es resoluble.
- Detección de direcciones en corpus de investigación: procesar grandes volúmenes de texto japonés en CPU con ONNX Runtime sin necesidad de GPU ni PyTorch.

## Benchmarks y rendimiento

| Split / modo de evaluacion | v1_linker | v2_linker | Falsas aserciones (v1 -> v2) | Significancia |
|---|---:|---:|---:|---|
| Componentes gold held-out oficial (n=4.814) | 1,0000 | 1,0000 | 0 -> 0 | p = 1,0000 (sin regresion) |
| E2E NER+Linker held-out oficial (n=5.000) | 0,9938 | 0,9942 (+0,04 pt) | 0 -> 0 | p = 0,5000 |
| Wild-4 refugios reales de la GSI (n=100, no sintetico) | 66,00 % | 95,00 % | 0 -> 0 | Robustez ante nombres de instalacion y variantes |

Además, la model card indica un Span Micro-F1 oficial held-out de 0,9963 para el NER de Stage-1 (`model_selective_mp.onnx`, 11 etiquetas BIO).

## Requisitos de hardware

- Modelo de 110,6 millones de parámetros; la variante FP32 ONNX pesa 422,19 MiB y la de precisión mixta selectiva INT8/FP32 pesa 134,72 MiB.
- No se han publicado estimaciones de VRAM ni de latencia o throughput en la información disponible.
- Al estar pensado para ONNX Runtime con `CPUExecutionProvider`, el ejemplo de la model card ejecuta la inferencia en CPU con `intra_op_num_threads = 4`, por lo que cabe en equipos sin GPU.
- Opciones de despliegue documentadas: ONNX Runtime (sin PyTorch), con dependencias `onnxruntime`, `fugashi`, `unidic-lite` y `numpy`.
- No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---:|---|---|---|---|
| `japan-opendata/ja-address-ner-v2` | 110,6 M | No disponible (ejemplo con 256) | NER de direcciones japonesas + enlazador JIS | Apache-2.0 | ONNX sin PyTorch; F1 held-out 0,9963 |
| `tohoku-nlp/bert-base-japanese-v3` (modelo base) | No disponible en la información | No disponible | Modelo base de lenguaje japonés | Apache-2.0 | Base sobre la que se ajusta el NER |
| Alternativas específicas de address NER en japonés | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Requiere un diccionario maestro oficial de municipios japoneses externo para la resolución a códigos JIS X 0401/0402 con `linker_v2.AddressLinkerV2`; el modelo no incluye ese recurso.
- Abstención segura: los municipios recién fusionados no registrados, los nombres de lugar ambiguos sin prefectura y las denominaciones coloquiales se rechazan con `null` en lugar de adivinarse; esto implica que no se resuelven todos los casos.
- Cobertura lingüística limitada al japonés; no se documenta soporte multilingüe.
- No se han publicado datos sobre sesgos ni sobre riesgo de alucinación más allá de la política de abstención documentada.
- La model card declara que el modelo es un artefacto independiente de Japan Open Data Lab, sin respaldo ni afiliación oficial con los autores del modelo base ni con agencias gubernamentales.
- Atribución y dependencias: los registros de evaluación de la GSI están bajo PDL 1.0 / CC BY 4.0 y UniDic bajo Modified BSD / GPL / LGPL; deben respetarse sus condiciones al redistribuir datos o derivados.
- La licencia Apache-2.0 permite uso comercial, pero el enlazador de Stage-2 depende de un diccionario maestro cuya licencia debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-address-ner-v2
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
