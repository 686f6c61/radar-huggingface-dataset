# h-siyuan/RoMA-27B

## Resumen

RoMA-27B es un modelo vision-lenguaje (VLM) post-entrenado específicamente como política de control robótico, desarrollado por el autor h-siyuan y presentado en el artículo "RoMA: VLM as Universal Robot Policy via Environment Scaling". Parte del modelo base Qwen3.8-27B y se especializa en controlar un brazo robótico de extremo a extremo en bucle cerrado: en cada turno lee la instrucción, dos imágenes RGB (frontal y de muñeca) con su calibración de cámara y el estado del robot, localiza objetivos mediante grounding 2D nativo y razonamiento calibrado, y responde con hasta cuatro acciones primitivas sin herramientas de percepción externas.

Su relevancia radica en la metodología de entrenamiento: un agente de código basado en VLM sintetiza 5.000 entornos SAPIEN ejecutables (para brazos Franka y PiPER + Pika), cada uno con una función `check()` verificada automáticamente, y el modelo se post-entrena dentro de ellos con SFT y RL GRPO sin usar datos de robots externos ni demostraciones humanas. Esto permite transferencia zero-shot a simuladores no vistos (MuJoCo, Isaac Sim), a una pinza no vista (Robotiq) y a hardware real (AgileX PiPER + Pika).

El modelo conserva las capacidades generales del Qwen3.8-27B subyacente (matemáticas, VQA multimodal, seguimiento de instrucciones) con variaciones mínimas según los benchmarks publicados, lo que lo convierte en una base interesante para investigación en robótica basada en VLM sin sacrificar el rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5, según tag `qwen3_5`), post-entrenado como política robótica |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 55,6 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RoMA-27B es un fine-tuning del Qwen3.8-27B (tag de arquitectura `qwen3_5`), un transformer multimodal de 27,36 mil millones de parámetros que procesa texto e imágenes. La innovación central no está en la arquitectura del modelo sino en el pipeline de datos: un agente de código VLM genera 5.000 entornos SAPIEN ejecutables para brazos Franka y PiPER + Pika, cada uno con una función `check()` verificada automáticamente, y el modelo se post-entrena dentro de esos entornos con SFT seguido de RL GRPO. No se utilizan datos de robots externos ni demostraciones humanas, y los entornos de entrenamiento no contienen tareas ni escenas de LIBERO ni de RoboLab.

En cada turno, el prompt incluye la instrucción de la tarea, las imágenes RGB frontal y de muñeca (384 × 384) con su calibración (posición, ejes e intrínsecos de cada cámara en el marco base del robot, en centímetros) y el estado del robot. El modelo localiza un píxel objetivo (u, v) y proyecta el punto sobre su rayo calibrado mediante p = C + λRK⁻¹[u, v, 1]ᵀ, fijando λ con una restricción física (altura de la superficie de apoyo, rayo de la segunda cámara o puntas de los dedos visibles). El resultado es un control de bucle cerrado con hasta cuatro acciones primitivas por turno, sin percepción externa.

## Capacidades

- Control robótico de extremo a extremo en bucle cerrado: genera hasta cuatro acciones primitivas por turno a partir de instrucción, imágenes y estado del robot.
- Grounding 2D nativo y razonamiento geométrico calibrado para localizar objetivos en el espacio 3D a partir de píxeles y calibración de cámara.
- Razonamiento matemático de competición (MATH-500: 98,6) y VQA multimodal (MMMU, RealWorldQA, MMMU-Pro).
- Razonamiento encarnado (ERQA: 62,8) y seguimiento de instrucciones (IFBench: 71,3).
- Capacidad de operar con configuraciones de cámara, simulador o brazo distintos cambiando únicamente los números de calibración del prompt.
- Transferencia zero-shot a simuladores no vistos (MuJoCo, Isaac Sim), pinza no vista (Robotiq) y hardware real (PiPER + Pika).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el bucle cerrado por turnos es la interfaz de actuación.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: los benchmarks se evalúan con muestreo en modo thinking (T = 1,0, top-p 0,95, top-k 20).

## Casos de uso

- Manipulación robótica de precisión en laboratorio: inserción con holgura estrecha, apilado vertical y anidamiento en dos etapas, como los demostrados en el brazo real PiPER + Pika (colocar el rollo de cinta sobre una lata, apilar latas, introducir una pelota en el rollo dentro de un cuenco).
- Investigación en políticas VLM: servir de base para estudiar transferencia zero-shot entre simuladores (MuJoCo, Isaac Sim) y hardware real sin reentrenar.
- Sustitución de pipelines de percepción dedicados: al integrar grounding 2D y matemáticas calibradas en el propio modelo, elimina la necesidad de herramientas externas de detección de objetos en el bucle de control.
- Evaluación comparativa de entornos sintéticos: usar los 5.000 entornos SAPIEN verificables como banco de pruebas reproducible para medir el efecto del escalado de datos (de 100 a 5.000 entornos sube el éxito zero-shot en LIBERO-Pro del 11,07 % al 56,07 %).
- Prototipado rápido con brazos Franka o PiPER + Pika: el prompt admite nuevas cámaras o brazos cambiando solo la calibración, lo que facilita adaptar la política a un montaje nuevo.
- Tareas de razonamiento visual generalista: conserva las capacidades del Qwen3.8-27B (MMMU, RealWorldQA, MATH-500), por lo que puede reutilizarse en evaluación multimodal y matemáticas dentro del mismo despliegue.

