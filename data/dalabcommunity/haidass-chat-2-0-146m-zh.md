# DALabCommunity/Haidass-Chat-2.0-146M-zh

## Resumen

Haidass-Chat-2.0-146M-zh es un modelo de lenguaje conversacional de 146 millones de parametros desarrollado por DALabCommunity, especializado en chat diario multi-turno en chino mandarin. Se construye sobre el modelo base Haidass-2.0-146M-Base mediante transplante de tablas de n-gramas entre idiomas, un mid-training de 71.500 millones de tokens en chino, un SFT de dos etapas con 600.000 + 60.000 dialogos y tres rondas de GRPO on-policy con doble juez conservador. El resultado es un modelo pequeno (aproximadamente 282 MiB en BF16) pensado para despliegue on-device.

El modelo no es un asistente generalista: esta afinado para conversacion cotidiana concisa en chino (unas 30 tokens por respuesta, 99,8 % de paradas limpias por EOS y sin plantillas de "conferencia" de IA). Su relevancia actual radica en demostrar que un modelo de 146M puede competir, en calidad de conversacion natural, con modelos cuatro veces mayores como Qwen3-0.6B en modo no-thinking, con una licencia Apache 2.0 permisiva y un coste de inferencia muy bajo.

La arquitectura es un transformer con una capa de memoria in-network basada en tablas de bigramas y trigramas de 15 millones de parametros (el 10,2 % del total), reentrenada para chino. Ademas del modelo en chino, existe un hermano en ingles y un motor de inferencia para hardware Ascend publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de memoria n-gram (tablas de bigramas y trigramas en red) |
| Parametros totales | 146.420.938 (146M); 15.000.064 (10,2 %) en `model.ngram.table` |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se publica en BF16, ~282 MiB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de Haidass-2.0-146M-Base, con arquitectura transformer potenciada por una tabla de consulta de n-gramas in-network (`model.ngram.table`) de 15.000.064 parametros. En el base original, solo el 0,04 % de los bigramas y el 0,00 % de los trigramas tenian entradas integramente en chino. El entrenamiento de Haidass-Chat-2.0-146M-zh transpone las tablas de indices de bigramas y trigramas a frases chinas de alta frecuencia, manteniendo los 131M de pesos del backbone preentrenado y reactivando los 15M de la capa de memoria para chino. A continuacion realiza un mid-training de 71.500 millones de tokens en 16 dies Ascend 910 dentro de un cluster Huawei Atlas 800T A3.

La fase de alineado emplea 600.000 dialogos sinteticos de cinco pilares y 60.000 dialogos de annealing de alta densidad (incluyendo 3.072×2 dialogos verificados anti-fabricacion y de actualizacion estricta de restricciones, y 4.096 dialogos de role-binding), sintetizados con Qwen3.8-27B sin exposicion de datos del juez MoE (`moe_exposure = 0`). Sobre ellos aplica tres rondas de GRPO on-policy con un objetivo de consenso conservador entre dos jueces densos (`Qwen3.8-27B` y `Qwen3-4B-Instruct-2507`): `0.60·z_27B + 0.40·z_4B − 0.25·|z_27B − z_4B|`, con `beta = 0.06`, `anchor_ce = 0.14` y buffers de n-gramas congelados. Verificadores de anti-echo, anti-fabricacion y role-binding restringen la optimizacion.

## Capacidades

- Generacion de texto conversacional en chino mandarin, con respuestas cortas (en torno a 30 tokens) y parada limpia por EOS en el 99,8 % de casos.
- Chat multi-turno con seguimiento de detalles de la conversacion: nombres, roles y cambios de restricciones introducidos en turnos previos.
- Estilo coloquial y empatico: evaluacion interna con alta puntuacion en banter (4,30/5) y empatia (3,90/5).
- Grounding basico: respuestas ancladas a lo dicho en la conversacion (puntuacion 3,30/5, maximo historico del modelo).
- Reescritura practica de mensajes (por ejemplo, cambiar hora o tono de un mensaje, eliminar saludos).
- Abstencion sobre detalles no mencionados, dentro de los limites del presupuesto de 146M de parametros.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (no es apto para matematicas, programacion ni QA enciclopedico).

## Casos de uso

