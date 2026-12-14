# Hana-ame/maze-transformer

## Resumen

MazeGPT es un modelo de investigación publicado por Hana-ame que explora si un transformer autorregresivo compacto puede aprender navegación espacial reactiva en laberintos 2D parcialmente observables (POMDP) mediante aprendizaje por refuerzo puro, sin preentrenamiento previo. No es un modelo de lenguaje: es una política de decisión entrenada con GRPO sobre un entorno de laberintos sintéticos, con observación local de 4 celdas (arriba, abajo, izquierda, derecha) y recompensa dispersa únicamente al alcanzar la meta.

La arquitectura es un transformer minúsculo de 2 capas, dimensión 64 y 4 cabezas de atención, entrenado durante 120 pasos de GRPO sobre laberintos de tamaño variable entre 5x5 y 9x9. El repositorio incluye además un checkpoint baseline recurrente (GRU-RNN de 1 capa y 128 dimensiones) y un baseline supervisado con rutas BFS como cota superior, lo que permite comparar RL puro frente a supervisión con caminos óptimos.

Su relevancia es metodológica y educativa: sirve como banco de pruebas reproducible (notebook de Colab, configuración JSON, script de evaluación multiescala y benchmark de cuantización INT8 dinámica) para estudiar estabilidad de políticas RL en modelos pequeños, compresión de contexto y cuantización. Con 0 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación de nicho, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo decoder-only (2 capas, d=64, 4 cabezas) |
| Parametros totales | no disponible (orden de decenas de miles; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de observaciones por episodio; `steps`=120 en la configuración de entrenamiento) |
| Tipos de cuantizacion | INT8 dinámica (PyTorch `torch.quantization` sobre capas lineales) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; entrada simbólica de celdas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2 capas con dimensión oculta 64 y 4 cabezas de atención, que consume una secuencia de observaciones locales de 4 celdas (`U, D, L, R`, con `.` para camino libre y `#` para muro, tratando fuera de límites como muro) y emite acciones discretas `U, D, L, R` con delimitadores de paso. La dinámica del entorno penaliza colisiones manteniendo al agente en su celda y otorga recompensa +1.0 solo al alcanzar la meta, sin recompensas intermedias ni supervisión de caminos óptimos (BFS/A*) durante el entrenamiento.

El entrenamiento es RL puro con GRPO durante 120 pasos, con `batch_size` 6 y `lr` 3e-4, sobre laberintos perfectos aleatorios de tamaño entre 5 y 9. El repositorio incluye además dos referencias: un baseline GRU-RNN (1 capa, 128 dimensiones) entrenado con el mismo protocolo y un baseline supervisado con rutas BFS que actúa como cota superior. Se documentan 13 experimentos comparando GRPO, REINFORCE y RNN en 60, 120 y 300 pasos, además de compresión de contexto y cuantización INT8.

## Capacidades

- Navegación reactiva en laberintos 2D con observabilidad parcial (POMDP) usando solo el campo de visión local de 4 celdas.
- Toma de decisiones secuenciales con acciones discretas y manejo de colisiones (acción ilegal = permanecer en la celda).
- Aprendizaje por refuerzo desde cero (zero pretraining) con recompensa dispersa.
- Evaluación multiescala en topologías de 5x5, 5x7, 6x6 y 6x9.
- Cuantización INT8 dinámica para medir la degradación de la política.
- No soporta tool calling, function calling, agentes multi-paso genéricos, visión, audio ni capacidades multilingües: su espacio de entrada es simbólico y restringido al entorno de laberintos.

## Casos de uso

- Investigación en RL con recompensa dispersa: el modelo sirve como banco de pruebas reproducible para estudiar cómo GRPO converge en entornos POMDP con señal de recompensa mínima, usando la configuración `maze_config.json` y el entrenador incluido.
- Docencia y divulgación: el notebook de Colab permite ejecutar entrenamiento y evaluación completos en CPU o GPU gratuita, lo que lo hace adecuado para explicar transformers aplicados a decisiones secuenciales.
- Comparación de algoritmos de RL: los 13 experimentos registrados en `EXPERIMENTS_ALL.xlsx` permiten contrastar GRPO, REINFORCE y baselines recurrentes en igualdad de condiciones.
- Estudio de cuantización en políticas pequeñas: el script `maze_transformer.quantize` aplica INT8 dinámico y evalúa la estabilidad de la tasa de alcance de meta, útil para investigar despliegue en dispositivos con recursos limitados.
- Baseline para investigación en memoria y contexto: el contraste entre el transformer de 2 capas y el GRU-RNN de referencia permite analizar la necesidad de recurrencia en navegación parcialmente observable.
- Prototipado de simuladores de agentes: el simulador interactivo (`use_model.sh`) permite visualizar trayectorias en laberintos aleatorios de 5x7 para depurar políticas antes de escalar experimentos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son la tasa de alcance de meta del checkpoint principal y la existencia de comparaciones internas; no se detallan métricas del baseline RNN ni del baseline supervisado.

