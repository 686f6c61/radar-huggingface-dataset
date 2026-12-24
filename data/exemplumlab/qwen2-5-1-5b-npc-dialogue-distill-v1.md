# ExemplumLab/qwen2.5-1.5b-npc-dialogue-distill-v1

## Resumen

`ExemplumLab/qwen2.5-1.5b-npc-dialogue-distill-v1` es un adaptador LoRA de ámbito específico (task-scoped) publicado por ExemplumLab sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su objetivo no es el chat generalista, sino el diálogo de personajes no jugables (NPC) en videojuegos y experiencias interactivas: mantener la voz del personaje, la continuidad factual de la historia y unos límites explícitos de interacción.

El adaptador se ha entrenado con un método de destilación sobre 437 ejemplos de entrenamiento y 146 de validación, en un régimen corto de 60 pasos con tasa de aprendizaje 0,0001. El impacto medido es muy marcado en la tarea: pasa de 0/30 en el pack de desarrollo `npc-dialogue` (versión 2027-09) con el modelo base a 27/30 con el adaptador (90,0 %), y de 0/10 a 7/10 en una puerta sellada privada cuyos resultados solo se publican como recuento.

Es relevante ahora porque propone un patrón de publicación de adaptadores verificables y acotados (checksums, evidencia de evaluación incluida, verificación determinista de etiquetas) para un caso de uso muy concreto: NPC conversacionales en juegos. El coste de inferencia es bajo (modelo de 1,5 B en bf16), pero hay que asumir que es un adaptador, no pesos fusionados, y que el rendimiento fuera de su tarea declarada no está respaldado por la evidencia publicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (modelo base Qwen2.5-1.5B-Instruct) con adaptador PEFT LoRA |
| Parametros totales | 1,5 B (modelo base; el adaptador LoRA se suma aparte, tamaño total no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bf16 en el adaptador; no se incluyen pesos fusionados ni GGUF ni MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter/adapter_model.safetensors`) |

Datos adicionales del release: ID de repo `ExemplumLab/qwen2.5-1.5b-npc-dialogue-distill-v1`, versión `v1`, slug `qwen2.5-1.5b-npc-dialogue-distill`, método `distill`, tamaño del repositorio 0,1 GB, revisión del modelo base fijada en `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

## Arquitectura y entrenamiento

El modelo cargo es un adaptador LoRA (PEFT) que se aplica sobre una revisión fijada de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer autoregresivo decoder-only de 1,5 B parámetros. El repositorio incluye los ficheros del adaptador (`adapter_config.json`, `adapter_model.safetensors`, plantilla de chat `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json`), la evidencia de evaluación y metadatos de release con checksums (`manifest.json`, `SHA256SUMS`).

El entrenamiento sigue la receta `npc-dialogue-distill-qwen25-1p5b-v1`, con el pack de entrenamiento `npc-dialogue-distill-basics`, 437 ejemplos de entrenamiento y 146 de validación (hashes SHA-256 publicados en la model card). El calendario de fine-tuning es de 60 pasos con tasa de aprendizaje 0,0001 y método de destilación. Las etiquetas de entrenamiento se filtraron mediante un verificador determinista de npc-dialogue. No se informa en la información disponible de número de tokens, composición del dataset, ni de fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional acotada a personajes NPC, con voz de personaje, continuidad factual de la historia y límites de interacción explícitos.
- Cumplimiento de esquema y límites de respuesta cuando se incluyen en el prompt la ficha de personaje, el estado de la historia, el esquema permitido y los límites de longitud.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está declarado como de tarea específica y no como chat general.
- Modo de pensamiento, visión o audio: no disponible.
- Rendimiento medido en su tarea: 27/30 (90,0 %) en el pack de desarrollo `npc-dialogue` versión 2027-09, frente a 0/30 del base; 7/10 frente a 0/10 del base en la puerta sellada privada (solo recuentos).

## Casos de uso

- Diálogo de NPC en videojuegos RPG o de mundo abierto: integrar el adaptador sobre el modelo base y construir el prompt con la ficha del personaje, el estado narrativo actual, el esquema de respuesta y el máximo de tokens por réplica, delegando la generación de respuestas coherentes con el canon.
- Sistemas de conversación con límites duros: escenarios en los que el personaje no debe salirse de su rol ni revelar información fuera del estado de la historia; el adaptador está evaluado específicamente en límites explícitos de interacción.
- Prototipado rápido de guiones y ramas narrativas: generar variantes de réplica para ramas de diálogo con voz de personaje consistente, usando un modelo de 1,5 B que cabe en GPU de consumo.
- Generación asistida en pipelines de escritura de contenido: producir borradores de líneas de diálogo sujetas a esquema, con verificación determinista posterior, antes de pasar por edición humana.
- Sistemas de prueba automatizada de narrativa: usar el adaptador para simular respuestas de NPC contra un conjunto de casos de continuidad y límites, complementando el verificador determinista del autor.
- Despliegue en entornos con presupuesto de VRAM reducido: al ser un adaptador sobre 1,5 B en bf16, permite alojar múltiples personajes como adaptadores intercambiables sobre una misma instancia del modelo base, siempre que la inferencia soporte carga dinámica de adaptadores.
- Investigación sobre publicación reproducible de adaptadores: el release incluye `manifest.json`, `SHA256SUMS` y evidencia de evaluación, útil como referencia de trazabilidad en trabajos de ajuste fino acotado.

## Benchmarks y rendimiento

| Pack | Version | Base | Adapter | p50 base | p50 adapter |
|---|---|---:|---:|---:|---:|
| `npc-dialogue` | `2027-09` | 0/30 | 27/30 | 269 ms | 505 ms |

| Pack | Version | Passed | Total | Rate | State |
|---|---|---:|---:|---:|---|
| `npc-dialogue` | `2027-09` | 27 | 30 | 90,0 % | verified |

La puerta sellada privada reporta 0/10 con el base y 7/10 con el adaptador, pero solo como recuento y sin evidencia incluida. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Todas las métricas anteriores son mediciones deterministas de packs de desarrollo, no afirmaciones de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medida publicada; al tratarse de un adaptador sobre un modelo de 1,5 B en bf16, el modelo base pesa del orden de 3 GB en bf16, a lo que se suma el adaptador (repo de 0,1 GB) y la memoria de activaciones y KV cache según contexto.
- GPU recomendadas: no disponible en la información proporcionada; en términos generales, un modelo de 1,5 B en bf16 es apto para GPU de consumo con suficiente VRAM, pero el autor no publica recomendaciones.
- ¿Cabe en GPU de consumo? No disponible como afirmación del autor; por tamaño, sí es esperable en GPUs de consumo con VRAM suficiente para bf16.
- Opciones de despliegue: ha de cargarse con herramientas compatibles con PEFT sobre el modelo base fijado (ejemplo de la model card con `transformers` y `peft`: `AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-1.5B-Instruct')` + `PeftModel.from_pretrained(base, 'adapter')`). No se incluyen pesos fusionados, GGUF ni MLX, por lo que no hay artefactos listos para llama.cpp u Ollama en esta versión.
- Latencia y throughput: p50 de 269 ms con el modelo base y 505 ms con el adaptador en el pack de desarrollo `npc-dialogue` 2027-09; no se especifica el hardware de medida ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExemplumLab/qwen2.5-1.5b-npc-dialogue-distill-v1 | 1,5 B (base) + LoRA | No disponible | Adaptador LoRA para diálogo NPC | Apache 2.0 | Hugging Face, solo adaptador |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5 B | No disponible en esta ficha | Chat generalista | Apache 2.0 | Hugging Face, pesos completos |
| Otros adaptadores LoRA de diálogo NPC | No disponible | No disponible | Tarea específica | No disponible | No disponible en la información proporcionada |

Frente al modelo base, el adaptador sube de 0/30 a 27/30 en el pack de desarrollo, a costa de aumentar la latencia mediana de 269 ms a 505 ms. No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito estrictamente acotado: no es un modelo de chat general; requiere incluir en el prompt la ficha de personaje, el estado de la historia, el esquema permitido y los límites de respuesta.
- Las puntuaciones publicadas (27/30 en desarrollo, 7/10 en puerta sellada) son mediciones deterministas de packs concretos y no deben extrapolarse a capacidad general.
- La evidencia de la puerta sellada es solo de recuentos y no está incluida en el release; no es verificable de forma independiente.
- Distribución solo de adaptador: no hay pesos fusionados, GGUF ni MLX, lo que obliga a cargar el modelo base fijado y limita opciones de despliegue.
- Idiomas soportados no disponibles: no hay garantía publicada de comportamiento multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; como todo modelo generativo, existe riesgo de deriva fuera de personaje si el prompt no fija el estado y los límites.
- Licencia Apache 2.0 en el adaptador, pero el uso queda sujeto también a la licencia y condiciones del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0): el ecosistema de validación externa es inexistente.
- Recomendación del autor: verificar el release con `sha256sum -c SHA256SUMS` antes de usarlo y validar sobre prompts, esquemas y entorno propios.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/qwen2.5-1.5b-npc-dialogue-distill-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
