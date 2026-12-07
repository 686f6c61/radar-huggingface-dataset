# hweller1/wayfinder-qwen-35b-a3b-eff

## Resumen

wayfinder-qwen-eff es un ajuste fino de Qwen3.6-35B-A3B (35.951.822.704 parámetros totales, 3B activos por token) orientado a actuar como subagente de búsqueda de código. Lo publica el usuario hweller1 y parte del modelo base de Alibaba Qwen, un transformer MoE con arquitectura `qwen3_5_moe` y capacidad image-text-to-text. El modelo no es un asistente general: está post-entrenado específicamente para recorrer repositorios, lanzar búsquedas híbridas y devolver una lista corta de ficheros relevantes para una petición dada.

La propuesta técnica es la eficiencia. Frente a su punto de partida supervisado (wayfinder-qwen), mantiene el mismo recall en tareas con briefs largos (120-165 palabras) pero consume aproximadamente la mitad de tokens (106k frente a 213k) y realiza unas 2,6 vueltas menos por búsqueda (5,3 frente a 7,9). Esa reducción se traduce en un coste por búsqueda de 0,026 dólares frente a 0,047 según los precios de lista de Tinker.

Es relevante ahora porque los pipelines agénticos de ingeniería de software gastan la mayor parte del presupuesto en exploración de código: un subagente que localice ficheros con menos turnos y menos tokens abarata directamente el coste de los agentes de codificación que lo invocan. El repositorio es una release de pesos (71,9 GB en safetensors bf16) y no contiene datos de entrenamiento ni trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0-and-muse-model-license (Derivative bajo Muse Model License) |
| Formato de pesos | safetensors (bf16), con config, tokenizer y chat template de Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con mezcla de expertos en el que se activan 3B parámetros por token sobre un total de 35,9B. Conserva sin cambios el config, el tokenizer y el chat template del base, lo que facilita el reemplazo directo en infraestructuras que ya sirven el modelo original. La modalidad declarada incluye image-text-to-text, aunque el ajuste se centra en búsqueda de código.

El post-entrenamiento tiene dos fases. Primero, un ajuste LoRA de rango 64 sobre los mismos transcripts de búsqueda empleados en wayfinder-qwen, fusionado después en los pesos base. Segundo, 10 pasos de reinforcement learning sobre un pool de 1.046 tareas con briefs largos, con una recompensa compuesta: 0,7 veces recall más 0,3 veces recall ponderado por rango, multiplicado por un factor de eficiencia de 1 menos coste sobre un techo fijo, donde el coste combina la mitad de las vueltas sobre 20 más la mitad de los tokens sobre 400k. Los pesos publicados corresponden al checkpoint del paso 10. La innovación no está en la arquitectura sino en la función de recompensa, que penaliza explícitamente el gasto de turnos y tokens.

## Capacidades

- Búsqueda de código como subagente: recibe una petición en lenguaje natural y devuelve una lista de como máximo 12 ficheros relevantes.
- Uso de herramientas (tool calling): ejecuta búsqueda híbrida y otras herramientas definidas en la model card de wayfinder-qwen.
- Razonamiento multi-paso: encadena varias vueltas de búsqueda hasta cerrar el informe final.
- Generación de informes finales: en las 400 ejecuciones del benchmark, todas las del modelo eff presentaron informe final.
- Eficiencia controlada: hábito entrenado de reducir turnos y tokens sin sacrificar recall en briefs largos.
- Capacidad multimodal heredada del base (image-text-to-text), no evaluada en el ajuste.
- Multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Agentes de codificación con subagente de búsqueda: un agente principal delega la localización de ficheros en wayfinder-qwen-eff, que con unas 5,3 vueltas y 106k tokens devuelve la lista corta, reduciendo el coste total del pipeline.
- Revisión de pull requests a gran escala: dado un brief del cambio, el modelo identifica los ficheros afectados y sus dependencias para que el revisor priorice la lectura.
- Enrutado de incidencias a equipos: a partir de la descripción de un bug, localiza los módulos implicados en repositorios grandes y entrega la lista al sistema de tickets.
- Onboarding en bases de código desconocidas: responde a peticiones del tipo "dónde se gestiona la autenticación" con los ficheros concretos, útil para nuevos integrantes del equipo.
- Indexación y catalogación de monorepos: ejecutado en lote sobre briefs generados, produce mapas de ficheros por funcionalidad que alimentan sistemas de documentación interna.
- Automatización de tareas de mantenimiento: localiza los puntos de cambio para refactors mecánicos (renombrados, migraciones de API) antes de invocar al agente que aplica las modificaciones.
- Evaluación comparativa de buscadores de código: sirve como referencia interna para medir recall y coste de otras soluciones sobre los mismos briefs.

