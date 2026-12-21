# DALabCommunity/Haidass-Chat-2.0-146M-zh

## Resumen

Haidass-Chat-2.0-146M-zh es un modelo de lenguaje conversacional de 146 millones de parametros desarrollado por DALabCommunity, derivado del modelo base Haidass-2.0-146M-Base mediante mid-training en chino de 71.500 millones de tokens, SFT multi-turno en dos etapas y GRPO on-policy con verificadores deterministas. Su objetivo es la conversacion cotidiana multi-turno en chino, con respuestas breves (media de 34 caracteres), parada limpia de fin de turno (100% de tasa EOS) y seguimiento de detalles de persona y contexto entre turnos.

El modelo destaca por una innovacion poco habitual: la base original almacena 15.000.064 parametros (10,2% del total) en una tabla de lookup de bigramas y trigramas integrada en la red (`model.ngram.table`), donde solo el 0,04% de los bigramas y el 0,00% de los trigramas contenian entradas integramente en chino. El equipo trasplanto los indices a frases chinas de alta frecuencia, reactivando esa capa de memoria de 15M de parametros sin tocar los 131M de pesos del backbone preentrenado.

Es relevante ahora porque demuestra que un modelo de 146M de parametros (unos 282 MiB en BF16) puede competir en conversacion natural china frente a modelos cuatro veces mayores como Qwen3-0.6B en modo no-thinking, con un 67,50% de tasa de victoria media en evaluacion ciega con jueces duales. Su licencia Apache 2.0 y su tamano lo hacen apto para despliegue on-device y en hardware Ascend. Es importante senalar que el modelo esta especializado en chat cotidiano y no es un asistente generalista: no esta disenado para matematicas, programacion, QA enciclopedico ni generacion de ensayos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base con tabla de lookup de bigramas y trigramas integrada en la red, `model.ngram.table`) |
| Parametros totales | 146.420.938 (146M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (codigo personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la model card, salvo que el backbone preentrenado cuenta con 131M de parametros y que el modelo incorpora una tabla de lookup de bigramas y trigramas en red de 15.000.064 parametros (10,2% del total), denominada `model.ngram.table`. Sobre el base original, orientado al ingles, se realizo un trasplante de indices N-grama a frases chinas de alta frecuencia, porque en la version original solo el 0,04% de los bigramas y el 0,00% de los trigramas contenian entradas en chino.

El entrenamiento consta de tres fases: un mid-training en chino de 71.500 millones de tokens ejecutado sobre 16 dies Ascend 910 en un cluster Huawei Atlas 800T A3; un SFT multi-turno en dos etapas; y un GRPO on-policy con 1.536 prompts y 12.288 rollouts, regularizado con KL (`beta = 0.06`, `anchor_ce = 0.12`). El GRPO combino puntuacion por rubrica con un juez `Qwen3.8-27B` y verificadores programaticos deterministas: anti-eco, vinculacion de entidades y roles, penalizacion de falsa ignorancia, comprobacion de reescritura sin cambios, comprobacion de inversion de perspectiva y guarda de registro.

## Capacidades

- Generacion de texto conversacional en chino cotidiano, con respuestas concisas (media de 34,0 caracteres) y parada limpia de fin de turno (100% de tasa EOS).
- Seguimiento de detalles de personajes y roles a lo largo de conversaciones multi-turno (2 a 4 turnos en el benchmark interno).
- Capacidad de banter y humor, con tasa de victoria del 71,7% frente a Qwen3-0.6B en la categoria de chacota y conversacion informal.
- Empatia conversacional y respuesta a compartir experiencias diarias (66,5% de tasa de victoria en la categoria de empatia).
- Grounding: evitar afirmaciones sin base y no adivinar hechos no confirmados (70,6% en la categoria de grounding).
- Reescritura practica de mensajes (cambiar tono, eliminar vocativos, ajustar registro) con 63,3% en la categoria practica.
- Capacidades multilingues limitadas a zh y en, con foco claro en el chino.
- No soporta, segun el propio autor, matematicas, programacion, QA enciclopedico ni generacion de ensayos largos.
- No se menciona soporte de tool calling, function calling, agentes, modo thinking ni capacidades de vision o audio.

## Casos de uso

- Chat conversacional on-device en chino: con 146M de parametros y unos 282 MiB en BF16, el modelo cabe en dispositivos con memoria muy limitada y ofrece respuestas breves y naturales, adecuadas para asistentes integrados en moviles, altavoces o terminales embebidos.
- Atencion al cliente informal y mensajeria: el modelo mantiene el hilo de conversaciones de 2 a 4 turnos y rastrea quien hizo que (por ejemplo, quien recibio un premio y quien lo fue a recoger), lo que permite gestionar dialogos cotidianos de soporte ligero sin plantillas rigidas.
- Reescritura de mensajes: puede adaptar el tono de un mensaje (mas o menos formal, eliminar saludos, acortar a una frase) en varias iteraciones, util para herramientas de composicion de mensajes en apps de mensajeria.
- Generacion de respuestas empaticas: en aplicaciones de bienestar o diarios personales, el modelo responde a compartir experiencias diarias con un tono proximo y sin discursos moralizantes, con 3,48/5 en la escala unilateral de calidad del juez de 35B MoE en la categoria de empatia.
- Banter y entretenimiento: chatbots de ocio o companions conversacionales que necesitan responder a chistes, quejas o comentarios ironicos con naturalidad (71,7% de tasa de victoria frente a Qwen3-0.6B en esa categoria).
- Filtrado de conversaciones con deteccion de incertidumbre: su capacidad de grounding (70,6%) lo hace util como primera capa en sistemas que deben evitar inventar hechos cuando el usuario pregunta por situaciones no confirmadas.
- Prototipado e investigacion de tecnicas de alineacion: el pipeline documentado (trasplante de N-gramas, SFT multi-turno, GRPO con verificadores deterministas) sirve como referencia reproducible para experimentos de alineacion en modelos pequenos sobre hardware Ascend.

## Benchmarks y rendimiento

Los resultados provienen de un benchmark interno de 200 dialogos multi-turno en chino (`zh100_eval_200.jsonl`, 2 a 4 turnos por dialogo, auto-rollout completo sin teacher forcing), con cinco pilares (Banter, Empathy, Grounding, Memory, Practical). El autor advierte de que no es un leaderboard publico de terceros y de que etapas historicas de la linea del checkpoint tuvieron exposicion indirecta a la familia de jueces MoE durante la exploracion de datos.

Comparacion cara a cara con `Qwen/Qwen3-0.6B` (4 veces mayor, modo no-thinking), con evaluacion ciega de posiciones intercambiadas y empates a 0,5:

| Metrica (200 dialogos multi-turno, auto-rollout) | Haidass-Chat-2.0-146M-zh | Qwen3-0.6B (no-thinking) |
|---|---|---|
| Tasa de victoria media con jueces duales (27B dense y 35B MoE), greedy | 67,50% | 50,00% |
| Tasa de victoria con juez 27B dense, greedy | 80,25% | 50,00% |
| Tasa de victoria con juez 35B MoE, greedy | 54,75% | 50,00% |
| Tasa de victoria media con jueces duales, 3 semillas muestreadas | 64,71% | 50,00% |
| Puntuacion unilateral de calidad del juez 35B MoE (escala 1-5) | 3,005 / 5,0 (75/200 claros) | No disponible |
| Parada limpia de fin de turno (tasa EOS) | 100,0% | No disponible |
| Longitud media de respuesta / eco de historial de 6-gramas | 34,0 caracteres / 10,95% | No disponible |

Desglose por pilar (decodificacion greedy, 200 dialogos bloqueados):

| Pilar | Tasa de victoria con jueces duales vs Qwen3-0.6B | Puntuacion unilateral 35B MoE (1-5) | Longitud media de respuesta |
|---|---|---|---|
| Banter (chacota y charla) | 71,7% | 4,17 / 5,0 | 37,3 caracteres |
| Grounding (no adivinar hechos) | 70,6% | 2,80 / 5,0 | 40,1 caracteres |
| Empathy (empatia emocional) | 66,5% | 3,48 / 5,0 | 38,0 caracteres |
| Memory (detalles de personajes multi-turno) | 66,0% | 2,52 / 5,0 | 27,8 caracteres |
| Practical (reescritura practica) | 63,3% | 2,13 / 5,0 | 27,9 caracteres |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 282 MiB en BF16 para los pesos, segun indica la model card; no se proporcionan cifras para otras cuantizaciones.
- GPU recomendadas: el entrenamiento se realizo en 16 dies Ascend 910 (cluster Huawei Atlas 800T A3); para inferencia no se especifican GPU concretas, pero por tamano cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 146M de parametros (unos 282 MiB en BF16).
- Opciones de despliegue: PyTorch/Transformers con `trust_remote_code=True` (Quickstart documentado en la model card); existe un motor C especifico para Ascend, Haidass2.0-Ascend, en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M-zh | 146M | No disponible | 67,50% de tasa de victoria media con jueces duales vs Qwen3-0.6B | Apache 2.0 | Hugging Face (DALabCommunity), demo en Space |
| Qwen3-0.6B (modo no-thinking) | 0,6B (4x mayor) | No disponible | 50,00% (referencia de paridad en la comparacion) | No disponible en la informacion | Hugging Face (Qwen) |
| Haidass-Chat-2.0-146M (version en ingles) | 146M | No disponible | No disponible | Apache 2.0 (segun tags del modelo hermano) | Hugging Face (DALabCommunity) |
| Haidass-2.0-146M-Base | 146M | No disponible | No disponible | No disponible | Hugging Face (DALabCommunity) |

## Limitaciones y advertencias

- El propio autor declara que el modelo no es un asistente generalista: no esta disenado para matematicas, programacion, QA enciclopedico ni generacion de ensayos largos.
- El benchmark de evaluacion es interno (200 dialogos multi-turno en chino) y no un leaderboard publico de terceros; ademas, etapas historicas de la linea del checkpoint tuvieron exposicion indirecta a la familia de jueces MoE durante la exploracion de datos, lo que puede introducir sesgo en las puntuaciones.
- La puntuacion unilateral de calidad global es de 3,005 sobre 5, con solo 75 de 200 dialogos clasificados como claros; los pilares de Memory (2,52) y Practical (2,13) obtienen puntuaciones notablemente mas bajas que Banter (4,17).
- Existe un eco de historial de 6-gramas del 10,95%, es decir, el modelo repite fragmentos de turnos anteriores en aproximadamente una de cada diez respuestas.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con conversaciones largas.
- El soporte multilingue se limita a chino e ingles, con foco claro en el chino; el rendimiento en ingles no esta cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor y anade superficie de riesgo en produccion.
- No se documentan cuantizaciones disponibles ni soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar el despliegue en infraestructura convencional.
- Riesgo de alucinacion no cuantificado fuera del pilar de grounding; el propio autor enfatiza que el modelo no debe usarse para QA factua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M-zh
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Version en ingles: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Demo interactiva (Space, EN / 中文): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor C para Ascend: https://github.com/Haidass/Haidass2.0-Ascend
