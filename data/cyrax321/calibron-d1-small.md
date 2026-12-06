# Cyrax321/calibron-d1-small

## Resumen

`calibron-d1-small` es un modelo compacto de 2.265.228 parámetros desarrollado por Cyrax321, perteneciente a la familia Calibron (Calibrated Adaptive Decision Engine). No es un modelo de lenguaje: es un modelo de decisión entrenado desde cero para control continuo mediante aprendizaje por refuerzo offline, concretamente sobre el entorno `mujoco/hopper/medium-v0` del ecosistema Minari. Su función es predecir acciones de control a partir de estados y retornos objetivo, incorporando estimación de incertidumbre por acción.

La arquitectura `CalibronModel` combina fusión de estado y retorno en un único token por paso, enrutamiento adaptativo Mixture-of-Depths con una ratio de capacidad de 0.75, regularización implícita de valor por expectiles y predicción de dinámica latente con stop-gradient. El modelo opera sobre ventanas de 20 pasos temporales, con `state_dim=11` y `action_dim=3`, y produce tanto la acción como una medida de incertidumbre heterocedástica.

Su relevancia radica en que demuestra que un modelo de decisión de tamaño muy reducido puede igualar o superar a baselines Transformer de ~1,8 millones de parámetros en retorno de rollout, con menor varianza entre episodios y mejor calibración probabilística (NLL de -1.2817 frente a -0.8458 del decision transformer). El repositorio incluye logs de entrenamiento, metadatos del dataset y checkpoints de los baselines para reproducibilidad completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `CalibronModel` (transformer con enrutamiento Mixture-of-Depths; `d_model=192`, `n_layers=4`, `n_heads=4`, `d_ff=512`) |
| Parámetros totales | 2.265.228 |
| Parámetros activos | no aplica (no es MoE; MoD con ratio de capacidad 0.75 y token de decisión final fijado) |
| Longitud de contexto | 20 pasos temporales (1 token fusionado por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `calibron`, PyTorch) |

## Arquitectura y entrenamiento

`CalibronModel` es un transformer de 4 capas y dimensión 192 que procesa ventanas de 20 pasos temporales. Cada paso se comprime en un único token que fusiona el estado (`state_dim=11`) con el retorno objetivo. Sobre esa secuencia se aplica enrutamiento Mixture-of-Depths con ratio de capacidad 0.75, lo que reduce el cómputo por capa descartando dinámicamente tokens, manteniendo siempre fijo el token de decisión final. El modelo incorpora tres mecanismos adicionales: regularización implícita de valor basada en expectiles (en la línea de IQL), predicción de dinámica latente con stop-gradient como objetivo auxiliar, y una cabeza de incertidumbre heterocedástica que estima la varianza de cada acción.

El entrenamiento es puramente offline sobre el dataset `mujoco/hopper/medium-v0` de Minari, con 802.038 ventanas de entrenamiento, 97.999 de validación y 99.367 de test, separadas por fronteras de episodio con `seed=42`. No se reporta uso de RLHF ni DPO (no aplica a este dominio). La innovación principal es la combinación de decisión con estimación de incertidumbre calibrada, lo que permite cuantificar la fiabilidad de cada acción predicha en entornos con ruido.

## Capacidades

- Predicción de acciones de control continuo (3 dimensiones) en el entorno Hopper a partir de estados de 11 dimensiones y retornos objetivo.
- Condicionamiento por retorno objetivo (return-to-go): permite solicitar políticas con distintos niveles de rendimiento deseado.
- Estimación de incertidumbre heterocedástica por acción, útil para detectar estados fuera de distribución.
- Robustez ante perturbaciones gaussianas del estado (σ=0.1), con MSE de 0.0773.
- Ejecución en ventanas de 20 pasos temporales con contexto limitado.
- Inferencia de baja latencia (4.83 ms según la model card).
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL offline: servir como baseline compacto y reproducible para comparar algoritmos de decision transformer, IQL o variantes con enrutamiento adaptativo sobre Hopper y entornos similares de Minari.
- Control de políticas con cuantificación de riesgo: la cabeza de incertidumbre permite filtrar o rechazar acciones en estados poco cubiertos por el dataset, lo que resulta útil en pipelines de validación de políticas antes de despliegue.
- Prototipado rápido en robótica simulada: con 2,3 millones de parámetros y 4,83 ms de latencia, el modelo puede ejecutarse en bucles de simulación a alta frecuencia sin GPU dedicada.
- Estudio de eficiencia arquitectónica: el enrutamiento Mixture-of-Depths con ratio 0.75 permite analizar el compromiso entre cómputo y calidad de decisión en modelos de decisión pequeños.
- Docencia y reproducción de experimentos: el repositorio incluye logs (`runs/`), metadatos del dataset y checkpoints de baselines, lo que facilita replicar el pipeline completo en cursos o trabajos académicos.
- Evaluación de robustez ante ruido sensorial: el modelo está evaluado explícitamente con perturbaciones gaussianas, por lo que sirve para estudiar la degradación de políticas ante ruido en observaciones.

