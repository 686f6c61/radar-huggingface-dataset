# altslate/indian-sms-transaction-parser-small

## Resumen

El modelo `indian-sms-transaction-parser-small` es un etiquetador de tokens (token classification) desarrollado por altslate, especializado en extraer informacion estructurada de SMS bancarios, de UPI, tarjetas y carteras digitales de India. A partir de un mensaje de texto, determina si el dinero salio o entro (debito, credito o ninguno) y extrae campos como importe, cuenta, contraparte, banco, fecha, saldo y numero de referencia. Esta construido sobre `jhu-clsp/mmBERT-small`, un modelo multilingue de 140,6 millones de parametros con arquitectura ModernBERT.

La relevancia del modelo reside en su enfoque: al ser un etiquetador que copia fragmentos literales del SMS en lugar de generar texto, no puede inventar valores, lo que reduce el riesgo de alucinacion en un dominio donde la exactitud numerica es critica. Ademas, funciona en CPU con baja latencia y esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. El autor afirma que supera a todos los parsers de SMS abiertos que encontro (ocho evaluados, de hasta 1.700 millones de parametros) en su conjunto de prueba retenido de 600 SMS.

El modelo maneja plantillas bancarias en ingles, alertas abreviadas, SMS en hindi con escritura devanagari y texto hinglish. Su ventana de contexto efectiva para inferencia es de 192 tokens, suficiente para la longitud tipica de un SMS bancario. Es un modelo pequeno y especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) para token classification |
| Parametros totales | 140.648.851 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | Ingles (en), hindi (hi), hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140 millones de parametros adaptado a token classification con esquema BIO (Begin, Inside, Outside) sobre campos especificos: tipo de transaccion (debito, credito, ninguno), importe, cuenta, contraparte, banco, fecha, saldo y referencia. Al tratarse de un etiquetador extractivo, la salida se obtiene copiando los spans del texto original segun las etiquetas predichas, sin generacion autoregresiva.

El conjunto de prueba descrito en la model card consta de 600 SMS generados por Qwen3.8-27B a partir de una rejilla con 37 bancos, carteras y emisores de tarjetas, 19 tipos de mensaje (UPI enviado y recibido, gastos con tarjeta, cajero automatico, NEFT/IMPS, nomina, EMI/NACH, reembolsos, pagos de facturas, transacciones rechazadas, OTP, ofertas, alertas de saldo, recordatorios de vencimiento, alertas KYC, etc.) y 5 estilos: plantilla estandar en ingles (321), abreviaturas concisas (134), hindi en devanagari (65), hinglish (47) y alertas largas con lineas de atencion telefonica (33). Qwen etiqueto cada SMS bajo reglas de campo escritas y solo se conservaron etiquetas copiadas literalmente del texto. La distribucion de tipos fue 269 debitos, 160 creditos y 171 ninguno. El autor indica que los datos de entrenamiento fueron generados por un modelo abierto con licencia MIT, lo que permite uso comercial. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un etiquetador).

## Capacidades

- Extraccion de tipo de transaccion: clasifica cada SMS como debito, credito o ninguno (por ejemplo, OTP, ofertas o transacciones rechazadas).
- Extraccion de importe, cuenta (incluidos ultimos digitos enmascarados), contraparte, banco, fecha, saldo y numero de referencia.
- Procesamiento de plantillas bancarias en ingles, alertas abreviadas tipo "A/c XX12 Dr Rs...", SMS en hindi con escritura devanagari y texto hinglish.
- Manejo de mensajes de multiples tipos: UPI, tarjeta, cajero, NEFT/IMPS, nomina, EMI/NACH, reembolsos, facturas, transacciones rechazadas, OTP, ofertas, alertas de saldo, recordatorios de vencimiento y KYC.
- Inferencia rapida en CPU gracias a su tamano reducido (140M parametros).
- Salida determinista y extractiva: los valores se copian tal cual aparecen en el SMS, sin normalizacion ni conversion a numero.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (no es un modelo generativo).

## Casos de uso

