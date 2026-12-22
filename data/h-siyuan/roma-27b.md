# h-siyuan/RoMA-27B

## Resumen

RoMA-27B es un modelo de visión-lenguaje (VLM) post-entrenado como política robótica de extremo a extremo, desarrollado por h-siyuan a partir de Qwen3.8-27B. Su propósito es controlar un brazo robótico en bucle cerrado: en cada turno lee la instrucción en lenguaje natural, dos imágenes RGB (frontal y de muñeca) junto con su calibración de cámara y el estado del robot, localiza el objetivo mediante grounding 2D nativo y responde con hasta cuatro acciones primitivas, sin herramientas de percepción externas.

La relevancia del modelo reside en su método de entrenamiento: un agente de código basado en VLM sintetiza 5.000 entornos SAPIEN ejecutables y verificables (con función `check()` automática) para brazos Franka y PiPER + Pika, y RoMA-27B se post-entrena dentro de ellos con SFT y GRPO RL sin usar datos reales de robots ni demostraciones humanas. El resultado transfiere zero-shot a simuladores no vistos (MuJoCo, Isaac Sim), a una pinza no vista (Robotiq) y a hardware real (AgileX PiPER + Pika).

Con 27.356.728.560 parámetros y licencia Apache 2.0, el modelo mantiene las capacidades generales de su base (matemáticas, QA visual, seguimiento de instrucciones) mientras añade control robótico, lo que lo convierte en una referencia útil para investigar políticas universales basadas en VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (derivada de Qwen3.8-27B, tipo `qwen3_5` en transformers) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | h-siyuan/roma-envs (5.000 entornos SAPIEN + 500 bonus) |

## Arquitectura y entrenamiento

RoMA-27B es un fine-tuning de Qwen3.8-27B, un VLM de 27,36 mil millones de parámetros con arquitectura transformer y capacidades nativas de grounding 2D. El modelo recibe como entrada la instrucción, dos imágenes RGB (cámara frontal y de muñeca) con su calibración (posición, ejes e intrínsecos en el marco base del robot, en centímetros) y el estado del robot. A partir de ahí proyecta el píxel objetivo (u, v) sobre su rayo calibrado mediante la fórmula **p** = **C** + λ **R** **K**⁻¹ [u, v, 1]ᵀ, fijando λ con una restricción física (la altura de la superficie de apoyo), y emite hasta cuatro acciones primitivas por turno.

El post-entrenamiento se realiza íntegramente en simulación: un agente de código basado en VLM genera 5.000 entornos SAPIEN ejecutables para brazos Franka y PiPER + Pika, cada uno con una función `check()` verificada automáticamente, y el modelo se entrena con SFT seguido de GRPO RL dentro de esos entornos. No se emplean datos externos de robots ni demostraciones humanas, y los entornos de entrenamiento no contienen tareas ni escenas de LIBERO ni de RoboLab. El escalado del pool sintético de 100 a 5.000 entornos eleva el éxito zero-shot en LIBERO-Pro del 11,07% al 56,07%.

## Capacidades

- Control robótico de extremo a extremo en bucle cerrado: hasta cuatro acciones primitivas por turno a partir de instrucción, dos cámaras RGB calibradas y estado del robot.
- Grounding 2D nativo para localizar objetivos en imagen y matemáticas calibradas para proyectarlos al espacio 3D.
- Razonamiento multimodal general heredado de Qwen3.8-27B: QA visual, razonamiento matemático de competición y seguimiento de instrucciones.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- Modo thinking (etiquetas think) en la configuración de evaluación con vLLM en BF16.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Manipulación robótica en simulación: ejecutar tareas de inserción, apilado y anidamiento en MuJoCo o Isaac Sim usando el modelo como política zero-shot, aprovechando su transferencia a simuladores no vistos.
- Control de brazo real AgileX PiPER + Pika: desplegar el modelo en bucle cerrado con cámaras frontal y de muñeca calibradas para tareas como colocar un rollo de cinta sobre una lata o apilar latas, con 23/30 éxitos en las pruebas del autor.
- Generación de datos sintéticos de entrenamiento: usar el pipeline de entornos SAPIEN verificables (5.000 entornos publicados) como base para entrenar o evaluar otras políticas robóticas.
- Investigación en grounding y calibración: estudiar la proyección píxel-rayo con restricciones físicas como método para convertir percepción 2D en acciones 3D sin módulos de percepción externos.
- Evaluación de transferencia zero-shot: medir el rendimiento de políticas VLM en benchmarks como LIBERO-Pro (3.000 rollouts) y RoboLab-120 (1.200 rollouts con pinza Robotiq no vista).
- Asistente multimodal general: reutilizar las capacidades de Qwen3.8-27B (MATH-500 98,6; RealWorldQA 83,5) en tareas de QA visual y razonamiento, dado que el fine-tuning no degrada significativamente las capacidades generales.
- Benchmarking de latencia en producción: servir el modelo con vLLM en 2× H100 (TP=2, BS=1) con 4,75 s/turno, 8,9× más rápido que PEAR-27B (42,23 s/turno).

