# manuelgscom/esanon-mrbert-es

## Resumen

`esanon-mrbert-es` es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales (PII) en textos en castellano de España y América. Lo desarrolla el autor `manuelgscom` como parte de la colección `esanon`, un conjunto de siete modelos centrados en privacidad y anonimización, y se distribuye con licencia Apache 2.0. El modelo es un ajuste completo (full fine-tune) de `BSC-LT/MrBERT-es`, el encoder tipo RoBERTa entrenado por el Barcelona Supercomputing Center para español.

El modelo resuelve un problema concreto de cumplimiento normativo: identificar y localizar hasta 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones, correos electrónicos, etc.) antes de que un texto se almacene, se comparta o se envíe a un LLM en la nube. A diferencia de enfoques basados en LLMs generativos con prompts largos, `esanon-mrbert-es` es un encoder de 150 millones de parámetros que ofrece latencia de milisegundos y un formato de salida estructurado (spans con inicio, fin y tipo de entidad) directamente consumible por pipelines de redacción.

Su relevancia actual radica en que combina un rendimiento alto en detección de PII en español (F1 estricto de 0,991, 0,981 y 0,925 en las tres partes de `esanon-bench`) con un coste de inferencia muy bajo (25 ms en GPU, 131 ms en CPU por texto), lo que lo hace viable para procesar volúmenes grandes de documentos en entornos de producción con requisitos de RGPD.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / RoBERTa-like, base `BSC-LT/MrBERT-es`) |
| Parametros totales | 150.272.293 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamaño del repo | 0,6 GB |
| Modelo base | BSC-LT/MrBERT-es |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `BSC-LT/MrBERT-es`, un encoder basado en la arquitectura ModernBERT adaptada al español por el Barcelona Supercomputing Center. La tarea de ajuste es token classification con 18 tipos de entidad PII, lo que produce una cabeza de clasificación sobre la representación contextual del encoder. El modelo devuelve spans con posición de inicio, posición de fin y etiqueta de tipo de entidad, lo que permite tanto la detección como la redacción posterior.

El autor indica que el modelo fue entrenado con ajuste completo y que todos los modelos de la colección `esanon` se entrenaron sobre los mismos datos y se evaluaron una sola vez sobre el mismo banco de pruebas, `esanon-bench`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a token classification). Tampoco se documentan innovaciones técnicas específicas más allá del propio ajuste supervisado. La model card menciona que el modelo no produce falsas alarmas en 307 textos sin datos personales, lo que sugiere un cuidado explícito en el equilibrio de la clase negativa durante el entrenamiento.

## Capacidades

- Detección de datos personales en textos en castellano de España y América, con localización exacta (spans de inicio y fin) de cada entidad.
- Cobertura de 18 tipos de entidad PII, entre los que se incluyen nombres de persona, DNI, NIE, CIF, IBAN, teléfonos, direcciones, correos electrónicos y otros doce tipos adicionales.
- Salida estructurada en formato de spans (`start`, `end`, `type`, `text`), directamente consumible por pipelines de redacción y anonimización.
- Capacidad de redacción: el script `esanon.py` incluido en el repo sustituye cada entidad detectada por una etiqueta entre corchetes (`[PERSONA]`, `[DNI]`, `[IBAN]`, etc.).
- Soporte multilingüe limitado a español e inglés, según los metadatos del modelo.
- Integración directa con el pipeline `token-classification` de `transformers` con `aggregation_strategy="simple"`.
- No dispone de modo de razonamiento, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de clasificación de tokens, no generativo.

## Casos de uso

