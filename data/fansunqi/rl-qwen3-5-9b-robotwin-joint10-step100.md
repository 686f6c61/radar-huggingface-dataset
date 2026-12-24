# fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100

## Resumen

RL-Qwen3.5-9B-RoboTwin-joint10-step100 es un checkpoint de aprendizaje por refuerzo (GRPO en línea) derivado directamente de Qwen/Qwen3.5-9B, un modelo multimodal de vision y lenguaje de 9.410 millones de parametros. Lo publica el usuario fansunqi en Hugging Face y su proposito es actuar como agente de manipulacion robotica ("robot-use-agent") sobre el simulador RoboTwin 2.0, mapeando observaciones de imagen y texto a comandos de accion sin ningun entrenamiento supervisado previo en robotica (zero-SFT).

El entrenamiento se realiza de forma conjunta sobre 10 tareas de RoboTwin 2.0 (7 tareas de manipulacion "Orig-7" y 3 tareas ancla "Easy-3") y se captura en el paso 100 de GRPO. El resultado clave: la tasa de exito media en las 10 tareas entrenadas pasa del 24,9% del modelo base al 50,6%, y en las 40 tareas no vistas (zero-shot OOD) sube del 8,7% al 15,7%, casi duplicando el rendimiento sin SFT.

Es relevante ahora porque demuestra que el RL directo sobre un VLM generalista, sin cold-start supervisado, puede producir mejoras sustanciales de transferencia en tareas robotizadas multi-tarea, y porque la licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), tipo qwen3_5; detalles de atencion no disponibles |
| Parametros totales | 9.409.813.744 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene safetensors; no se listan cuantizaciones GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 19,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un VLM de arquitectura transformer con capacidad de procesar imagen y texto (pipeline image-text-to-text), y se ajusta mediante GRPO (Group Relative Policy Optimization), un metodo de RL con recompensa basada en grupo. No hay SFT de robotica: el checkpoint se obtiene directamente del modelo base preentrenado/instruido, lo que el autor etiqueta como "zero-SFT".

El entrenamiento conjunto cubre 10 tareas: las 7 tareas de manipulacion Orig-7 (place_a2b_left, place_container_plate, beat_block_hammer, turn_switch, place_mouse_pad, move_playingcard_away, place_phone_stand) y las 3 ancla Easy-3 (press_stapler, click_bell, shake_bottle). La evaluacion se realiza con el protocolo oficial RoboTwin 2.0 demo_randomized de 100 semillas, con conjunto test100 filtrado por experto cuRobo y sin solapamiento con semillas de entrenamiento/validacion, en modo no pensante (enable_thinking=false) y con 5.000 episodios por modelo. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Comprension de imagen y texto para decisiones de accion robotica en el simulador RoboTwin 2.0.
- Ejecucion de tareas de manipulacion de objetos: colocar, mover, girar, pulsar y agitar objetos.
- Razonamiento multi-tarea sobre 10 tareas entrenadas y transferencia zero-shot a 40 tareas no vistas.
- Modo no pensante (enable_thinking=false) durante la evaluacion; el modelo base admite etiquetas think.
- Capacidad general de VLM heredada del modelo base (generacion de texto y dialogo); no se documentan tool calling, function calling ni capacidades de agente fuera del dominio robotico.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Politica de manipulacion en simulacion RoboTwin 2.0: usar el checkpoint como agente que, a partir de la imagen de la escena y la descripcion de la tarea, emite acciones para completar tareas como place_a2b_left (68% de exito) o move_playingcard_away (51%).
- Generacion de datos de entrenamiento por RL: emplear el checkpoint como politica inicial o de referencia en pipelines GRPO para ampliar el conjunto de tareas robotizadas sin partir de SFT.
- Evaluacion de transferencia zero-shot: medir el rendimiento en las 40 tareas OOD (15,7% medio) para estudiar la generalizacion de VLMs en robotica.
- Investigacion en aprendizaje por refuerzo multi-tarea: analizar el efecto de entrenar conjuntamente tareas core y tareas ancla (Easy-3) con GRPO en un VLM de 9B.
- Prototipado de agentes roboticos en entornos simulados antes de trasladar politicas a hardware real, aprovechando la licencia Apache 2.0.
- Benchmarking comparativo de metodos zero-SFT frente a enfoques con cold-start supervisado, usando el protocolo oficial de 100 semillas.

## Benchmarks y rendimiento

Evaluacion oficial RoboTwin 2.0 demo_randomized, 100 semillas por tarea, modo enable_thinking=false, 5.000 episodios por modelo.

