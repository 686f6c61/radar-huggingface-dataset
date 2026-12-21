# litert-community/turath-fiqh-embed-litert

## Resumen

Turath Fiqh Embed es un modelo de embeddings semánticos trilingüe (árabe, indonesio e inglés) especializado en textos islámicos: Corán, hadices, fetuas de la DSN-MUI y estándares contables PSAK 412/109. Lo desarrolla el usuario ridloabelian y la comunidad litert-community lo ha convertido a LiteRT (`.tflite`) para su ejecución 100 % offline en dispositivos móviles Android.

El modelo parte de `intfloat/multilingual-e5-small` y se ha ajustado con datos de estudios islámicos. Tiene 117,6 millones de parámetros y produce embeddings de 384 dimensiones con soporte Matryoshka (384/256/128), lo que permite truncar la dimensión según el compromiso entre precisión y coste de almacenamiento. La conversión a LiteRT mediante `litert-torch` y `ai-edge-quantizer` ofrece tres variantes (FP32, INT8 solo pesos e INT8 dinámico) con paridad numérica verificada frente al modelo original en PyTorch y ONNX.

Su relevancia radica en cubrir un caso de uso de recuperación semántica multilingüe en un dominio muy específico (fiqh y finanzas islámicas) con un artefacto ligero, cuantizado y listo para integrarse en aplicaciones móviles sin conexión a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `intfloat/multilingual-e5-small`) |
| Parametros totales | 117,6 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (secuencia de inferencia verificada; contexto máximo del backbone no disponible) |
| Tipos de cuantizacion | FP32, INT8 weight-only, INT8 dynamic |
| Idiomas soportados | Árabe (ar), indonesio (id), inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (también existe el modelo base en ONNX: `ridloabelian/turath-fiqh-embed-onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5 multilingüe pequeña (`multilingual-e5-small`), con 117,6 millones de parámetros y salida de embeddings de 384 dimensiones. Incorpora representaciones Matryoshka, de modo que el vector puede truncarse a 256 o 128 dimensiones manteniendo una calidad de recuperación decreciente pero utilizable, lo que reduce el coste de índice en bases vectoriales.

El ajuste fino se realizó sobre textos islámicos públicos y conjuntos de datos de dominio específico: `ridloabelian/fiqh-muashir`, `ridloabelian/indonesian-ziswaf-standards` y `ridloabelian/dalil-citation-bench`. El autor declara que los datos están libres de información personal identificable. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO (poco habituales en modelos de embeddings).

La conversión a LiteRT se realizó con `litert-torch` y `ai-edge-quantizer`, con verificación de paridad coseno frente a PyTorch FP32 y ONNX INT8 (valores entre 0,9935 y 1,0 según la variante).

## Capacidades

- Generación de embeddings de texto para recuperación semántica (pipeline `feature-extraction`).
- Representaciones Matryoshka truncables a 384, 256 o 128 dimensiones.
- Recuperación multilingüe cruzada entre árabe, indonesio e inglés (por ejemplo, consulta en inglés contra corpus en árabe).
- Búsqueda semántica sobre Corán, hadices, fetuas DSN-MUI y estándares PSAK 412/109.
- Ejecución 100 % offline en dispositivos Android mediante LiteRT.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles del Corán: el usuario plantea una pregunta en indonesio o inglés y el modelo recupera los versículos relevantes en árabe, ejecutándose íntegramente en el dispositivo gracias a las variantes `.tflite` cuantizadas.
- Recuperación de hadices para asistentes islámicos offline: integrado en una app Android que sugiere hadices de Sahih Bukhari y Muslim a partir de consultas en inglés, con la ventaja de no requerir conexión a red.
- Consulta de fetuas DSN-MUI en finanzas islámicas: un sistema de ayuda para profesionales que necesiten localizar fetuas relevantes a partir de descripciones de productos financieros.
- Búsqueda en estándares contables PSAK 412/109: recuperación de secciones normativas relevantes para auditores y contables que trabajen con reportes de finanzas islámicas.
- Sistemas RAG de bajo coste en servidor: usando la variante ONNX o FP32 en un pipeline de recuperación vectorial con embeddings de 128 dimensiones truncados para reducir memoria de índice.
- Clasificación y agrupamiento de documentos islámicos: los embeddings sirven para clustering de fatuas o detección de duplicados en corpus de estudios islámicos.
- Filtrado previo en pipelines de generación aumentada: el embedder reduce el corpus a los documentos más relevantes antes de pasarlos a un LLM generativo, ahorrando contexto y latencia.

## Benchmarks y rendimiento

Métricas publicadas por el autor (evaluación upstream, sin comparación con modelos similares):

| Tarea | Metrica | Valor |
|---|---|---|
| Qur'an held-out Surah ID→AR | MRR@10 | 0,9109 |
| Sahih Bukhari/Muslim held-out EN→AR | MRR@10 | 0,9158 |
| Zero-shot `turath-graph` Masalah ID→EN | MRR@10 | 0,9306 |

Paridad de las variantes LiteRT (secuencia 256, CPU):

| Variante | Tamano (MB) | Latencia CPU | Coseno vs PyTorch FP32 | Coseno vs ONNX INT8 |
|---|---:|---:|---:|---:|
| FP32 | 448,773 | 179,09 ms | 1,0 | 0,994179 |
| INT8 weight-only | 116,719 | 935,29 ms | 0,99973 | 0,994293 |
| INT8 dynamic | 116,654 | 154,61 ms | 0,998501 | 0,993494 |

## Requisitos de hardware

- VRAM estimada: no aplica en el caso móvil; en servidor, la variante FP32 ocupa aproximadamente 450 MB de pesos y la INT8 unos 117 MB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU móvil (Android) mediante LiteRT.
- Cabe en GPU consumer sin problema (menos de 1 GB de pesos en cualquier variante).
- Opciones de despliegue: LiteRT (`.tflite`) para Android y edge; ONNX Runtime para el modelo base `ridloabelian/turath-fiqh-embed-onnx`; en servidor puede servirse con cualquier runtime compatible con ONNX o PyTorch.
- Latencia observada en CPU con secuencia 256: 179 ms (FP32), 155 ms (INT8 dynamic), 935 ms (INT8 weight-only). La variante INT8 dynamic es la más rápida y ligera a la vez, lo que la convierte en la opción recomendada para móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Turath Fiqh Embed (LiteRT) | 117,6 M | 256 (verificado) | ar, id, en | MIT | Especializado en fiqh; Matryoshka; offline móvil |
| `intfloat/multilingual-e5-small` | ~118 M | 512 | multilingüe | MIT | Modelo base genérico; sin ajuste de dominio islámico |
| `intfloat/multilingual-e5-base` | ~278 M | 512 | multilingüe | MIT | Mayor tamaño y calidad general; sin especialización |
| `BAAI/bge-m3` | ~568 M | 8192 | multilingüe | MIT | Muy superior en contexto y calidad general; mayor coste |

La ventaja diferencial de Turath Fiqh Embed es su ajuste específico al dominio islámico y su empaquetado LiteRT para móvil; en cambio, los modelos E5 genéricos ofrecen mayor contexto y cobertura idiomática, pero peor rendimiento en recuperación de textos de fiqh.

## Limitaciones y advertencias

- Solo cubre tres idiomas (árabe, indonesio e inglés); no hay soporte para otros idiomas.
- La ventana de contexto verificada es de 256 tokens; textos más largos deben dividirse en fragmentos.
- Es un modelo de embeddings, no un generador: no puede responder preguntas ni razonar por sí mismo.
- Riesgo de alucinación no aplica directamente, pero sí de recuperación errónea en consultas ambiguas o fuera del dominio entrenado.
- El ajuste está orientado a textos islámicos y financieros islámicos; su rendimiento fuera de ese dominio no está documentado.
- Licencia MIT, por lo que permite uso comercial, pero conviene revisar las condiciones de los datasets de origen si se redistribuye el modelo.
- No hay datos publicados sobre sesgos; el corpus fuente puede reflejar sesgos propios de la literatura islámica clásica.
- El modelo tiene pocas descargas y likes en Hugging Face, por lo que su madurez en producción es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/turath-fiqh-embed-litert
- Modelo base ONNX: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