## Benchmarks y rendimiento

Resultados de transferencia zero-shot publicados por el autor:

| Benchmark | Configuracion | Referencia | RoMA-27B (zero-shot) |
|---|---|---|---|
| LIBERO-Pro (MuJoCo) | 3.000 rollouts (Spatial / Object / Goal) | — | 56,07% (70,8% Spatial) |
| RoboLab-120 (Isaac Sim) | 1.200 rollouts, pinza Robotiq no vista | 37,3% (PEAR-27B, RL en Isaac Sim) | 39,3% (53,0 Score, 22,9% Complex) |
| Robot real PiPER + Pika | 10 tareas × 3 ensayos, sin datos reales | — | 23 / 30 |
| Latencia de inferencia | 2× H100 (TP=2, BS=1), 60 tareas LIBERO-Pro | 42,23 s/turno (PEAR-27B) | 4,75 s/turno (8,9× más rápido) |

Capacidades generales comparadas con el modelo base (evaluadas con `evalscope` 1.13.0 y vLLM BF16 en modo thinking, T = 1.0, top-p 0.95, top-k 20):

| Benchmark | Capacidad | Qwen3.8-27B | RoMA-27B |
|---|---|---:|---:|
| MATH-500 | Matemáticas de competición | 98,0 | 98,6 |
| RealWorldQA | QA visual del mundo real | 83,4 | 83,5 |
| MMMU (val) | Multimodal nivel universitario | 79,9 | 79,6 |
| MMMU-Pro (standard) | Multimodal difícil de 10 opciones | 76,3 | 75,4 |
| MMMU-Pro (vision) | Multimodal solo visión | 74,9 | 73,9 |
| IFBench | Seguimiento de instrucciones | 73,3 | 71,3 |
| ERQA | Razonamiento encarnado | 65,0 | 62,8 |

El autor indica que todos los intervalos de confianza bootstrap pareados al 95% cruzan el cero. Las tablas completas están en el paper.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27,36 mil millones de parámetros, en BF16 se requieren aproximadamente 55 GB de pesos (el repositorio ocupa 55,6 GB), por lo que se necesita al menos una GPU de 80 GB o dos GPUs en tensor paralelo.
- GPU recomendadas: el autor reporta inferencia con 2× H100 (TP=2, batch size 1) a 4,75 s/turno.
- GPU de consumo: no cabe en GPUs de consumo individuales en BF16; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: vLLM en BF16 con modo thinking (configuración usada en las evaluaciones); compatible con transformers por su `library_name` y el tag `endpoints_compatible`.
- Latencia y throughput: 4,75 s/turno en 2× H100 (TP=2, BS=1) sobre 60 tareas de LIBERO-Pro; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoMA-27B | 27,36 mil millones | No disponible | LIBERO-Pro 56,07%; RoboLab-120 39,3%; 23/30 en robot real | Apache 2.0 | Hugging Face (h-siyuan/RoMA-27B) |
| Qwen3.8-27B (base) | 27,36 mil millones | No disponible | MATH-500 98,0; RealWorldQA 83,4; MMMU 79,9 | No disponible en la informacion | Hugging Face (Qwen/Qwen3.8-27B) |
| PEAR-27B | No disponible | No disponible | RoboLab-120 37,3% (RL en Isaac Sim); 42,23 s/turno | No disponible en la informacion | Referencia citada en el paper |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.8-27B hereda los sesgos del modelo base.
- Alucinación: no se cuantifica el riesgo de alucinación; en tareas de control robótico, una localización errónea del objetivo puede provocar acciones incorrectas.
- Idioma: solo se declara soporte de inglés (`en`); el rendimiento en otros idiomas no está documentado.
- Contexto: la longitud de contexto no está disponible, lo que dificulta planificar tareas de horizonte largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- Producción: el entrenamiento se realizó íntegramente en simulación; aunque hay resultados en robot real (23/30), la generalización a otras morfologías, pinzas o entornos no evaluados no está garantizada.
- Hardware: los pesos en BF16 (55,6 GB) exigen GPUs de 80 GB o configuraciones multi-GPU; no hay cuantizaciones publicadas para despliegue en GPUs de consumo.
- Evaluación: el autor señala que los intervalos de confianza al 95% de las comparaciones con el modelo base cruzan el cero, por lo que las diferencias en capacidades generales no son estadísticamente significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h-siyuan/RoMA-27B
- Paper (arXiv): https://arxiv.org/abs/2611.41797
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.41797
- Página del proyecto: https://vlm-as-policy.github.io/RoMA/
- Repositorio de código: https://github.com/vlm-as-policy/RoMA
- Dataset de entornos: https://huggingface.co/datasets/h-siyuan/roma-envs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
