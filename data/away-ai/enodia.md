# Away-AI/enodia

## Resumen

Enodia es un clasificador de correo electrónico desarrollado por Away-AI, un fine-tuning de ModernBERT-base (149 millones de parámetros) especializado en correos procedentes de bandejas de entrada indias. El modelo resuelve una tarea de clasificación de secuencias en 19 etiquetas agrupadas en tres categorías amplias: viajes (travel), finanzas (finance) y ninguna de las anteriores (none). Es relevante porque aborda un dominio muy concreto y ruidoso —correos bancarios, de aerolíneas, de portales de viajes y de estafas por suplantación— con un modelo encoder compacto y una licencia permisiva.

La arquitectura es ModernBERT, un transformer encoder con atención de contexto largo y sesgo rotatorio posicional, adaptado aquí a clasificación de texto con una cabeza de 19 clases. El contexto de entrada es de 512 tokens, suficiente para concatenar remitente, asunto y cuerpo en texto plano. El modelo fue entrenado sobre 41.556 correos en una única GPU L4 durante 36,4 minutos, lo que refleja un coste de entrenamiento muy bajo y un enfoque pragmático de ingeniería de datos más que de escala.

La versión v7 incorpora una regla de negocio relevante: los avisos genuinos de KYC (conocimiento del cliente) de bancos y plataformas de inversión se clasifican como administración de cuenta (none) y no como finanzas. Además, el modelo calibra sus probabilidades mediante temperatura (0,667) y está pensado para distinguir correos legítimos de estafas que imitan correos de viajes o tarjetas. Su licencia Apache 2.0 y su reducido tamaño lo hacen desplegable en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificación de secuencias |
| Parametros totales | 149.619.475 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés, hindi, tamil, telugu, bengalí, maratí (estos cuatro últimos en transliteración latina); hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | answerdotai/ModernBERT-base |
| Tarea | Clasificación de texto (19 etiquetas, 3 grupos: travel, finance, none) |
| Entrada | Remitente + asunto + cuerpo en texto plano, hasta 512 tokens |
| Calibración | Temperatura 0,667 (campo `ece_temperature` en config.json) |
| Tamaño del repositorio | 0,6 GB |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer que sustituye la atención tradicional por atención con sesgo rotatorio posicional y soporta longitudes de contexto mayores que BERT clásico; en este fine-tuning la ventana se fija en 512 tokens. Sobre el encoder se añade una cabeza de clasificación lineal que produce 19 logits, correspondientes a las etiquetas del mapa de clases (10 de travel, 8 de finance y la clase other dentro de none). La entrada se construye concatenando remitente, asunto y cuerpo en texto plano.

El entrenamiento se realizó sobre 41.556 correos del dataset público Away-AI/email-classification-engine-data, en una sola GPU L4 durante 36,4 minutos. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa; se trata de un fine-tuning supervisado de clasificación. La innovación destacable no es arquitectónica sino de ingeniería de datos y de reglas de negocio: la versión v7 incorpora la relabelización de 57 filas de KYC a la clase none y una calibración de probabilidades por temperatura para que las confianzas sean interpretables en producción.

## Capacidades

- Clasificación de correo electrónico en tres grupos amplios (travel, finance, none) y 19 etiquetas finas.
- Distinción entre correos legítimos y estafas de suplantación (phishing) que imitan correos de viajes o de tarjetas, incluyendo dominios parecidos y solicitudes de OTP, CVV, PIN de UPI o "tarifas de procesamiento".
- Reconocimiento de correos de viajes: reservas de vuelo, cambios y cancelaciones, check-in y embarque, búsquedas abandonadas, tren y autobús, estancias de hotel, programas de fidelización, viajes pasados, investigación de viajes y promociones de agencias online.
- Reconocimiento de correos financieros: gasto con tarjeta de crédito y débito, extractos, puntos de recompensa, nuevas tarjetas, ofertas de tarjetas, transacciones bancarias y facturas o cuotas de préstamos.
- Clasificación de correos que no son ni viajes ni finanzas: OTP, pagos UPI, avisos de KYC, boletines, compras, correo laboral y estafas.
- Capacidades multilingües limitadas a inglés, hinglish, hindi y transliteraciones latinas de tamil, telugu, bengalí y maratí.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador, no un modelo generativo.
- No dispone de modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Filtrado automático de bandejas de entrada: el modelo clasifica cada correo entrante en travel, finance o none, lo que permite enrutar mensajes a carpetas o etiquetas sin intervención manual, aprovechando su ventana de 512 tokens para remitente, asunto y cuerpo.
- Detección de phishing en correos que imitan viajes o tarjetas: con una tasa de captura del 100% sobre 204 estafas disfrazadas y un 99,2% de correos legítimos equivalentes dejados pasar, puede integrarse como primera capa de un sistema antiphishing en pasarelas de correo.
- Extracción de eventos de viaje para asistentes personales: al identificar `travel.flight_booking`, `travel.hotel_stay` o `travel.checkin_boarding`, un asistente puede crear eventos de calendario o recordatorios de check-in a partir del correo.
- Gestión de finanzas personales: la clasificación en `finance.cc_spend`, `finance.bank_txn` o `finance.bills_emi` permite agregar gastos y facturas en aplicaciones de presupuesto sin que el usuario etiquete manualmente.
- Moderación de notificaciones en aplicaciones de correo indias: el modelo distingue boletines bancarios, OTP y avisos de KYC (clase none) de transacciones reales, lo que reduce falsos positivos en alertas push.
- Automatización de atención al cliente en fintech: clasificar los correos entrantes de usuarios permite enrutar consultas de viajes o finanzas al equipo adecuado y detectar intentos de fraude antes de que lleguen a un agente humano.
- Análisis de corpus de correo para investigación: al ser un modelo pequeño y con licencia Apache 2.0, puede ejecutarse sobre grandes volúmenes de correos históricos para estudios de comportamiento o auditoría sin costes elevados de inferencia.