- Clasificacion automatica de gastos personales: el modelo procesa cada SMS bancario entrante y devuelve un JSON con tipo, importe, contraparte y fecha, que se puede volcar directamente a una hoja de calculo o base de datos de finanzas personales. Es adecuado por su precision en campos numericos y su bajo coste de inferencia en CPU.
- Construccion de un parser de transacciones para apps de finanzas: integrado como microservicio, recibe el texto del SMS y devuelve los campos estructurados. La naturaleza extractiva evita que se inventen importes, algo critico en contabilidad.
- Enriquecimiento de datos para agregadores financieros: permite convertir grandes volumenes de SMS historicos en registros estructurados para analisis de patrones de gasto, con la ventaja de que el modelo es pequeno y se puede ejecutar en lote en CPU.
- Deteccion de transacciones fraudulentas o no reconocidas: al extraer contraparte e importe, un sistema posterior puede comparar con el historial del usuario y marcar cargos no habituales. El modelo identifica correctamente transacciones rechazadas como tipo "ninguno".
- Filtrado de OTP y mensajes no transaccionales: clasifica como "ninguno" los SMS de OTP, ofertas o alertas de saldo sin movimiento, lo que permite descartarlos antes de procesarlos en un pipeline de gastos.
- Soporte multilingue en la India: maneja SMS en hindi (devanagari) e hinglish ademas del ingles, lo que lo hace util para usuarios que reciben alertas bancarias en su idioma local.
- Procesamiento en el dispositivo (on-device): por su tamano (140M parametros) y su capacidad de ejecucion en CPU, puede integrarse en aplicaciones moviles que parsean SMS localmente sin enviar datos a la nube, mejorando la privacidad.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de prueba propio de 600 SMS, nunca usado en entrenamiento ni ajuste. La metrica es F1 de coincidencia exacta por campo tras normalizacion ligera: importes comparados como numeros, cuentas por sus ultimos 4 digitos, fechas como dia/mes (el ano solo cuenta si ambos lados lo tienen) y otros campos sin distinguir mayusculas ni puntuacion. "Type" es la exactitud sobre debito/credito/ninguno. "Mean" promedia el tipo y los 7 campos. Un modelo que no emite un campo obtiene 0 en el.

El autor indica que el modelo supera a todos los parsers de SMS abiertos que encontro (8 evaluados, de hasta 1.700 millones de parametros), pero no se incluyen en la informacion proporcionada las tablas numericas completas con los valores de F1 por campo ni los resultados de los competidores. Tampoco se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un etiquetador de tokens especializado.

Datos cualitativos de la model card: el error mas visible es el corte de importes cuando la etiqueta de direccion cambia a mitad del numero (por ejemplo, "Rs 899.00" se corta a "Rs 8" en una transaccion rechazada). Esto ocurre en 20 de los 600 importes de prueba, y la puntuacion de importe reportada incluye esos errores. El tipo de transaccion en ese ejemplo sigue siendo correcto ("ninguno", porque el pago fue rechazado).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precision completa (fp32) para los 140M parametros; en fp16 alrededor de 300 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con latencia baja. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) acelera el procesamiento en lote, pero no es necesaria.
- Cabe en GPU consumer: si, en todas, incluidas integradas.
- Opciones de despliegue: transformers (con AutoModelForTokenClassification), ONNX Runtime (se distribuyen pesos ONNX), y cualquier framework compatible con modelos de token classification. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles de forma numerica. La model card afirma que "runs fast on CPU" y que es adecuado para procesamiento en dispositivo, pero no se proporcionan medidas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada. La model card menciona que se evaluaron 8 parsers de SMS abiertos de hasta 1.700 millones de parametros y que este modelo los supera, pero no se detallan sus nombres, parametros, contexto ni licencias.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| altslate/indian-sms-transaction-parser-small | 140,6M | 192 tokens | Apache-2.0 | Etiquetador extractivo especializado en SMS bancarios indios |
| Alternativas open de parsing de SMS | hasta 1.700M (segun model card) | no disponible | no disponible | No se especifican nombres ni resultados numericos |

## Limitaciones y advertencias

- El modelo puede cortar importes cuando la etiqueta de direccion cambia a mitad del numero; ocurre en 20 de los 600 importes de prueba (aproximadamente el 3,3 %). El tipo de transaccion suele seguir siendo correcto en esos casos.
- Los valores se copian literalmente: "रु.1,200.00" permanece en devanagari y "Rs 150" no se convierte a numero. El posprocesamiento numerico corre a cargo del usuario.
- No extrae el codigo OTP en si, aunque si clasifica el mensaje como tipo "ninguno".
- La ventana de contexto es de 192 tokens; SMS mas largos se truncan, lo que puede provocar la perdida de campos al final del mensaje.
- El conjunto de prueba fue generado sinteticamente por Qwen3.8-27B, no con SMS reales de produccion; el rendimiento en trafico real podria diferir.
- El modelo esta especializado en el contexto bancario indio (bancos, UPI, carteras, formato de fecha dia-mes-ano); no se ha validado para otros paises ni sistemas financieros.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso. Su uso esta limitado a extraccion de entidades.
- No se dispone de informacion sobre sesgos especificos mas alla de los derivados de los datos sinteticos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla si los datos de entrenamiento sinteticos tienen alguna restriccion adicional mas alla de haber sido generados por un modelo MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indian-sms-transaction-parser-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
