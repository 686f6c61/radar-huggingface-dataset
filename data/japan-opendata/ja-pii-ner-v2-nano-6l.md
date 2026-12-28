# japan-opendata/ja-pii-ner-v2-nano-6l

## Resumen

`ja-pii-ner-v2-nano-6l` es un modelo de etiquetado de tokens (token classification) especializado en deteccion de informacion personal identificable (PII) en japones, publicado por el usuario `japan-opendata`. Deriva de `tohoku-nlp/bert-base-japanese-v3` mediante poda estructural de capas (se conservan las capas `[0, 2, 4, 6, 8, 11]` de las 12 originales) y destilacion de conocimiento por logits, y se distribuye en formato ONNX cuantizado con precision mixta selectiva.

El objetivo es ofrecer un detector de PII de 18 tipos con umbral de capacidad estructural propio: segun la model card, los modelos de 4 capas (51,9 MiB) alcanzan un suelo de capacidad que se traduce en tasas de falsos positivos del 13,3 %-20,0 % en documentos reglamentarios EDINET, frente al 6,7 % de la variante de 6 capas. Por eso la 6-capas se fija como el minimo de produccion.

Su relevancia practica radica en el despliegue: el artefacto ONNX cuantizado ocupa 87,01 MiB, la huella de memoria en CPU alcanza 239,1 MB con `b=1`, y la inferencia no necesita PyTorch (solo ONNX Runtime, `fugashi` y `unidic-lite`). La longitud de contexto maxima observada en los ejemplos es de 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con poda estructurada de capas a 6 capas + destilacion por logits |
| Parametros totales | 68.117.797 (metadatos del Hub); artefacto ONNX cuantizado de 87,01 MiB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_len=256` en los datos de rendimiento publicados; no se especifica otra) |
| Tipos de cuantizacion | FP32 (ONNX de referencia, 259,98 MiB) e INT8/FP32 con precision mixta selectiva (`model_selective_mp.onnx`, 87,01 MiB) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_selective_mp.onnx`); tambien safetensors en el repo |

## Arquitectura y entrenamiento

Es un encoder BERT japones resultante de la poda estructurada de `tohoku-nlp/bert-base-japanese-v3`: de las 12 capas del modelo base se conservan las capas `[0, 2, 4, 6, 8, 11]`. Sobre esa estructura se aplico destilacion de conocimiento por logits desde el modelo docente (`ja-pii-ner-v2`, 12 capas). El modelo final se convierte a ONNX y se cuantiza con precision mixta selectiva (INT8/FP32), generando un unico archivo sin `.data` externo de 87,01 MiB.