## Benchmarks y rendimiento

| Benchmark | Configuración | Referencia | RoMA-27B (zero-shot) |
|---|---|---|---|
| LIBERO-Pro (MuJoCo) | 3.000 rollouts (Spatial / Object / Goal) | — | 56,07 % (70,8 % Spatial) |
| RoboLab-120 (Isaac Sim) | 1.200 rollouts, pinza Robotiq no vista | 37,3 % (PEAR-27B, RL en Isaac Sim) | 39,3 % (53,0 Score, 22,9 % Complex) |
| PiPER + Pika real | 10 tareas × 3 ensayos, sin datos reales | — | 23 / 30 |
| Latencia de inferencia | 2× H100 (TP=2, BS=1), 60 tareas LIBERO-Pro | 42,23 s/turno (PEAR-27B) | 4,75 s/turno (8,9× más rápido) |

| Benchmark | Capacidad | Qwen3.8-27B | RoMA-27B |
|---|---|---:|---:|
| MATH-500 | Matemáticas de competición | 98,0 | 98,6 |
| RealWorldQA | VQA del mundo real | 83,4 | 83,5 |
| MMMU (val) | Multimodal nivel universitario | 79,9 | 79,6 |
| MMMU-Pro (standard) | Multimodal difícil de 10 opciones | 76,3 | 75,4 |
| MMMU-Pro (vision) | Multimodal solo visión | 74,9 | 73,9 |
| IFBench | Seguimiento de instrucciones | 73,3 | 71,3 |
| ERQA | Razonamiento encarnado | 65,0 | 62,8 |

Ambos modelos se evalúan con `evalscope` 1.13.0 y muestreo BF16 en vLLM en modo thinking (T = 1,0, top-p 0,95, top-k 20); todos los intervalos de confianza bootstrap pareados al 95 % cruzan cero. El escalado del pool sintético de 100 a 5.000 entornos eleva el éxito zero-shot en LIBERO-Pro del 11,07 % al 56,07 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros), más overhead de activaciones y KV cache; el repo completo ocupa 55,6 GB.
- GPU recomendadas: 2× H100 para el despliegue de referencia con tensor parallelism (TP=2, batch size 1), que reporta 4,75 s/turno en LIBERO-Pro.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización (no publicada en la información disponible) o descarga parcial a CPU.
- Opciones de despliegue: transformers (librería declarada) y vLLM (usado en la evaluación con BF16 y modo thinking); compatibilidad con endpoints según el tag `endpoints_compatible`. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia: 4,75 s/turno con 2× H100 en TP=2 y batch size 1, frente a 42,23 s/turno de PEAR-27B en la misma configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento robótico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoMA-27B | 27,36 mil millones | no disponible | LIBERO-Pro 56,07 %; RoboLab-120 39,3 %; real 23/30 | Apache 2.0 | Hugging Face |
| PEAR-27B | 27 mil millones (implícito) | no disponible | RoboLab-120 37,3 %; 42,23 s/turno | no disponible | no disponible |
| Qwen3.8-27B (base) | 27,36 mil millones | no disponible | no es política robótica; referencia en MATH-500 98,0, MMMU 79,9 | no disponible | Hugging Face |

La comparación con PEAR-27B se limita a los datos citados en la model card (rendimiento en RoboLab-120 y latencia); no se dispone de sus especificaciones completas. Frente al Qwen3.8-27B base, RoMA-27B mantiene las capacidades generales con diferencias dentro del intervalo de confianza y añade control robótico zero-shot.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo genera acciones primitivas y podría producir comandos incorrectos ante escenas fuera de distribución.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está publicada.
- Dependencia de calibración: el razonamiento geométrico asume que el prompt incluye posición, ejes e intrínsecos correctos de cada cámara en el marco base del robot; una calibración errónea degrada el control.
- Rendimiento zero-shot moderado: 56,07 % en LIBERO-Pro y 23/30 en el brazo real indican que la política falla en una fracción relevante de tareas; no es apta para producción sin supervisión.
- Entrenamiento exclusivamente en entornos sintéticos SAPIEN: aunque transfiere a MuJoCo, Isaac Sim y hardware real, no se han usado datos reales, lo que puede limitar la robustez ante condiciones de iluminación, oclusión o fricción no modeladas.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema de validación externa aún muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h-siyuan/RoMA-27B
- Artículo (arXiv): https://arxiv.org/abs/2611.41797
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.41797
- Página del proyecto: https://vlm-as-policy.github.io/RoMA/
- Repositorio de código: https://github.com/vlm-as-policy/RoMA
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
