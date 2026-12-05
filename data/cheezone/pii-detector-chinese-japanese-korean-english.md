# CheezOne/pii-detector-chinese-japanese-korean-english

## Resumen

El modelo `CheezOne/pii-detector-chinese-japanese-korean-english` es un detector de información personal identificable (PII) basado en `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT adaptado a múltiples idiomas. Está desarrollado por el usuario CheezOne y se distribuye con licencia Apache-2.0. Resuelve el problema de la detección y etiquetado de datos personales en textos en chino, japonés, coreano e inglés, un ámbito tradicionalmente dominado por modelos centrados en inglés y lenguas europeas.

El modelo tiene aproximadamente 140,6 millones de parámetros y emplea una arquitectura transformer encoder con token-classification (etiquetado BIO). Su principal valor diferencial es el enfoque en lenguas CJK: el tokenizador segmenta el chino de forma fina, lo que permite distinguir componentes como el apellido (SURNAME) y el nombre propio (GIVENNAME) dentro de un mismo nombre chino. Detecta 20 tipos de entidad, entre ellos nombres, teléfonos, documentos de identidad, tarjetas bancarias, correos electrónicos, direcciones y fechas.

Es relevante ahora porque se publica con pesos Apache-2.0, exportación a ONNX (fp32 e int8) y compatibilidad con transformers.js para ejecución en navegador, lo que lo hace adecuado para tareas de desidentificación en pipelines de limpieza de datos, registros y cumplimiento normativo como la PIPL china. El repositorio ocupa 1,4 GB e incluye pesos safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT vía mmBERT-small), token-classification |
| Parámetros totales | 140.657.321 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 y int8 (ONNX); safetensors en precisión original |
| Idiomas soportados | zh, ja, ko, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingüe de la familia ModernBERT. Sobre esa base se ha realizado un ajuste fino para token-classification con etiquetas BIO orientadas a la detección de PII. El tokenizador está optimizado para segmentar texto chino de forma granular, lo que permite etiquetar por separado apellido y nombre propio en nombres chinos.

El entrenamiento combina el conjunto público `ai4privacy/pii-masking-openpii-1.5m` (CC-BY-4.0) con un conjunto sintético propio, `CheezOne/pii-synthetic-chinese-japanese-korean-english`, generado mediante un script reproducible que produce identificadores con formato real de China continental: documentos de identidad de 18 dígitos con checksum válido, móviles con prefijo `1[3-9]`, teléfonos fijos, tarjetas UnionPay con validación Luhn, códigos unificados de crédito social, direcciones con estructura provincia/ciudad/distrito/carretera/número y números de pasaporte. Según la model card, no se emplearon datos personales reales. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Detección y etiquetado de 20 tipos de entidad PII: SURNAME, GIVENNAME, TITLE, DATE, TIME, CITY, STREET, BUILDINGNUM, ZIPCODE, TELEPHONENUM, EMAIL, IDCARDNUM, CREDITCARDNUMBER, SOCIALNUM, PASSPORTNUM, DRIVERLICENSENUM, TAXNUM, SEX y AGE, entre otras.
- Token-classification con etiquetas BIO y agregación de entidades mediante `aggregation_strategy="simple"`.
- Soporte multilingüe en chino, japonés, coreano e inglés, con especial atención a formatos de identificación de China continental.
- Exportación a ONNX (fp32 e int8) para Optimum y ONNX Runtime.
- Compatibilidad con transformers.js para ejecución en navegador y Node (descarga int8 de aproximadamente 230 MB).
- Función de redacción/anonimización mediante reemplazo de entidades por marcadores como `[SURNAME]` o `[CREDITCARDNUMBER]`.
- No dispone de tool calling, capacidades de agente, visión ni audio; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Limpieza de datos para entrenamiento de LLM: el modelo permite recorrer grandes corpus en chino, japonés, coreano e inglés y sustituir entidades PII por marcadores antes de usar los textos en el preentrenamiento o el ajuste fino, reduciendo el riesgo de memorización de datos personales.
- Desidentificación de registros y logs: integrado en pipelines de logging, etiqueta y redacta teléfonos, correos y documentos de identidad en tiempo de escritura, con la ventaja de que el formato ONNX int8 permite ejecución en CPU.
- Cumplimiento de la PIPL y normativas de privacidad: sirve como capa de detección previa a la exportación o al almacenamiento de textos con datos personales de ciudadanos chinos, cubriendo formatos locales como el documento de identidad de 18 dígitos o las tarjetas UnionPay.
- Redacción en atención al cliente: en conversaciones multi-turno con clientes de habla china, japonesa o coreana, permite enmascarar nombres, direcciones y números de tarjeta antes de almacenar o analizar los transcripts.
- Ejecución en navegador para formularios: gracias a transformers.js y al ONNX int8, puede validar y resaltar PII directamente en el cliente sin enviar el texto al servidor, lo que encaja en aplicaciones web de gestión documental.
- Anonimización de documentos jurídicos o médicos: permite preprocesar expedientes en los cuatro idiomas soportados y sustituir identificadores antes de compartirlos con terceros o con sistemas de análisis.
- Filtrado previo en pipelines de moderación y DLP: como clasificador rápido en CPU, puede actuar como primera etapa que marque documentos sospechosos de contener PII y derive el resto a revisión humana o a modelos mayores.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card; no están verificados de forma independiente.

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| PII detection | openpii-1.5m validation (zh/ja/ko/en, 4k ejemplos) | Entity F1 (span exacto) | 0,9614 |
| PII detection | Chinese PII realista (plantillas no vistas) | Entity F1 (span exacto) | 0,9784 |

La propia model card advierte que estas cifras proceden de conjuntos construidos con las mismas plantillas y generadores que los datos de entrenamiento, por lo que son optimistas. Sobre un conjunto adicional de 703 documentos redactados por un LLM en estilos distintos (invitaciones, chats, formularios, tickets), con spans de referencia exactos, el autor reporta un recall exacto global del 58,4 % y una precisión exacta del 62,4 %. El desglose por entidad incluye, entre otros:

| Entidad | n | Recall exacto % | Precisión exacta % |
|---|---|---|---|
| SURNAME | 575 | 64,3 | 83,0 |
| GIVENNAME | 526 | 62,9 | 57,8 |
| TITLE | 465 | 9,0 | 51,9 |
| DATE | 251 | 63,7 | 68,1 |
| CITY | 183 | 63,4 | 52,5 |
| BUILDINGNUM | 165 | 55,2 | 38,4 |
| STREET | 162 | 73,5 | 58,9 |
| TELEPHONENUM | 157 | 95,5 | 80,2 |
| EMAIL | 130 | 91,5 | 89,5 |
| ZIPCODE | 93 | 81,7 | 69,7 |
| TIME | 73 | 68,5 | 63,3 |
| IDCARDNUM | 47 | 46,8 | 95,7 |
| SEX | 38 | 42,1 | 80,0 |
| CREDITCARDNUMBER | 37 | 75,7 | 58,3 |
| SOCIALNUM | 29 | 65,5 | 33,9 |
| PASSPORTNUM | 28 | 71,4 | 58,8 |
| AGE | 27 | 96,3 | 44,1 |
| DRIVERLICENSENUM | 24 | 50,0 | 22,6 |
| TAXNUM | 20 | 10,0 | 6,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,6 GB para los pesos (140,6 M de parámetros); en int8, en torno a 0,15 GB. El repositorio completo ocupa 1,4 GB por incluir safetensors y exportaciones ONNX.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda muy sobredimensionada para este modelo. El caso de uso natural es CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU moderna, y también en CPU sin GPU.
- Opciones de despliegue: transformers (pipeline de token-classification), Optimum con ONNX Runtime, transformers.js en navegador o Node, y servidores de inferencia basados en transformers.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. El autor indica que es "suficientemente rápido para CPU" y que la versión int8 de transformers.js descarga aproximadamente 230 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| CheezOne/pii-detector-chinese-japanese-korean-english | 140,6 M | zh, ja, ko, en | no disponible | Apache-2.0 | PII CJK-first, ONNX y navegador |
| Modelos PII chinos existentes citados en la model card | 278 M–600 M | zh (principalmente) | no disponible | no disponible | PII en chino |
| Modelos PII abiertos centrados en inglés y lenguas europeas | no disponible | en y europeas | no disponible | no disponible | PII en inglés y Europa |

La comparativa se limita a lo que menciona la model card: el autor sitúa su modelo frente a detectores PII chinos de entre 278 M y 600 M de parámetros, destacando un tamaño menor con un tokenizador más fino para chino, y frente a la mayoría de detectores PII abiertos, orientados a inglés y lenguas europeas. No se dispone de datos de benchmarks cruzados con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones F1 de la tabla principal proceden de conjuntos generados con las mismas plantillas que el entrenamiento y son optimistas; en documentos de estilos distintos el recall exacto cae al 58,4 % y la precisión al 62,4 %.
- Los correos con dominios tipo `example.com` pierden la parte del dominio.
- Los apellidos se pierden con frecuencia cuando el nombre no va seguido de un título.
- Los límites de la entidad TITLE (por ejemplo, si se etiqueta 先生 o 様) no coinciden con la convención del conjunto de evaluación.
- Entidades con rendimiento muy bajo en el conjunto realista: TAXNUM (recall 10,0 %, precisión 6,7 %), TITLE (recall 9,0 %), DRIVERLICENSENUM (precisión 22,6 %) y SOCIALNUM (precisión 33,9 %).
- Riesgo de alucinación de entidades: la precisión de BUILDINGNUM (38,4 %) y AGE (44,1 %) indica falsos positivos frecuentes en esos tipos.
- El modelo está especializado en formatos de China continental; los identificadores de otros países de habla china, Japón o Corea pueden no ajustarse a los patrones aprendidos.
- La longitud de contexto no está documentada; al ser un encoder ModernBERT, se espera una ventana limitada, pero no se confirma en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de la detección; en producción conviene combinarlo con reglas y revisión humana.
- No se han publicado datos sobre sesgos demográficos ni sobre el rendimiento por subgrupos de población.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english
- Demo en el navegador: https://huggingface.co/spaces/CheezOne/pii-detector-demo
- Script de generación de PII sintética: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english/blob/main/scripts/gen_zh_realistic.py
- Utilidad `pii.js` del Space de demostración: https://huggingface.co/spaces/CheezOne/pii-detector-demo/blob/main/pii.js
- Conjunto de datos sintético: https://huggingface.co/datasets/CheezOne/pii-synthetic-chinese-japanese-korean-english
- Conjunto de datos base: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
