# japan-opendata/ja-pii-ner-v2

## Resumen

ja-pii-ner-v2 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto japones. Lo desarrolla el usuario japan-opendata sobre el modelo base tohoku-nlp/bert-base-japanese-v3, con 110,6 millones de parametros y una arquitectura BERT encoder. Clasifica tokens en 37 etiquetas BIO correspondientes a 18 categorias de PII (pasaporte, cuenta bancaria, seguro de salud, permiso de conducir, organizacion, fecha de nacimiento, secreto, etc.) y es compatible etiqueta por etiqueta con su predecesor ja-pii-ner-v1.

La version 2.0 es relevante porque introduce dos mejoras tecnicas combinadas: un ajuste fino con Focal Loss ponderada por etiquetas debiles (`P2_bert_v3_cft_focal`) y un decodificador Viterbi con restricciones de transicion BIO (`viterbi_constrained`). Segun la model card, estas mejoras llevan el Span Exact F1 en el conjunto OOD Stress de 0,7862 a 0,9758 (+18,96 puntos) y reducen la tasa de falsos positivos en documentos sin PII del 22,73 % al 0,00 %, sin regresion en el conjunto dev_holdout (0,9776 de Span Exact F1).

El modelo se distribuye en formato safetensors y con variantes ONNX (FP32 y precision mixta selectiva), estas ultimas con una reduccion de tamano del 68,1 % y una aceleracion de casi 2x en CPU respecto a la variante FP32, con una tasa de coincidencia del 100 % frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (base: tohoku-nlp/bert-base-japanese-v3) |
| Parametros totales | 110.645.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens; chunking recomendado de 1200 caracteres con solapamiento de 200 |
| Tipos de cuantizacion | ONNX FP32 y ONNX Selective-MP (5 de 73 capas MatMul en FP32, resto en precision reducida) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17) |
| Tarea | Token classification (37 clases BIO: 18 tipos de PII x B-/I- + O) |
| Temperatura de calibracion | 0.789695 (temperature scaling sobre dev_cal, n=1000) |
| Decodificador recomendado | viterbi_constrained |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de tohoku-nlp/bert-base-japanese-v3, un encoder BERT de 110,6 millones de parametros entrenado para japones. Sobre esa base se anade una cabeza de clasificacion de tokens con 37 clases en esquema BIO. La salida se decodifica obligatoriamente con un Viterbi restringido que prohibe las transiciones BIO invalidas (por ejemplo, un `I-` tras un `O` o tras un `B-` de otro tipo), asignandoles probabilidad -inf. La model card documenta que el decodificador alternativo `bio_repair` (promocion simple de `I-` aislados) empeora el Span Exact F1 entre 0,29 y 5,09 puntos en los cuatro modelos comparados, mientras que `viterbi_constrained` mejora entre 0,32 y 1,26 puntos en todos ellos.

El ajuste fino v2.0 se realizo con el run `P2_bert_v3_cft_focal`: continuacion del ajuste fino desde la version v1 publica mas una Focal Loss con pesos por etiqueta debil. Los datos de entrenamiento suman 52.000 ejemplos: 36.000 de rejuego (replay) y 16.000 nuevos de ampliacion con negativos dificiles, de los cuales 4.500 no contienen PII. La calibracion se ajusto con temperature scaling sobre 1.000 ejemplos no solapados (dev_cal). La variante ONNX Selective-MP aplica una receta universal sin calibracion (`bv3_univ_k5`) que mantiene 5 de los 73 MatMul en FP32.

## Capacidades

