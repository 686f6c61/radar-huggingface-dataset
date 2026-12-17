# melser/es-en-translate-tiny-es-en-v67

## Resumen

es-en-translate-tiny-es-en-v67 es un modelo de traduccion automatica espanol-ingles basado en la arquitectura Marian (encoder-decoder transformer) y desarrollado por el usuario melser como un fine-tuning del modelo Helsinki-NLP/opus-mt-es-en. Con 69,5 millones de parametros, pertenece a la familia de estudiantes "tiny" orientada a minimizar la latencia en entornos de alta concurrencia o con recursos limitados de CPU.

La version v67 se entrena mediante una continuacion directa de 1000 pasos sobre datos "lengthmix100k" escalados (80.000 pares originales mas 20.000 pares concatenados) combinados con SocialQE. El modelo esta pensado para escenarios donde la velocidad prima sobre la calidad maxima, ofreciendo un equilibrio entre throughput y fidelidad de traduccion.

Su relevancia radica en que demuestra que un modelo de traduccion de apenas 70M de parametros puede alcanzar 33,53 BLEU en WMT24++ es-MX y 38,68 BLEU en el test set de OPUS, con velocidades de 113,84 frases por segundo en una Tesla T4 usando CTranslate2 int8. Todo ello bajo licencia Apache 2.0, lo que facilita su despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 69.075.945 (~69,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo usa max_len=256 en evaluacion) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2 disponible) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder clasico disenado especificamente para traduccion automatica neuronal. Con 69,5M de parametros, es una version compacta del modelo base Helsinki-NLP/opus-mt-es-en, que a su vez forma parte del proyecto OPUS-MT de la Universidad de Helsinki.

El entrenamiento consistio en un fine-tuning sobre el modelo base con datos "lengthmix100k" escalados: 80.000 pares originales mas 20.000 pares concatenados, combinados con datos de SocialQE. El checkpoint v67 se selecciono tras 1000 pasos de continuacion directa sobre esos datos. No se menciona en la informacion disponible el uso de RLHF ni DPO, ni el numero total de tokens de entrenamiento del modelo base original.

La innovacion principal es la optimizacion para baja latencia: el modelo se exporta a CTranslate2 en formato int8 para despliegue, lo que permite alcanzar 113,84 frases por segundo en una Tesla T4 con batch 96 y 18,96 frases por segundo en una CPU Xeon con batch 32 y 4 hilos internos.

## Capacidades

- Traduccion automatica de espanol a ingles (direccion es→en).
- Generacion de texto secuencial mediante decodificacion beam search (beam 2 recomendado, beam 1 mas rapido pero de menor calidad).
- Inferencia de baja latencia optimizada para CPU y GPU de gama media.
- Exportacion a CTranslate2 int8 para despliegue en produccion.
- Compatible con la libreria transformers mediante MarianMTModel y MarianTokenizer.
- Capacidades multilingues limitadas exclusivamente al par es-en.

## Casos de uso

- Traduccion de documentacion tecnica en tiempo real: el modelo puede traducir parrafos de documentacion espanola a ingles con baja latencia (113 frases/s en T4), adecuado para pipelines de localizacion continua donde la velocidad importa mas que la perfeccion estilistica.
- Atencion al cliente multilingue: integrado en un backend de chat, puede traducir mensajes de usuarios hispanohablantes al ingles para que los agentes o sistemas downstream trabajen en un unico idioma, con la ventaja de su bajo coste computacional.
- Procesamiento por lotes de corpus en CPU: con 18,96 frases/s en un Xeon de 4 hilos, es viable traducir grandes volumenes de texto en servidores sin GPU, por ejemplo para normalizar datasets de entrenamiento o analisis de sentimiento cross-lingue.
- Traduccion de subtitulos y contenido audiovisual: la baja latencia permite traducir transcripciones o subtitulos casi en tiempo real en aplicaciones de streaming o herramientas de accesibilidad.
- Pipeline de aumento de datos para NLP: puede generar versiones en ingles de textos espanoles para entrenar modelos downstream (clasificacion, NER) sin necesidad de modelos de traduccion de mayor tamano.
- Traduccion en dispositivos edge: al ocupar aproximadamente 0,3 GB en el repositorio y soportar cuantizacion int8, es desplegable en entornos con memoria limitada, como aplicaciones de escritorio o dispositivos embebidos con CPU.
- Normalizacion de consultas de busqueda: en un motor de busqueda bilingue, puede traducir consultas en espanol a ingles para recuperar documentos indexados en ingles con latencia minima.

## Benchmarks y rendimiento

Evaluacion con exportacion CTranslate2 int8, beam 2 (es→en):

| Benchmark | Frases | BLEU |
|---|---|---|
| WMT24++ es-MX (max_len=256) | 959 | 33,53 |
| FLORES-200 devtest | 1012 | 25,21 |
| OPUS test | 300 | 38,68 |

Rendimiento medido (es→en):

| Entorno | Throughput | Configuracion |
|---|---|---|
| Tesla T4 | 113,84 frases/s | CTranslate2 int8, batch 96 |
| Xeon CPU | 18,96 frases/s | batch 32, intra_threads 4 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32; menos de 0,2 GB en int8 con CTranslate2.
- GPU recomendadas: Tesla T4 (medido a 113,84 frases/s); cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada para este modelo.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas o sin GPU dedicada.
- Opciones de despliegue: transformers (MarianMTModel), CTranslate2 (exportacion int8 incluida en `ctranslate2/tiny-es-en-int8`), y potencialmente servidores compatibles con el formato transformers.
- Latencia y throughput: 113,84 frases/s en T4 con batch 96; 18,96 frases/s en Xeon CPU con batch 32 y 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melser/es-en-translate-tiny-es-en-v67 | 69,5M | No disponible | 25,21 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-es-en (base) | ~74M | No disponible | No disponible en esta ficha | CC-BY-4.0 (segun modelo base) | Hugging Face |
| Otros modelos OPUS-MT es-en | ~74M | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada. El modelo base Helsinki-NLP/opus-mt-es-en es el referente directo, pero no se han incluido sus metricas BLEU en esta ficha.

## Limitaciones y advertencias

- Solo traduce en direccion espanol→ingles; no soporta la direccion inversa.
- El modelo esta optimizado para baja latencia, por lo que puede presentar perdida de calidad frente a modelos de mayor tamano; el autor lo recomienda solo cuando "cierta perdida de calidad es aceptable".
- Riesgo de alucinacion en textos con terminologia muy especializada o fuera de dominio.
- No se dispone de informacion sobre sesgos especificos, pero al entrenarse sobre corpus OPUS y SocialQE puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 cubre el modelo, pero el autor advierte de revisar las licencias de los corpus OPUS subyacentes antes de redistribuir.
- No se especifica la longitud maxima de contexto soportada; el ejemplo de evaluacion usa max_len=256, lo que sugiere limitaciones en textos largos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es un checkpoint reciente sin validacion comunitaria extensa.
- La fecha de creacion (2026-12-17) y actualizacion (2026-12-17) indican que es un lanzamiento muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-tiny-es-en-v67
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/nglmercer/es-en-translate
- Notas de version y metricas completas: https://github.com/nglmercer/es-en-translate/blob/main/release/README.md
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
