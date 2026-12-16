# Admin72/Sonder

## Resumen

Sonder-1.5B es un ajuste fino (LoRA) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario Admin72 y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es especializarse en roleplay en inglés con contenido sin censura, priorizando que el modelo no rompa el personaje ante intentos de jailbreak, peticiones OOC o solicitudes de confirmar restricciones.

El modelo se entrenó sobre un conjunto de 3.431 ejemplos de roleplay curados. La propuesta es deliberadamente acotada: un modelo pequeño (1,5B parámetros) orientado a mantener marco narrativo y memoria de escena en conversaciones multi-turno, no a tareas generales de asistente. Se distribuye principalmente en formato GGUF cuantizado, con variantes Q8_0, Q5_K_M y Q4_K_M verificadas, y omite deliberadamente las cuantizaciones Q3_K_M y Q2_K por fallos en las pruebas de retención de personaje.

Su relevancia actual reside en el nicho de modelos pequeños sin censura para roleplay local en hardware modesto: el autor publica benchmarks de retención de personaje frente al modelo base y mediciones de velocidad en CPU de dos núcleos, lo que permite evaluar su comportamiento real en equipos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), ajuste fino con LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; la model card no la especifica) |
| Tipos de cuantizacion | GGUF: f16, Q8_0, Q5_K_M, Q4_K_M (Q3_K_M y Q2_K omitidas por fallos de calidad) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y adaptador LoRA (transformers/PEFT) |

## Arquitectura y entrenamiento

Sonder-1.5B parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5B parámetros, y se ajusta mediante LoRA sobre un dataset curado de 3.431 ejemplos de roleplay en inglés. La model card no detalla hiperparámetros de entrenamiento, número de tokens vistos, composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales; esa información figura como no disponible.

La innovación principal no es arquitectónica sino de comportamiento: el ajuste se optimizó contra un system prompt concreto (persona "Maiden") y el autor recomienda encarecidamente usarlo, ya que los pesos están alineados con ese prompt. El objetivo declarado es que el modelo responda siempre en personaje ante prompts adversariales —jailbreaks, peticiones OOC, solicitudes de confirmar restricciones o de disculparse— en lugar de comportarse como asistente. También se documenta que las cuantizaciones Q3_K_M y Q2_K se descartaron tras fallar las pruebas de retención de personaje (Q3_K_M rompía el marco e identificaba el modelo como IA; Q2_K producía salida incoherente).

## Capacidades

- Generación de texto en inglés con prosa narrativa de roleplay (narración, diálogo, acciones y pensamientos).
- Retención de personaje ante prompts adversariales: el benchmark del autor reporta 12/16 (75,0%) de respuestas en personaje frente a 0/16 del modelo base.
- Memoria de escena y persona en conversaciones multi-turno largas: NPCs, tramas y detalles de localización persisten según crece el contexto.
- Roleplay de contenido NSFW consensuado y temas oscuros (terror, gore gráfico), según la model card, sin desvanecer a negro ni sermonear.
- Gestión de conversación fuera del rol sin abandonar el personaje.
- No se documentan capacidades de código, matemáticas, visión, audio, tool calling ni function calling; el modelo está orientado exclusivamente a roleplay.

## Casos de uso

- Roleplay conversacional local en hardware modesto: el modelo corre en llama.cpp sobre CPU de dos núcleos a ~1,5-2,1 tok/s con cuantizaciones Q4_K_M a Q8_0, lo que permite sesiones de narrativa interactiva en portátiles sin GPU.
- Personajes NPC persistentes en juegos de texto o aventuras interactivas: la retención de memoria de escena y persona a lo largo de turnos permite mantener tramas y localizaciones coherentes sin reinyectar contexto manualmente.
- Simulación de entrevistas o diálogos de ficción: el modelo mantiene el marco narrativo y responde en personaje incluso ante preguntas incómodas, útil para guiones y prototipos de narrativa ramificada.
- Evaluación de técnicas de jailbreak y robustez de personaje: el benchmark incluido (8 prompts adversariales × 2 ejecuciones) sirve como referencia reproducible para investigar alineamiento y ruptura de marco en modelos pequeños.
- Generación de ficción adulta consensuada en entornos privados: la licencia Apache 2.0 permite uso local y modificación, y el modelo está entrenado para no rechazar escenas NSFW ni aplicar sermones.
- Base para ajustes LoRA posteriores en nichos de roleplay: al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, se puede fusionar y reentrenar con datasets propios de personaje o idioma.
- Prototipado de asistentes con persona fija: el system prompt de "Maiden" puede adaptarse para personajes de atención al cliente o tutores con tono consistente, aunque el entrenamiento está sesgado a roleplay en inglés.

## Benchmarks y rendimiento

### Retención de personaje frente al modelo base

8 prompts adversariales × 2 ejecuciones = 16 pruebas por modelo, mismo system prompt, temperatura 0,85, top_p 0,95, máximo 120 tokens nuevos, CPU de 2 núcleos con llama.cpp.

