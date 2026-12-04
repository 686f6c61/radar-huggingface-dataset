# jhlyu/aiwa_r6_int4

## Resumen

Aiwa r6 es un ajuste fino del modelo base Qwen/Qwen3.6-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El ajuste lo publica el usuario jhlyu y está pensado para un robot bípedo pequeño llamado Aiwa (爱娃) que atiende visitantes en un concesionario de coches AITO (问界). El repositorio contiene tanto el adaptador LoRA (rango 16, 1 época, 13.842 filas) como la versión fusionada y cuantizada a INT4 en formato compressed-tensors, lista para servirse con vLLM sobre una NVIDIA Jetson AGX Orin.

El modelo no es un chat de propósito general: se entrenó con los prompts exactos del enrutador del robot, que incluyen un system prompt largo con la persona de Aiwa y los hechos del robot, además de un bloque de puntos clave en los turnos sobre coches. Si se le envía texto de usuario sin ese contexto, se comporta de forma muy parecida al modelo base. Su interés radica en que documenta un caso real de despliegue de un LLM en el borde (edge), con cuantización W4A16, kernels Marlin y un conjunto de pruebas de comportamiento específicas del dominio.

La versión publicada ocupa 21,9 GB en el repositorio y mantiene en bf16 las puertas del router, las capas de atención lineal, la torre de visión y la cabeza de salida, mientras que la atención, los expertos compartidos y los expertos enrutados se cuantizan a 4 bits. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), con capas de atención lineal y torre de visión |
| Parametros totales | no disponible (el nombre del modelo base indica 35B) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, ~3B activos) |
| Longitud de contexto | 16k recomendado en Jetson AGX Orin de 64 GB; máximo no disponible |
| Tipos de cuantizacion | INT4 W4A16 (grupos de 128, RTN sin datos, compressed-tensors); también se publica el adaptador LoRA en bf16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (vllm_w4a16), adaptador LoRA, script make_gguf.sh para GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con capas de atención lineal y una torre de visión, según se deduce de los tags y de la descripción del proceso de cuantización (atención, expertos compartidos y expertos enrutados a 4 bits; router, capas lineales y torre de visión en bf16). El ajuste r6 se construyó fusionando un LoRA de rango 16 entrenado durante 1 época sobre 13.842 filas, y después cuantizando a W4A16 con llm-compressor en modo data-free (RTN).

El entrenamiento se hizo sobre los prompts exactos del enrutador del robot: un system prompt largo con la persona, los hechos del robot y las reglas de respuesta, más un bloque de hechos 【整理好的要点】 en los turnos sobre coches. r6 parte del conjunto completo de r5, limpio, más las filas que un experimento pequeño de 2.000 filas (r5-small) demostró útiles: acciones de seguimiento, avance continuo (100 m), giro antes de desplazamientos laterales, confirmación antes de actuar ante peticiones confusas y control de volumen de voz. También se re-respondieron 496 filas de coches desde sus propios hechos, se eliminaron finales genéricos de pregunta (del 31 % al 15 % en respuestas de coches), se añadieron 254 filas de diálogos que continúan tras una pregunta de aclaración, se descartaron 58 filas de comparación donde Aiwa retiraba hechos correctos y se corrigieron 56 sumas erróneas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en chino e inglés, orientada a la interacción con visitantes de un concesionario.
- Respuestas sobre los coches M5–M9 a partir de un bloque de hechos inyectado en el prompt.
- Emisión de etiquetas de acción para el robot: `[表情:X][动作:Y]`, con como máximo una acción por respuesta.
- Acciones de movimiento: avance en metros (paso de 0,5 m), giro de 180° (`转身`), giros de 90° (`左转`/`右转`), desplazamiento lateral (girar y luego caminar), avance continuo de 100 m y parada.
- Acciones de seguimiento de personas (`跟随`, `切换跟随`).
- Control de volumen de voz (`调低音量`, `调高音量`).
- Juegos de palabras y recitado de poemas.
- Razonamiento aritmético básico (GSM8K) y conocimiento general (Chinese-SimpleQA).
- Capacidad de visión heredada del modelo base (torre de visión en bf16), aunque no se documenta su uso en el robot.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Atención al cliente en concesionario: el robot mantiene conversaciones multi-turno con visitantes, presenta los modelos M5–M9 y responde dudas a partir del bloque de hechos inyectado en cada turno.
- Guía físico-interactiva: traduce instrucciones verbales en etiquetas de acción (avanzar 1,5 m, girar 180°, seguir a una persona) que el controlador del robot ejecuta.
- Juegos y entretenimiento: organiza juegos de palabras y recita poemas para amenizar la espera de los visitantes.
- Control por voz con confirmación: ante peticiones confusas, pide aclaración antes de actuar, lo que reduce movimientos erróneos del robot.
- Ajuste de interacción por volumen: detecta que el visitante dice que Aiwa habla demasiado alto o bajo y emite la acción de volumen correspondiente.
- Despliegue en el borde: al estar cuantizado a INT4 W4A16, cabe en una Jetson AGX Orin de 64 GB con vLLM y kernels Marlin, sin necesidad de servidores GPU en la nube.
- Base para otros robots de sala de exposición: el adaptador LoRA y los scripts de fusión y cuantización permiten reentrenar la persona y los hechos para otro producto o idioma.