- Chat conversacional on-device en movil o dispositivo empotrado: el modelo ocupa ~282 MiB en BF16 y puede ejecutarse en CPU o NPU sin conexion, gestionando charla cotidiana multi-turno en chino con respuestas breves.
- Compañia conversacional y bienestar ligero: por su puntuacion alta en empatia (3,90/5) y banter (4,30/5), encaja en asistentes de conversacion casual que responden con tono coloquial y sin plantillas rigidas.
- Seguimiento de detalles en conversaciones largas de chat, por ejemplo recordar quien recibio un premio o quien lo fue a recoger en turnos sucesivos (role-binding con 31,7 % de acierto en el test interno de 60 dialogos).
- Reescritura de mensajes de texto: reescribir un SMS con otra hora, cambiar el tono o eliminar saludos y vocativos, como muestra la propia model card.
- Jugueteo y banter en espanol no disponible: solo chino e ingles; puede usarse en productos de chat para usuarios chinos con necesidades de baja latencia y coste.
- Prototipado de pipelines de generacion de datos conversacionales en chino: al ser pequeño y con licencia Apache 2.0, puede servir como generator o anotador dentro de un pipeline mas grande.
- Investigacion sobre capas de memoria n-gram in-network: la implementacion permite experimentar con transplante de tablas de n-gramas y evaluar el impacto en idiomas distintos del original.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un benchmark interno de 200 dialogos multi-turno en chino (2-4 turnos por dialogo, sin teacher forcing), evaluado por un juez MoE de 35B (`Qwen3.6-35B-A3B`) sin exposicion al entrenamiento ni a la seleccion.

| Metrica | Valor |
|---|---|
| Puntuacion global de calidad (juez 35B MoE, 200 dialogos) | 3,210 / 5,0 (87/200 aprobados claros) |
| Puntuacion inicial de referencia | 2,960 / 5,0 (+0,250; IC 95 % [+0,025, +0,470]) |
| Banter | 4,30 / 5,0 |
| Empatia | 3,90 / 5,0 |
| Grounding | 3,30 / 5,0 |
| Practical | 2,37 / 5,0 |
| Memory | 2,30 / 5,0 |
| Win rate vs Qwen3-0.6B (3 semillas) | 67,75 % (DE 0,81 pp; juez 35B MoE 54,67 %; +3,29 pp; IC 95 % [+0,63, +5,92]) |
| Head-to-head vs release inicial en chino (3 semillas) | 54,54 % (IC 95 % [52,38 %, 56,71 %]; juez 35B MoE 53,00 %) |
| Role-binding accuracy (suite de 60 dialogos) | 31,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 282 MiB en BF16; unos 150 MiB en cuantizacion de 4 bits (la cuantizacion no esta documentada en la informacion proporcionada, pero el tamaño de pesos lo permite).
- GPU recomendadas: cualquiera con mas de 1 GiB de memoria; el entrenamiento se realizo en 16 dies Huawei Ascend 910 (cluster Atlas 800T A3).
- Cabe en GPU consumer y, muy probablemente, en dispositivos moviles o CPU: es un modelo on-device por diseno.
- Opciones de despliegue: el modelo usa `custom_code` (requiere `trust_remote_code`), por lo que la compatibilidad con llama.cpp, Ollama, vLLM o TGI no esta confirmada en la informacion disponible. Existe un motor de inferencia especifico para Ascend en GitHub (`Haidass2.0-Ascend`).
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo detiene en EOS en el 99,8 % de casos y genera en promedio unas 30 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M-zh | 146M | No disponible | Apache 2.0 | 3,210/5,0 en el benchmark interno (juez 35B MoE); 67,75 % win rate vs Qwen3-0.6B | Hugging Face; demo ZeroGPU |
| Qwen3-0.6B (no-thinking) | 600M (4× mayor) | No disponible en la informacion | Licencia de Qwen (no disponible detalle) | Referencia de comparacion; win rate 67,75 % a favor de Haidass y 54,67 % con juez 35B MoE | Hugging Face |
| Haidass-Chat-2.0-146M (ingles) | 146M | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | No disponible | Usado como juez en GRPO, no como comparable directo | Hugging Face |

## Limitaciones y advertencias

- El propio autor la define como limitada para matematicas, programacion, QA enciclopedico y redaccion larga: esta afinada para conversacion cotidiana en chino.
- Riesgo de alucinacion: pese a los verificadores anti-fabricacion y a la abstencion entrenada, el modelo puede inventar detalles; el acierto en memoria multi-turno sobre detalles no mencionados es bajo (2,30/5,0).
- El role-binding accuracy es del 31,7 % en la suite interna, lo que supone errores frecuentes al atribuir acciones a personajes.
- Contexto: la longitud de contexto no esta documentada, por lo que no se garantiza el manejo de conversaciones muy largas.
- Idiomas: solo chino e ingles; no hay soporte documentado de espanol.
- Sesgos: no se han publicado analisis de sesgos; el entrenamiento con datos sinteticos de Qwen3.8-27B puede heredar sesgos de ese generador.
- Licencia Apache 2.0: permite uso comercial sin restricciones de produccion por parte de la licencia, pero requiere `trust_remote_code` por el codigo personalizado; hay que auditar dicho codigo antes de desplegar en produccion.
- El benchmark publicado es interno (200 dialogos) y no un leaderboard de terceros; la comparativa con Qwen3-0.6B usa un modo no-thinking y debe interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M-zh
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Modelo hermano en ingles: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Demo interactivo (Space ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor Ascend: https://github.com/Haidass/Haidass2.0-Ascend
