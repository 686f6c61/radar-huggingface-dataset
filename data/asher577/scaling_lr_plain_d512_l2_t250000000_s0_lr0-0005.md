# asher577/scaling_lr_plain_d512_L2_t250000000_s0_lr0.0005

## Resumen

`scaling_lr_plain_d512_L2_t250000000_s0_lr0.0005` es un checkpoint de investigación publicado por el usuario asher577 en Hugging Face. No se trata de un modelo de lenguaje destinado a uso general, sino de una pieza dentro de un barrido experimental sobre entrenamiento de transformers con dispersión de pesos (weight sparsity), siguiendo el procedimiento descrito por Gao et al. (2025). El nombre codifica los hiperparámetros del experimento: dimensión 512, 2 capas, 250 millones de tokens de entrenamiento, semilla 0 y tasa de aprendizaje 0.0005.

El modelo es extremadamente pequeño: 2 capas, dimensión de modelo 512, dimensión de cabeza 16 y un vocabulario de solo 4096 tokens. Está entrenado sobre el dataset sintético SimpleStories, diseñado para experimentos controlados de interpretabilidad y escalado, no para tareas del mundo real. Su contexto máximo es de 512 tokens.

Su relevancia es puramente metodológica: sirve para estudiar cómo interactúan la tasa de aprendizaje, la dispersión de pesos (objetivo L0 del 1 %) y la dispersión de activaciones en modelos de escala reducida. No es un modelo desplegable en producción ni compite con modelos de lenguaje convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dispersión de pesos y de activaciones (procedimiento de Gao et al., 2025) |
| Parametros totales | no disponible (2 capas, dimensión 512, vocabulario 4096; el recuento exacto no se publica) |
| Parametros activos | no disponible (no es MoE; la dispersión es a nivel de pesos, no de expertos) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, dataset sintético en inglés) |
| Licencia | no disponible |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 2 capas con dimensión de modelo 512 y dimensión de cabeza 16, entrenado con el procedimiento de dispersión de pesos de Gao et al. (2025). El checkpoint declara dispersión de pesos activa con una fracción L0 objetivo de 0.01 (es decir, aproximadamente el 1 % de los pesos activos) y dispersión de activaciones. El vocabulario es de 4096 tokens, coherente con el tokenizador SimpleStories-1.25M.

El entrenamiento se realizó sobre `jacobcd52/simplestories-tokenized`, un corpus sintético de historias generadas, con un total de 250 millones de tokens procesados. El identificador del run incluye la tasa de aprendizaje (0.0005) y la semilla (0), lo que confirma que forma parte de un barrido sistemático de hiperparámetros. No se documenta en la model card el uso de RLHF, DPO ni ninguna fase de alineación; tampoco se detalla la composición exacta del dataset más allá de su origen. No hay innovaciones de inferencia (decodificación especulativa, atención lineal, etc.) declaradas.

## Capacidades

- Generación de texto a nivel de investigación sobre dominios sintéticos de historias simples (SimpleStories).
- Modelado de lenguaje de siguiente token con vocabulario reducido (4096 tokens).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es sintético y en inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- Su función real es servir como sujeto de experimentos de dispersión y escalado de tasa de aprendizaje.

## Casos de uso

- Investigación sobre dispersión de pesos: reproducir o comparar el efecto de una fracción L0 del 1 % sobre la calidad del modelado en un transformer de 2 capas, usando este checkpoint como punto de referencia del barrido.
- Estudios de escalado de tasa de aprendizaje: el nombre del checkpoint fija lr=0.0005 y semilla 0, lo que permite emparejarlo con otras ejecuciones del mismo barrido para aislar el efecto de la tasa de aprendizaje.
- Experimentos de interpretabilidad: el dataset SimpleStories está pensado para analizar circuitos y comportamientos en modelos pequeños, y este checkpoint encaja en ese tipo de análisis.
- Validación de pipelines de entrenamiento: por su tamaño mínimo, sirve para comprobar que un flujo de carga de state dicts, tokenización y evaluación funciona antes de escalar a modelos mayores.
- Docencia y divulgación: ilustra de forma concreta qué es un transformer con dispersión de pesos y activaciones en un entorno controlado y de bajo coste computacional.
- Reproducción de resultados académicos: permite verificar hallazgos de Gao et al. (2025) en la configuración exacta d512/L2 con 250 millones de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2 capas y dimensión 512 el modelo cabe holgadamente en cualquier GPU consumer, aunque el recuento exacto de parámetros no se publica.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para entrenamiento o barridos, una RTX 4090 o una A100 aceleran la iteración, pero no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo moderno, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, ya que requiere la clase de modelo SparseGPT del repositorio del autor para cargar el state dict. El uso previsto es mediante PyTorch y `torch.load`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scaling_lr_plain_d512_L2_t250000000_s0_lr0.0005 | no disponible (2 capas, d=512) | 512 | no disponible | Hugging Face, 0 descargas | Checkpoint de investigación con dispersión de pesos |
| Otros checkpoints del mismo barrido (asher577) | similares | 512 | no disponible | Hugging Face | Variaciones de lr y semilla; comparables directamente |
| Modelos de la familia SimpleStories | variables (hasta ~1.25M tokens de vocabulario y escalas pequeñas) | variable | no disponible | Hugging Face | Entrenados sobre el mismo corpus sintético |

No se dispone de información suficiente para comparar con modelos de propósito general de tamaño similar, ya que este checkpoint no está pensado para tareas estándar.

## Limitaciones y advertencias

- No es un modelo de propósito general: su vocabulario de 4096 tokens y su entrenamiento sobre historias sintéticas lo hacen inadecuado para tareas reales.
- Riesgo de alucinación y de generación incoherente fuera del dominio de SimpleStories; no se ha evaluado su calidad.
- Contexto máximo de solo 512 tokens, insuficiente para la mayoría de aplicaciones prácticas.
- Idiomas: no hay evidencia de soporte multilingüe; el corpus es sintético en inglés.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Requiere código específico del repositorio del autor (clase SparseGPT) para cargar los pesos; no es plug-and-play con librerías estándar.
- Sin datos de benchmarks, no es posible afirmar nada sobre su calidad relativa frente a otros checkpoints.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t250000000_s0_lr0.0005
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/ech89fm6
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
