# CheezOne/pii-detector-zh-ja-ko-en

## Resumen

El modelo `pii-detector-zh-ja-ko-en` es un detector de información personal identificable (PII) basado en `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT adaptado a múltiples idiomas. Lo desarrolla el usuario CheezOne y está pensado para localizar y etiquetar datos personales en textos en chino, japonés, coreano e inglés: nombres, teléfonos, números de identificación nacional, tarjetas bancarias, correos electrónicos, direcciones y fechas, con un total de 20 tipos de entidad.

Su relevancia actual radica en su enfoque explícito hacia el ámbito CJK, un terreno poco cubierto por los modelos abiertos de detección de PII, que suelen estar centrados en inglés y lenguas europeas. Con aproximadamente 140 millones de parámetros, ofrece un equilibrio entre precisión y coste computacional que permite ejecutarlo en CPU, algo poco habitual en modelos de este tipo.

Se distribuye con licencia Apache-2.0, incluye pesos en safetensors y exportaciones ONNX (fp32 e int8) para Optimum, ONNX Runtime y transformers.js, lo que facilita su despliegue tanto en servidor como en navegador. Está entrenado exclusivamente con datos sintéticos y conjuntos con licencia CC-BY-4.0, sin datos personales reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parámetros totales | 140.657.321 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, int8 (ONNX cuantizado) |
| Idiomas soportados | Chino (zh), japonés (ja), coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT orientado a multilingüismo. Sobre esa base se ha realizado un ajuste fino para token classification con esquema BIO, con 20 tipos de entidad PII. El tokenizador está adaptado para segmentar el chino con granularidad fina, de modo que nombres como `张伟` se dividen en `张` (apellido) y `伟` (nombre), lo que permite etiquetar correctamente las partes de un nombre chino.

El entrenamiento combina el conjunto público `ai4privacy/pii-masking-openpii-1.5m` (licencia CC-BY-4.0) con un corpus sintético propio, `CheezOne/pii-synthetic-chinese-japanese-korean-english`, generado mediante un script reproducible que produce formatos reales de China continental: números de identificación de 18 dígitos con checksum válido, móviles con prefijo `1[3-9]`, teléfonos fijos, tarjetas UnionPay con validación Luhn, códigos de crédito social unificado, direcciones con estructura provincia/ciudad/distrito/carretera/número y números de pasaporte. No se han empleado datos personales reales. La model card no detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Detección y etiquetado de 20 tipos de entidad PII: apellidos, nombres, títulos, fechas, horas, ciudades, calles, números de edificio, códigos postales, teléfonos, correos electrónicos, números de identificación, tarjetas de crédito, números de pasaporte, números de seguridad social, permisos de conducir, números fiscales, edad, sexo y otros.
- Token classification con esquema BIO, con agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Redacción y anonimización de texto: sustitución de entidades detectadas por marcadores como `[SURNAME]` o `[CREDITCARDNUMBER]`.
- Soporte multilingüe en chino, japonés, coreano e inglés dentro del mismo modelo.
- Ejecución en CPU y en navegador mediante ONNX int8 y transformers.js.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: es un modelo discriminativo de etiquetado, no generativo.
- No soporta visión ni audio.

## Casos de uso

- Limpieza de datos para entrenamiento de modelos: el detector permite eliminar o enmascarar PII de corpus multilingües antes de usarlos en el preentrenamiento o ajuste fino de modelos generativos, reduciendo el riesgo de memorización de datos personales.
- Desensibilización de logs de servidor: integrado como paso previo al almacenamiento, etiqueta teléfonos, correos y números de identificación en las trazas, de modo que los logs queden libres de datos personales sin perder estructura útil para depuración.
- Cumplimiento de la PIPL y el RGPD en atención al cliente: en conversaciones multi-turno con usuarios chinos, japoneses o coreanos, el modelo detecta y redacta datos personales antes de que las transcripciones se almacenen o se envíen a sistemas externos.
- Anonimización en el navegador: gracias a la exportación int8 para transformers.js, se puede ejecutar la detección en el propio cliente, de forma que el texto nunca sale del dispositivo del usuario, lo que resulta adecuado para formularios y chats con requisitos estrictos de privacidad.
- Preprocesado de documentos para pipelines de OCR y extracción: tras el reconocimiento de texto en documentos escaneados en CJK, el modelo localiza y marca los campos sensibles antes de indexarlos en un sistema de búsqueda o archivado.
- Enmascarado en herramientas de soporte interno: en paneles de agentes o sistemas de tickets, se redactan automáticamente los datos de los clientes en las vistas de personal no autorizado, aplicando una política de mínimo privilegio sobre la información.
- Filtrado previo en moderación de contenido: combinado con otros clasificadores, permite separar mensajes que contienen PII y aplicarles un tratamiento distinto (retención limitada, revisión manual) frente al resto del tráfico.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| openpii-1.5m validation (zh/ja/ko/en, 4k ejemplos) | Entity F1 (span exacto) | 0,9614 |
| Chinese PII realista (plantillas retenidas) | Entity F1 (span exacto) | 0,9784 |

El propio autor advierte que estas cifras son optimistas porque los conjuntos de prueba se construyeron con las mismas plantillas y generadores que los de entrenamiento. Sobre un conjunto más realista de 703 documentos redactados por un LLM en estilos distintos (invitaciones, chats, formularios, tickets), con spans dorados exactos, el rendimiento cae de forma notable: recall exacto global del 58,4 % y precisión exacta del 62,4 %. El desglose por entidad es el siguiente:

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

- VRAM estimada para inferencia: en fp32, alrededor de 0,6 GB para los pesos (140 M de parámetros); en int8, en torno a 0,15 GB. Con activaciones y overhead del runtime, un despliegue típico consume menos de 1 GB en fp32 y menos de 0,5 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria sirve; una RTX 3060, RTX 4090, A100 o H100 están sobradimensionadas para este modelo y se usarían solo por agregación de carga.
- Cabe en cualquier GPU de consumo e incluso en CPU. La model card indica explícitamente que es lo bastante rápido para ejecutarse en CPU.
- Opciones de despliegue: transformers con `pipeline("token-classification")`, Optimum con ONNX Runtime (`ORTModelForTokenClassification`), transformers.js en navegador o Node (descarga de aproximadamente 230 MB en int8), y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y la naturaleza de la tarea, se espera un coste por documento bajo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| CheezOne/pii-detector-zh-ja-ko-en | 140 M | zh, ja, ko, en | No disponible | Apache-2.0 | Enfoque CJK, ONNX int8, ejecución en navegador |
| Modelos chinos de PII citados por el autor (sin identificar) | 278 M – 600 M | zh principalmente | No disponible | No disponible | Según la model card, son los detectores chinos abiertos existentes; mayor tamaño y sin cobertura de japonés ni coreano |
| Detectores PII multilingües centrados en inglés y lenguas europeas | No disponible | en y lenguas europeas | No disponible | No disponible | La model card los describe como la mayoría de los modelos abiertos de PII; no cubren bien CJK |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de F1 de la model card (0,96 y 0,98) son optimistas: proceden de conjuntos construidos con las mismas plantillas que el entrenamiento. En documentos con estilos distintos, el recall exacto baja al 58,4 % y la precisión al 62,4 %.
- Los títulos (`TITLE`) tienen un recall muy bajo (9,0 %) en el conjunto realista, y los números fiscales (`TAXNUM`) rinden mal tanto en recall (10,0 %) como en precisión (6,7 %).
- Los correos con dominios del estilo `example.com` pierden la parte del dominio; otros dominios funcionan correctamente.
- Los apellidos se pierden con frecuencia cuando el nombre no va seguido de un título.
- Los límites de `TITLE` no coinciden con la convención del conjunto de evaluación (por ejemplo, si se etiqueta 先生 o 様), lo que afecta a la medición.
- La model card no detalla sesgos conocidos ni el número de tokens de entrenamiento; al entrenarse solo con datos sintéticos y CC-BY-4.0, el modelo puede no reflejar la distribución real de PII en dominios muy específicos.
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto libre, pero puede producir falsos positivos que redacten fragmentos legítimos, lo que conviene mitigar con un umbral de confianza (`min_score`) y revisión en flujos críticos.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la validación frente a la PIPL o el RGPD es responsabilidad del integrador.
- Para producción, conviene evaluar el modelo sobre una muestra representativa del dominio propio antes de confiar en las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/pii-detector-zh-ja-ko-en
- Demo en el navegador: https://huggingface.co/spaces/CheezOne/pii-detector-demo
- Script de generación de datos sintéticos: https://huggingface.co/CheezOne/pii-detector-zh-ja-ko-en/blob/main/scripts/gen_zh_realistic.py
- Utilidad `pii.js` para spans y redacción: https://huggingface.co/spaces/CheezOne/pii-detector-demo/blob/main/pii.js
- Conjunto de datos sintético: https://huggingface.co/datasets/CheezOne/pii-synthetic-chinese-japanese-korean-english
- Conjunto de datos base: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