El modelo trabaja con el tokenizador WordPiece del modelo base y requiere segmentacion morfologica japonesa con `fugashi` y `unidic-lite` (o UniDic). La decodificacion recomendada es Viterbi restringido sobre esquema BIO (`viterbi_constrained`), con parametros de calibracion congelados (`temperature = 0.789695`) ajustados exclusivamente sobre `dev_cal` (`n=1.000`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Etiquetado de tokens BIO para 18 tipos de PII en japones sobre documentos de texto plano.
- Inferencia sin PyTorch: ejecucion independiente con ONNX Runtime (CPU o GPU).
- Deteccion de entidades con decodificacion Viterbi restringida BIO, calibrada con temperatura fija.
- Etiquetas de PII que incluyen `ORGANIZATION` y `SECRET` (claves de API y credenciales), entre las 18 definidas en el modelo.
- No se documentan capacidades de generacion, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; el pipeline es exclusivamente `token-classification`.
- Soporte multilingue: no; solo japones.
- No se indica modo de razonamiento ni etiquetas think.

## Casos de uso

- Redaccion y anonimizacion de documentos juridicos japoneses: el modelo marca spans de PII en contratos o expedientes para sustituirlos o enmascararlos antes de archivar o compartir.
- Cumplimiento en tramitacion de documentos reglamentarios (EDINET): con una tasa de falsos positivos del 6,7 % en EDINET, es apto para cribar presentaciones antes de revision humana, reduciendo el volumen de revision manual.
- Preprocesado de datasets para entrenamiento: filtra corpus japoneses antes de usarlos en ajuste fino, detectando nombres, telefonos y direcciones.
- Enmascarado en pipelines de logging: el modelo procesa registros con `max_len=256` en contenedores de 512 MB con una huella de 239,1 MB (`b=1`), lo que permite ejecutarlo junto al servicio de aplicacion.
- Revision de correos y formularios de atencion al cliente: etiqueta entidades en mensajes para derivar solo los campos necesarios a sistemas internos.
- Clasificacion previa de documentos (`has_pii`): el ejemplo de la model card devuelve un booleano `has_pii` con los tokens etiquetados, util para enrutar documentos hacia flujos con o sin tratamiento de datos personales.
- Deteccion de credenciales como capa adicional: dado el bajo recall en `SECRET`, se usa combinado con reglas deterministas de regex y entropia para detectar claves de API y tokens.

## Benchmarks y rendimiento

Evaluacion one-shot en `nemotron-test.jsonl` (`n=10.001`) y documentos publicos reales `Wild-1`:

| Modelo | ONNX (MiB) | Span Micro-F1 | Precision / Recall | Doc Exact Acc | ORGANIZATION F1 | SECRET F1 (TP/190) | Wild-1 All-18 / EDINET FPR |
|---|---:|---:|---|---:|---:|---:|---|
| `ja-pii-ner-v2` (12L SMP) | 134,81 | 0,9768 | 0,9963 / 0,9581 | 0,9364 | 0,9319 | 0,8736 (152/190) | 4,0 % / 3,3 % |
| `ja-pii-ner-v2-nano-6l` (6L SMP) | 87,01 | 0,9743 | 0,9948 / 0,9546 | 0,9267 | 0,9292 | 0,2348 (29/190) | 5,0 % / 6,7 % |
| Nano-4L SQ-INT8 (no recomendado) | 51,87 | 0,9643 | 0,9873 / 0,9424 | 0,9185 | 0,8791 | 0,0628 (7/190) | 9,0 % / 20,0 % |

- Diferencia de Span F1 frente al docente de 12 capas: -0,25 puntos (IC 95 % [-0,31, -0,20] pt; McNemar Doc-Exact p < 1e-8).
- Las etiquetas sin ocurrencias en `nemotron-test` (`DRIVER_LICENSE`, `PASSPORT`) y `no_pii_doc_fpr` se registran como no disponibles (`N/A`).
- Rendimiento en ejecucion (`max_len=256`): mejor en CPU 127,2 docs/s (`t8/b4`); mejor en GPU RTX 3060 1936,8 docs/s (`fp16/b128`, 271,4 MiB de VRAM; 8,6 min por millon de documentos).

## Requisitos de hardware

- Memoria en CPU: pico de conjunto de trabajo aislado de 239,1 MB con `b=1` y 334,2 MB con `b=32`; cabe en contenedores de 512 MB incluso con `batch=32`.
- VRAM en GPU: 271,4 MiB con `fp16/b128` en RTX 3060; cabe en cualquier GPU consumer con al menos 512 MB de VRAM libre.
- GPU recomendadas: no se especifican modelos superiores; los datos publicados corresponden a RTX 3060 (1936,8 docs/s) y a pruebas en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con `onnxruntime`, `fugashi`, `unidic-lite` y `numpy`; no requiere PyTorch. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a un modelo de etiquetado de tokens.
- Latencia y throughput: 127,2 docs/s en CPU (`t8/b4`) y 1936,8 docs/s en RTX 3060 (`fp16/b128`), con `max_len=256`.

## Comparativa con modelos similares

| Modelo | Capas / tamano ONNX | Span Micro-F1 | SECRET F1 | Wild-1 EDINET FPR | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `ja-pii-ner-v2-nano-6l` | 6 capas / 87,01 MiB | 0,9743 | 0,2348 | 6,7 % | Apache-2.0 | Hub (repo `japan-opendata/ja-pii-ner-v2-nano-6l`) |
| `ja-pii-ner-v2` (12L SMP) | 12 capas / 134,81 MiB | 0,9768 | 0,8736 | 3,3 % | no disponible | Hub |
| Nano-4L SQ-INT8 | 4 capas / 51,87 MiB | 0,9643 | 0,0628 | 20,0 % | no disponible | Hub (no recomendado por el autor) |
| `ja-guard-5in1-v1` | no disponible | no disponible | 0,9733 | no disponible | no disponible | Hub |

## Limitaciones y advertencias

- Colapso de recall en la clase rara `SECRET`: baja de 0,8736 (12 capas) a 0,2348 (6 capas), con 29 verdaderos positivos de 190 spans. Para proteccion frente a fugas de credenciales hay que combinarlo con reglas regex/entropia o desplegar el modelo de 12 capas o `ja-guard-5in1-v1`.
- Dependencia del tokenizador: requiere `fugashi` + `unidic-lite` (o UniDic) compatible con `tohoku-nlp/bert-base-japanese-v3`; un tokenizador distinto altera los resultados.
- Contexto limitado a 256 tokens en los datos de rendimiento publicados; los documentos mas largos deben trocearse, con riesgo de spans partidos en los bordes.
- Las etiquetas `DRIVER_LICENSE` y `PASSPORT` no tienen ocurrencias en el conjunto de evaluacion, por lo que no hay evidencia publicada de su rendimiento.
- Modelo exclusivamente en japones; no cubre otros idiomas.
- Riesgo de falsos positivos del 5,0 % global y 6,7 % en EDINET en `Wild-1`, lo que exige revision humana o umbrales adicionales en flujos sensibles.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y avisos del modelo base `tohoku-nlp/bert-base-japanese-v3`.
- No se publican datos de sesgo ni de calibracion alejados del conjunto `dev_cal` empleado; la temperatura congelada (`0.789695`) esta ajustada a ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-pii-ner-v2-nano-6l
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Artefacto ONNX cuantizado: https://huggingface.co/japan-opendata/ja-pii-ner-v2-nano-6l/tree/main/onnx
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
