# DALabCommunity/Haidass-Chat-2.0-146M-zh

## Resumen
Haidass-Chat-2.0-146M-zh es un modelo de conversación en chino de 146,4 millones de parámetros desarrollado por DALabCommunity, afinado desde el modelo base Haidass-2.0-146M-Base. Está diseñado específicamente para chat cotidiano multi-turno en chino con respuestas breves (aproximadamente 34 tokens por respuesta), tono natural y sin plantillas de "asistente artificial", además de aritmética básica de suma, resta, multiplicación y división con números positivos y negativos entre 1 y 100.

El modelo parte de una arquitectura propietaria con una tabla de consulta de n-gramas (bigramas y trigramas) dentro de la red que concentra 15.000.064 parámetros (el 10,2 % del total). DALabCommunity transplantó esa tabla a frases chinas de alta frecuencia, reactivando la capa de memoria para chino mientras preservaba los 131 millones de parámetros del backbone preentrenado en inglés.

El post-entrenamiento combina 71,5 mil millones de tokens de mid-training en chino, 3,40 millones de diálogos (1,14 mil millones de tokens) de SFT multi-turno en dos etapas, tres rondas de GRPO on-policy y un parche de vectores de tarea específico para aritmética con signo. Es relevante ahora por su enfoque en despliegue en dispositivo (on-device) con solo ~282 MiB en BF16 y por su entrenamiento sobre hardware Ascend de Huawei (Atlas 800T A3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de n-gramas integrada (bigramas/trigramas), código personalizado (custom_code) |
| Parametros totales | 146.420.938 (146,4 M); 15.000.064 en la tabla de n-gramas (10,2 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; repositorio de 1,8 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer con una tabla de consulta de n-gramas (bigramas y trigramas) embebida en la red (model.ngram.table) que almacena 15.000.064 parámetros, el 10,2 % del total. En el modelo base original en inglés esa tabla contenía solo un 0,04 % de bigramas y un 0,00 % de trigramas con entradas íntegramente en chino; el proceso de transplantación de tablas entre idiomas la reasignó a frases chinas de alta frecuencia, reactivando los 15 M de parámetros para chino sin alterar los 131 M de pesos del backbone preentrenado. El modelo requiere código personalizado (custom_code) para cargarse.

El entrenamiento se realizó sobre un clúster de 16 die de Huawei Atlas 800T A3 e incluye: mid-training en chino con 71,5 mil millones de tokens; SFT multi-turno en dos etapas con 3,40 millones de diálogos (1,14 mil millones de tokens) de procedencia limpia; tres rondas de GRPO on-policy con doble juez conservador (Conservative Dual-Clean-Judge); y, en la revisión Rev.2 del 27 de diciembre de 2026, un parche de vectores de tarea de aritmética con signo pura ($\lambda = 0{,}80$) aplicado sobre el checkpoint de 3,40 M + GRPO, entrenado con 3.600 ejemplos aritméticos con signo, 1.000 positivos, 240 de rechazo y 6.000 de replay de chat frente a 6.000 de control, todo con cero fuga (zero-leakage) en la evaluación. La tabla de n-gramas y los cuatro buffers de consulta int64 permanecen sin cambios bit a bit.

## Capacidades
- Chat multi-turno natural y conciso en chino cotidiano, con respuestas de unos 34 tokens y parada EOS limpia del 100,00 % en la suite de evaluación.
- Aritmética cotidiana de cuatro operaciones con números positivos entre 1 y 100 y con signo/negativos: resta con minuendo menor (14/15), resta negativa (11/15), multiplicación/división con signo y doble negación (13/15), suma negativa (8/15), temperaturas bajo cero, saldos y cambios simples.
- Seguimiento de entidades y detalles en conversaciones multi-turno (por ejemplo, quién recibió un premio y quién fue a recogerlo).
- Reconocimiento de información ausente: ante preguntas sobre gastos no mencionados responde pidiendo aclaración (10/10 en la suite de rechazo por contexto ausente) con 0 rechazos falsos.
- Reescritura práctica de mensajes (SMS, correcciones de horario) ajustando el registro en turnos sucesivos.
- Capacidad de responder con empatía y humor en intercambio cotidiano, sin plantillas de asistente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modelo hermano en inglés: Haidass-Chat-2.0-146M.

## Casos de uso
- Chat de compañía en dispositivo (on-device) para dispositivos con poca memoria: con ~282 MiB en BF16 cabe en móviles, routers o placas ARM y puede gestionar conversaciones cotidianas multi-turno con bajo coste de inferencia.
- Asistente de mensajería para reescritura de textos: el modelo ajusta el registro de un SMS o mensaje en turnos sucesivos (por ejemplo, cambiar día, tono y eliminar el saludo), útil en aplicaciones de mensajería que necesitan reformulación rápida.
- Cálculos cotidianos embebidos en aplicaciones de finanzas personales: resuelve restas con saldo negativo, diferencias de temperatura y cálculos de cambio (99/100 en la suite positiva y 76,7 % en la suite con signo) sin necesidad de invocar una herramienta externa.
- Evaluación de la falta de contexto en asistentes de gestión de gastos: el modelo plantea aclaraciones cuando faltan datos, lo que permite integrarlo como primer filtro antes de consultar una base de datos en una app de registro de compras.
- Seguimiento de entidades en asistentes de agenda o secretaría: mantiene el hilo de quién es quién y qué se ha dicho en turnos anteriores, adecuado para recordatorios ligeros o gestión de notas rápidas.
- Base para afinado o investigación de SFT y GRPO en chino de bajo coste: los datos de reproducibilidad y la arquitectura con tabla de n-gramas permiten estudiar estrategias de transplantación entre idiomas sobre hardware Ascend, con licencia Apache 2.0 para uso comercial.
- Tareas de conversación en entornos sin GPU: al ser un modelo pequeño de 146 M, puede ejecutarse en CPU y servir de demostración o prototipo para chatbots de dominio reducido antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Aritmetica china con signo/negativa (60 preguntas, zero-leakage) | 46/60 (76,7 %) frente a 3/60 (5,0 %) antes del parche (+71,7 pp) |
| Resta con minuendo menor | 14/15 (antes 0/15) |
| Resta negativa | 11/15 (antes 1/15) |
| Multiplicacion/division con signo y doble negacion | 13/15 (antes 2/15) |
| Suma negativa | 8/15 (antes 0/15) |
| Rechazos por contexto ausente | 10/10; rechazos falsos: 0 |
| Aritmetica positiva china 1-100 (100 preguntas) | 99/100 (99,0 %) frente a 96/100 antes del parche |
| Aritmetica positiva con fraseo alternativo (100 preguntas) | 99/100 frente a 92/100 antes del parche |
| Chat multi-turno vs pre-parche (200 dialogos, 3 semillas, doble juez, 27B Dense) | 49,42 % ± 2,13 % (paridad) |
| Chat multi-turno vs pre-parche (35B MoE held-out) | 51,75 % ± 3,27 % |
| Chat multi-turno vs Qwen3-0.6B (media 3 semillas, doble juez) | 67,59 % (79,92 % ± 1,23 % Dense; 55,25 % ± 2,22 % MoE) |
| Chat multi-turno vs Qwen3-0.6B (greedy) | 69,75 % (83,50 % Dense; 56,00 % MoE) |
| Parada EOS limpia | 100,00 % (antes 99,94 %) |
| Tasa de repeticion | 1,18 % (antes 1,30 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~282 MiB en BF16 según la model card; el resto de cuantizaciones no está detallado.
- GPU recomendadas: no se especifican modelos de GPU concretos para inferencia; el entrenamiento se realizó sobre un clúster de 16 die Huawei Atlas 800T A3.
- Cabe en GPU de consumo: sí, con 282 MiB en BF16, cabe en cualquier GPU actual, integrada o dedicada, y en dispositivos de poca memoria; también en CPU.
- Opciones de despliegue: el modelo requiere custom_code, por lo que no se garantiza la compatibilidad directa con vLLM, llama.cpp u Ollama; existe una demo en vivo en ZeroGPU (Hugging Face Spaces) y un motor C para Ascend (Haidass2.0-Ascend).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en chat frente a este modelo |
|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M-zh | 146,4 M | no disponible | zh, en | Apache 2.0 | — |
| Qwen3-0.6B | ~600 M (no confirmado en la ficha) | no disponible | no disponible | no disponible | 67,59 % de victorias para Haidass en media de 3 semillas (doble juez) |
| Haidass-Chat-2.0-146M (ingles) | 146,4 M | no disponible | en | Apache 2.0 | Modelo hermano, misma familia |

El modelo también se compara internamente con su versión previa al parche (3640c17886) y con jueces de 27B Dense y 35B MoE; no se dispone de datos de otros modelos pequeños de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No es un asistente de propósito general: está fuera de su alcance la matemática de competición, la generación de código, el QA enciclopédico y la redacción extensa.
- Su rendimiento en aritmética con signo es del 76,7 % (46/60), no del 100 %; la suma negativa (8/15) y la resta con signo de divisiones/multiplicaciones son los puntos más débiles.
- Tabla de n-gramas y buffers int64 congelados: cualquier cambio en ellos rompería los comportamientos ajustados.
- La evaluación de regresión de chat frente al pre-parche se mantiene en paridad dentro de la varianza aleatoria (49,42 % ± 2,13 % en el juez de 27B), por lo que algunas conversaciones pueden degradarse de forma imperceptible o leve.
- El modelo requiere código personalizado (custom_code) para cargarse; las herramientas estándar de inferencia pueden no soportarlo directamente.
- La longitud de contexto y los tipos de cuantización no están documentados: no se pueden planificar despliegues con ventanas largas ni formatos comprimidos sin pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero no se han auditado sesgos ni riesgos de alucinación en dominios sensibles; el modelo se ha entrenado para rechazar preguntas con contexto ausente, no para responderlas.
- La tabla de n-gramas se transplantó a frases chinas de alta frecuencia; no hay garantía de calidad equivalente para chino de baja frecuencia o para entradas mixtas chino-inglés.

## Enlaces
- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M-zh
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Modelo hermano en inglés: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Demo interactiva (ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor C para Ascend: https://github.com/Haidass/Haidass2.0-Ascend
- Archivo de reproducibilidad (carpeta repro del repositorio): ./repro/zh450_neg_20261227 y ./repro/zh450_20261227
