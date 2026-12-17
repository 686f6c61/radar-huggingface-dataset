# fansunqi/RL-9B-RoboTwin-place_container_plate-step45

## Resumen

RL-9B-RoboTwin-place_container_plate-step45 es un checkpoint de aprendizaje por refuerzo (GRPO online) obtenido a partir del modelo Fast-RUA-9B-SFT, un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B y orientado a robótica y agentes de uso de robot (robot-use agent). Lo publica el usuario fansunqi en Hugging Face y está especializado en una única tarea de manipulación robótica de RoboTwin 2.0: `place_container_plate` (colocar un recipiente sobre un plato con un brazo robótico, con un límite de 400 pasos por episodio).

El modelo resuelve el problema de convertir instrucciones en lenguaje natural y observaciones visuales en decisiones de acción de bajo nivel para un robot, y su relevancia radica en que el ajuste con GRPO eleva la tasa de éxito del 22 % del modelo SFT base al 82 % en el protocolo oficial de 100 semillas de RoboTwin 2.0, con instrucciones no vistas y en modo no-thinking. Cuenta con 9.409.813.744 parámetros, se distribuye en formato safetensors con licencia Apache 2.0 y un tamaño de repositorio de 19,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basado en Qwen3.5-9B (familia `qwen3_5`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana de contexto; el presupuesto de episodio es `MAX_PROMPT=20480` y `MAX_RESPONSE=8192` |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un modelo Qwen3.5-9B ajustado con SFT y co-entrenamiento 50:50 con VQA, que recibe imágenes y texto y produce decisiones de acción para un agente robótico. Sobre esa base se aplica GRPO online (con filtro de grupo DAPO y centrado de puntuaciones) ejecutado en el motor Fast-RUA verl + Ray. La recompensa es binaria: éxito o fracaso de la tarea según la comprobación de éxito de RoboTwin, evaluada únicamente al final del episodio (terminal only).

El entrenamiento se realiza en modo no-thinking (`enable_thinking=false`) para obtener decisiones de acción concisas en tiempo real, coherentes con el protocolo de evaluación. El actor se entrena con FSDP8 / Ulysses-SP4 a parámetros completos sobre 8×A100-40GB, y el rollout se ejecuta con réplicas vLLM TP1 junto con escenas SAPIEN de RoboTwin y percepción 3D SAM3. El checkpoint corresponde al paso 45 de GRPO. La tarea objetivo es `place_container_plate` de RoboTwin 2.0, de manipulación con un solo brazo y límite de 400 pasos.

## Capacidades

- Generación de decisiones de acción robótica a partir de instrucciones en lenguaje natural y observaciones visuales (pipeline image-text-to-text).
- Comprensión de imágenes y texto combinados para localizar objetos y planificar la manipulación en escenas simuladas.
- Ejecución de una tarea de manipulación concreta: colocar un recipiente sobre un plato con un brazo robótico.
- Funcionamiento en modo no-thinking para respuestas breves y decisiones en tiempo real.
- Integración con el pipeline de evaluación 3D `rua_harness` y con el formato de herramientas y prompts de Fast-RUA.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible de forma explícita; el modelo sigue el formato de herramientas de Fast-RUA.
- Razonamiento multi-paso dentro de un episodio de hasta 400 pasos.

## Casos de uso

- Manipulación robótica simulada en RoboTwin 2.0: el modelo ejecuta la tarea `place_container_plate` con un 82 % de éxito en el protocolo de 100 semillas, por lo que sirve como política de referencia para comparar algoritmos de RL en simulación.
- Investigación en aprendizaje por refuerzo para robótica: el checkpoint permite reproducir y analizar el efecto de GRPO online sobre un modelo SFT, comparando el paso 45 frente a la base del 22 % de éxito.
- Evaluación de agentes de uso de robot (robot-use agents): se puede integrar en el pipeline `rua_harness` con percepción 3D SAM3 para medir generalización ante instrucciones no vistas.
- Generación de datos de entrenamiento: las trayectorias exitosas del modelo pueden usarse para ampliar datasets de imitación o para inicializar nuevos ciclos de RL.
- Prototipado de políticas de manipulación de un solo brazo: al estar limitado a 400 pasos por episodio, encaja en experimentos de control de horizonte corto en entornos SAPIEN.
- Benchmarking de modelos multimodales para robótica: sirve como punto de comparación frente a modelos SFT sin RL y frente a otras políticas de la misma tarea.
- Despliegue en investigación con vLLM: el checkpoint se puede servir con réplicas vLLM TP1, el mismo motor usado en el rollout del entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| RoboTwin 2.0 `place_container_plate`, protocolo oficial de 100 semillas (test100 filtrado por experto, instrucciones no vistas, no-thinking) | 82 % de éxito | Fast-RUA-9B-SFT: 22 % de éxito |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en safetensors, la inferencia en precisión completa requiere del orden de 19 GB solo para pesos, más memoria para el contexto y las imágenes.
- GPU recomendadas: el entrenamiento se realizó con 8×A100-40GB (FSDP8 / Ulysses-SP4); para inferencia se usaron réplicas vLLM TP1.
- Cabe en GPU de consumo: no disponible; no se especifica cuantización ni requisitos para GPUs consumer.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento) y transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_container_plate-step45 | 9.409.813.744 | no disponible (presupuesto de episodio 20480/8192) | 82 % de éxito en RoboTwin 2.0 `place_container_plate` | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Fast-RUA-9B-SFT | no disponible | no disponible | 22 % de éxito en la misma tarea | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación especializado en una única tarea (`place_container_plate`); no se ha validado su generalización a otras tareas de RoboTwin ni a entornos reales.
- El entrenamiento y la evaluación se realizan en modo no-thinking; el comportamiento con razonamiento activado no está documentado.
- Los idiomas soportados no están declarados, por lo que el rendimiento multilingüe es desconocido.
- No se han publicado datos sobre sesgos, tasas de alucinación ni robustez ante instrucciones ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación sin garantías de robustez en producción.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado documentación adicional sobre cuantizaciones o despliegue en GPU de consumo.
- El checkpoint corresponde al paso 45 de GRPO; no se indica si es el mejor paso ni si existen versiones posteriores.
- La evaluación se limita al protocolo de 100 semillas de RoboTwin 2.0 en simulación; el rendimiento en hardware físico no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_container_plate-step45
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