| Modelo / checkpoint | Arquitectura | Protocolo | Tasa de alcance (5x7) |
|---|---|---|---|
| `l2_d64_maze_forced_obs_rl_final.pt` | 2L · 64d · 4 cabezas | RL puro (GRPO, 120 pasos) | 83,3 % |
| `l2_d64_maze_rnn_rl_ref.pt` | 1L · 128d · GRU-RNN | RL puro (120 pasos) | no disponible |
| `l2_d64_maze_sft_ref.pt` | 2L · 64d · transformer | SFT con rutas BFS | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni tiene sentido aplicarlos a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (2 capas, d=64); el repo completo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el notebook de Colab está pensado para GPU gratuita o CPU.
- Cabe en cualquier GPU consumer y en Raspberry Pi o entornos embebidos con PyTorch.
- Opciones de despliegue: PyTorch nativo (scripts `maze_transformer.train`, `maze_transformer.evaluate`, `maze_transformer.quantize`), exportación a INT8 dinámico; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de un modelo de decenas de miles de parámetros, la latencia está dominada por el bucle del entorno, no por la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MazeGPT (Hana-ame) | 2L · 64d · 4 cabezas | Observación local de 4 celdas | Navegación en laberintos POMDP | MIT | Hugging Face, 0 descargas |
| Baseline GRU-RNN incluido | 1L · 128d | Estado recurrente | Navegación en laberintos POMDP | MIT | Incluido en el repo |
| Baseline SFT con BFS incluido | 2L · 64d | Observación local de 4 celdas | Navegación supervisada | MIT | Incluido en el repo |
| Modelos de RL para laberintos de la literatura (p. ej. agentes basados en DQN o PPO) | no disponible | no disponible | Navegación 2D | variable | no disponible en esta búsqueda |

No se dispone de comparaciones con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades multilingües ni de código.
- El espacio de observación está restringido a 4 celdas adyacentes; no hay memoria explícita más allá de la ventana de contexto del transformer, lo que limita la navegación en laberintos grandes.
- La recompensa es puramente dispersa (+1.0 solo en la meta), lo que provoca alta varianza en el entrenamiento y sensibilidad a la inicialización.
- Los resultados reportados (83,3 % en 5x7) provienen de un único checkpoint y de un protocolo de evaluación con 24 ensayos por tamaño; no hay intervalos de confianza ni repeticiones con semillas distintas documentadas.
- Riesgo de sobreajuste a las topologías de entrenamiento (laberintos perfectos aleatorios de 5 a 9); el rendimiento en laberintos con bucles, obstáculos dinámicos o mapas mayores no está caracterizado.
- La cuantización INT8 puede degradar la política; el repositorio incluye el benchmark, pero no se publican las tasas de alcance tras cuantizar.
- Licencia MIT: permite uso comercial y modificación, pero al ser un artefacto de investigación sin validación en producción, no se recomienda su despliegue en sistemas críticos.
- Sin datos de sesgos: al operar sobre un entorno sintético, no aplican sesgos sociales, pero tampoco hay auditoría de robustez frente a distribuciones fuera del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hana-ame/maze-transformer
- Notebook de Colab: https://colab.research.google.com/github/Hana-ame/agent/blob/hf-submodule/Colab_Run_Maze_Transformer.ipynb
- Repositorio GitHub referenciado: https://github.com/Hana-ame/agent
- Libro de experimentos: `EXPERIMENTS_ALL.xlsx` (incluido en el repositorio del modelo)
- Checkpoints: `checkpoints/l2_d64_maze_forced_obs_rl_final.pt`, `checkpoints/l2_d64_maze_rnn_rl_ref.pt`, `checkpoints/l2_d64_maze_sft_ref.pt`
- PyTorch: https://pytorch.org/
