# CheezOne/pii-detector-cjk-small

## Resumen

El PII detector para chino, japonés, coreano e inglés (small) es un modelo de clasificación de tokens desarrollado por CheezOne que localiza y etiqueta datos personales en texto multilingüe. Detecta 20 tipos de entidad, entre ellos nombres, teléfonos, documentos nacionales de identidad (身份证), tarjetas bancarias, correos electrónicos, direcciones y fechas. Con unos 140 millones de parámetros, está pensado para ejecutarse en CPU y se distribuye también en formato ONNX (fp32 e int8) para Optimum, ONNX Runtime y transformers.js.

El modelo parte de jhu-clsp/mmBERT-small, un transformer encoder de tipo ModernBERT multilingüe, y se ha afinado específicamente para el espacio CJK, donde la mayoría de los detectores abiertos de PII están centrados en inglés y en formatos europeos. El tokenizador segmenta el chino de forma fina, lo que permite separar apellido y nombre de pila en entidades distintas. Además, el autor publica un generador reproducible de PII con formato real de China continental (documentos de 18 dígitos con checksum válido, móviles 1[3-9], tarjetas UnionPay con Luhn, direcciones con estructura provincial/municipal/distrital).

Su relevancia práctica está en el cumplimiento normativo: sirve para desidentificar logs, conversaciones de atención al cliente y datasets de entrenamiento antes de alimentar modelos mayores, en línea con la Ley de Protección de Información Personal (PIPL) china y normativas equivalentes. La licencia Apache-2.0 y el entrenamiento exclusivo con datos CC-BY-4.0 y sintéticos propios facilitan su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.657.321 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32, ONNX int8 (q8) |
| Idiomas soportados | zh, ja, ko, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-small. Se entrena como clasificador de tokens con esquema BIO para 20 tipos de entidad. El tokenizador, orientado a CJK, realiza una segmentación fina del chino que permite distinguir componentes de nombres compuestos (por ejemplo, 张伟 se separa en apellido y nombre de pila).

Los datos de entrenamiento combinan el dataset público ai4privacy/pii-masking-openpii-1.5m con un corpus sintético propio, CheezOne/pii-synthetic-chinese-japanese-korean-english, que añade PII con formatos reales de China continental: documentos de identidad de 18 dígitos con checksum válido, móviles con prefijo 1[3-9], teléfonos fijos, tarjetas UnionPay con validación Luhn, códigos de crédito social unificado, direcciones con estructura 省/市/区/路/号 y números de pasaporte. El autor declara que solo se usaron datos CC-BY-4.0 y sintéticos generados, sin datos personales reales. No se especifica en la información disponible si hubo RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Detección y etiquetado de 20 tipos de entidad PII: SURNAME, GIVENNAME, TITLE, DATE, TIME, CITY, STREET, BUILDINGNUM, ZIPCODE, TELEPHONENUM, EMAIL, IDCARDNUM, CREDITCARDNUMBER, SOCIALNUM, PASSPORTNUM, DRIVERLICENSENUM, TAXNUM, SEX, AGE, entre otras.
- Clasificación de tokens con esquema BIO, con agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Redacción y anonimización de texto sustituyendo cada entidad por una etiqueta entre corchetes.
- Soporte multilingüe en chino, japonés, coreano e inglés dentro del mismo modelo.
- Inferencia en CPU y en navegador mediante ONNX int8 y transformers.js.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Desidentificación de logs de producción: el modelo se aplica sobre cada línea de log antes de almacenarla o enviarla a un sistema de observabilidad, sustituyendo teléfonos, correos y documentos de identidad por etiquetas. Su tamaño reducido permite procesar flujos continuos en CPU sin GPU dedicada.
- Limpieza de datasets de entrenamiento: antes de usar corpus web o conversaciones reales para afinar un LLM, se pasa el detector para eliminar PII y reducir riesgos legales y de memorización. La licencia Apache-2.0 permite integrarlo en pipelines comerciales.
- Cumplimiento de PIPL en atención al cliente: en transcripciones de chats y correos con clientes chinos, el modelo localiza nombres, direcciones y números de tarjeta para redactarlos antes de que el texto llegue a un modelo generativo o a un sistema de analítica.
- Redacción en el navegador: con transformers.js y el ONNX int8 (unos 230 MB de descarga, cacheada), se puede ejecutar la detección en el cliente para que el texto no salga del dispositivo, útil en formularios y herramientas internas con requisitos estrictos de privacidad.
- Enmascarado de documentos en japonés y coreano: el soporte ja/ko permite tratar currículums, facturas y formularios de contacto en esos idiomas dentro de la misma infraestructura, sin desplegar un modelo por idioma.
- Preprocesado para moderación y auditoría: el etiquetado de entidades sirve para construir informes de exposición de datos personales en grandes volúmenes de texto y para verificar que los procesos de anonimización previos funcionan.
- Integración en pipelines de CI/CD: como paso de validación que comprueba que los artefactos y fixtures de test no contienen PII antes de publicarse.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Conjunto | Métrica | Valor |
|---|---|---|---|
| Detección de PII | openpii-1.5m validation (zh/ja/ko/en, 4k ejemplos) | Entity F1 (span exacto) | 0.9614 |
| Detección de PII | PII chino realista (plantillas retenidas) | Entity F1 (span exacto) | 0.9784 |

