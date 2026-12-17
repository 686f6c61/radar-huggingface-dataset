# manuelgscom/esanon-mmbert-base

## Resumen

`esanon-mmbert-base` es un modelo de clasificación de tokens (NER) especializado en la detección de datos personales (PII) en textos en castellano de España y América. Lo desarrolla el autor `manuelgscom` como parte de la colección esanon, un conjunto de siete modelos orientados a privacidad y cumplimiento del RGPD. El modelo identifica y localiza hasta 18 tipos de datos personales: nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones, correos electrónicos, entre otros, devolviendo los offsets exactos para poder anonimizar o redactar el texto antes de almacenarlo, compartirlo o enviarlo a un LLM en la nube.

Se trata de un fine-tuning completo de `jhu-clsp/mmBERT-base`, un encoder transformer de arquitectura ModernBERT con 307,5 millones de parámetros y licencia Apache 2.0. El modelo base mmBERT está diseñado para multilingüismo con foco en eficiencia y contexto extendido, lo que proporciona a esta variante una ventana de contexto amplia para procesar documentos completos. Su relevancia actual radica en que ofrece un detector de PII de código abierto, en castellano y con métricas publicadas que superan a detectores dedicados previos y a LLMs genéricos con prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.558.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de mmBERT-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT optimizado para eficiencia computacional y contexto largo. Sobre esa base se ha realizado un ajuste completo (full fine-tuning) para la tarea de token classification orientada a detección de PII, con 18 etiquetas de entidad. El pipeline declarado es `token-classification` y la librería es `transformers`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos encoder de clasificación). El autor sí menciona que los siete modelos de la colección esanon se entrenaron con los mismos datos y se evaluaron sobre el mismo banco de pruebas, `esanon-bench`, lo que sugiere un pipeline de entrenamiento homogéneo y reproducible. El repositorio pesa 1,3 GB y el modelo se distribuye en formato safetensors.

## Capacidades

- Detección de datos personales en textos en castellano con 18 tipos de entidad (PERSONA, DNI, NIE, CIF, IBAN, TELEFONO, EMAIL, DIRECCION, entre otros).
- Localización exacta de cada entidad mediante offsets de inicio y fin, lo que permite redacción selectiva.
- Redacción y anonimización directa del texto sustituyendo cada valor por una etiqueta entre corchetes (por ejemplo, `[PERSONA]`, `[DNI]`).
- Soporte de textos en español de España y América, más inglés como idioma secundario declarado.
- Integración con el pipeline estándar de `transformers` (`token-classification` con `aggregation_strategy="simple"`).
- Script auxiliar `esanon.py` de cuarenta líneas que expone funciones `detect` y `redact`.
- Sin capacidad de generación de texto, razonamiento abierto, tool calling ni agentes: es un modelo exclusivamente de clasificación de tokens.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento extendido.

## Casos de uso

- Anonimización previa al envío a LLMs en la nube: el modelo detecta y redacta nombres, DNI, IBAN y direcciones antes de que el texto salga del perímetro de la organización, reduciendo el riesgo de fuga de datos personales en prompts enviados a APIs externas.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso de preprocesado en ETL, permite marcar o eliminar PII antes de almacenar registros en bases de datos analíticas o entornos de desarrollo con datos no productivos.
- Atención al cliente automatizada: en el preprocesado de tickets y conversaciones multi-turno, el modelo localiza y redacta datos personales antes de que los textos se registren en sistemas de ticketing o se incluyan en datasets de entrenamiento.
- Sanidad y documentación clínica: con un F1 de 0,9135 sobre MEDDOCAN (parte C del benchmark), el modelo es adecuado para anonimizar informes clínicos antes de compartirlos con investigadores o almacenarlos en repositorios de datos abiertos.
- Redacción de correos y documentos internos: mediante el script `esanon.py`, un usuario o sistema puede redactar correos antes de reenviarlos a terceros, manteniendo el contexto y sustituyendo solo los valores sensibles por etiquetas.
- Construcción de datasets para entrenamiento: al redactar PII de forma automática, el modelo permite generar corpus de texto utilizables para entrenar otros sistemas sin incurrir en tratamiento de datos personales.
- Moderación y auditoría de contenidos: en plataformas que reciben texto libre de usuarios, el modelo puede señalar qué fragmentos contienen PII para aplicar políticas de retención o avisos al usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre `esanon-bench`, con F1 estricto en textos en castellano y 18 tipos de entidad:

