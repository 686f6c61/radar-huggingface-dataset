# AcxelinLabs/hisaabsaathi-model

## Resumen

HisaabSaathi-model es un modelo de lenguaje especializado y cuantizado, desarrollado por Acxelin Labs, que se distribuye como artefacto LiteRT-LM para ejecución en dispositivo (on-device) en Android. Parte del modelo base Qwen/Qwen3-0.6B (Apache-2.0), sobre el que se aplicó un ajuste fino con LoRA en seis idiomas (hindi, odia, telugu, kannada, tamil e inglés) y cuyos pesos se fusionaron y convirtieron a 8 bits. El modelo forma parte de HisaabSaathi, una aplicación de libreta de cuentas por voz offline dirigida a trabajadores con salario diario en India.

El modelo no realiza aritmética: la aplicación calcula todas las operaciones por sí misma. El modelo cumple dos tareas acotadas. Primero, dado un enunciado del trabajador y los números que contiene, etiqueta cada número según su rol (horas, piezas, tarifa, salario, recibido, adelanto, gasto u otro). Segundo, para enunciados que las reglas de la aplicación no logran interpretar, determina si se trata de una pregunta sobre los registros del trabajador y a qué periodo se refiere; la aplicación responde con sus propios totales.

Su relevancia radica en el despliegue local: el artefacto principal ocupa 616.873.984 bytes y se ejecuta en CPU mediante Google LiteRT-LM, sin conexión a red. El repositorio incluye además un modelo de reconocimiento de voz para inglés (NVIDIA Parakeet TDT-CTC 110M en ONNX int8 para sherpa-onnx).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B), ajuste fino con LoRA |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (LiteRT-LM, conversion con litert-torch); ONNX int8 para el modelo de voz |
| Idiomas soportados | Hindi (hi), odia (or), telugu (te), kannada (kn), tamil (ta), ingles (en) |
| Licencia | Apache-2.0 (modelo de comprension); CC-BY-4.0 (modelo de voz en ingles) |
| Formato de pesos | LiteRT-LM (.litertlm) y ONNX (int8) para el modelo de voz |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-0.6B, un transformer decoder-only de aproximadamente 600 millones de parámetros. El ajuste fino se realizó con LoRA sobre las dos tareas descritas (etiquetado de números y detección de preguntas con su periodo) en los seis idiomas indicados. Posteriormente se fusionaron los pesos y se convirtieron a 8 bits en formato LiteRT-LM mediante litert-torch. La plantilla de chat es la de Qwen3, con el modo de razonamiento desactivado y sin turno de sistema.

La selección del modelo base se justificó con una comparación empírica frente a Gemma 3 1B y Qwen2.5-0.5B, fine-tuneados de la misma forma y sobre datos idénticos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que cubre las dos tareas en los seis idiomas. Tampoco se documenta el uso de RLHF o DPO.

## Capacidades

- Etiquetado semántico de números en enunciados: clasifica cada cifra como horas, piezas, tarifa, salario, recibido, adelanto, gasto u otro.
- Detección de preguntas sobre registros: identifica si un enunciado no comprendido por las reglas es una consulta sobre los registros del trabajador y determina el periodo al que se refiere.
- Generación de texto restringida a las dos tareas anteriores; no está diseñado como modelo de propósito general.
- Multilingüe en hindi, odia, telugu, kannada, tamil e inglés.
- Ejecución en dispositivo (on-device) en CPU mediante LiteRT-LM en Android, sin conexión.
- Modo de razonamiento desactivado en la plantilla de chat (sin etiquetas think).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en el modelo de comprensión.

## Casos de uso