El propio autor advierte que estas cifras son optimistas porque los conjuntos de test se construyeron con las mismas plantillas y generadores que los datos de entrenamiento. Sobre un conjunto más realista de 703 documentos redactados por un LLM en estilos distintos (invitaciones, chats, formularios, tickets), con los huecos de PII rellenados programáticamente, el rendimiento global baja a un recall de span exacto del 58,4 % y una precisión del 62,4 %. El desglose por entidad en ese conjunto es el siguiente:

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

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (140,7 M de parámetros, en torno a 560 MB de pesos) y alrededor de 150 MB en int8.
- GPU recomendadas: no necesita GPU; cualquier GPU consumer (RTX 3060, RTX 4090) acelera el procesamiento por lotes, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el ONNX int8 está pensado para CPU y navegador.
- Opciones de despliegue: pipeline de transformers, Optimum con ONNX Runtime (`ORTModelForTokenClassification`), transformers.js en navegador y Node, y servidores de inferencia compatibles con la API de transformers (el tag `endpoints_compatible` así lo indica).
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo (1,4 GB) incluye pesos safetensors y los artefactos ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CheezOne/pii-detector-cjk-small | 140,7 M | zh, ja, ko, en | no disponible | Apache-2.0 | safetensors, ONNX |
| Detectores PII chinos previos citados por el autor | 278-600 M | zh (principalmente) | no disponible | no disponible | no disponible |
| Detectores PII multilingües centrados en inglés/europeo | no disponible | en y lenguas europeas | no disponible | no disponible | no disponible |

La comparativa se limita a lo que menciona la model card: el autor sitúa su modelo frente a detectores chinos de entre 278 y 600 millones de parámetros, con la ventaja de un tamaño menor y un tokenizador que separa apellido y nombre. No se dispone de datos de rendimiento de esos modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de F1 de la model card son optimistas: proceden de conjuntos con las mismas plantillas que el entrenamiento. En documentos de estilos distintos el recall exacto cae al 58,4 % y la precisión al 62,4 %.
- Los correos con dominios tipo `example.com` pierden la parte del dominio; otros dominios funcionan correctamente.
- Los apellidos se pierden con frecuencia cuando el nombre no va seguido de un título.
- Los límites de la entidad TITLE (si se etiqueta 先生 o 様) no coinciden con la convención del conjunto de evaluación, lo que explica parte del bajo recall de esa entidad (9,0 %).
- Entidades con rendimiento muy bajo en el conjunto realista: TAXNUM (recall 10,0 %, precisión 6,7 %), DRIVERLICENSENUM (recall 50,0 %, precisión 22,6 %), SOCIALNUM (precisión 33,9 %) y BUILDINGNUM (precisión 38,4 %). No es fiable para documentos fiscales o de identificación vial sin revisión humana.
- Riesgo de alucinación de entidades: al ser un clasificador de tokens, puede etiquetar como PII fragmentos que no lo son, especialmente en textos con formatos numéricos ambiguos.
- Cobertura lingüística limitada a zh, ja, ko y en; no se ha evaluado en otras lenguas ni en variedades dialectales.
- La longitud de contexto no está documentada; conviene trocear documentos largos en fragmentos antes de la inferencia.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor no ofrece garantías sobre la exactitud en dominios no cubiertos por sus datos; para producción se recomienda validar sobre una muestra propia y combinar con expresiones regulares como respaldo (el propio autor incluye una para correos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/pii-detector-cjk-small
- Demo en el navegador (Space): https://huggingface.co/spaces/CheezOne/pii-detector-demo
- Script de generación de PII china realista: https://huggingface.co/CheezOne/pii-detector-cjk-small/blob/main/scripts/gen_zh_realistic.py
- Dataset sintético: https://huggingface.co/datasets/CheezOne/pii-synthetic-chinese-japanese-korean-english
- Dataset base: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Utilidad `pii.js` para transformers.js: https://huggingface.co/spaces/CheezOne/pii-detector-demo/blob/main/pii.js
