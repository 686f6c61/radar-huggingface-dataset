# davidheineman/nanogpt-pretraining-interaction-base-32m-python

## Resumen

NanoGPT: base, mbpp_docstring es un checkpoint de investigación publicado por davidheineman dentro de su proyecto `nanogpt-pretraining-interaction`, orientado al estudio de la interacción entre el preentrenamiento y el aprendizaje por refuerzo en modelos de lenguaje de muy pequeña escala. El modelo parte de la familia NanoGPT, una implementación minimalista de transformer decoder-only en PyTorch, y se ha entrenado sobre la tarea de generación de docstrings del dataset MBPP (Mostly Basic Python Problems), un corpus de problemas de programación en Python con descripciones en lenguaje natural.

El repositorio contiene dos puntos de control: `sft.pt`, que corresponde al endpoint de un ajuste supervisado (SFT), y `model.pt`, que es el endpoint final tras el proceso de RL. Ambos conservan los bytes originales de entrenamiento, lo que lo convierte en un artefacto pensado para reproducibilidad y análisis, no para despliegue en producción. El sufijo `32m` del identificador sugiere un tamaño aproximado de 32 millones de parámetros, coherente con la escala de los experimentos de NanoGPT.

Su relevancia es metodológica: permite inspeccionar cómo evoluciona un modelo diminuto desde el preentrenamiento hasta el RL sobre una tarea concreta de código, con paneles de evaluación fijos y curvas de entrenamiento publicadas en el dataset asociado. No es un modelo de propósito general ni compite con LLM comerciales; es una pieza de un estudio empírico reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia NanoGPT, PyTorch) |
| Parametros totales | aproximadamente 32M (según el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`), cargable con `model.py` incluido |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT implementado en PyTorch dentro del marco NanoGPT, con un tamaño de aproximadamente 32 millones de parámetros según el identificador del repositorio. El checkpoint se distribuye junto con el archivo `model.py` necesario para instanciar la red y cargar los pesos, y el paquete de entrenamiento congelado expone además la función `tiny_rl.training.sampling.load_model`. No se detallan en la model card el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto empleada.

El entrenamiento sigue un pipeline en dos fases: primero un ajuste supervisado (SFT) cuyo endpoint se guarda en `sft.pt`, y después un proceso de aprendizaje por refuerzo cuyo endpoint final es `model.pt`. La tarea objetivo es la generación de docstrings para problemas de Python del dataset MBPP. El autor publica en el dataset `davidheineman/nanogpt-pretraining-interaction` los datos, los paneles de evaluación fijos, el entrenador congelado y las curvas crudas, lo que permite reproducir el experimento. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni el algoritmo de RL empleado (PPO, DPO u otro).

## Capacidades

- Generación de texto autoregresiva a pequeña escala, limitada al dominio de Python y descripciones de problemas de programación.
- Generación de docstrings para funciones o problemas de Python, que es la tarea concreta sobre la que se ha entrenado.
- Ajuste por refuerzo sobre una tarea de código, con endpoints SFT y RL separados para comparación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se centra en Python y texto en inglés presumiblemente, aunque no se confirma.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Investigación sobre dinámicas de RL: comparar los endpoints `sft.pt` y `model.pt` para medir el efecto del aprendizaje por refuerzo sobre una tarea concreta de código, usando los paneles de evaluación fijos publicados.
- Reproducibilidad de experimentos: el paquete de entrenamiento congelado y las curvas crudas permiten replicar el pipeline completo en una sola GPU de consumo.
- Estudio de la interacción preentrenamiento-RL: analizar cómo la inicialización y el preentrenamiento condicionan la ganancia obtenida durante el RL en modelos de 32M de parámetros.
- Docencia y formación: servir como ejemplo mínimo y ejecutable de un ciclo SFT más RL sobre generación de docstrings, adecuado para cursos de aprendizaje automático.
- Desarrollo de metodología de evaluación: utilizar los paneles fijos para probar métricas de calidad de docstrings generados automáticamente.
- Prototipado de pipelines de RLHF/RL ligero: emplear el código de `tiny_rl.training.sampling` como base para experimentos con recompensas programáticas en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32M de parámetros, en fp32 ocuparía aproximadamente 128 MB de pesos; en fp16, unos 64 MB. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650 o superior; también es viable en CPU para inferencia puntual.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: carga directa con PyTorch usando `model.py` o `tiny_rl.training.sampling.load_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser pesos `.pt` propietarios del proyecto, requeriría conversión a safetensors o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT base mbpp_docstring (este) | ~32M | no disponible | SFT + RL sobre docstrings de Python | no disponible | Hugging Face |
| NanoGPT original (Karpathy) | ~124M (config por defecto) | 1024 tokens (config típica) | Preentrenamiento de texto general | MIT (código) | GitHub |
| Modelos de código pequeños tipo CodeParrot-small o similar | cientos de millones | variable | Generación de código | variable | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo para contrastarlo con alternativas, y su naturaleza es fundamentalmente de investigación.

## Limitaciones y advertencias

- Modelo de investigación de muy pequeño tamaño (32M de parámetros), sin capacidad de propósito general; su uso fuera de la tarea de docstrings de Python es limitado.
- Riesgo alto de alucinación y de generar código o descripciones incorrectas, dado el escaso volumen de parámetros y el dominio restringido.
- No se documentan sesgos conocidos, pero al entrenarse sobre MBPP puede heredar sesgos de ese corpus.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no confirmados; probablemente limitado a inglés y Python.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en tareas con entradas largas.
- Los pesos están en formato `.pt` con código de carga específico del proyecto; no son directamente compatibles con ecosistemas estándar de inferencia.
- No apto para producción sin validación previa y sin una licencia clara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-base-32m-python
- Dataset asociado: https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (repositorio original de Andrej Karpathy): https://github.com/karpathy/nanoGPT
