# asher577/scaling_lr_plain_d512_L2_t125000000_s0_lr0.0005

## Resumen

`scaling_lr_plain_d512_L2_t125000000_s0_lr0.0005` es un modelo de investigación publicado por el usuario asher577 en Hugging Face. Se trata de un transformer con pesos dispersos (weight-sparse) entrenado siguiendo el procedimiento descrito por Gao et al. (2025), con el objetivo de estudiar el efecto de distintas tasas de aprendizaje sobre la dispersión de pesos a lo largo de un entrenamiento a escala controlada. No es un modelo de propósito general ni está pensado para uso en producción.

El modelo es deliberadamente pequeño: 2 capas, dimensión de modelo 512, dimensión de cabeza 16, vocabulario de 4096 tokens y una longitud de contexto de 512 tokens. Fue entrenado sobre 125 millones de tokens del dataset SimpleStories, un corpus sintético de historias cortas diseñado para experimentos de interpretabilidad y escalado. El nombre del repositorio codifica los hiperparámetros del experimento: dimensión 512, 2 capas, 125M tokens, semilla 0 y tasa de aprendizaje 0.0005.

Su relevancia es exclusivamente académica: sirve como punto de datos dentro de un barrido de tasas de aprendizaje sobre dispersión de pesos, útil para investigadores que estudien técnicas de sparse training, poda estructurada o regularización implícita. No dispone de model card orientada a uso, licencia declarada ni pipeline definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dispersión de pesos (weight-sparse) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`, state_dict) |

Datos adicionales de configuracion: 2 capas, dimensión de modelo 512, dimensión de cabeza 16, vocabulario de 4096 tokens, dispersión de pesos activada con fracción L0 objetivo de 0.01, dispersión de activaciones activada.

## Arquitectura y entrenamiento

La arquitectura es un transformer estándar de 2 capas y dimensión 512, modificado para incorporar dispersión de pesos según el procedimiento de Gao et al. (2025). La fracción L0 objetivo es 0.01, lo que implica que solo aproximadamente el 1 % de los pesos por capa permanecen activos durante el entrenamiento. El modelo también activa dispersión en las activaciones. No se especifica el mecanismo exacto de enmascaramiento ni la estrategia de annealing de la máscara, más allá de la referencia al paper.

El entrenamiento se realizó sobre 125 millones de tokens del dataset `jacobcd52/simplestories-tokenized`, tokenizado con `SimpleStories/SimpleStories-1.25M` (vocabulario de 4096 tokens). La tasa de aprendizaje fue de 0.0005, con semilla 0, y los detalles completos del run están registrados en Weights & Biases. No se menciona uso de RLHF, DPO ni fases de ajuste fino; se trata de un preentrenamiento puro de un modelo de lenguaje pequeño sobre un corpus sintético.

## Capacidades

- Generación de texto a nivel de continuación de historias cortas, limitada al dominio de SimpleStories.
- Modelado de lenguaje autorregresivo con contexto de 512 tokens.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no documentada; el corpus de entrenamiento es en inglés sintético.
- No dispone de modo thinking, visión ni audio.
- Su interés principal es como objeto de estudio de dispersión de pesos, no como modelo funcional.

## Casos de uso

- Investigación en sparse training: reproducir o comparar el efecto de la tasa de aprendizaje 0.0005 sobre la fracción L0 alcanzada en un transformer de 2 capas, usando este checkpoint como referencia frente a otros runs del mismo barrido.
- Estudio de escalado de tasas de aprendizaje: el nombre del repositorio indica que forma parte de una serie (`scaling_lr_...`), por lo que sirve para trazar curvas de pérdida frente a learning rate en condiciones controladas.
- Análisis de dispersión de activaciones: al tener activaciones dispersas además de pesos dispersos, permite medir el solapamiento entre máscaras de pesos y patrones de activación en un modelo de juguete.
- Docencia y experimentación con transformers pequeños: sus 2 capas y vocabulario de 4096 tokens permiten entrenar y evaluar variantes en hardware muy modesto, útil en cursos de interpretabilidad.
- Validación de pipelines de extracción de máscaras: útil para comprobar que las herramientas de análisis de sparse models (lectura de state_dict, reconstrucción de máscaras) funcionan correctamente antes de aplicarlas a modelos mayores.
- Reproducción de resultados de Gao et al. (2025): punto de comparación para verificar que la implementación propia del procedimiento de dispersión converge a métricas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (perplejidad, MMLU, HumanEval, GSM8K ni otras), y el run de W&B referenciado es el único artefacto de seguimiento indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero dado el tamaño (2 capas, dimensión 512, vocabulario 4096) el checkpoint cabe holgadamente en cualquier GPU consumer; el repositorio ocupa 0.0 GB según Hugging Face.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales.
- Opciones de despliegue: el modelo se distribuye como `pytorch_model.bin` y requiere la clase `SparseGPT` del repositorio del autor, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa. La carga se realiza con `torch.load` y `hf_hub_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scaling_lr_plain_d512_L2_t125000000_s0_lr0.0005 | no disponible (2 capas, d=512) | 512 | no disponible | Hugging Face, pesos PyTorch |
| Otros runs del barrido `scaling_lr_*` de asher577 | misma arquitectura, distinta LR/semilla | 512 | no disponible | Hugging Face |
| Modelos de SimpleStories (p. ej. variantes del corpus) | del orden de millones | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación más directa es con los demás checkpoints del mismo barrido de tasas de aprendizaje publicado por el mismo autor, que comparten arquitectura y dataset y difieren en hiperparámetros.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción.
- Dominio restringido: entrenado únicamente sobre SimpleStories, un corpus sintético de historias; generalizará mal fuera de ese registro.
- Contexto muy corto (512 tokens), insuficiente para la mayoría de aplicaciones reales.
- Vocabulario minúsculo (4096 tokens), lo que limita la cobertura léxica.
- Riesgo elevado de alucinación y de texto incoherente fuera del dominio de entrenamiento.
- Licencia no declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Requiere código específico del autor (clase `SparseGPT`) para cargar los pesos; no es plug-and-play con librerías estándar.
- No se han documentado sesgos, pero al entrenarse sobre datos sintéticos en inglés puede reflejar las limitaciones del generador del corpus.
- Sin pipeline declarado ni idiomas especificados en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t125000000_s0_lr0.0005
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/unjcfls7
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizer: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Paper de referencia (Gao et al., 2025): no disponible en la informacion proporcionada.