- Libreta de cuentas por voz para trabajadores con salario diario: la aplicación captura el enunciado hablado, el modelo etiqueta cada número y la app realiza la aritmética y actualiza el registro.
- Registro de jornadas laborales: a partir de frases como las horas trabajadas y la tarifa, el modelo asigna roles a las cifras y la aplicación calcula el salario correspondiente.
- Control de adelantos y gastos: el modelo distingue si una cifra corresponde a un adelanto recibido o a un gasto, permitiendo a la app mantener el saldo actualizado.
- Consultas en lenguaje natural sobre el historial: para enunciados que las reglas no interpretan, el modelo detecta que se trata de una pregunta y su periodo, y la app responde con sus totales.
- Uso en entornos sin conectividad: al ejecutarse en CPU con LiteRT-LM en Android, es adecuado para zonas rurales o con red intermitente donde no se puede depender de servicios en la nube.
- Transcripción de voz en inglés: el modelo Parakeet incluido en el repositorio permite el reconocimiento de voz en inglés vía sherpa-onnx, complementando la entrada por voz.
- Privacidad de datos financieros: al procesar todo localmente, los registros de ingresos y gastos del trabajador no salen del dispositivo.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre frases no vistas en entrenamiento:

| Modelo | Frases etiquetadas correctamente | Preguntas detectadas (de 147, con las reglas de la app) | Tiempo por respuesta (PC) |
|---|---|---|---|
| Qwen3-0.6B (fine-tune) | 140 / 140 | 118 | 1,0 s |
| Gemma 3 1B (fine-tune) | 127 / 140 | 100 | 1,3 s |
| Qwen2.5-0.5B (fine-tune) | 127 / 140 | 54 (solo las reglas) | 0,8 s |

- Tras la conversión a 8 bits: 138 de 140 etiquetadas correctamente, aproximadamente 1,1 s por respuesta en PC.
- Salida real del reconocedor de voz: 100 de 168 entradas habladas completamente correctas con las reglas de la app, frente a 95 solo con las reglas.
- Ningún modelo confundió una frase ordinaria con una pregunta.

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto de 8 bits ocupa 616.873.984 bytes (unos 0,62 GB), por lo que la inferencia requiere del orden de 1 GB de memoria o menos en CPU.
- GPU recomendadas: no aplica; el runtime objetivo es CPU en Android mediante LiteRT-LM.
- Cabe en cualquier dispositivo Android moderno con memoria suficiente para el artefacto; no requiere GPU de consumo dedicada.
- Opciones de despliegue: Google LiteRT-LM (Android) para el modelo de comprensión; sherpa-onnx para el modelo de voz ONNX int8.
- Latencia: aproximadamente 1,0 s por respuesta en PC con el modelo sin cuantizar y 1,1 s tras la conversión a 8 bits; no se documenta throughput en dispositivo móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etiquetado correcto (held-out) | Licencia | Formato |
|---|---|---|---|---|---|
| HisaabSaathi (Qwen3-0.6B fine-tune) | 0,6 B | No disponible | 140/140 (138/140 en 8 bits) | Apache-2.0 | LiteRT-LM 8 bits |
| Gemma 3 1B (fine-tune) | 1 B | No disponible | 127/140 | No disponible en la informacion | No disponible |
| Qwen2.5-0.5B (fine-tune) | 0,5 B | No disponible | 127/140 | No disponible en la informacion | No disponible |

La comparación se limita a la tarea específica de etiquetado y detección de preguntas; no hay datos de benchmarks generales para contrastar.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre dos tareas acotadas y no debe emplearse como modelo de texto de propósito general.
- No realiza aritmética; depende de que la aplicación calcule los totales, lo que exige integrar correctamente ambas partes.
- Idiomas limitados a hindi, odia, telugu, kannada, tamil e inglés; no se documenta cobertura de otras lenguas de India.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al tratarse de un modelo pequeño, la fiabilidad fuera de la distribución de entrenamiento no está garantizada.
- Longitud de contexto no disponible; no se recomienda su uso con entradas largas.
- Licencia Apache-2.0 permite uso comercial del modelo de comprensión; el modelo de voz conserva CC-BY-4.0, cuyas condiciones deben respetarse por separado.
- El artefacto está empaquetado para LiteRT-LM en Android; su uso en otros runtimes requeriría conversión adicional no documentada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AcxelinLabs/hisaabsaathi-model
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del modelo de voz NVIDIA Parakeet TDT-CTC 110M: no disponible en la información proporcionada
- Paper o blog de Acxelin Labs: no disponible en la información proporcionada