- Anonimización previa a almacenamiento: antes de persistir un texto en una base de datos o un sistema de logs, el modelo detecta y localiza los datos personales para sustituirlos por etiquetas, reduciendo el riesgo de incumplimiento del RGPD.
- Redacción previa al envío a un LLM en la nube: en pipelines RAG o de asistentes conversacionales, el modelo actúa como filtro de entrada que elimina PII antes de que el prompt salga del perímetro de la organización, con una latencia de 25 ms en GPU.
- Procesamiento de documentación sanitaria o legal: el modelo se ha evaluado sobre MEDDOCAN (parte C de `esanon-bench`), un corpus de documentos clínicos en español, por lo que es adecuado para anonimizar informes médicos o expedientes antes de su análisis.
- Cumplimiento de solicitudes de derecho al olvido: localización sistemática de identificadores personales en corpus históricos para construir índices de qué documentos contienen PII y qué tipo de dato.
- Enmascarado en atención al cliente: redacción de transcripciones de chats y correos antes de enviarlos a herramientas de analítica o de calidad, manteniendo la estructura del texto para su posterior revisión.
- Construcción de datasets de entrenamiento conformes: filtrado de PII en corpus recopilados de la web antes de publicarlos o de usarlos para entrenar otros modelos, con evaluación de falsos positivos sobre textos sin datos.
- Auditoría de fugas de información: análisis por lotes de repositorios documentales para detectar DNI, IBAN o direcciones expuestas accidentalmente en informes o exportaciones.
- Integración en pipelines de CI/CD documental: verificación automática de que los artefactos generados (informes, exportaciones, correos plantilla) no contienen datos personales reales antes de su publicación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Dataset | Configuración | Métrica | Valor |
|---|---|---|---|
| esanon-bench (parte A, sintética) | part_a / test | Strict F1, textos en español, 18 tipos | 0,9911 |
| esanon-bench (parte B, escrita por otro LLM) | part_b / test | Strict F1, textos en español, 18 tipos | 0,9814 |
| esanon-bench (parte C, MEDDOCAN) | — | Strict F1, textos en español, 18 tipos | 0,9246 |

Datos adicionales aportados en la model card:

| Métrica | Valor |
|---|---|
| Falsas alarmas en 307 textos sin datos personales | Ninguna |
| Tiempo por texto en GPU | 25 ms |
| Tiempo por texto en CPU | 131 ms |
| Tamaño del modelo | 150M parámetros, 601 MB |

Según la model card, en la parte B del benchmark el mejor detector dedicado medido (GLiNER2-PII) obtiene 0,746, y un Qwen3.5-9B con prompt largo y sin fine-tune obtiene 0,898, frente al 0,981 de `esanon-mrbert-es`.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 600 MB de pesos más overhead de activaciones, en torno a 1-1,5 GB en total para lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 300 MB de pesos más overhead, en torno a 0,8-1 GB en total.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y también en CPU, con 131 ms por texto medidos en CPU según el autor.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso interactivo, cualquier GPU con al menos 2 GB de VRAM libre.
- Opciones de despliegue: pipeline `token-classification` de `transformers`, script `esanon.py` proporcionado por el autor, y servidores de inferencia compatibles con modelos `transformers` (por ejemplo, TGI o endpoints de Hugging Face, ya que el modelo está marcado como `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: 25 ms por texto en GPU y 131 ms por texto en CPU, según la model card. No se especifica el hardware exacto empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en parte B (F1 estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| esanon-mrbert-es | Encoder token classification | 150M | No disponible | 0,981 | Apache 2.0 | Hugging Face |
| GLiNER2-PII | Detector dedicado de PII | No disponible | No disponible | 0,746 | No disponible | No disponible |
| Qwen3.5-9B (prompt largo, sin fine-tune) | LLM generativo | 9B (aprox.) | No disponible | 0,898 | No disponible | No disponible |

La comparativa se limita a los modelos medidos en el mismo banco de pruebas según la model card del autor. No se dispone de datos de otros detectores de PII en español (por ejemplo, modelos basados en BETO o en RoBERTa) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible. Al estar entrenado sobre datos sintéticos y generados por LLM (partes A y B de `esanon-bench`), puede presentar sesgos de distribución respecto a textos reales de dominios muy específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades; el autor reporta cero falsas alarmas en 307 textos sin PII, pero no se detalla la tasa de falsos negativos por tipo de entidad.
- Limitaciones de contexto o idioma: el modelo está orientado a español (España y América) e inglés; no se documenta la longitud máxima de contexto soportada, lo que es relevante para textos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el `model-index`). El pipeline de `transformers` devuelve el espacio previo a la palabra como parte del span, por lo que es necesario aplicar un recorte (trim) de espacios para obtener los spans medidos, tal como indica la model card. La cuantización no está documentada, por lo que el despliegue en entornos con restricciones de memoria debe validarse empíricamente.
- El modelo es un encoder discriminativo: no genera texto ni razona; su uso debe limitarse a la tarea de detección de entidades para la que fue ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mrbert-es
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Dataset de evaluación: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Script de inferencia: https://huggingface.co/manuelgscom/esanon-mrbert-es/blob/main/esanon.py
- Demo en vídeo: https://huggingface.co/manuelgscom/esanon-mrbert-es/resolve/main/assets/demo.mp4
