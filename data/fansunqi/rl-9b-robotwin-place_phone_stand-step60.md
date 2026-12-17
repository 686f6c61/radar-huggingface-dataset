# fansunqi/RL-9B-RoboTwin-place_phone_stand-step60

## Resumen

RL-9B-RoboTwin-place_phone_stand-step60 es un checkpoint de aprendizaje por refuerzo (GRPO online) obtenido a partir del modelo Fast-RUA-9B-SFT, un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B y orientado a robótica y agentes encarnados. Lo publica el usuario fansunqi en Hugging Face y esta especializado en una única tarea de manipulación robótica de RoboTwin 2.0: `place_phone_stand`, que consiste en colocar un soporte de teléfono con un brazo robótico dentro de un límite de 400 pasos.

El checkpoint corresponde al paso 60 de un entrenamiento GRPO y reporta un 90 % de éxito en el protocolo oficial de 100 semillas de RoboTwin 2.0 (conjunto `test100` revisado por expertos, con instrucciones no vistas y en modo no-thinking), frente al 40 % del modelo base SFT. Esta mejora de 50 puntos porcentuales en una sola tarea demuestra el valor del RL con recompensa binaria de éxito para afinar políticas de acción en robótica.

Su relevancia radica en que documenta un pipeline completo de RL para agentes robóticos (verl + Ray, vLLM para rollout, escenas SAPIEN y percepción 3D SAM3) sobre un modelo de 9.4 mil millones de parámetros con licencia Apache 2.0, lo que facilita la reproducción y la extensión a otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de episodio: `MAX_PROMPT=20480`, `MAX_RESPONSE=8192`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un Qwen3.5-9B ajustado con SFT y co-entrenamiento VQA en proporción 50:50, con pipeline image-text-to-text y modo no-thinking para decisiones de acción en tiempo real. Sobre esa base se aplica GRPO online con filtro de grupo DAPO y centrado de puntuaciones, implementado en el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: el chequeo de éxito de la tarea RoboTwin `place_phone_stand`.

El entrenamiento usa actualización de parámetros completos con FSDP8 y Ulysses-SP4 sobre 8 GPU A100 de 40 GB, con rollout mediante réplicas vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D con SAM3. El presupuesto de episodio es de 20 480 tokens de prompt y 8 192 de respuesta. El checkpoint publicado corresponde al paso 60 de GRPO.

## Capacidades

- Generación multimodal image-text-to-text: procesa observaciones visuales y texto para producir decisiones de acción.
- Control de agente robótico: genera acciones de manipulación de un brazo para la tarea `place_phone_stand` en RoboTwin 2.0.
- Modo no-thinking (`enable_thinking=false`) para decisiones concisas y en tiempo real, coherente con el protocolo de evaluación.
- Percepción 3D integrada en el pipeline de evaluación mediante SAM3.
- Soporte de instrucciones no vistas en el conjunto de evaluación `test100`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL para robótica: reproducir el pipeline GRPO sobre Fast-RUA y extenderlo a otras tareas de RoboTwin 2.0, usando este checkpoint como referencia de convergencia en el paso 60.
- Evaluación comparativa de políticas: medir la ganancia de RL frente al SFT base (90 % vs 40 % de éxito) en el protocolo oficial de 100 semillas.
- Manipulación de un brazo en simulación: ejecutar la tarea `place_phone_stand` en escenas SAPIEN con el harness `rua_harness` y el formato de prompt/tool de Fast-RUA.
- Generación de datos de demostración: usar el checkpoint para producir trayectorias exitosas en simulación que alimenten entrenamientos posteriores o destilación.
- Estudio de recompensas binarias terminales: analizar cómo una señal de éxito escasa y terminal afecta la convergencia de GRPO en tareas de horizonte largo (400 pasos).
- Base para ajuste en tareas relacionadas: partir de este checkpoint (en lugar del SFT) para RL en tareas de colocación de objetos con requisitos de precisión similares.
- Benchmark de infraestructura de RL: validar despliegues verl + Ray + vLLM TP1 con FSDP8 y Ulysses-SP4 en clústeres de 8×A100-40GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| RoboTwin 2.0 `place_phone_stand`, protocolo oficial 100 semillas (`test100`, instrucciones no vistas, no-thinking) | 90 % de éxito | Fast-RUA-9B-SFT: 40 % de éxito |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4 B de parámetros en safetensors (repo de 19,8 GB), la inferencia en bf16 requiere aproximadamente 19 GB de pesos más overhead de contexto y visión.
- GPU recomendadas: el entrenamiento se realizó en 8×A100-40GB; para inferencia se recomienda al menos una A100-40GB o H100.
- Cabe en GPU de consumo: no disponible; un modelo de 9,4 B en bf16 no cabe en GPUs de 24 GB sin cuantización, y no se documentan cuantizaciones para este checkpoint.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento, TP1), transformers; no se documentan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_phone_stand-step60 | 9,4 B | no disponible | 90 % éxito (RoboTwin `place_phone_stand`, test100) | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | 9,4 B (base Qwen3.5-9B) | no disponible | 40 % éxito (misma tarea y protocolo) | Apache 2.0 | Hugging Face (Haodong082399) |
| Otros modelos comparables de robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el checkpoint está ajustado a una única tarea (`place_phone_stand`) y no se garantiza su rendimiento en otras tareas de manipulación.
- Checkpoint de investigación: el autor lo describe como un resultado experimental de RL de una sola tarea; no hay validación en producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada; en robótica el riesgo se manifiesta como acciones incorrectas o inseguras.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de su base Qwen3.5-9B y de Fast-RUA-9B-SFT, que conviene revisar.
- Dependencia del pipeline: la evaluación requiere el harness `rua_harness`, escenas SAPIEN, percepción SAM3 y el formato de prompt/tool de Fast-RUA; sin ellos los resultados no son reproducibles.
- Modo no-thinking obligatorio en la evaluación: el checkpoint se entrenó y evaluó con `enable_thinking=false`; su comportamiento con thinking activado no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_phone_stand-step60
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
