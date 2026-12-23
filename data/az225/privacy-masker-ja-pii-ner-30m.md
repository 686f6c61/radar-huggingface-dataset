# az225/privacy-masker-ja-pii-ner-30m

## Resumen

`az225/privacy-masker-ja-pii-ner-30m` es un modelo de reconocimiento de entidades nombradas (NER) a nivel de carácter, especializado en detectar información personal identificable (PII) en texto japonés. Lo desarrolla el autor `az225` como componente de detección del motor del proyecto `privacy-masker`, una biblioteca Python con licencia MIT para anonimizar y seudonimizar texto en japonés. El modelo no es un modelo generativo: es un clasificador de etiquetas BIO que devuelve *spans* de carácter para cinco tipos de entidad: PERSON, ORG, LOCATION, FACILITY y ADDRESS.

Se construye sobre el encoder `cl-nagoya/ruri-v3-30m` (arquitectura ModernBERT, 10 capas, dimensión oculta 256, Apache-2.0), afinado en todas sus capas, al que se añade una pequeña cabeza de carácter que expande los estados ocultos de subpalabra a nivel de carácter. El modelo completo tiene 36.705.536 parámetros y ocupa unos 0,3 GB en el repositorio de Hugging Face. Su relevancia actual radica en que aborda un problema de cumplimiento normativo (protección de datos antes de enviar texto a LLMs o almacenarlo) con un modelo pequeño, ejecutable en CPU, y con un diseño de evaluación y control de falsos negativos explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (`cl-nagoya/ruri-v3-30m`, 10 capas, hidden 256) con cabeza de clasificación a nivel de carácter |
| Parametros totales | 36.705.536 (encoder + cabeza de carácter, 87.947 parámetros adicionales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Chunks de 400 caracteres con solapamiento de 50, máximo 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `char_head.safetensors`, `person_role_head.safetensors`) |
| Pipeline | token-classification (etiquetas BIO a nivel de carácter, 11 etiquetas) |
| Modelo base | `cl-nagoya/ruri-v3-30m` (commit `24899e5de370b56d179604a007c0d727bf144504`) |
| Librería | `privacy-masker` (no compatible con `transformers` pipeline estándar) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 10 capas y dimensión oculta 256 (`ruri-v3-30m`), afinado en su totalidad, con una cabeza de carácter que toma los estados ocultos de subpalabra, los expande a carácter y les añade características de embedding de carácter, tipo de carácter y posición dentro del token. La salida es una etiqueta BIO por carácter con 11 etiquetas posibles (PERSON, ORG, LOCATION, FACILITY, ADDRESS con B/I/O). Los pesos finales son la media simple de 8 entrenamientos con distinto orden de datos (cada uno promediado sobre las 3 últimas épocas), y el sesgo de la etiqueta O de la cabeza se ajusta con texto real sin etiquetar.

Los datos de entrenamiento incluyen el dataset `stockmark/ner-wikipedia-dataset` (CC BY-SA 3.0), las particiones de entrenamiento y desarrollo de UD Japanese GSD (CC BY-SA 4.0), documentos sintéticos generados con `Qwen/Qwen3.8-27B-FP8` a partir de plantillas y valores de `nvidia/Nemotron-Personas-Japan` (CC BY 4.0) y datos de códigos postales de Japan Post, además de ejemplos negativos sin PII. Se añadieron unos 10.000 párrafos aleatorios de Wikipedia japonesa (CC BY-SA 4.0) sin etiquetas, mediante destilación: la media de probabilidades de los 8 modelos sirve de objetivo, corregida con etiquetas de entidades asignadas por un LLM (`gpt-6.1-terra`) en los caracteres etiquetados. Los textos de evaluación se excluyeron del entrenamiento.

Existe además una cabeza opcional de rol de persona (`person_role_head`) que clasifica si una mención de nombre corresponde a una figura pública o a un particular, entrenada con el encoder congelado sobre plantillas sintéticas y etiquetas débiles. No se usa por defecto y solo sirve para revocar la conservación de nombres que coinciden con datos de conocimiento público.

## Capacidades

- Detección de entidades PII en japonés a nivel de carácter: PERSON, ORG, LOCATION, FACILITY y ADDRESS.
- Distinción de convenciones: ADDRESS con número de bloque y LOCATION sin él; honoríficos y cargos quedan fuera del span.
- Integración con `privacy-masker` para reemplazo por tokens del tipo `<PERSON_001>`, seudonimización o anonimización según política.
- Combinable con detectores de expresiones regulares (teléfono, correo, código postal, fecha) y de identificadores de usuario de la propia biblioteca.
- Cabeza opcional de rol de persona para decidir si un nombre coincidente con conocimiento público debe conservarse o no (umbral por defecto 0,8).
- Procesamiento por chunks de 400 caracteres con solapamiento de 50; si hay caracteres sin cubrir o salidas no finitas, lanza excepción en lugar de devolver un resultado vacío.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador de etiquetas.

## Casos de uso

