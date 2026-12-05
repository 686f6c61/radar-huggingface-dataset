# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos multilingües. Lo desarrolla el autor independiente coo-quack como un fine-tuning del modelo base jhu-clsp/mmBERT-base, un encoder de arquitectura ModernBERT de aproximadamente 307 millones de parámetros. El modelo identifica entidades como nombres de personas, correos electrónicos, teléfonos, direcciones postales, documentos de identidad, tarjetas de crédito y cuentas bancarias, devolviendo los resultados como spans de caracteres.

La relevancia del modelo radica en su enfoque práctico para el cumplimiento normativo: además de la cabeza de token classification, incorpora dos cabezas adicionales que evalúan el documento completo, asignando un nivel de sensibilidad (`none`, `low`, `high`) y clasificándolo en 19 categorías de información personal. Los niveles siguen criterios del RGPD europeo, la ley japonesa de protección de información personal y la CPRA californiana. Está pensado para integrarse en la herramienta de línea de comandos pii-sentinel, que añade reglas regex y ejecuta todo localmente, sin enviar datos a servicios externos.

El modelo cubre ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español) y se distribuye con licencia MIT. Su tamaño contenido (307 millones de parámetros) y su naturaleza de encoder lo hacen adecuado para despliegues en CPU o GPU de consumo, aunque su ventana de entrenamiento de 1024 tokens obliga a fragmentar documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clase `ModernBertForTokenClassification` |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (BIO tagging) + cabezas de documento |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 3.7 GB |
| Libreria | transformers (probado con transformers 5.18 y torch 2.14) |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-base, un encoder de la familia ModernBERT que incorpora mejoras sobre el transformer clasico: atencion con rotatory positional embeddings (RoPE), alternancia entre atencion global y local, y un preentrenamiento orientado a contextos largos. Sobre esta base se anaden tres cabezas: una cabeza de token classification con etiquetas BIO para los grupos de entidades (PERSON, EMAIL, PHONE, ADDRESS, CREDIT_CARD, BANK_ACCOUNT, NATIONAL_ID, PASSPORT_LICENCE, DATE_OF_BIRTH, entre otros), y dos cabezas a nivel de documento que predicen el nivel de sensibilidad y las 19 categorias de informacion personal.

El fine-tuning se realizo sobre ventanas de 1024 tokens. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo discriminativo de este tipo). Tampoco se especifica si hubo aumento de datos o estrategias de balanceo de clases. La model card indica que el modelo distingue entidades personales de entidades corporativas o genericas (por ejemplo, EMAIL frente a EMAIL_GENERIC, PHONE frente a PHONE_CORPORATE), lo que sugiere un etiquetado cuidadoso orientado a reducir falsos positivos en contextos empresariales.

## Capacidades

- Deteccion de nombres de personas (nombre completo, apellido o nombre de pila, alias que refieran a una persona concreta).
- Deteccion de correos electronicos personales y distincion de direcciones genericas de rol (support@, info@).
- Deteccion de numeros de telefono personales y corporativos.
- Deteccion de direcciones postales a nivel de calle, con distincion entre direcciones personales y corporativas.
- Deteccion de documentos de identidad: numero individual japones (MY_NUMBER), identificadores nacionales, pasaporte y carnet de conducir.
- Deteccion de numeros de tarjeta de credito y cuentas bancarias.
- Deteccion de fechas de nacimiento.
- Clasificacion del documento completo en nivel de sensibilidad (`none`, `low`, `high`).
- Clasificacion en 19 categorias de informacion personal (salud, datos biometricos, religion, opinion politica, orientacion sexual, situacion migratoria, antecedentes penales, etc.).
- Capacidad multilingue en ocho idiomas.
- Integracion con la herramienta pii-sentinel para analisis completo de documentos, reglas regex y ejecucion local.

## Casos de uso