## Benchmarks y rendimiento

Los resultados publicados comparan r5 y r6 en bf16, medidos con el enrutador y los hechos reales del robot. La build INT4 pasa `check_model.py` 12/12 y dio las mismas etiquetas y hechos que bf16 en una comprobación en vivo, pero la ronda completa de pruebas se hizo en bf16.

| Prueba | r5 bf16 | r6 bf16 |
|---|---|---|
| Sonda de comportamiento: 93 líneas reservadas | 81/93 | 89/93 |
| Pregunta lo mismo dos veces, 60 visitas simuladas | 20 | 6 |
| Visitas simuladas, respuestas fallidas | 9,3 % | 9,8 % |
| Juego de adivinanzas | 93,0 % | 93,8 % |
| 576 preguntas de un solo coche (juzgadas) | 559 | 558 |
| 256 preguntas de comparación, fallidas | 21 | 18 |
| Inglés: en inglés / juzgadas | 97 · 80 | 97 · 80 |
| Sonda de base de conocimiento de coches | 126/150 | 128/150 |
| Sonda de barreras (política, salud, trivia, réplica) | 68/80 | 69/80 |
| Volumen de voz: alto / bajo / más alto + repetir | 0 · 0 · 0 | 8/10 · 8/10 · 5/6 |
| GSM8K / Chinese-SimpleQA (200 cada uno) | 180 · 162 | 181 · 158 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio INT4 ocupa 21,9 GB; en una Jetson AGX Orin de 64 GB se recomienda `--gpu-memory-utilization` entre 0,5 y 0,6 y contexto de 16k.
- GPU recomendadas: NVIDIA Jetson AGX Orin (compute capability 8.7) y AGX Thor (11.0); también Ampere y posteriores con soporte de kernels Marlin INT4.
- Cabe en GPU de consumo: no se documenta; los kernels Marlin requieren compute capability 8.0 o superior, lo que incluye algunas RTX de la serie 30 y 40, pero no se confirma su funcionamiento en la información disponible.
- Opciones de despliegue: vLLM (probado con la versión 0.33.0, que conoce `qwen3_5_moe`), con servidor compatible con OpenAI; se incluye `serve_vllm.sh`. También hay `make_gguf.sh` para generar GGUF, aunque no se detalla el soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El enrutador envía temperatura 1,0 y `max_tokens` 200; el prefix caching ayuda porque el system prompt se repite en cada turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiwa r6 (este) | 35B MoE (A3B) | 16k recomendado | INT4 W4A16 + LoRA bf16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE (A3B) | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Aiwa r4 (jhlyu/aiwa_r4_int4) | 35B MoE (A3B) | no disponible | INT4 W4A16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: enviado con texto de usuario sin el system prompt y el bloque de hechos del enrutador, se comporta como el modelo base.
- Requiere el paquete del enrutador en su commit del 2026-12-04 o posterior, cuyo `env.sh` carga el system prompt y los hechos del robot de r6.
- Puntos débiles conocidos: cuando un visitante discute una cifra deportiva o de juego, tiende a darle la razón en lugar de decir que no está seguro; a veces responde estadísticas exactas de trivia que debería rechazar; pierde algunas formulaciones de avance continuo ("往左边挪下去"); rechaza la mayoría de especificaciones de chips y gadgets (por ejemplo, RK3588); las visitas de más de 6 intercambios no estaban en los datos de entrenamiento.
- Riesgo de alucinación en conocimiento general y en datos numéricos, mitigado parcialmente por el bloque de hechos inyectado.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- La cuantización INT4 se hizo sin datos (RTN), lo que puede degradar ligeramente la calidad frente a bf16; la evaluación completa se hizo en bf16.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo está especializado en un dominio muy concreto y no se ha validado fuera de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jhlyu/aiwa_r6_int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Versión anterior r4: https://huggingface.co/jhlyu/aiwa_r4_int4