| Split | Tareas | Base (Qwen3.5-9B) | joint10-step100 | Ganancia |
|---|---:|---:|---:|---:|
| Orig-7 (entrenadas core) | 7 | 9,3% (65/700) | 38,3% (268/700) | +29,0% |
| Easy-3 (ancla entrenadas) | 3 | 61,3% (184/300) | 79,3% (238/300) | +18,0% |
| Entrenadas (10, in-distribution) | 10 | 24,9% (249/1000) | 50,6% (506/1000) | +25,7% |
| No vistas OOD (zero-shot) | 40 | 8,7% (347/4000) | 15,7% (629/4000) | +7,0% |
| Todas las tareas RoboTwin 2.0 | 50 | 11,9% (596/5000) | 22,7% (1135/5000) | +10,8% |

Resultados por tarea en las 10 tareas entrenadas (100 semillas cada una):

| Tarea | Grupo | Base | joint10-step100 | Ganancia |
|---|---|---:|---:|---:|
| place_a2b_left | Orig-7 | 24% | 68% | +44% |
| place_container_plate | Orig-7 | 9% | 24% | +15% |
| beat_block_hammer | Orig-7 | 1% | 11% | +10% |
| turn_switch | Orig-7 | 12% | 41% | +29% |
| place_mouse_pad | Orig-7 | 9% | 39% | +30% |
| move_playingcard_away | Orig-7 | 9% | 51% | +42% |
| place_phone_stand | Orig-7 | 1% | 34% | +33% |
| press_stapler | Easy-3 | 84% | 89% | +5% |
| click_bell | Easy-3 | 60% | 69% | +9% |
| shake_bottle | Easy-3 | 40% | 80% | +40% |

Mejoras destacadas en tareas OOD no vistas (zero-shot):

| Tarea | Base | joint10-step100 | Ganancia |
|---|---:|---:|---:|
| place_a2b_right | 21% | 64% | +43% |
| shake_bottle_horizontally | 46% | 77% | +31% |
| place_empty_cup | 26% | 56% | +30% |
| grab_roller | 2% | 30% | +28% |
| adjust_bottle | 1% | 27% | +26% |
| open_laptop | 4% | 27% | +23% |
| place_object_scale | 26% | 48% | +22% |
| move_stapler_pad | 5% | 27% | +22% |
| place_object_stand | 28% | 49% | +21% |
| move_can_pot | 10% | 27% | +17% |
| place_bread_skillet | 5% | 18% | +13% |
| click_alarmclock | 44% | 56% | +12% |
| place_object_basket | 2% | 14% | +12% |

En las 40 tareas OOD, el modelo gana en 20, empata en 9 y pierde en 11 frente al base. Tambien hay retrocesos notables, como open_microwave (16% a 8%), place_cans_plasticbox (11% a 2%) y stack_blocks_two (23% a 18%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa a partir del tamano, un modelo de 9,4B en FP16/BF16 requiere alrededor de 19 GB de pesos, coincidiendo con el tamano del repo (19,8 GB).
- GPU recomendadas: no disponible. No se documentan A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; con cuantizacion a 8 bits o 4 bits seria probablemente viable en GPUs de 24 GB o 16 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria indicada); el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Resultado clave |
|---|---:|---|---|---|---|
| RL-Qwen3.5-9B-RoboTwin-joint10-step100 | 9,41B | no disponible | Apache 2.0 | RL GRPO zero-SFT sobre 10 tareas RoboTwin 2.0 | 50,6% medio en 10 tareas entrenadas; 15,7% en 40 OOD |
| Qwen/Qwen3.5-9B (base) | 9,41B | no disponible | no especificada en la ficha | VLM base sin RL robotico | 24,9% en 10 tareas entrenadas; 8,7% en 40 OOD |
| Alternativas de agentes roboticos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se incluyen otros modelos roboticos comparables; la unica comparacion documentada es frente a Qwen/Qwen3.5-9B, su propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base de Qwen, pueden persistir los sesgos del VLM original, aunque no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el dominio de aplicacion es simulacion robotica, no generacion de texto abierto.
- Limitaciones de contexto o idioma: no se informa de longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveat importante para produccion: el modelo esta evaluado exclusivamente en el simulador RoboTwin 2.0 con el protocolo de 100 semillas; no hay evidencia de transferencia a robots fisicos.
- Rendimiento bajo en tareas OOD: 15,7% de media en 40 tareas no vistas, con tareas en 0% (por ejemplo dump_bin_bigbin, handover_block, lift_pot, pick_diverse_bottles) y retrocesos respecto al base en 11 tareas.
- El checkpoint corresponde al paso 100 de GRPO; no se documenta si es el mejor checkpoint ni su curva de entrenamiento completa.
- El rendimiento se midio en modo no pensante (enable_thinking=false); el comportamiento con etiquetas think activadas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper referenciado en tags: arxiv:2612.06021 (no se proporciona URL completa en la informacion disponible)
