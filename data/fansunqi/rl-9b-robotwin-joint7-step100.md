# fansunqi/RL-9B-RoboTwin-joint7-step100

## Resumen

RL-9B-RoboTwin-joint7-step100 es un checkpoint de aprendizaje por refuerzo (GRPO online) publicado por el usuario fansunqi sobre el modelo base Fast-RUA-9B-SFT, un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-9B y orientado a robótica y agentes encarnados (embodied AI). El modelo resuelve el problema de convertir instrucciones en lenguaje natural e imágenes del entorno en decisiones de accionamiento robótico de múltiples tareas, y se ha entrenado de forma conjunta en 7 tareas del benchmark RoboTwin 2.0.

Su relevancia radica en que demuestra que un único checkpoint multimodal de 9.400 millones de parámetros puede mejorar simultáneamente en tareas entrenadas y transferir de forma zero-shot a tareas no vistas: frente al modelo base SFT, pasa de un 28,7 % a un 72,4 % de éxito medio en las 7 tareas entrenadas (+43,7 puntos) y de un 25,4 % a un 33,4 % en las 43 tareas OOD no vistas (+8,1 puntos). El checkpoint corresponde al paso 100 de GRPO y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5-9B (tag `qwen3_5`) |
| Parámetros totales | 9.409.813.744 (aproximadamente 9,4 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; en entrenamiento se usan `MAX_PROMPT=20480` y `MAX_RESPONSE=8192` como presupuesto de episodio completo |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el repo ocupa 19,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un modelo multimodal de 9,4 B parámetros basado en Qwen3.5-9B que combina SFT con co-entrenamiento VQA en proporción 50:50. Sobre esa base se aplica un entrenamiento de refuerzo online multi-tarea con GRPO (DAPO group filter, centrado de scores y muestreo adaptativo por estado inicial) ejecutado sobre el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: el éxito de la tarea según el verificador de RoboTwin.

El entrenamiento conjunto cubre 7 tareas de RoboTwin 2.0 (`place_a2b_left`, `place_container_plate`, `beat_block_hammer`, `turn_switch`, `place_mouse_pad`, `move_playingcard_away`, `place_phone_stand`) con `BATCH=16` grupos × `N=8` trayectorias por paso, 10 semillas de aprendizaje por tarea (70 estados en total) y modo no-thinking (`enable_thinking=false`) para decisiones de acción concisas en tiempo real. La infraestructura empleada fue un clúster de 6×8 A100-40GB: un nodo de entrenamiento con FSDP8 de parámetros completos y Ulysses-SP4, y cinco nodos de rollout con 20 réplicas de vLLM TP1, 15 servidores RoboTwin SAPIEN (75 escenas concurrentes) y percepción 3D SAM3 local en cada nodo.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Control robótico multi-tarea: predicción de acciones para 7 tareas de manipulación en RoboTwin 2.0 y transferencia zero-shot a 43 tareas adicionales no vistas.
- Agente de uso de robot (robot-use-agent): integración con el pipeline `rua_harness` de Fast-RUA para percepción 3D, formato de herramientas y prompts.
- Modo no-thinking: decisiones de acción concisas y de baja latencia, coherentes con el protocolo de evaluación.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la model card).
- Soporte de tool calling / function calling: no disponible de forma explícita; el uso se realiza a través del harness de Fast-RUA.

## Casos de uso

- Manipulación robótica multi-tarea en simulación: el checkpoint resuelve 7 tareas de RoboTwin 2.0 con una tasa media del 72,4 % en el protocolo oficial de 100 semillas, lo que lo hace adecuado como política base para experimentos de sim-to-real en entornos SAPIEN.
- Transferencia zero-shot a tareas nuevas: con un 33,4 % medio en 43 tareas no vistas (frente al 25,4 % del SFT), sirve para inicializar políticas en tareas de manipulación no incluidas en el entrenamiento, como `place_empty_cup` (85 %) o `click_bell` (62 %).
- Investigación en RL para agentes encarnados: el checkpoint en el paso 100 de GRPO permite reproducir y analizar la dinámica de entrenamiento multi-tarea con recompensa binaria terminal y comparar con los resultados single-task RL reportados.
- Evaluación de percepción 3D y grounding visual: al ser un modelo image-text-to-text con pipeline `rua_harness` y SAM3, puede emplearse para validar la calidad de la percepción 3D en escenas manipulativas.
- Generación de políticas de acción en tiempo real: el modo no-thinking (`enable_thinking=false`) y el presupuesto de respuesta de 8192 tokens están pensados para bucles de control con decisiones concisas por paso.
- Base para fine-tuning específico de tarea: al estar bajo Apache 2.0 y en formato safetensors compatible con `transformers`, puede adaptarse con SFT o RL adicional a tareas concretas de un laboratorio o línea de producción.

## Benchmarks y rendimiento

Evaluación con el protocolo oficial RoboTwin 2.0 `demo_randomized` de 100 semillas (conjunto `test100` cribado por experto cuRobo, sin solapamiento con semillas de train/val, modo no-thinking).