- Extraccion de entidades PII en japones: 18 categorias con etiquetas BIO, incluyendo `PASSPORT`, `BANK_ACCOUNT`, `HEALTH_INSURANCE`, `SECRET`, `DRIVER_LICENSE`, `DATE_OF_BIRTH` y `ORGANIZATION`.
- Clasificacion de tokens a nivel de secuencia con decodificacion Viterbi restringida por transiciones BIO validas.
- Gestion de documentos largos mediante fragmentacion en ventanas de 1200 caracteres con 200 de solapamiento.
- Inferencia en CPU mediante ONNX Runtime con la variante Selective-MP: 139,0 ms de p50 con 4 hilos y 224,3 ms con 1 hilo sobre n=200.
- Salida calibrada (ECE de 0,0013 en 10 bins en el conjunto OOD) apta para umbrales de confianza en produccion.
- Restauracion de coordenadas de caracter desde un tokenizador de tipo MeCab gracias al modulo `offsets_util.py` incluido.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Redaccion de PII en sistemas de atencion al cliente: interceptar conversaciones o transcripciones antes de almacenarlas y enmascarar nombres, cuentas bancarias o direcciones detectadas por el modelo. La baja tasa de falsos positivos en texto sin PII (0,00 % en el conjunto OOD) evita borrados innecesarios.
- Cumplimiento de la ley japonesa de proteccion de datos (APPI): clasificar ficheros corporativos en japonés y marcar aquellos que contienen datos personales antes de su publicacion o comparticion externa.
- Analisis forense de pasaportes y permisos de conducir digitalizados: el modelo mantiene un Exact Recall del 100 % en `PASSPORT` y `BANK_ACCOUNT` sobre el conjunto OOD n=84, lo que lo hace adecuado para pipelines de extraccion asistida.
- Enmascaramiento previo a la ingestion en modelos generativos: colocar el NER por delante de un LLM para no enviar datos identificativos a APIs de terceros, usando la variante ONNX Selective-MP para mantener latencias bajas en CPU.
- Procesamiento de formularios medicos o de seguros: las etiquetas `HEALTH_INSURANCE` y `SECRET` alcanzan un 100 % de Exact Recall en OOD, permitiendo redactar numeros de poliza o identificadores sensibles en registros clinicos.
- Auditoria de logs de aplicacion: detectar fugas accidentales de identificadores personales en logs en japonés antes de retenerlos, con la etiqueta `ORGANIZATION` al 91,67 % de Exact Recall en OOD.
- Anonimizacion en batch para conjuntos de datos de investigacion: el chunking de 1200 caracteres con solapamiento de 200 permite procesar documentos largos de forma reproducible en CPU con el export ONNX de 134,81 MiB.

## Benchmarks y rendimiento

| Evaluacion | Metrica | v1 (raw_argmax) | v2.0 (P2 + viterbi) | Delta |
|---|---|---:|---:|---:|
| dev_holdout (n=2000) | Span Exact F1 | 0,9776 | 0,9776 | +0,00 pt |
| dev_holdout (n=2000) | Doc Exact Acc | 93,95 % | 93,95 % | +0,00 pt |
| OOD Stress (n=84) | Span Exact F1 | 0,7862 | 0,9758 | +18,96 pt |
| OOD Stress (n=84) | Doc Exact Acc | 58,33 % | 92,86 % | +34,52 pt |
| OOD Stress (n=84) | no-PII FPR (n=22) | 22,73 % (5/22) | 0,00 % (0/22) | -22,73 pt |
| OOD Stress (n=84) | ECE (10 bins) | 0,0611 | 0,0013 | -0,0598 |

| Recall Exact por etiqueta (OOD, n=84) | Gold | v1 | v2.0 | Delta |
|---|---:|---:|---:|---:|
| `PASSPORT` | 5 | 0,00 % | 100,00 % | +100,0 pt |
| `BANK_ACCOUNT` | 7 | 14,29 % | 100,00 % | +85,7 pt |
| `HEALTH_INSURANCE` | 4 | 25,00 % | 100,00 % | +75,0 pt |
| `SECRET` | 6 | 50,00 % | 100,00 % | +50,0 pt |
| `DRIVER_LICENSE` | 4 | 25,00 % | 75,00 % | +50,0 pt |
| `DATE_OF_BIRTH` | 11 | 81,82 % | 81,82 % | +0,0 pt |
| `ORGANIZATION` | 12 | 83,33 % | 91,67 % | +8,3 pt |