## Benchmarks y rendimiento

Resultados sobre `mujoco/hopper/medium-v0` y `Hopper-v5`, con 10 episodios de rollout cerrado y `target_return=3600.0`:

| Modelo | Parámetros | Retorno rollout (10 eps) | Longitud media de episodio | NLL | MSE limpio | MSE con ruido (σ=0.1) | Latencia (ms) |
|---|---|---|---|---|---|---|---|
| `calibron-d1-small` | 2.265.228 | 3574.14 ± 14.35 | 1000.0 | -1.2817 | 0.0575 | 0.0773 | 4.83 |
| `calibron-d1-nano` | 348.682 | 3462.99 ± 289.96 | 948.8 | -1.2153 | 0.0659 | 0.0844 | 2.85 |
| `decision_transformer` | 1.779.459 | 3570.09 ± 28.32 | 1000.0 | -0.8458 | 0.0417 | 0.0915 | 2.68 |
| `transformer` | 1.778.691 | 3574.05 ± 23.96 | 1000.0 | -0.8448 | 0.0420 | 0.0797 | 2.62 |
| `mlp` | 69.635 | 1439.06 ± 60.89 | 373.1 | -0.7938 | 0.0558 | 0.0882 | 0.24 |

El modelo logra el mayor retorno medio con la menor varianza entre episodios, la mejor calibración probabilística (NLL más bajo) y el menor error bajo ruido gaussiano. El decision transformer y el transformer plano obtienen mejor MSE en condiciones limpias (0.0417 y 0.0420 frente a 0.0575), pero peor NLL y peor robustez ante ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (2,27 millones de parámetros); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GTX 1050, RTX 3050, RTX 4090, A100 o H100. También funciona en CPU.
- Cabe en cualquier GPU consumer actual y en dispositivos embebidos con PyTorch.
- Opciones de despliegue: librería `calibron` (PyTorch) mediante `DecisionPredictor.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia reportada: 4,83 ms por inferencia según la model card; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Retorno (Hopper) | NLL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `calibron-d1-small` | 2.265.228 | 20 pasos | 3574.14 ± 14.35 | -1.2817 | AGPL-3.0 | Hugging Face + GitHub |
| `calibron-d1-nano` | 348.682 | 20 pasos | 3462.99 ± 289.96 | -1.2153 | AGPL-3.0 (presumible, misma familia) | Hugging Face |
| `decision_transformer` (baseline) | 1.779.459 | no disponible | 3570.09 ± 28.32 | -0.8458 | no disponible | Checkpoint incluido en el repo |
| `transformer` (baseline) | 1.778.691 | no disponible | 3574.05 ± 23.96 | -0.8448 | no disponible | Checkpoint incluido en el repo |

Los baselines `decision_transformer` y `transformer` forman parte del propio repositorio del autor como referencia de comparación, no como modelos publicados de forma independiente. No se dispone de comparación con otras familias externas de RL offline (por ejemplo, CQL, IQL o TD3+BC) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre `mujoco/hopper/medium-v0`; la generalización fuera de la distribución depende de la cobertura estado-acción del dataset y no está garantizada.
- No está pensado para control físico en sistemas de seguridad crítica sin validación específica de dominio.
- Ventana de contexto muy corta (20 pasos temporales), lo que limita la planificación a largo plazo.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado bajo la misma licencia; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- No se documentan sesgos específicos, pero al derivar de un dataset offline concreto puede heredar los sesgos de cobertura y calidad de las trayectorias de Minari.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones poco fiables en estados fuera de distribución; la cabeza de incertidumbre debe usarse para detectarlos.
- No se han publicado datos de cuantización ni de despliegue en formatos distintos de safetensors/PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyrax321/calibron-d1-small
- Modelo hermano `calibron-d1-nano`: https://huggingface.co/Cyrax321/calibron-d1-nano
- Repositorio GitHub: https://github.com/Cyrax321/calibron
- Dataset de entrenamiento: `mujoco/hopper/medium-v0` (Minari)
- Entorno de evaluación: `Hopper-v5` (Gymnasium/MuJoCo)
