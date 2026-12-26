# altslate/indian-sms-transaction-parser-small

## Resumen
`altslate/indian-sms-transaction-parser-small` es un modelo de etiquetado de tokens (token classification) especializado en extraer transacciones de SMS bancarios indios, avisos de UPI, tarjetas y monederos digitales. Lo desarrolla el usuario de Hugging Face `altslate` y se construye sobre `jhu-clsp/mmBERT-small`, un transformer encoder multilingüe de 140,6 millones de parámetros. El problema que resuelve es acotado pero crucial para fintech: convertir texto no estructurado de notificaciones bancarias en campos estructurados (tipo de movimiento, importe, cuenta, contraparte, banco, fecha, saldo y referencia).

La relevancia del enfoque está en que el modelo no genera texto, sino que copia fragmentos literales del SMS. Eso elimina de raíz la alucinación de importes o números de cuenta, algo crítico en una tarea donde un error de un dígito implica un registro financiero incorrecto. Además, con 140M de parámetros y exportación a ONNX, puede ejecutarse en CPU con baja latencia.

El modelo cubre inglés con plantillas bancarias, abreviaturas telegráficas del tipo "A/c XX12 Dr Rs…", hindi en devanagari y hinglish. La model card indica que supera a todos los parsers abiertos de SMS que el autor evaluó (ocho modelos, hasta 1.700 millones de parámetros). Se publica bajo licencia Apache 2.0, con datos de entrenamiento generados por un modelo abierto con licencia MIT, lo que habilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), especializado en etiquetado de tokens (BIO) |
| Parametros totales | 140.648.851 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como dato oficial de la model card; el ejemplo de uso aplica truncamiento a `max_length=192` tokens |
| Tipos de cuantizacion | no disponible explícitamente; el repositorio incluye pesos `safetensors` y exportación a ONNX |
| Idiomas soportados | en, hi (inglés, hindi en devanagari y hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (repositorio de 1,4 GB) |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/mmBERT-small`, un codificador `modernbert` multilingüe de la Universidad Johns Hopkins (CLSP). Sobre esa base se ha ajustado mediante token classification con un esquema de etiquetas BIO. Cada token recibe una etiqueta de campo (`bank`, `account`, `counterparty`, `date`, `ref`, `balance`, `amount_*`) y las etiquetas de importe codifican además la dirección del movimiento: `amount_debit`, `amount_credit`, `amount_none`. El modelo base aparece marcado como cuantizado en los metadatos del Hub (`base_model:quantized:jhu-clsp/mmBERT-small`).

El conjunto de pruebas descrito en la model card consta de 600 SMS sintéticos generados por un modelo externo (citado como Qwen3.8-27B) a partir de una parrilla de 37 bancos, monederos e emisores de tarjeta y 19 tipos de mensaje (UPI enviado y recibido, compras con tarjeta, cajero, NEFT/IMPS, nómina, EMI/NACH, reembolsos, pagos de facturas, transacciones rechazadas, OTP, ofertas, alertas de saldo, recordatorios de vencimiento, avisos KYC). Los estilos cubiertos son cinco: plantilla estándar en inglés (321), abreviaturas telegráficas (134), hindi en devanagari (65), hinglish (47) y alertas largas con líneas de atención al cliente (33). La distribución de tipos es 269 débitos, 160 créditos y 171 sin dirección. Solo se mantuvieron etiquetas copiadas literalmente del texto. No se detalla el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Un detalle técnico relevante es la función de decodificación de spans: une fragmentos contiguos del mismo campo y, si la dirección del importe cambia en medio de una cifra (por ejemplo, una etiqueta pasa de `none` a `debit` dentro de "899.00"), fusiona los fragmentos. Esto corrige el fallo de la versión anterior que recortaba importes a la primera cifra.

## Capacidades
- Clasificación de la dirección del movimiento: distingue débito, crédito y sin movimiento (`none`), usando la etiqueta del importe como portadora de la dirección.
- Extracción de entidades: importe, número de cuenta (últimos dígitos enmascarados), contraparte, banco, fecha, saldo y número de referencia.
- Soporte de SMS con plantillas bancarias en inglés, abreviaturas telegráficas, hindi en devanagari y hinglish.
- Copia literal de valores: los importes y textos se devuelven tal como aparecen, sin normalizar ni convertir divisas.
- Manejo de mensajes sin transacción efectiva: OTP, transacciones rechazadas, alertas de saldo o recordatorios devuelven `type: none` preservando los campos detectados.
- No ejecuta generación de texto ni tool calling, y no es un modelo de agentes.
- Recomendación explícita del autor: usar la función `parse()` personalizada en lugar de `pipeline(..., aggregation_strategy="simple")`, que fragmenta importes y coincidió con la decodificación probada en solo 557 de 600 SMS de prueba.
- No extrae el código OTP del texto.

## Casos de uso
- Clasificación automática de gastos personales: ingerir los SMS bancarios del usuario y alimentar un registro de finanzas personales con tipo, importe, contraparte y fecha sin transcripción manual.
- Conciliación en aplicaciones fintech: extraer de las alertas de UPI y tarjeta el importe, la cuenta y la referencia para casarlas con movimientos en el backend.
- Detección de fraudes y anomalías: clasificar patrones de importe, contraparte y canal (UPI, NEFT, IMPS) para disparar reglas basadas en umbrales.
- Asistentes de finanzas integrados en Android: inferencia en dispositivo (ONNX/CPU) sin enviar el SMS a la red, reduciendo riesgo de privacidad.
- Automatización de gabinetes personales o educativos: consumo de SMS de clientes para registrar ingresos y egresos en libros contables.
- Extracción de plantillas para sistemas de alertas: clasificar mensajes de rechazo, cobro o reembolso para enrutar a los flujos correctos.
- Análisis de canales de soporte: filtrar avisos de KYC, vencimiento de cuotas y ofertas frente a transacciones reales.

No está pensado para generación de texto, resúmenes ni razonamiento general.

## Benchmarks y rendimiento
No se detallan resultados numéricos concretos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card describe que el autor evaluó el modelo sobre un conjunto de prueba propio de 600 SMS nunca vistos, con métrica exact-match F1 por campo tras normalización ligera (importes por número, cuentas por las últimas cuatro cifras, fechas como día/mes, texto insensible a mayúsculas y puntuación) y precisión para la clasificación débito/crédito/none. El texto de la model card se corta antes de mostrar la tabla completa de resultados del autor.

La única afirmación cuantitativa disponible es que el modelo «supera a todos los parsers abiertos de SMS encontrados (8 evaluados, hasta 1,7B de parámetros)» en la partición de retención, y que la función de decodificación probada coincidió con la agregación de la pipeline en 557 de 600 SMS de prueba.

## Requisitos de hardware
- VRAM estimada: con 140,6 millones de parámetros en fp16, aproximadamente 280-300 MB de memoria de modelo más el activador de batch pequeño; cómodamente por debajo de 1 GB en fp32 (unos 560 MB de pesos).
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) es sobrada. En entornos de servidor, una A100 o H100 sería infrautilizada.
- Ejecución en consumer: sí, cabe en CPU y en GPU integradas. La model card indica explícitamente que «funciona rápido en CPU».
- Opciones de despliegue: transformers, servidor de inferencia con ONNX Runtime (hay exportación a ONNX en el repositorio), además de los endpoints de Hugging Face (Metadatos con `endpoints_compatible`).
- Latencia y throughput estimados: no disponible como cifra concreta; el autor solo indica que es rápido en CPU. Se recomienda truncar a 192 tokens por SMS, lo que acota la latencia.
- Tamaño en disco: 1,4 GB para el repositorio completo (safetensors, ONNX y archivos de tokenizador).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indian-sms-transaction-parser-small | 140,6M | no disponible (truncado a 192 en uso) | NER / parseo de SMS bancarios indios | Apache 2.0 | Hugging Face (58 descargas) |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe base | no disponible | Hugging Face |
| Parsers abiertos de SMS de la comparativa del autor (8 modelos, hasta 1,7B) | hasta 1.700M | no disponible | Parseo de SMS | diversas | no especificados |

La model card menciona haber evaluado ocho parsers abiertos de hasta 1.700 millones de parámetros, pero no detalla sus nombres ni sus resultados numéricos, por lo que la comparación cuantitativa no está disponible. Otros parsers de SMS bancarios concretos (por ejemplo, modelos especializados publicados por otros usuarios) no se mencionan de forma explícita.

## Limitaciones y advertencias
- Es un etiquetador de spans: cualquier campo que no sea copia literal del SMS, o que el modelo no marcó con la etiqueta correcta, no se reconstruye; no normaliza formatos ni convierte importes ni divisas.
- El código OTP no se extrae por diseño, aunque los mensajes de OTP se clasifican como `type: none` conservando los campos numéricos detectados.
- Los valores se devuelven tal cual aparecen: en SMS en hindi la moneda se conserva en devanagari («रु.») y no en formato ISO; los importes con coma de mil («Rs.2,340.00») no se convierten a número.
- La decodificación recomendada requiere usar la función `parse()` personalizada; la pipeline estándar con `aggregation_strategy="simple"` fragmenta cifras (ejemplo citado: «Rs 899.00» se convierte en «Rs 8»), lo que puede generar registros corruptos.
- Entrenamiento basado en SMS sintéticos generados por un modelo (Qwen3.8-27B) sobre una parrilla de 37 bancos y 19 tipos de mensaje: pueden existir plantillas reales de bancos, idiomas regionales o negocios no representados, y sesgos de distribución derivados del generador.
- Cobertura multilingüe limitada a inglés, hindi en devanagari y hinglish; no incluye otros idiomas regionales indios (tamil, telugu, marathi, bengalí, etc.) según los idiomas declarados.
- Licencia Apache 2.0 y datos de entrenamiento generados por un modelo abierto MIT: el autor afirma que el uso comercial es viable, pero conviene revisar las condiciones del modelo generador antes de un despliegue comercial.
- Repositorio muy reciente (creado el 13/12/2026, última actualización el 25/12/2026) con 58 descargas y 0 likes: la comunidad de validación es aún pequeña.
- Dependencia de `base_model: quantized` en los metadatos del Hub: conviene verificar la precisión efectiva frente a una versión no cuantizada del encoder base.
- Riesgo de alucinación bajo por la naturaleza extractiva, pero persiste el riesgo de que una etiqueta se asigne a un fragmento incorrecto del SMS, especialmente en mensajes largos o con varios importes.

## Enlaces
- Hugging Face: https://huggingface.co/altslate/indian-sms-transaction-parser-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio de referencia del tokenizador y código de ejemplo: incluido en la model card del enlace principal.
- Paper de ModernBERT / mmBERT: no disponible en la información proporcionada.
- Blog del autor con resultados del arreglo de diciembre de 2026: no disponible como URL directa en la información proporcionada.
- Demos interactivas: no disponible.