| Variante ONNX | Tamano | CPU 4t p50 | CPU 1t p50 | Coincidencia vs PyTorch | confidence-ECE (15 bins) |
|---|---:|---:|---:|---:|---:|
| model_fp32.onnx | 422,27 MiB | 271,9 ms | 499,8 ms | 100,00 % | 0,0001 |
| model_selective_mp.onnx | 134,81 MiB (-68,1 %) | 139,0 ms (1,96x) | 224,3 ms (2,23x) | 100,00 % | 0,0001 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa 110,6 millones de parametros, aproximadamente 0,42 GiB en FP32 y 0,13 GiB en la variante Selective-MP. No requiere GPU.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM si se ejecuta en PyTorch, o incluso CPU sin GPU con las variantes ONNX.
- Compatibilidad con consumer GPU: si, cabe en cualquier GPU de gama de entrada (GTX 1650 en adelante); tambien se ejecuta integramente en CPU.
- Opciones de despliegue: ONNX Runtime (variantes incluidas en el repo), Transformers con PyTorch, y exportacion adicional a TGI o vLLM si se necesita batching masivo.
- Latencia estimada: 139,0 ms p50 en CPU con 4 hilos y 224,3 ms p50 con 1 hilo para la variante Selective-MP (evaluacion n=200). La variante FP32 tarda 271,9 ms y 499,8 ms respectivamente.
- Throughput: no disponible explicitamente, pero la mejora de 1,96x a 2,23x en latencia sugiere un throughput equivalente en los mismos hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-ner-v2 | 110,6 M | 512 tokens | PII NER japones (37 BIO) | Apache-2.0 | Hugging Face, ONNX incluido |
| ja-pii-ner-v1 | 110,6 M | 512 tokens | PII NER japones (37 BIO) | No disponible | Referenciado en la model card del v2 |
| tohoku-nlp/bert-base-japanese-v3 | 110,6 M | 512 tokens | Base encoder japones | Apache-2.0 | Hugging Face |
| sbintuitions/modernbert-ja-130m | 130 M | no disponible | Base encoder japones | MIT | Referenciado como candidato comparado |

La model card menciona que sbintuitions/modernbert-ja-130m (MIT) fue evaluado como candidato comparativo, pero no se incluiran datos numericos de esa comparacion porque no estan detallados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre japones; cualquier texto en otro idioma queda fuera del alcance.
- La longitud maxima de contexto es de 512 tokens, por lo que los documentos deben trocearse con chunking (recomendado 1200 caracteres con 200 de solapamiento). Un solapamiento mal configurado puede generar duplicados o entidades cortadas en los bordes de ventana.
- El decodificador Viterbi restringido es obligatorio: la model card documenta que `bio_repair` degrada el F1 respecto al decodificador Viterbi, y que `raw_argmax` (el usado en v1) tambien empeora los resultados OOD. Usar argmax simple en produccion reduce la calidad.
- El modelo esta calibrado con temperature scaling (0.789695) sobre 1000 ejemplos; los umbrales de confianza deberian validarse sobre datos propios antes de fijarlos en produccion.
- Las metricas OOD corresponden a un conjunto de solo 84 ejemplos, por lo que las cifras de recall por etiqueta tienen alta varianza.
- Riesgo de alucinacion: como NER, no genera texto, pero puede etiquetar como PII fragmentos que no lo son si el texto contiene patrones similares (por ejemplo, cadenas numericas que parecen cuentas bancarias).
- Sesgos de dominio: el conjunto de entrenamiento es sintetico (52.000 ejemplos con rejuego de 36.000), por lo que la generalizacion a dominios no representados en el corpus (por ejemplo, textos legales arcaicos o registros diarios de Japones coloquial) no esta verificada.
- La licencia Apache-2.0 permite uso comercial, redistribucion y modificacion con atribucion.
- La model card incluye codigo de ejemplo para usar el decodificador Viterbi; hay que integrarlo manualmente porque no esta empaquetado como dependencia.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-pii-ner-v2
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Modelo candidato comparado: https://huggingface.co/sbintuitions/modernbert-ja-130m
