# afnchi/bert-klasifikasi-diskriminasi

## Resumen

`afnchi/bert-klasifikasi-diskriminasi` es un modelo de clasificación de texto basado en la arquitectura BERT, publicado en Hugging Face por el usuario `afnchi`. Por el nombre del identificador, el modelo está orientado a la detección o clasificación de discriminación en texto, presumiblemente en indonesio o malayo ("klasifikasi" es "clasificación" en indonesio/malayo), aunque este dato no está confirmado en la información disponible.

El modelo cuenta con 109.483.778 parámetros (aproximadamente 109,5 millones), lo que lo sitúa en el rango típico de un BERT-base o BERT-large ajustado. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors. El pipeline declarado es `text-classification`.

La model card está generada automáticamente y no contiene información sustantiva sobre entrenamiento, datos, licencia o evaluación. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 16 de diciembre de 2026, lo que indica una publicación muy reciente y sin tracción conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es `bert`, un transformer encoder bidireccional. Con 109,5 millones de parámetros, el modelo encaja en el rango de BERT-base (habitualmente 110 millones de parámetros) o un ajuste cercano. No se dispone de información sobre el checkpoint base del que parte, el número de capas, la dimensión oculta ni el número de cabezas de atención.

No hay datos disponibles sobre el procedimiento de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicó ajuste fino supervisado, destilación o algún tipo de alineación. La model card no incluye hiperparámetros, régimen de precisión ni detalles del corpus. Tampoco se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que el modelo está diseñado para asignar etiquetas a secuencias de texto.
- Detección de discriminación: por el identificador del modelo, se espera que clasifique texto discriminatorio, aunque las etiquetas concretas y el número de clases no están documentados.
- Codificación de texto: al ser un encoder BERT, puede emplearse para extraer representaciones (embeddings) de texto, aunque no está declarado como modelo de embeddings.
- Generación de texto: no aplica; BERT es un encoder, no un modelo generativo.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no confirmadas; el nombre sugiere indonesio/malayo, pero no hay documentación.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación de contenido en foros y redes sociales: el modelo puede clasificar comentarios y publicaciones para señalar posibles mensajes discriminatorios antes de su publicación o en revisión posterior, siempre que se valide su rendimiento con datos propios.
- Filtrado de comentarios en plataformas de noticias: integrado en un pipeline de premoderación, permitiría priorizar la revisión humana de los textos marcados como discriminatorios.
- Análisis de encuestas abiertas: procesar respuestas de texto libre para detectar lenguaje discriminatorio en estudios sociológicos o de satisfacción.
- Investigación en ciencias sociales: clasificar grandes corpus de texto (por ejemplo, redes sociales) para cuantificar la prevalencia de discurso discriminatorio a lo largo del tiempo.
- Detección de sesgos en atención al cliente: analizar transcripciones de chats para identificar casos de discriminación por parte de agentes o clientes.
- Clasificación de reseñas y comentarios en comercio electrónico: filtrar reseñas que contengan lenguaje discriminatorio antes de publicarlas.
- Componente en sistemas de moderación más amplios: combinado con otros clasificadores (toxicidad, odio, spam) para construir una taxonomía de moderación más granular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 109,5 millones de parámetros en fp32 se requieren aproximadamente 0,44 GB solo para pesos; en fp16 unos 0,22 GB. En la práctica, con overhead de activaciones y batch, el consumo ronda 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs de consumo como GTX 1050, RTX 2060, RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (tag declarado), endpoints compatibles, ONNX Runtime y llama.cpp no aplica (no es un modelo GGUF).
- Latencia y throughput estimados: no disponible. Para un BERT-base en GPU moderna se esperan latencias de milisegundos por secuencia, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| afnchi/bert-klasifikasi-diskriminasi | 109,5 M | no disponible | no disponible | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face |
| indobert-base-p1 | 124,5 M | 512 tokens | MIT | Hugging Face |

La comparación se limita a arquitecturas BERT-base genéricas, ya que no se dispone de información sobre modelos específicos de clasificación de discriminación en indonesio. `bert-base-uncased` e `indobert-base-p1` son alternativas consolidadas con licencias permisivas y documentación completa, frente a las cuales este modelo no aporta datos de evaluación comparables.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta datos de entrenamiento, evaluación ni uso previsto.
- No se dispone de licencia declarada, lo que impide conocer las restricciones de uso comercial.
- No hay información sobre sesgos, riesgos de alucinación (no aplica a un clasificador, pero sí el riesgo de falsos positivos y falsos negativos) ni sobre el idioma exacto de entrenamiento.
- El modelo tiene 0 descargas y 0 likes, y fue publicado recientemente; no hay evidencia de uso en producción ni validación por la comunidad.
- Al ser un clasificador, los umbrales de decisión y las etiquetas concretas no están documentados, lo que dificulta su integración directa sin inspeccionar la configuración del modelo.
- No se recomienda su uso en producción sin una evaluación previa sobre un conjunto de datos propio y sin verificar la idoneidad del idioma y del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/afnchi/bert-klasifikasi-diskriminasi
- Paper de referencia citado en los tags (BERT): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