- Cumplimiento del RGPD en pipelines de datos: el modelo puede escanear conjuntos de datos antes de compartirlos con terceros, marcando documentos con nivel `high` para revision manual. Su capacidad de clasificar por categorias permite priorizar los datos de salud o biometricos, que requieren proteccion reforzada.
- Redaccion de documentos legales o medicos: antes de publicar un documento, el modelo detecta nombres, direcciones y numeros de identificacion que deben anonimizarse, reduciendo el riesgo de filtraciones accidentales.
- Monitorizacion de logs de aplicaciones: al procesar registros de servidor, el modelo identifica direcciones IP asociadas a personas, correos electronicos y numeros de telefono que no deberian persistir en texto plano, permitiendo aplicar politicas de retencion.
- Filtrado de mensajes en atencion al cliente: en un sistema de ticketing, el modelo puede marcar conversaciones que contengan datos sensibles (salud, situacion migratoria) para que se gestionen con protocolos especificos y no se almacenen en sistemas no cifrados.
- Deteccion de fugas en correos electronicos corporativos: integrado en una pasarela de correo, el modelo puede alertar cuando un empleado envia un mensaje con numeros de tarjeta o documentos de identidad, actuando como capa de prevencion de perdida de datos (DLP).
- Preparacion de datasets para entrenamiento de modelos: antes de usar un corpus para fine-tuning, el modelo permite identificar y eliminar PII, reduciendo el riesgo de que el modelo final memorice y reproduzca datos personales.
- Auditoria de bases de datos heredadas: el modelo puede analizar volcados de texto de sistemas antiguos para localizar campos que contengan informacion personal no inventariada, facilitando la clasificacion y el tratamiento conforme a la normativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion, pero no se han proporcionado las metricas numericas (precison, recall, F1) en la informacion accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (307 millones de parametros x 4 bytes), unos 0,6 GB en fp16 y alrededor de 0,3 GB en cuantizacion de 8 bits. El repositorio ocupa 3,7 GB, lo que sugiere que puede incluir pesos en multiples precisiones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Una NVIDIA RTX 3060, RTX 4060 o superior funciona sin problemas. Para procesamiento por lotes a gran escala, una A100 o H100 ofrece mayor throughput, aunque el modelo es lo bastante pequeno como para que una GPU de consumo sea suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM. Tambien es viable en CPU para documentos individuales, aunque con mayor latencia.
- Opciones de despliegue: transformers (pipeline de token-classification), la herramienta pii-sentinel (via uvx), y potencialmente ONNX Runtime o servidores de inferencia compatibles con transformers. No se mencionan integraciones con vLLM o llama.cpp, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible. Al ser un encoder de 307 millones de parametros, se espera una latencia de decenas de milisegundos por ventana de 1024 tokens en GPU moderna y de cientos de milisegundos en CPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| coo-quack/mmBERT-pii-sentinel | 307 M | 1024 tokens | 8 | Token classification + clasificacion de documento | MIT |
| Microsoft Presidio (spaCy + regex) | Variable (depende del modelo NER) | Depende del modelo base | Multiples via modelos | Deteccion de PII basada en reglas y NER | MIT |
| dslim/bert-base-NER | 110 M | 512 tokens | Ingles principalmente | NER generico (PER, ORG, LOC, MISC) | MIT |
| jhu-clsp/mmBERT-base | 307 M | 8192 tokens (preentrenamiento) | Multiples | Modelo base (no especializado) | MIT |

La comparativa con Presidio es la mas directa en cuanto a proposito: Presidio combina reconocedores basados en reglas con modelos NER y es el estandar de facto para deteccion de PII. mmBERT-pii-sentinel ofrece un modelo unico integrado con etiquetas especificas de PII y clasificacion de sensibilidad, lo que simplifica el despliegue, aunque Presidio cuenta con un ecosistema mas amplio y mayor madurez. Frente a dslim/bert-base-NER, el modelo de coo-quack esta especializado en PII y cubre mas idiomas, mientras que el modelo de dslim es generico y limitado al ingles. No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una ayuda de cribado, no una garantia: puede pasar por alto informacion personal y no debe ser la unica salvaguarda para datos que no deben filtrarse.
- No esta disenado para anonimizar texto con fines legales; su uso en contextos regulados requiere revision humana.
- La ventana de entrenamiento es de 1024 tokens, por lo que los documentos mas largos deben fragmentarse, lo que puede romper entidades que crucen los limites de los fragmentos.
- No se han publicado metricas de evaluacion (precision, recall, F1) en la informacion disponible, lo que dificulta valorar su fiabilidad real.
- El modelo se entreno con criterios del RGPD, la ley japonesa y la CPRA; su aplicabilidad a otras jurisdicciones no esta garantizada.
- La deteccion de entidades en textos muy informales, con errores ortograficos o mezclas de idiomas puede degradarse.
- Riesgo de alucinacion: al ser un modelo discriminativo, no genera texto, pero puede producir falsos positivos (marcar como PII lo que no lo es) o falsos negativos (no detectar PII real).
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre la precision del modelo.
- El modelo depende de la herramienta pii-sentinel para aprovechar las cabezas de clasificacion de documento; su uso aislado mediante transformers solo expone la cabeza de token classification.
- No se especifica la composicion del dataset de entrenamiento, lo que impide evaluar posibles sesgos en la deteccion segun el origen o el tipo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de la herramienta pii-sentinel: https://github.com/coo-quack/pii-sentinel
- Politica de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README de la herramienta: https://github.com/coo-quack/pii-sentinel#readme
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