## Benchmarks y rendimiento

Resultados sobre 200 tareas held-out de repositorios no vistos en entrenamiento, con briefs largos (120-165 palabras, mediana 155), 2 muestras por tarea (400 ejecuciones por modelo), temperatura 0,85, top-p 0,95, top-k 20. Recall@12 mide la proporción de ficheros correctos en la lista final de hasta 12 tras la cascada de recuperación.

| Modelo | Recall@12 | Turnos por búsqueda | Tokens por búsqueda | Coste por búsqueda |
|---|---|---|---|---|
| wayfinder-qwen (inicio supervisado) | 0,744 | 7,9 | 213k | 0,047 USD |
| wayfinder-qwen-eff | 0,743 | 5,3 | 106k | 0,026 USD |
| Diferencia | -0,001 (±0,010) | -2,6 (±0,2) | -107k (±11k) | -0,021 USD (±0,003) |

En consultas cortas (asunto de commit de una línea) el recall baja a 0,527 frente a 0,544 del modelo supervisado (diferencia -0,017, intervalo -0,030 a -0,003), con 105k frente a 240k tokens. En una comprobación de 20 tareas con vLLM, los turnos y tokens coincidieron con el modelo servido en Tinker (5,2 frente a 5,15 turnos; 91k frente a 93k tokens) y el recall fue 0,81 frente a 0,84, dentro del ruido de 20 tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 35,9B parámetros en bf16 los pesos ocupan aproximadamente 72 GB, por lo que la inferencia en precisión completa requiere múltiples GPU.
- GPU recomendadas: no disponible de forma explícita; el benchmark se sirvió con vLLM y el modelo base se asocia a despliegues en H100 según la base de coste de la model card.
- Cabe en consumer GPU: no en bf16; requeriría cuantización a 4 bits (no publicada en el repositorio) para acercarse a 24 GB de VRAM.
- Opciones de despliegue: vLLM (verificado en la comprobación de 20 tareas) y transformers; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; solo se reportan turnos y tokens por búsqueda (5,3 turnos, 106k tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@12 (briefs largos) | Tokens por búsqueda | Licencia |
|---|---|---|---|---|---|
| wayfinder-qwen-eff | 35,9B totales / 3B activos | no disponible | 0,743 | 106k | Apache-2.0 + Muse Model License |
| wayfinder-qwen | 35,9B totales / 3B activos | no disponible | 0,744 | 213k | Apache-2.0 + Muse Model License |
| Qwen3.6-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | Apache-2.0 |

La model card menciona comparaciones con "frontier searchers", Agents-A1 y puntos agrupados, pero los valores concretos no se incluyen en la información disponible.

## Limitaciones y advertencias

- Un solo run de entrenamiento y una sola semilla: la diferencia de recall frente a wayfinder-qwen está dentro del intervalo, pero otra ejecución podría dar resultados distintos.
- Sin medir: la tasa de éxito end-to-end en tareas de codificación con este buscador, y el comportamiento en repositorios y lenguajes fuera del conjunto held-out.
- El hábito de eficiencia cuesta recall en consultas cortas de una línea; el uso previsto son briefs largos.
- Idiomas: solo inglés declarado.
- Licencia: los pesos son un Derivative bajo la Muse Model License; deben acompañarse `LICENSE-MUSE-SPARK-OPEN.md` y `USE_POLICY-MUSE-SPARK-OPEN.md`, y la atribución debe aparecer en cualquier producto o servicio que los use. Revisar el fichero `NOTICE` con las tres obras de las que deriva.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo emite informes finales y podría listar ficheros inexistentes, por lo que conviene validar la salida contra el repositorio.
- El repositorio no incluye datos de entrenamiento ni trayectorias, lo que limita la auditoría del comportamiento aprendido.
- El coste por búsqueda reportado usa precios de Tinker, no coste de autoalojamiento; la posición en la figura de Pareto es una estimación escalada, no una medición directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hweller1/wayfinder-qwen-35b-a3b-eff
- Modelo predecesor (wayfinder-qwen): https://huggingface.co/hweller1/wayfinder-qwen-35b-a3b
- Modelo base (Qwen3.6-35B-A3B): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia Muse Spark Open: https://huggingface.co/hweller1/wayfinder-qwen-35b-a3b-eff/blob/main/LICENSE-MUSE-SPARK-OPEN.md