- Anonimización previa al envío de texto a LLMs: el modelo detecta nombres, organizaciones y direcciones en japonés y `privacy-masker` los sustituye por tokens `<TYPE_NNN>`, evitando filtrar datos personales en prompts enviados a APIs externas.
- Cumplimiento de protección de datos en registros de atención al cliente: se procesan transcripciones o correos en japonés antes de almacenarlos o compartirlos con terceros, combinando el NER con los detectores de teléfono y correo de la biblioteca.
- Seudonimización de historiales clínicos o administrativos: se reemplazan nombres de pacientes y direcciones por identificadores consistentes mediante el resolver de duplicados de la biblioteca, manteniendo la coherencia entre menciones.
- Preparación de corpus para investigación: se limpian documentos japoneses de PII antes de publicarlos o de entrenar modelos, con revisión humana posterior dado el riesgo de falsos negativos.
- Enmascarado en pipelines de datos de RRHH o legales: detección de nombres de empleados, empresas y direcciones en contratos y expedientes antes de indexarlos en sistemas de búsqueda.
- Filtrado de contenido en foros o comentarios: se identifican menciones a personas y lugares en texto generado por usuarios para moderación o para cumplir políticas de privacidad.
- Evaluación de riesgo de reidentificación: la cabeza opcional de rol de persona permite decidir si un nombre que coincide con una figura pública debe conservarse o enmascararse según la política configurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una tabla de evaluación de la cabeza opcional de rol de persona (no del NER principal), con el número de nombres conservados como figuras públicas bajo umbral 0,8:

| Documento | Nombres | Solo reglas | Con cabeza de rol |
|---|---|---|---|
| Documento de particulares con nombres sustituidos por nombres comunes | 152 | 152 | 1 |
| Documento de particulares con nombres sustituidos por nombres de famosos | 152 | 152 | 4 |
| Nombres en frases de prensa (figuras públicas) | 62 | 41 | 36 |

En frases sintéticas no usadas en entrenamiento, con umbral 0,8, la tasa de menciones de particulares clasificadas como públicas fue del 0,40 % y la de menciones públicas conservadas del 87,0 %. El autor advierte que estas cifras son orientativas y que los documentos de la tabla se usaron también durante el desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 36,7 M de parámetros y el repositorio ocupa 0,3 GB; en precisión completa requiere menos de 1 GB de memoria, y en cuantización de 8 o 4 bits sería aún menor (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo está pensado para ejecutarse en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: la vía prevista es la biblioteca `privacy-masker` con `CharHeadNerDetector` (`pip install 'privacy-masker[transformers]'`). No es compatible con `pipeline("token-classification")` ni con `AutoModelForTokenClassification` de `transformers`; solo el encoder es cargable con `AutoModel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesamiento se realiza por chunks de 400 caracteres con solapamiento de 50 y máximo 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `az225/privacy-masker-ja-pii-ner-30m` | 36,7 M | 512 tokens (chunks de 400 caracteres) | NER de PII en japonés, 5 tipos de entidad | Apache-2.0 | Hugging Face, vía `privacy-masker` |
| `cl-nagoya/ruri-v3-30m` (modelo base) | ~30 M | 512 tokens | Encoder de embeddings japonés | Apache-2.0 | Hugging Face |
| Otros modelos NER japoneses de Hugging Face | no disponible | no disponible | NER general en japonés | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparación con el modelo base es estructural: este modelo añade una cabeza de carácter y un ajuste específico para PII, por lo que no es directamente sustituible por el encoder original para la tarea de detección.

## Limitaciones y advertencias

- Puede producir tanto falsos negativos (PII no detectada) como falsos positivos (entidades detectadas que no son PII). El autor recomienda revisión humana y evaluación previa con documentos propios antes de usarlo en producción.
- Solo cubre japonés y solo cinco tipos de entidad; teléfono, correo, código postal y fecha quedan fuera y dependen de los detectores de expresiones regulares de `privacy-masker`.
- No es compatible con el pipeline estándar de `transformers` para token-classification; requiere la biblioteca `privacy-masker` y su clase `CharHeadNerDetector`.
- El procesamiento por chunks de 400 caracteres implica que entidades que crucen los límites de chunk pueden no detectarse correctamente, aunque hay solapamiento de 50 caracteres.
- La cabeza de rol de persona es una estimación contextual y puede equivocarse: menciones cortas o con poco contexto tienden a clasificarse como particulares (ocultando figuras públicas), y particulares con nombre de famoso en frases ambiguas pueden conservarse.
- Los datos de entrenamiento no se distribuyen, lo que dificulta la auditoría independiente de sesgos y de la composición del corpus.
- El modelo se actualizó para `privacy-masker` 0.16.0; la versión anterior de los pesos está disponible fijando la revisión `8825f623204afa11f5f7758cc50443022be39249`.
- Aunque la licencia del modelo es Apache-2.0, los datasets de entrenamiento tienen licencias propias (CC BY-SA 3.0, CC BY-SA 4.0, CC BY 4.0) que conviene revisar si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/az225/privacy-masker-ja-pii-ner-30m
- Repositorio de la biblioteca privacy-masker: https://github.com/NishidaAzuharu/privacy-masker
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Dataset NER de Wikipedia: https://huggingface.co/datasets/stockmark/ner-wikipedia-dataset
- Dataset Nemotron-Personas-Japan: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Japan
- UD Japanese GSD: https://github.com/megagonlabs/UD_Japanese-GSD
- Modelo usado para generar datos sintéticos: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
