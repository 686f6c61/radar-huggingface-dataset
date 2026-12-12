# davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-python

## Resumen

NanoGPT web-heavy, mbpp_docstring es un checkpoint de investigación publicado por davidheineman dentro del proyecto `nanogpt-pretraining-interaction`. Se trata de un modelo de tipo NanoGPT (implementación minimalista de un transformer decoder-only en PyTorch) de aproximadamente 32 millones de parámetros, entrenado mediante un pipeline de aprendizaje por refuerzo (RL) sobre una tarea de generación de código Python a partir de docstrings (mbpp_docstring), con un corpus de preentrenamiento con sesgo hacia datos web ("web-heavy").

El repositorio contiene dos puntos de control: `model.pt`, que es el endpoint final del entrenamiento por refuerzo, y `sft.pt`, el endpoint previo de ajuste supervisado (SFT) que sirve como referencia intermedia. Ambos ficheros conservan los bytes originales del entrenamiento, lo que los hace adecuados para reproducir curvas y análisis comparativos. El modelo se publica junto con un conjunto de datos, paneles de evaluación fijos, un entrenador congelado y las curvas en bruto, lo que lo convierte en un artefacto pensado para estudiar dinámicas de RL sobre modelos pequeños más que para uso en producción.

Su relevancia es metodológica: permite analizar cómo evoluciona un modelo de 32M de parámetros desde el SFT hasta el endpoint de RL en una tarea concreta de código, con evaluación reproducible. No es un modelo de propósito general ni compite con LLM de gran escala; es una pieza de un experimento controlado sobre preentrenamiento e interacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (PyTorch) |
| Parametros totales | ~32M (indicado en el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (presumiblemente ingles para docstrings de codigo) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` y `sft.pt` (PyTorch, pickle de tensores) |

## Arquitectura y entrenamiento

La arquitectura es la de NanoGPT: un transformer decoder-only con atención causal, pensado para ser entrenable en hardware modesto. El tamaño declarado de 32M de parámetros sitúa el modelo en la franja de los modelos "tiny" para experimentación. El pipeline de entrenamiento consta de dos fases: un ajuste supervisado (SFT) cuyo endpoint se guarda en `sft.pt`, seguido de un entrenamiento por refuerzo cuyo endpoint final se guarda en `model.pt`. La tarea objetivo es `mbpp_docstring`, es decir, generar código Python a partir de la descripción en docstring, un subconjunto derivado del benchmark MBPP.

El preentrenamiento se realizó sobre un corpus "web-heavy", según indica el nombre del checkpoint, dentro del proyecto `nanogpt-pretraining-interaction`. La model card no detalla el número de tokens, la composición exacta del dataset, ni el algoritmo de RL empleado (PPO, GRPO u otro), por lo que esos datos deben consultarse en el repositorio de datos y en el paquete de entrenamiento congelado (`tiny_rl`). No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código Python a partir de docstrings, tarea principal del checkpoint.
- Generación de texto autoregresiva básica, limitada por el tamaño del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento apunta a docstrings en inglés.
- No dispone de modo "thinking", visión ni audio.
- El checkpoint está pensado para evaluación e investigación, no como asistente general.

## Casos de uso

- Reproducción de experimentos de RL: cargar `model.pt` y `sft.pt` con el `model.py` incluido para comparar el comportamiento antes y después del RL en la tarea mbpp_docstring.
- Análisis de curvas de entrenamiento: usar los paneles de evaluación fijos y las curvas en bruto del repositorio de datos para estudiar la dinámica de aprendizaje de un modelo de 32M.
- Estudio de olvido catastrófico: comparar las capacidades de generación de texto del endpoint SFT frente al endpoint RL para medir degradación en tareas fuera de mbpp_docstring.
- Docencia y divulgación: ejemplo mínimo de pipeline SFT + RL en PyTorch que se ejecuta en hardware de consumo.
- Investigación sobre recompensas en código: validar funciones de recompensa o filtros de calidad sobre las salidas del modelo en un entorno controlado.
- Baseline para comparativas de modelos pequeños: usar el checkpoint como referencia de 32M en experimentos de generación de código con docstrings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (32M de parámetros, ~128 MB en fp32), holgada en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo con el `model.py` incluido o `tiny_rl.training.sampling.load_model`; no hay versiones GGUF ni soporte documentado para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT web-heavy 32M (este) | ~32M | no disponible | Generacion de codigo desde docstrings (RL) | no disponible | Hugging Face, PyTorch |
| GPT-2 small | 124M | 1024 | Generacion de texto general | MIT | Amplia, multiples formatos |
| Modelos NanoGPT de referencia (Karpathy) | ~10M-124M | variable | Generacion de texto | MIT | GitHub, PyTorch |

La comparación con modelos de propósito general no es directa: este checkpoint es un artefacto de investigación con una tarea y un pipeline de entrenamiento específicos, no un modelo listo para producción.

## Limitaciones y advertencias

- Modelo de 32M de parámetros: capacidad lingüística y de razonamiento muy limitada; no apto para uso en producción.
- Riesgo alto de alucinación y de generar código Python sintácticamente válido pero incorrecto.
- Restringido de facto a la tarea mbpp_docstring; el rendimiento fuera de ella no está documentado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; probable sesgo hacia inglés.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- Los pesos están en formato PyTorch pickle; deben cargarse con el código del autor para evitar problemas de compatibilidad.
- No hay versiones cuantizadas ni integración con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-python
- Dataset y materiales del proyecto: https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
- Benchmark MBPP: https://github.com/google-research/google-research/tree/master/mbpp