| Dataset | F1 estricto | Notas |
|---|---:|---|
| esanon-bench parte A (sintético) | 0,9860 | Textos en castellano, 18 tipos |
| esanon-bench parte B (escrito por otro LLM) | 0,9837 | 550 textos escritos por un LLM distinto al de entrenamiento |
| esanon-bench parte C (MEDDOCAN) | 0,9135 | Textos clínicos en castellano |

Según la model card, el modelo no produce falsas alarmas en 307 textos sin datos personales. El tiempo por texto reportado es de 26 ms en GPU y 149 ms en CPU. En la parte B, el autor compara con otros detectores: GLiNER2-PII obtiene 0,746 y un Qwen3.5-9B con prompt largo sin fine-tuning alcanza 0,898, frente al 0,9837 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB de pesos más overhead de activaciones, entorno a 2-3 GB para lotes pequeños.
- En fp16/bf16: aproximadamente 0,6 GB de pesos, con un total estimado inferior a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo y también en CPU: el autor reporta 149 ms por texto en CPU y 26 ms en GPU.
- Opciones de despliegue: pipeline de `transformers`, servidor de inferencia con TGI o vLLM (aunque el modelo es encoder, no decoder), y exportación a ONNX para entornos de producción. No se menciona soporte GGUF en la información disponible.
- Throughput estimado: no disponible de forma agregada; con 26 ms por texto en GPU se pueden procesar del orden de 38 textos por segundo por GPU en inferencia secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-mmbert-base | 307,5 M | no disponible | 0,9837 | Apache 2.0 | Hugging Face |
| GLiNER2-PII | no disponible | no disponible | 0,746 | no disponible | no disponible |
| Qwen3.5-9B (prompt, sin fine-tuning) | ~9 B | no disponible | 0,898 | no disponible | no disponible |

La comparativa se limita a los datos que el autor reporta en la model card. No se dispone de información sobre otros detectores de PII en castellano con métricas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo está especializado en castellano; su rendimiento en inglés u otros idiomas no está cuantificado en la información disponible.
- Al ser un encoder de clasificación, no genera texto ni razona: cualquier tarea que requiera comprensión generativa debe combinarse con otro modelo.
- Riesgo de alucinación de entidades: como cualquier NER, puede producir falsos positivos en textos con nombres propios que no son datos personales o falsos negativos en formatos atípicos de DNI, IBAN o direcciones.
- La ventana de contexto no está especificada en la información disponible; para documentos muy largos conviene trocear el texto y gestionar entidades partidas entre fragmentos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo procesa datos personales: su despliegue debe cumplir con el RGPD y normativas equivalentes, incluyendo evaluación de impacto y medidas de seguridad.
- El modelo no sustituye una revisión humana en contextos regulados (sanidad, banca, legal) donde la anonimización incorrecta puede tener consecuencias legales.
- El repositorio tiene pocas descargas y likes en el momento de la ficha, lo que indica un modelo reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de evaluación: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Demo en vídeo: https://huggingface.co/manuelgscom/esanon-mmbert-base/resolve/main/assets/demo.mp4
- Gráfica de precisión frente a velocidad: https://huggingface.co/manuelgscom/esanon-mmbert-base/resolve/main/assets/accuracy-vs-speed.png
- Script auxiliar: https://huggingface.co/manuelgscom/esanon-mmbert-base/blob/main/esanon.py
