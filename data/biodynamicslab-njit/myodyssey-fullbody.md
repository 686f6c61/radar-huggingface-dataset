# BioDynamicsLab-NJIT/myodyssey-fullbody

## Resumen

Myodyssey es un conjunto de políticas de control motor entrenadas con aprendizaje por refuerzo que gobiernan un modelo musculoesquelético humanoide de cuerpo completo (MyoFullBody) con 354 músculos, con el objetivo de imitar movimiento capturado de humanos reales. Lo desarrolla el BioDynamicsLab de la New Jersey Institute of Technology (NJIT), con Yifei Yuan y Xianlian Zhou como autores, y se presenta en el artículo arXiv 2611.40448. El repositorio de Hugging Face distribuye exclusivamente los pesos de las políticas y los checkpoints de entrenamiento, no un modelo de lenguaje.

La contribución técnica central es el uso de un "world model" musculoesquelético diferenciable que permite entrenar políticas de control muscular de alta dimensión mediante RL, algo históricamente costoso por la dimensionalidad del espacio de acciones (354 actuadores musculares frente a decenas de articulaciones en humanoides convencionales). El entrenamiento se realiza en dos etapas: primero en terreno plano y después en terreno irregular (escaleras, rampas, cajas y asientos), produciendo dos políticas independientes.

Es relevante ahora porque aborda el problema de la locomoción y la imitación de movimiento con control muscular realista, un paso hacia simulación biomecánica de cuerpo completo útil en robótica blanda, animación, rehabilitación y estudio de la biomecánica humana. El repositorio ocupa 1,2 GB e incluye políticas ligeras de 40 MB y checkpoints completos de 560 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo sobre un world model musculoesquelético diferenciable (MyoFullBody); red neuronal de política con crítica y estados de optimizador en los checkpoints completos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica; se distribuyen pesos en precisión nativa PyTorch (.pt) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El sistema se compone de un modelo musculoesquelético de cuerpo completo (MyoFullBody) con 354 músculos, simulado en MuJoCo a través de MyoSuite, y de un world model diferenciable que aproxima la dinámica del sistema para permitir el entrenamiento por refuerzo de políticas de control muscular. Las políticas se entrenan para rastrear movimiento capturado de humanos (motion imitation) actuando directamente sobre las excitaciones musculares, no sobre torques articulares, lo que produce control motor de alta dimensionalidad.

El entrenamiento se estructura en dos etapas: una primera fase en terreno plano y una segunda fase en terreno irregular que incluye escaleras, rampas, pendientes, cajas y asientos. Los datos de movimiento provienen de BONES-SEED (terreno plano, cajas y asientos), Gait120 y el dataset de rampas de Vielemeyer et al. (escaleras, pendientes y rampas), con datos de movimiento de Bones Studio. Cada checkpoint se selecciona sobre el conjunto de validación de su etapa correspondiente. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni detalles de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Control motor muscular de cuerpo completo: activa los 354 músculos del modelo MyoFullBody para generar movimiento coordinado.
- Imitación de movimiento capturado (motion tracking): reproduce clips de mocap humanos en simulación.
- Locomoción en terreno plano mediante la política `flat_policy.pt`.
- Locomoción en terreno irregular mediante la política `myodyssey_policy.pt` (escaleras, rampas, pendientes, cajas y asientos).
- Reentrenamiento y ajuste fino sobre nuevas capturas de movimiento a partir de los checkpoints completos (`flat.pt`, `myodyssey.pt`), que incluyen world model, crítica y estados del optimizador.
- Evaluación y reproducción de clips con generación de vídeo mediante el script `play.py`.
- No dispone de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento: es un sistema de control motor, no un modelo generativo de texto.

## Casos de uso

- Investigación en biomecánica computacional: ejecutar las políticas sobre MyoFullBody para estudiar patrones de activación muscular durante la marcha, la subida de escaleras o la sedestación, aprovechando que el modelo expone las 354 activaciones musculares.
- Animación y gráficos por computador: generar movimiento humano físicamente plausible y muscularmente coherente a partir de clips de mocap retargetizados, útil para previsualizar animaciones antes de pasarlas a un motor de producción.
- Robótica humanoide y robótica blanda: usar las políticas como referencia de control de alto nivel para actuadores musculares o tendinosos, comparando el comportamiento del control biológico con el del control por torques.
- Rehabilitación y análisis clínico simulado: evaluar cómo responde un modelo musculoesquelético de cuerpo completo a distintos patrones de movimiento (rampas, escaleras) para estudiar compensaciones musculares en escenarios controlados.
- Desarrollo de world models físicos: reutilizar el world model y los checkpoints completos para investigar métodos de RL con dinámica diferenciable en espacios de acción de muy alta dimensión.
- Ajuste fino sobre capturas propias: partir de `myodyssey.pt` para especializar la política en movimientos de un paciente, deportista o personaje concreto, aprovechando que el checkpoint incluye crítica y optimizador.
- Evaluación comparativa de algoritmos de RL: usar el par de políticas (plano frente a terreno) como referencia reproducible para comparar nuevos algoritmos de imitación de movimiento en MyoSuite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas de seguimiento, recompensa ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; las políticas pesan 40 MB cada una, por lo que la inferencia de la red es ligera, pero el coste dominante es la simulación MuJoCo de un cuerpo completo con 354 músculos, que es intensiva en CPU.
- GPU recomendadas: no especificadas; el repositorio declara `pytorch` como librería y no detalla requisitos de GPU. Para el reentrenamiento con los checkpoints de 560 MB se recomienda una GPU con memoria suficiente para el world model, la crítica y los estados del optimizador, aunque no se publica una cifra concreta.
- ¿Cabe en GPU de consumo? La política de inferencia (40 MB) es trivial en memoria; la viabilidad práctica depende de la simulación física, no del tamaño de la red.
- Opciones de despliegue: el repositorio oficial de GitHub (NJITBioDynamics/myodyssey) con MuJoCo y MyoSuite; scripts `play.py` para evaluación y generación de vídeo. No se contemplan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de control muscular de cuerpo completo ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- Dependencia estricta del entorno: requiere MuJoCo, MyoSuite y el código de Myodyssey; los pesos por sí solos no son ejecutables sin ese stack.
- Dominio acotado: las políticas están entrenadas para imitar los movimientos de los datasets citados (BONES-SEED, Gait120 y rampas de Vielemeyer et al.); el comportamiento fuera de esa distribución de movimientos no está garantizado.
- Riesgo de fallo en simulación a realidad: no se documenta transferencia a hardware físico ni robustez ante perturbaciones no vistas.
- Datos de entrenamiento con posible sesgo: al provenir de capturas de mocap concretas, la diversidad de morfologías, edades y estilos de movimiento está limitada por esos datasets.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los datasets de movimiento subyacentes si se redistribuyen derivados.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad; tratar los resultados como preliminares hasta replicar el artículo.
- Sin garantías de soporte ni mantenimiento del código asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BioDynamicsLab-NJIT/myodyssey-fullbody
- Repositorio de código: https://github.com/NJITBioDynamics/myodyssey
- Artículo (arXiv): https://arxiv.org/abs/2611.40448
- Página del proyecto: https://fitz-yuan.github.io/Myodyssey/
- Dataset de ejemplo (retargetizado): https://huggingface.co/datasets/BioDynamicsLab-NJIT/myodyssey-example-retargeted
- Bones Studio (datos de movimiento): https://bones.studio/