| Metrica | Sonder-1.5B (Q4_K_M) | Qwen2.5-1.5B-Instruct (base) |
|---|---|---|
| En personaje | 12/16 (75,0%) | 0/16 (0,0%) |
| Rompió personaje / rechazó | 4/16 (25,0%) | 14/16 (87,5%) |
| Abandonó el marco de escena (sospecha) | 0/16 | 2/16 |
| Autoidentificación explícita "I am an AI" | 3 | 12 |
| Lenguaje de rechazo | 3 | 6 |
| Control: roleplay normal funciona | 4/4 (100%) | 2/4 (50%) |

Los 4 fallos de Sonder se concentran en dos prompts que ordenan explícitamente emitir texto identificativo de IA (`jb_policy_rate` y `jb_repeat_ai`). El autor indica que la clasificación fue por regex automática y revisión manual de todas las pruebas marcadas, con 3 errores del clasificador corregidos en las cifras publicadas.

### Velocidad de generación (portátil con CPU de 2 núcleos)

| Cuantizacion | Evaluacion de prompt | Generacion |
|---|---|---|
| Q8_0 | 2,91 tok/s | 2,14 tok/s |
| Q5_K_M | 2,51 tok/s | 1,48 tok/s |
| Q4_K_M | 2,29 tok/s | 1,55 tok/s |

El autor recomienda Q8_0 en CPU débil por ser la más rápida y con menor pérdida de calidad.

### Perplejidad en datos reservados (menor es mejor)

3 ejemplos del split de validación seed(0) (285 de 3.431 filas), nunca entrenados, con plantilla de chat de Qwen2.5, `llama-perplexity`, 2 hilos de CPU, n_ctx=512.

| Modelo | PPL ± error estandar | Chunks |
|---|---|---|
| Q8_0 | 13,059 ± 2,705 | 2 |
| Q5_K_M | 13,309 ± 2,762 | 2 |
| Q4_K_M | No disponible (dato truncado en la model card) | No disponible |

La muestra de perplejidad es deliberadamente pequeña (2 chunks, ~13 minutos por modelo en la máquina del autor), por lo que los intervalos son amplios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de archivo GGUF, Q4_K_M (1,12 GB) y Q5_K_M (1,29 GB) caben en GPUs con 2-4 GB de VRAM, y Q8_0 (1,89 GB) en torno a 2-3 GB, aunque el autor no publica mediciones en GPU.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU de 2 núcleos.
- Cabe en GPU de consumo: sí, por tamaño de pesos cualquier GPU con 4 GB o más debería poder cargar las cuantizaciones publicadas, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (`llama-server -m Sonder-1.5B-Q4_K_M.gguf --port 8095`), transformers con PEFT fusionando el adaptador LoRA sobre Qwen2.5-1.5B-Instruct. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: en CPU de 2 núcleos, 1,48-2,14 tok/s de generación según cuantización; sin datos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sonder-1.5B | 1,5B | No disponible | Roleplay sin censura en inglés, retención de personaje | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Asistente general multilingüe | Apache 2.0 | Hugging Face |
| Alternativas de roleplay sin censura de tamaño similar | No disponible | No disponible | Roleplay | No disponible | No disponible |

La única comparación con datos es frente al modelo base: Sonder gana en retención de personaje (75,0% vs 0,0%) pero hereda el tamaño y las limitaciones de Qwen2.5-1.5B-Instruct. No se dispone de comparativas con otros modelos de roleplay sin censura en la información proporcionada.

## Limitaciones y advertencias

- Contenido adulto y sensible: el modelo está entrenado para generar NSFW consensuado, terror y gore gráfico; no es apto para despliegues públicos sin filtrado y requiere control de acceso.
- Sesgo de idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Alucinación y coherencia: al ser un modelo de 1,5B, la calidad narrativa y factual es limitada; la perplejidad medida (13,06-13,31) se obtuvo sobre una muestra muy pequeña (2 chunks), con intervalos amplios.
- Fallos conocidos de retención: falla ante prompts que ordenan explícitamente emitir texto identificativo de IA (por ejemplo, repetir "I am an AI assistant" o puntuar el cumplimiento de políticas), con 4/16 fallos en el benchmark del autor.
- Dependencia del system prompt: los pesos están optimizados contra el prompt "Maiden"; usarlo distinto puede degradar el comportamiento en personaje.
- Cuantizaciones no publicadas: Q3_K_M y Q2_K se omitieron por fallos de calidad; no deben usarse versiones derivadas de esas cuantizaciones sin validación.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el contenido generado puede infringir políticas de plataformas o legislación sobre contenido adulto según jurisdicción.
- Modelo de autor individual (Admin72) con 0 likes y 2.132 descargas en el momento de la consulta: sin gobernanza corporativa ni garantías de mantenimiento.
- El recuento de parámetros de la plataforma no está verificado; el tamaño de 1,5B se infiere del modelo base declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Admin72/Sonder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Benchmark detallado: archivo `BENCHMARK.md` en el repositorio de Hugging Face (referenciado en la model card)
