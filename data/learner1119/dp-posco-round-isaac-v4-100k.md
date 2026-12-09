# learner1119/dp-posco-round-isaac-v4-100k

## Resumen

dp-posco-round-isaac-v4-100k es una política de difusión (Diffusion Policy) entrenada para el control robótico de manipulación bimanual en tareas de bandeja. Lo desarrolla el usuario learner1119 y se publica en Hugging Face como un checkpoint de investigación, no como un modelo de lenguaje. El modelo aprende a colocar dos tipos de objetos (un saggar cuadrado con la mano derecha y un saggar redondo con la mano izquierda) en sus bandejas correspondientes, a partir de demostraciones sintéticas generadas en Isaac Sim.

Técnicamente se apoya en la implementación DiffusionPolicy de lerobot 0.4.4 con tamaños por defecto y un backbone visual ResNet-18. Toma dos observaciones por paso (tres cámaras: cam_head, cam_wrist_left y cam_wrist_right) más el estado de 57 articulaciones, y produce objetivos absolutos de las 57 articulaciones a 10 Hz con un horizonte de predicción de 32 pasos y 10 pasos de muestreo DDIM. La tarea se codifica mediante un único valor (+1 o -1) en una dimensión del vector de estado, ya que el modelo no acepta instrucciones en lenguaje natural.

Su relevancia es acotada: se trata de un artefacto reproducible de un pipeline de entrenamiento (datos sintéticos en Isaac Sim, física PhysX, 150 episodios) más que de un modelo de propósito general. Resulta útil para quien quiera replicar o comparar políticas de difusión para manipulación bimanual con observaciones multivista y estado articular completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (lerobot 0.4.4, tamaños por defecto), backbone visual ResNet-18, muestreo DDIM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en `model.pt`) |
| Idiomas soportados | no aplica (no procesa lenguaje; la tarea se codifica con +1/-1 en el estado) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy que genera secuencias de acciones mediante un proceso de difusión condicionado por observaciones. La entrada combina tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) redimensionadas a 192 x 336 píxeles, procesadas por un ResNet-18, junto con el estado de 57 articulaciones. La salida son objetivos absolutos de las 57 articulaciones a 10 Hz, con un horizonte de 32 pasos y 10 pasos de muestreo DDIM. La tarea se indica con un valor +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) insertado en la dimensión 55 del estado normalizado (head_joint2), que permanece inmóvil en los datos; el modelo no acepta lenguaje.

El entrenamiento se realizó sobre el dataset `learner1119/posco_square_round_tray_mp_isaac` (revisión v2.1 / main), compuesto por 150 episodios (75 por tarea) con objetos distribuidos en una rejilla de 5 x 5, capturados a 10 fps. Las imágenes se renderizaron en Isaac Sim y los movimientos se ejecutaron con física PhysX (movimientos MP simples). Se usó AdamW con tasa de aprendizaje 1e-4, warm-up y decaimiento coseno, semilla 42, 100.000 pasos con batch de 32 y un checkpoint cada 10.000 pasos. El entrenamiento se ejecutó en una única NVIDIA B200 mediante `posco_act_train.py`. Se reservaron 4 episodios de cada tarea para validación (`val_episodes`), con el error de acción en unidades normalizadas registrado en `val_mse.json`.

## Capacidades

