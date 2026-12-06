# ChadTollison/pii-distilbert-v2

## Resumen

pii-distilbert-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto en inglés. Lo desarrolla ChadTollison como fine-tuning de `distilbert-base-cased`, la variante destilada de 6 capas de BERT, y se publica bajo licencia Apache 2.0. El modelo etiqueta con esquema BIO seis tipos de entidades: PERSON, EMAIL, PHONE, SSN, CREDIT_CARD e IP_ADDRESS.

Su propósito es actuar como primera etapa de un pipeline de redacción (redaction) de datos sensibles: detecta candidatos y deja que validadores de formato (checksum de Luhn para tarjetas, reglas estructurales para SSN e IPs) confirmen los tipos estructurados. Es relevante para equipos que necesitan anonimizar logs, tickets o corpus antes de enviarlos a modelos generativos o almacenarlos, con un coste computacional muy bajo gracias a sus 65,2 millones de parámetros.

El modelo se entrenó exclusivamente con 8.000 ejemplos sintéticos generados por plantillas y declara métricas altas en un conjunto de evaluación también sintético. Su tamaño reducido (repo de 0,3 GB) permite desplegarlo en CPU o en GPUs de gama baja, aunque su alcance queda limitado al inglés y a formatos estadounidenses.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parámetros totales | 65.200.909 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT; típicamente 512 tokens, no confirmado en la información proporcionada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT de 6 capas con 65,2 millones de parámetros, inicializado desde `distilbert-base-cased` (vocabulario case-sensitive). La cabeza de clasificación de tokens produce etiquetas BIO para las seis categorías de PII. No se trata de un modelo generativo: su salida es una secuencia de etiquetas por token, lo que lo hace adecuado para tareas de extracción y redacción.

El fine-tuning se realizó sobre 8.000 ejemplos sintéticos generados mediante plantillas, con nombres y formatos variados. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de tarea). La innovación principal es de proceso, no de arquitectura: el autor propone combinar la salida del modelo con validadores deterministas (Luhn para tarjetas, reglas para SSN e IPs) en una etapa posterior del pipeline. El código, la evaluación y un servicio FastAPI están publicados en el repositorio de GitHub del autor.

## Capacidades

- Detección de entidades PII con etiquetado BIO: PERSON, EMAIL, PHONE, SSN, CREDIT_CARD e IP_ADDRESS.
- Extracción de spans a nivel de token para su uso en pipelines de redacción o anonimización.
- Clasificación de tokens compatible con la librería `transformers` (pipeline `token-classification`).
- Integración con validadores externos de formato (checksum de Luhn, reglas estructurales) para reducir falsos positivos en tipos estructurados.
- Funcionamiento en inglés; no se declaran capacidades multilingües.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo discriminativo de clasificación, no generativo.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Redacción de logs de aplicación: el modelo detecta emails, teléfonos e IPs en líneas de log antes de almacenarlas o enviarlas a un sistema de observabilidad, reduciendo la exposición de datos personales en entornos de producción.
- Anonimización previa a entrenamiento de modelos: se ejecuta sobre corpus de texto para enmascarar nombres, emails y números de teléfono antes de usar esos datos en fine-tuning de modelos generativos, cumpliendo requisitos de minimización de datos.
- Cumplimiento de RGPD en pipelines de datos: como etapa de un pipeline ETL, marca los spans de PII para su revisión o eliminación, con la ventaja de que el modelo es pequeño y puede ejecutarse en CPU dentro del mismo flujo.
- Preprocesado de tickets de soporte: se aplica a conversaciones de atención al cliente para eliminar datos sensibles antes de que el texto se envíe a un LLM externo o se archive.
- Detección de tarjetas y SSN en formularios o documentos: combinado con el validador de Luhn para tarjetas y reglas estructurales para SSN, sirve como filtro de candidatos en sistemas de captura de datos que necesitan enmascarar información financiera.
- Servicio de redacción vía API: el autor publica un servicio FastAPI que envuelve el modelo, lo que permite desplegarlo como microservicio interno para que otras aplicaciones soliciten la detección de PII por HTTP.
- Enmascaramiento de IPs en entornos de seguridad: útil para anonimizar direcciones IP en informes de incidentes o datasets de análisis de tráfico antes de compartirlos con terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de evaluación de 1.000 ejemplos con plantillas y nombres no vistos (span-level exact match):

| Configuración | Precisión | Recall | F1 |
|---|---|---|---|
| Modelo solo | 0,97 | 0,98 | 0,97 |
| Modelo + validadores | 0,98 | 0,98 | 0,98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo de clasificación de tokens. Las métricas anteriores proceden de datos sintéticos y no deben extrapolarse a texto real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (65,2 millones de parámetros); en fp16 alrededor de 130 MB de pesos, más overhead de activaciones.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3060 o superiores; también funciona en CPU sin problemas para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso interactivo, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, servicio FastAPI del autor, ONNX Runtime para acelerar en CPU, o integración en contenedores ligeros. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pii-distilbert-v2 | 65,2 M | no disponible | Detección de PII (6 tipos) | Apache 2.0 | Hugging Face |
| distilbert-base-cased | 65,2 M | no disponible | Modelo base genérico | Apache 2.0 | Hugging Face |
| Modelos NER genéricos tipo spaCy | variable | no disponible | NER general (no específico de PII) | variable | Librerías locales |

No se dispone de datos de benchmarks comparativos con alternativas específicas de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con datos sintéticos; el rendimiento en texto real será previsiblemente inferior al 0,97-0,98 de F1 declarado.
- Solo cubre formatos estadounidenses (SSN, teléfonos de EE. UU., prefijo Visa); no detecta formatos europeos como DNI, NIE, IBAN o teléfonos españoles.
- No verifica checksums por sí mismo; para números de tarjeta debe combinarse con un validador de Luhn.
- Tiende a etiquetar como PERSON palabras capitalizadas al inicio de frase, lo que genera falsos positivos.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación no aplicable (modelo discriminativo), pero sí de falsos positivos y falsos negativos en la detección.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción; se recomienda evaluar con datos propios antes de desplegarlo.
- No se documentan sesgos específicos más allá de la limitación de formatos estadounidenses y del sesgo hacia nombres capitalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChadTollison/pii-distilbert-v2
- Repositorio GitHub con código, evaluación y servicio FastAPI: https://github.com/chadtollison/PII-Detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
