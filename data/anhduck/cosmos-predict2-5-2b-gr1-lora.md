# anhduck/cosmos-predict2.5-2b-gr1-lora

## Resumen

`anhduck/cosmos-predict2.5-2b-gr1-lora` es un adaptador LoRA de rango 32 entrenado sobre el modelo de mundo `nvidia/Cosmos-Predict2.5-2B` para generar vídeos en primera persona de un robot humanoide Fourier GR1 ejecutando tareas de manipulación sobre una mesa. Dado un único fotograma inicial y una instrucción textual, produce un vídeo de 93 fotogramas a resolución 432x768 con el pipeline `image-to-video` de diffusers.

El adaptador lo publica el usuario anhduck y responde a un problema concreto: el modelo base, al condicionarse con instrucciones de robótica, no mantiene la morfología de los brazos del robot ni la vista de cámara original. El LoRA, entrenado con 60 vídeos del conjunto `nvidia/PhysicalAI-Robotics-GR00T-GR1`, corrige ese comportamiento con unos 45,9 millones de parámetros entrenables.

Es relevante como ejemplo reproducible de ajuste fino ligero (un A100 de 40 GB, 6.000 pasos) de un world model de NVIDIA para robótica, con código y detalles de entrenamiento publicados en un repositorio de GitHub. No es una política de control: genera vídeo, no acciones motoras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre el modelo de difusión Cosmos-Predict2.5-2B; pipeline image-to-video |
| Parámetros totales | No disponible (el adaptador tiene unos 45,9 M de parámetros entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (genera 93 fotogramas a 432x768 por generación) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (las instrucciones textuales se proporcionan en inglés en los ejemplos de la model card) |
| Licencia | NVIDIA Open Model License (`other`, `nvidia-open-model-license`); datasets CC BY 4.0 |
| Formato de pesos | `pytorch_lora_weights.safetensors` (adaptador LoRA para diffusers); tamaño del repo 0,2 GB |
| Modelo base | `nvidia/Cosmos-Predict2.5-2B` (relación: adapter) |
| Librería / pipeline | diffusers, `Cosmos2_5_PredictBasePipeline`, tag `image-to-video` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 acoplado al modelo de mundo Cosmos-Predict2.5-2B de NVIDIA, que se usa a través de `Cosmos2_5_PredictBasePipeline` (revisión base `diffusers/base/post-trained`). El LoRA enseña al modelo base a conservar los brazos del propio robot y la vista original de la cámara cuando se condiciona con una instrucción de tarea.

El entrenamiento usó 60 vídeos del dataset `nvidia/PhysicalAI-Robotics-GR00T-GR1`, durante 100 épocas (6.000 pasos), con unos 45,9 millones de parámetros entrenables en una única A100 de 40 GB. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni detalles de la composición completa del dataset más allá de su procedencia.

## Capacidades

- Generación de vídeo image-to-video: a partir de un fotograma inicial en primera persona de un Fourier GR1 y un prompt textual, produce 93 fotogramas a 432x768.
- Condicionamiento por instrucción textual de la tarea a ejecutar.
- Preservación de la morfología del robot (brazos propios) y de la vista de cámara original, que es la mejora principal frente al modelo base.
- Simulación visual de tareas de manipulación sobre mesa en escenarios de robótica.
- Integración con el ecosistema diffusers mediante `pipe.load_lora_weights(...)`.
- No soporta tool calling, function calling ni razonamiento multi-paso orientado a agentes: es un modelo generativo de vídeo, no un LLM.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles (sin modo thinking, visión ni audio documentados).

## Casos de uso

- Generación de datos sintéticos para entrenamiento de políticas robóticas: a partir de fotogramas reales de un GR1 y prompts de tarea, se generan secuencias de vídeo que amplían el conjunto de demostraciones para aprendizaje por imitación.
- Evaluación cualitativa de world models en robótica: comparar el modelo base y el LoRA con el mismo fotograma, prompt y semilla para medir la fidelidad de la simulación de brazos y cámara.
- Prototipado rápido de tareas de manipulación: visualizar cómo se vería una instrucción concreta antes de ejecutarla en un entorno real o simulado.
- Investigación en modelos de mundo para humanoides: reproducir el ajuste fino (60 vídeos, 100 épocas, A100 40 GB) y estudiar el efecto del rango LoRA y del número de pasos.
- Planificación visual de alto nivel: usar los vídeos generados como referencia para que un sistema posterior extraiga objetivos y trayectorias aproximadas.
- Docencia y demostraciones: ilustrar conceptos de LoRA, diffusers y modelos de mundo con un caso real y de bajo coste computacional (adaptador de 0,2 GB).
- Benchmarking interno de prompts: los 50 prompts `gr1_object` de `nvidia/EVAL-175` sirven como banco cualitativo para comparar variantes del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación se hizo a ojo sobre 4 de los 50 prompts `gr1_object` de `nvidia/EVAL-175`, sin métrica cuantitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; el adaptador pesa 0,2 GB y se suma al modelo base `nvidia/Cosmos-Predict2.5-2B`.
- Entrenamiento documentado: una A100 de 40 GB, 6.000 pasos, 60 vídeos, LoRA rank 32.
- GPU recomendadas: no disponibles; por el entrenamiento documentado, una A100 40 GB es suficiente para el ajuste fino.
- ¿Cabe en GPU de consumo? No disponible (depende del modelo base y de la cuantización, no documentadas).
- Opciones de despliegue: diffusers con `Cosmos2_5_PredictBasePipeline` y `pipe.load_lora_weights("anhduck/cosmos-predict2.5-2b-gr1-lora")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anhduck/cosmos-predict2.5-2b-gr1-lora` | LoRA sobre Cosmos-Predict2.5-2B | ~45,9 M entrenables (adaptador) | 93 fotogramas 432x768 | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| `nvidia/Cosmos-Predict2.5-2B` | Modelo base de mundo (difusión) | 2B (según el nombre del modelo) | No disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Alternativas de vídeo image-to-video (p. ej. modelos de vídeo abiertos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos cuantitativos para comparar el rendimiento frente al modelo base ni frente a otros adaptadores de robótica.

## Limitaciones y advertencias

- Evaluación únicamente cualitativa: 4 de 50 prompts de `nvidia/EVAL-175` revisados a ojo, sin métricas.
- El movimiento generado puede quedarse corto respecto al objetivo o usar un número incorrecto de manos.
- La salida es solo vídeo: no es una política de control de robot ni produce acciones motoras.
- Entrenado con un conjunto pequeño (60 vídeos) de un único dominio: robot GR1 en primera persona sobre mesa; se desconoce su generalización a otras morfologías, cámaras o entornos.
- Idiomas soportados no disponibles; los ejemplos de la model card usan instrucciones en inglés.
- Licencia: el modelo base se rige por la NVIDIA Open Model License, con posibles restricciones para uso comercial; los datasets son CC BY 4.0 y requieren atribución.
- Repositorio recién creado (26 de diciembre de 2026), con 0 descargas y 0 likes: no hay evidencia de uso en producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación visual: no documentado de forma específica, pero al ser un modelo generativo de vídeo puede producir físicas y trayectorias no realistas.

## Enlaces

- Hugging Face: https://huggingface.co/anhduck/cosmos-predict2.5-2b-gr1-lora
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-GR1
- Dataset de evaluación: https://huggingface.co/datasets/nvidia/EVAL-175
- Código y detalles de entrenamiento: https://github.com/anhduckkzz/robot-world-model-nvidia-cosmos
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
