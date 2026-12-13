# cun-research/CunSeg

## Resumen

CunSeg es un modelo de segmentación de palabras en vietnamita distribuido como artefacto ONNX Runtime por el colectivo cun-research. Resuelve una tarea de preprocesamiento clásica en el pipeline de NLP vietnamita: dividir una secuencia de sílabas en unidades léxicas (palabras), paso previo necesario para POS tagging, parsing, NER y búsqueda. Se publica como `token-classification` con etiquetas BIO sobre sílabas, empaquetado en un único `model.onnx` de 1,81 MB cuantizado dinámicamente a int8.

El modelo sigue las convenciones de VnCoreNLP/RDRsegmenter, que actuó como teacher durante el desarrollo. No es un transformer entrenado desde cero ni un modelo generativo: es un componente ligero y portable pensado para integrarse en pipelines de producción con ONNX Runtime, sin dependencia de PyTorch ni de la librería Transformers. Su licencia es Apache-2.0, aunque la model card advierte de una decisión pendiente sobre la licencia de los pesos derivada del upstream GPL-3.0.

La relevancia es acotada pero clara: para equipos que construyen sistemas de NLP en vietnamita y necesitan un segmentador de palabras rápido, de menos de 2 MB y desplegable en CPU, CunSeg evita la dependencia de Java (VnCoreNLP) o de modelos pesados, a costa de una F1 en gold de 0,8413, inferior a la de los segmentadores de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX; la model card no detalla la topología interna) |
| Parametros totales | no disponible (pesos en `model.onnx` de 1,81 MB en int8 dinámico) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (única versión publicada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 (con reserva sobre los pesos por upstream GPL-3.0) |
| Formato de pesos | ONNX (`model.onnx`) + `vocab.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que es un artefacto ONNX Runtime sin operadores personalizados y que el contrato de featurización está documentado en el repositorio de GitHub. La salida es de tipo token-classification sobre sílabas, con etiquetas compatibles con el esquema BIO implícito en la segmentación de palabras. El vocabulario se distribuye aparte en `vocab.json`.

El entrenamiento se realizó con destilación desde VnCoreNLP/RDRsegmenter, usado como teacher para generar etiquetas sobre datos no anotados manualmente. La model card reporta dos métricas: word-F1 de 0,8413 sobre el conjunto gold segmentado a mano y word-F1 de 0,9955 sobre el conjunto held-out etiquetado por el teacher. Esta segunda cifra mide la fidelidad al teacher, no la calidad real de segmentación, y debe interpretarse como tal. Las sílabas fuera de vocabulario se representan mediante hash embeddings.

## Capacidades

- Segmentación de palabras en vietnamita a nivel de sílaba, con salida de etiquetas por token.
- Featurización documentada en el repositorio de GitHub, reproducible sin operadores ONNX personalizados.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de PyTorch ni de Transformers.
- Wrapper opcional en Python disponible en el repositorio de GitHub.
- Manejo de sílabas OOV mediante hash embeddings.
- Convención de segmentación compatible con VnCoreNLP/VLSP.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un segmentador.

## Casos de uso

- Preprocesamiento para POS tagging y parsing: CunSeg produce la segmentación de palabras que alimenta etiquetadores y analizadores sintácticos en vietnamita, sustituyendo la dependencia de VnCoreNLP basado en Java por un artefacto ONNX de 1,81 MB.
- Indexación y búsqueda en vietnamita: la segmentación correcta de palabras compuestas mejora la precisión de índices invertidos y motores de búsqueda; el modelo puede ejecutarse en el pipeline de ingesta en CPU sin GPU.
- Extracción de entidades (NER): al agrupar sílabas en palabras, CunSeg mejora los límites de entidades en sistemas NER vietnamitas construidos sobre modelos multilingües que tokenizan por subpalabras.
- Normalización de texto para análisis de sentimiento: en pipelines de clasificación de reseñas o redes sociales en vietnamita, la segmentación previa reduce la fragmentación de términos compuestos y estabiliza las features.
- Despliegue en entornos edge o serverless: el tamaño reducido y la ausencia de operadores personalizados permiten incluirlo en funciones lambda o contenedores mínimos con ONNX Runtime, donde un transformer no cabría por latencia o memoria.
- Generación de datasets de segmentación: la salida del modelo sobre corpus no anotados puede servir como preetiquetado para revisión humana, dado su alto acuerdo con el teacher (word-F1 0,9955).
- Traducción automática y sistemas de diálogo: como paso previo a la tokenización de entrada en pipelines de traducción vi→xx, donde la segmentación de palabras mejora la alineación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Word-F1 sobre gold (segmentado a mano) | 0,8413 |
| Word-F1 sobre held-out etiquetado por el teacher | 0,9955 |

No se han publicado resultados comparativos con otros segmentadores (VnCoreNLP, RDRsegmenter, underthesea, pyvi) en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU. El artefacto ONNX ocupa 1,81 MB, por lo que la memoria de trabajo es de unos pocos megabytes.
- GPU: no necesaria; cualquier GPU compatible con ONNX Runtime serviría, pero no aporta ventaja significativa frente a CPU.
- Consumer GPU: irrelevante; cabe en cualquier dispositivo con CPU moderna, incluidos Raspberry Pi y entornos serverless.
- Despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript) o el wrapper Python del repositorio de GitHub. No es compatible con `AutoModel` de Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Tamaño | Segmentación vi | Disponibilidad |
|---|---|---|---|---|---|
| CunSeg | ONNX token-classification | Apache-2.0 (pesos con reserva) | 1,81 MB int8 | word-F1 0,8413 (gold) | Hugging Face, ONNX Runtime |
| VnCoreNLP / RDRsegmenter | Java, CRF/RDR | GPL-3.0 | no disponible | referencia estándar en la literatura | GitHub, Java |
| underthesea | Python, CRF/SVM | Apache-2.0 | no disponible | segmentador ampliamente usado en la comunidad vi | PyPI |
| pyvi | Python, perceptron | MIT | no disponible | segmentador ligero | PyPI |

No se dispone de métricas comparativas directas publicadas en la información proporcionada; la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- F1 en gold de 0,8413: por debajo de los segmentadores de referencia en vietnamita, por lo que en aplicaciones sensibles a la segmentación conviene evaluar contra VnCoreNLP o underthesea antes de adoptarlo.
- La métrica de 0,9955 mide acuerdo con el teacher, no calidad absoluta; no debe citarse como rendimiento real.
- Licencia de los pesos pendiente de decisión por derivación de un upstream GPL-3.0; la model card remite a `NOTICE.md`. Verificar antes de uso comercial en producción.
- Las sílabas OOV se resuelven con hash embeddings, lo que puede degradar la segmentación en dominios con vocabulario técnico, nombres propios o neologismos.
- Convención de segmentación fija (VnCoreNLP/VLSP); no es configurable y puede no coincidir con la convención de otros corpus o anotadores.
- No es compatible con `AutoModel` de Transformers; requiere ONNX Runtime y el contrato de featurización documentado en el repositorio.
- Sin datos publicados sobre sesgos, latencia, throughput ni comportamiento en textos ruidosos (redes sociales, OCR).
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunSeg
- Repositorio GitHub con el contrato de featurización y wrapper Python: no disponible en la información proporcionada (la model card lo menciona sin URL).
- VnCoreNLP (upstream de referencia): no disponible en la información proporcionada.
- Paper o blog del modelo: no disponible en la información proporcionada.
