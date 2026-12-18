# Ka5en/phase0_diffusion_pusht

## Resumen

`Ka5en/phase0_diffusion_pusht` es una política de imitación basada en Diffusion Policy entrenada desde cero sobre el benchmark `lerobot/pusht` mediante la librería LeRobot v0.7.1. Se trata de un modelo de robótica (pipeline `robotics`) que aprende a controlar un agente bidimensional que debe empujar un bloque en forma de T hasta alinearlo con una pose objetivo, a partir de 206 demostraciones humanas (25.650 fotogramas) del dataset `lerobot/pusht`.

La arquitectura combina un backbone visual ResNet-18 preentrenado en ImageNet-1K con SpatialSoftmax (32 keypoints) y una UNet 1D condicional con condicionamiento FiLM de 263 millones de parámetros, que predice secuencias de acciones mediante difusión DDPM. El modelo consume observaciones de imagen RGB de 96×96 píxeles junto con el estado 2D del agente y genera horizontes de acción de 64 pasos (32 ejecutados en bucle abierto).

Es relevante como referencia reproducible de un pipeline completo de entrenamiento y evaluación en Embodied AI con LeRobot: documenta curvas de pérdida, métricas de éxito en PushT y análisis de modos de fallo, todo con licencia Apache 2.0 y pesos en safetensors de 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: UNet 1D condicional con FiLM + ResNet-18 (ImageNet-1K) + SpatialSoftmax (32 keypoints) |
| Parametros totales | 262.718.644 (~263 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; observacion de `n_obs_steps = 2`, horizonte de accion 64 (32 ejecutados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa una Diffusion Policy con una UNet 1D condicional y condicionamiento FiLM de 263 M de parámetros. La entrada visual pasa por un ResNet-18 preentrenado en ImageNet-1K seguido de SpatialSoftmax con 32 keypoints; la observación combina imagen RGB de 96×96 píxeles y el estado 2D del agente con `n_obs_steps = 2`. El planificador de ruido es DDPM con 100 pasos de entrenamiento, `squaredcos_cap_v2` y predicción de epsilon. La salida es un horizonte de acción de 64 pasos, de los cuales se ejecutan 32 en bucle abierto (`n_action_steps = 32`).

El entrenamiento se realizó desde cero con AdamW (`lr = 1e-4`), warmup lineal de 500 pasos y Cosine Annealing, `batch_size = 64` y 15.000 pasos (aproximadamente 37,4 épocas) sobre una RTX 4080 SUPER de 32 GB. La pérdida MSE de predicción de ruido bajó de 0,953 (paso 50) a 0,046 (paso 800) y 0,014 (paso 10.000). El autor documenta un cuello de botella de E/S en el DataLoader: la decodificación de vídeo con `pyav` en CPU consumía `data_s ≈ 0,33 s` frente a `updt_s ≈ 0,12 s` de forward/backward en GPU, con utilización de GPU en dientes de sierra (0–95 %) y CPU al ~1100 % (11 núcleos).

## Capacidades

- Generación de trayectorias de acción continuas para control robótico 2D a partir de observaciones de imagen y estado.
- Política de imitación entrenada sobre demostraciones humanas (206 episodios, 25.650 fotogramas) del benchmark PushT.
- Condicionamiento visual mediante ResNet-18 con SpatialSoftmax de 32 keypoints.
- Predicción de chunks de acción de 64 pasos con ejecución de 32 pasos en bucle abierto.
- Inferencia mediante difusión DDPM con 100 pasos de entrenamiento y predicción de epsilon.
- Integración nativa con la librería LeRobot (`DiffusionPolicy.from_pretrained`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de referencia en PushT: usar el modelo como baseline reproducible para comparar políticas de imitación sobre `lerobot/pusht` con la métrica `avg_max_reward` y `pc_success`.
- Prototipado de pipelines de entrenamiento en LeRobot: sirve como plantilla de configuración (UNet 1D + FiLM, DDPM de 100 pasos, AdamW con warmup y cosine) para validar infraestructura de entrenamiento en GPU antes de escalar a tareas reales.
- Estudio de modos de fallo en control de precisión: el modelo alcanza >93 % de alineación pero sobrepasa el umbral del 95 % en ajustes milimétricos, lo que lo hace útil para analizar el efecto de la resolución de entrada (96×96), el presupuesto de entrenamiento (15k pasos) y la longitud del chunk de acción (32 pasos).
- Benchmarking de decodificación de vídeo en DataLoader: el cuello de botella documentado con `pyav` permite comparar alternativas de carga de datos (decodificación en GPU, caché de fotogramas) en tareas de robótica.
- Docencia y formación en Diffusion Policy: ejemplo completo y documentado de entrenamiento desde cero con curvas de pérdida, métricas de evaluación y análisis de fallos.
- Base para fine-tuning en tareas de empuje 2D: los pesos Apache 2.0 permiten adaptar la política a variantes del entorno PushT o a datasets propios con observaciones de imagen de baja resolución.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| `avg_max_reward` | 0,916 | Evaluación PushT, 10 episodios, paso 10.000 |
| `avg_max_reward` (sanity check) | 0,008 | Paso 100 |
| `pc_success` (umbral estricto ≥ 95 %) | 20,0 % (2/10) | Evaluación PushT, paso 10.000 |
| Episodios con cobertura 1,0 | 2/10 | Evaluación PushT, paso 10.000 |
| Episodios con solapamiento 0,916–0,987 | 6/10 | Evaluación PushT, paso 10.000 |
| Pérdida MSE de ruido | 0,953 → 0,046 → 0,014 | Pasos 50 → 800 → 10.000 |

No se han publicado resultados de benchmarks comparativos frente a otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 263 M de parámetros en safetensors (1,1 GB de repo) la inferencia en fp32 requiere aproximadamente 1,1 GB de pesos más activaciones de la UNet 1D y del ResNet-18, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas para entrenamiento: el autor usó 1× RTX 4080 SUPER de 32 GB con `batch_size = 64`; para inferencia basta una GPU consumer de gama media.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB o superiores; no se proporcionan mediciones específicas.
- Opciones de despliegue: LeRobot (`DiffusionPolicy.from_pretrained`), con soporte de PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El autor reporta tiempos de entrenamiento (`data_s ≈ 0,33 s`, `updt_s ≈ 0,12 s` por paso), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ka5en/phase0_diffusion_pusht` | 263 M | `n_obs_steps = 2`, horizonte 64 (32 ejecutados) | `avg_max_reward` 0,916; `pc_success` 20 % | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy oficial de LeRobot en PushT | no disponible | no disponible | no disponible | no disponible | Repositorio LeRobot |
| Otras políticas de imitación sobre `lerobot/pusht` (ACT, TDMPC) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa queda limitada a la referencia del propio autor frente a los benchmarks completos de PushT (~200k pasos), que sitúan el presupuesto de entrenamiento de este modelo (15k pasos) muy por debajo.

## Limitaciones y advertencias

- Presupuesto de entrenamiento reducido: 15.000 pasos (~37,4 épocas) frente a ~200.000 pasos en los benchmarks completos de PushT, lo que explica el `pc_success` del 20 %.
- Sobreoscilación en ajustes finos: la política supera el 93 % de alineación pero a veces sobrepasa el objetivo al intentar ajustes milimétricos cerca del umbral del 95 %.
- Resolución de entrada baja (96×96 RGB): los bordes objetivo sub-milimétricos ocupan menos de 1 píxel, lo que limita la precisión final.
- Ejecución en bucle abierto de chunks largos (`n_action_steps = 32`): reduce la capacidad de corrección durante la trayectoria.
- Dominio muy restringido: entrenado exclusivamente en PushT 2D; no generaliza a otras tareas robóticas sin fine-tuning.
- Sin capacidades lingüísticas ni multimodales más allá de la observación visual de la tarea.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la deriva de la trayectoria en estados fuera de la distribución de entrenamiento.
- Sesgos: no documentados; el dataset proviene de 206 demostraciones humanas, por lo que hereda la distribución de esas demostraciones.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye tal cual, sin soporte del autor.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ka5en/phase0_diffusion_pusht
- Dataset `lerobot/pusht`: https://huggingface.co/datasets/lerobot/pusht
- Repositorio LeRobot: https://github.com/huggingface/lerobot