| Split | Tareas | Base (Fast-RUA-9B-SFT) | RL-9B-RoboTwin-joint7-step100 | Ganancia vs Base |
|---|---:|---:|---:|---:|
| Entrenadas (in-distribution) | 7 | 28,7 % (201/700) | 72,4 % (507/700) | +43,7 % |
| No vistas OOD (zero-shot) | 43 | 25,4 % (1.090/4.296) | 33,4 % (1.438/4.300) | +8,1 % |
| Todas las tareas RoboTwin 2.0 | 50 | 25,8 % (1.291/4.996) | 38,9 % (1.945/5.000) | +13,1 % |

Resultados por tarea en las 7 tareas entrenadas (100 semillas cada una):

| Tarea | Base (SFT) | Mejor RL single-task | joint7-step100 | Ganancia vs Base |
|---|---:|---:|---:|---:|
| `place_a2b_left` | 47 % | 91 % | 88 % | +41 % |
| `place_container_plate` | 22 % | 82 % | 60 % | +38 % |
| `beat_block_hammer` | 22 % | 72 % | 51 % | +29 % |
| `turn_switch` | 23 % | 60 % | 67 % | +44 % (+7 % vs single-RL) |
| `place_mouse_pad` | 21 % | 94 % | 78 % | +57 % |
| `move_playingcard_away` | 26 % | 92 % | 92 % | +66 % (empata con single-RL) |
| `place_phone_stand` | 40 % | 90 % | 71 % | +31 % |
| Media (7 tareas) | 28,7 % | 83,0 % | 72,4 % | +43,7 % |

En las 43 tareas OOD no vistas, el modelo gana en 28, empata en 6 y pierde frente al base en 9, con una media zero-shot del 33,4 % frente al 25,4 %. Ganancias destacadas de transferencia positiva: `place_empty_cup` 40 % → 85 % (+45 %), `click_bell` 19 % → 62 % (+43 %), `place_a2b_right` 58 % → 93 % (+35 %), `stack_bowls_two` 3 % → 29 % (+26 %), `shake_bottle` 70 % → 94 % (+24 %), `open_microwave` 2 % → 25 % (+23 %), `place_bread_basket` 53 % → 72 % (+19 %), `place_object_basket` 12 % → 31 % (+19 %) y `shake_bottle_horizontally` 81 % → 96 % (+15 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta. Con 9,4 B parámetros en safetensors (repo de 19,8 GB), la inferencia en BF16 requiere del orden de 19-20 GB de VRAM para los pesos, más el coste de activaciones y visión; en cuantización de 8 bits o 4 bits bajaría aproximadamente a 10 GB y 5-6 GB respectivamente (estimación basada en el tamaño de parámetros, no en datos del autor).
- GPU recomendadas: A100-40GB o H100 para el pipeline de evaluación completo con percepción 3D y servidores de simulación; el entrenamiento reportado usó 6×8 A100-40GB.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 (24 GB) con cuantización de 8 bits o 4 bits; en BF16 completo estaría al límite o fuera de rango en tarjetas de 24 GB.
- Opciones de despliegue: `transformers` (librería declarada), vLLM (usado en el entrenamiento con TP1), y el harness `rua_harness` de Fast-RUA para la evaluación robótica. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El modo no-thinking y el presupuesto de respuesta de 8192 tokens están orientados a decisiones rápidas, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboTwin 2.0 (tareas entrenadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-joint7-step100 | 9,4 B | No disponible (20480 prompt / 8192 respuesta en entrenamiento) | 72,4 % medio en 7 tareas; 33,4 % en 43 OOD | Apache 2.0 | Hugging Face (13 descargas, 0 likes) |
| Fast-RUA-9B-SFT (base) | 9,4 B | No disponible | 28,7 % medio en 7 tareas; 25,4 % en 43 OOD | No disponible en la información | Hugging Face |
| Mejor RL single-task por tarea | No disponible | No disponible | 83,0 % medio en 7 tareas (un modelo por tarea) | No disponible | Referencia interna del autor |

No se dispone de datos de otros modelos comparables de robótica multimodal en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 100 de GRPO, no un modelo final ni validado en producción; el autor lo describe explícitamente como research checkpoint.
- En las 7 tareas entrenadas, el rendimiento medio (72,4 %) queda por debajo del mejor RL single-task (83,0 %), por lo que el entrenamiento conjunto introduce un compromiso de rendimiento por tarea.
- En 9 de las 43 tareas OOD no vistas el modelo rinde peor que el base SFT, aunque la media global mejore; no hay garantía de transferencia positiva en tareas arbitrarias.
- Riesgo de alucinación y de decisiones erróneas en entornos físicos: las recompensas son binarias y terminales, y no se reportan métricas de calibración ni de robustez ante perturbaciones.
- Sesgos conocidos: no disponibles; la model card no documenta sesgos demográficos ni de otro tipo, y los idiomas soportados no están declarados.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no está declarada; los idiomas no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Fast-RUA-9B-SFT no declara licencia en la información disponible, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- Dependencia de infraestructura: la evaluación requiere el pipeline `rua_harness`, percepción 3D SAM3, servidores RoboTwin SAPIEN y vLLM, lo que limita su despliegue fuera del entorno de simulación del autor.
- El checkpoint está entrenado en modo no-thinking; no hay datos sobre su comportamiento con razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-joint7-step100
- Modelo base Fast-RUA-9B-SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