## Benchmarks y rendimiento

Los datos de la model card comparan las versiones v6 y v7 sobre el mismo conjunto de etiquetas de test de v7:

| Prueba | v6 | v7 |
|---|---|---|
| Avisos genuinos de KYC, en reserva (61) | 38% | 100% |
| Casos difíciles escritos a mano (68) | 65 | 68 |
| Diseños de bandeja real (504 en reserva, mitad reenviados de Gmail) | 100% | 100% |
| Estafas disfrazadas de viaje o tarjeta, capturadas (204) | 100% | 100% |
| Sus gemelos legítimos, dejados pasar (119) | 99,2% | 99,2% |
| Correos reales: Enron y conjuntos públicos de bandeja (1.046) | 98,4% | 98,2% |
| Mensajes estilo SMS (282) | 95,4% | 96,1% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,6 GB de pesos; en fp16, unos 0,3 GB; en int8, unos 0,15 GB. Con activaciones y batch pequeño, cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, una L4, A10 o A100 permiten mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (librería nativa), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y exportación a ONNX o cuantización con las herramientas estándar de transformers. No se documenta soporte nativo de llama.cpp u Ollama, aunque al ser un encoder podría convertirse.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 36,4 minutos en una L4 sugiere una inferencia muy rápida por correo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Away-AI/enodia | 149,6 M | 512 tokens | Clasificación de correo (19 clases) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8.192 tokens | Encoder base, fine-tuning genérico | Apache 2.0 | Hugging Face |
| BERT-base (google-bert/bert-base-uncased) | 110 M | 512 tokens | Encoder base, fine-tuning genérico | Apache 2.0 | Hugging Face |
| DistilBERT-base | 66 M | 512 tokens | Encoder destilado, fine-tuning genérico | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores de correo especializados no está disponible en la información proporcionada. Frente a los encoders base, enodia aporta un fine-tuning específico de dominio con etiquetas de negocio y calibración de probabilidades, a costa de una ventana de contexto reducida a 512 tokens.

## Limitaciones y advertencias

- Dominio muy restringido: está entrenado para correos de bandejas de entrada indias; su rendimiento fuera de ese contexto (por ejemplo, correos europeos o estadounidenses) no está documentado y probablemente sea inferior.
- Ventana de contexto de 512 tokens: correos largos con hilos completos o cuerpo extenso pueden truncarse y perder información relevante.
- Riesgo de alucinación bajo en sentido generativo, pero riesgo de clasificación errónea en casos límite: la propia model card reconoce que los casos difíciles escritos a mano se resuelven con 68 aciertos sobre 68, sin margen de error documentado en otros dominios.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con correos indios, puede estar sesgado hacia entidades bancarias, aerolíneas y plataformas de ese mercado.
- Los resultados del 100% en diseños de bandeja real son en distribución, según admite la model card, porque v6 y v7 aprendieron de las mismas descripciones de diseño; no debe interpretarse como una garantía de generalización.
- Las etiquetas de Enron son ruidosas, por lo que parte del 1,8% de error en correos reales puede ser el modelo acertando.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar el cumplimiento de las normativas de protección de datos al procesar correos personales.
- No es un modelo generativo: no puede redactar respuestas, resumir ni razonar; su uso está limitado a clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Away-AI/enodia
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Away-AI/email-classification-engine-data
- Repositorio del autor: https://huggingface.co/Away-AI