- Generación de trayectorias de acción para 57 articulaciones a 10 Hz en tareas de manipulación bimanual.
- Percepción visual multivista mediante tres cámaras (cabeza y ambas muñecas) con ResNet-18.
- Condicionamiento de tarea binario mediante un valor +1/-1 en el vector de estado (no hay instrucciones en lenguaje natural).
- Colocación de un saggar cuadrado en la bandeja derecha con la mano derecha y de un saggar redondo en la bandeja izquierda con la mano izquierda.
- Generalización limitada a variaciones de posición de objetos dentro de la rejilla 5 x 5 del dataset de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Replicación de experimentos de Diffusion Policy: el checkpoint y el script `posco_act_train.py` permiten reproducir el entrenamiento y comparar configuraciones con la misma semilla y dataset.
- Evaluación de pipelines de datos sintéticos: sirve para medir cómo afecta el renderizado en Isaac Sim y la física PhysX a la calidad de la política aprendida frente a datos reales.
- Investigación en manipulación bimanual: proporciona una referencia para tareas de colocación con dos efectores y tres cámaras, útil para estudiar coordinación entre manos.
- Estudio de condicionamiento de tarea sin lenguaje: el uso de una dimensión del estado (+1/-1) es un caso concreto para analizar alternativas a las instrucciones textuales en políticas robóticas.
- Base para fine-tuning en tareas de bandeja: el checkpoint puede inicializar políticas para objetos o bandejas similares, reduciendo pasos de entrenamiento.
- Validación de infraestructura de inferencia robótica: permite probar integraciones con lerobot y medir latencia de muestreo DDIM con 10 pasos en hardware concreto.
- Docencia y divulgación: ejemplo compacto (3,3 GB) de un pipeline completo de datos sintéticos, entrenamiento y validación con episodios reservados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el error de acción en validación (`val_mse.json`), expresado en unidades normalizadas sobre 4 episodios de saggar cuadrado y 4 de saggar redondo, pero no se proporcionan sus valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 3,3 GB e incluye checkpoints cada 10.000 pasos, por lo que el peso de un único `model.pt` es inferior a esa cifra. Con ResNet-18 y tres cámaras a 192 x 336, la inferencia cabe previsiblemente en GPUs consumer de 8-12 GB, aunque no se confirma en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se puede usar cualquier GPU compatible con PyTorch, incluidas RTX 4090, RTX 3090 o A100.
- Cabe en GPU consumer: probable, sin confirmación explícita; se recomienda verificar con la implementación de lerobot 0.4.4.
- Opciones de despliegue: lerobot 0.4.4 con `make_dp_policy` / `make_act_policy` de `posco_act_common`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El muestreo DDIM con 10 pasos y horizonte 32 condiciona la latencia, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-round-isaac-v4-100k | no disponible | horizonte 32, DDIM 10 pasos | Manipulación bimanual en bandeja (saggar cuadrado/redondo) | no disponible | Hugging Face (learner1119) |
| Diffusion Policy original (Chi et al.) | no disponible | configurable | Manipulación visual general | código de referencia publicado | Repositorio académico |
| ACT (Action Chunking Transformer, lerobot) | no disponible | configurable | Manipulación con chunking de acciones | código abierto en lerobot | Hugging Face / lerobot |
| Otras políticas de lerobot | no disponible | configurable | Manipulación diversa | según implementación | Hugging Face / lerobot |

No se dispone de datos numéricos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una tarea: solo coloca saggars cuadrados y redondos en sus bandejas; no generaliza a otras tareas sin reentrenamiento.
- Sin soporte de lenguaje: la tarea se selecciona con un valor +1/-1 en el estado; no admite instrucciones textuales.
- Datos exclusivamente sintéticos: entrenado con renderizados de Isaac Sim y física PhysX, por lo que puede sufrir una brecha de sim-to-real no cuantificada.
- Generalización espacial limitada: los objetos se distribuyen en una rejilla 5 x 5; posiciones fuera de ese rango no están cubiertas.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere consulta al autor.
- Validación reducida: solo 4 episodios por tarea para validación, lo que limita la fiabilidad estadística de las métricas.
- Riesgo de sobreajuste al entorno de simulación y a la configuración de cámaras concreta (tres vistas, resolución 192 x 336).
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de lo descrito; no aplica el concepto de alucinación de modelos de lenguaje, pero sí el de acciones erróneas en estados no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/dp-posco-round-isaac-v4-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_isaac
- Repositorio de lerobot (implementación DiffusionPolicy): https://github.com/huggingface/lerobot
- Paper de Diffusion Policy: https://arxiv.org/abs/2303.04137
- Documentación de Isaac Sim: https://developer.nvidia.com/isaac-sim
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales específicos de este modelo.
