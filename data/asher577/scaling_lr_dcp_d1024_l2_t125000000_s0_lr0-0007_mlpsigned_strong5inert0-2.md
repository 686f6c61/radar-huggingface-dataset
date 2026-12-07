# asher577/scaling_lr_dcp_d1024_L2_t125000000_s0_lr0.0007_mlpsigned_strong5inert0.2

## Resumen

Este repositorio contiene un transformer disperso en pesos (weight-sparse transformer) de caracter experimental, entrenado por el usuario asher577 siguiendo el procedimiento descrito por Gao et al. (2025). No se trata de un modelo de proposito general ni de un asistente conversacional, sino de un artefacto de investigacion disenado para estudiar el escalado de la tasa de aprendizaje en regimenes de dispersidad estructural. El modelo consta de solo 2 capas, una dimension de modelo de 1024 y una longitud de contexto de 512 tokens, con un vocabulario reducido de 4096 entradas.

El entrenamiento se realizo sobre el dataset jacobcd52/simplestories-tokenized con el tokenizador SimpleStories-1.25M, acumulando 125 millones de tokens. La nomenclatura del repositorio codifica los hiperparametros del experimento: dimension 1024, 2 capas, 125M tokens, semilla 0, tasa de aprendizaje 0.0007, y variantes de configuracion de dispersidad en las MLP (mlpsigned, strong5, inert0.2). El objetivo declarado es la investigacion sobre dispersidad en pesos y activaciones, no el despliegue en produccion.

Su relevancia es acotada: sirve como evidencia reproducible de un estudio de escalado de learning rate bajo restricciones de dispersidad (target L0 fraction de 0.01), y su interes radica en la metodologia y los resultados del entrenamiento, no en capacidades funcionales. Con 0 descargas y 0 likes en el momento de la consulta, y sin pipeline declarado, debe tratarse como un checkpoint de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dispersidad en pesos y activaciones (weight-sparse, activation-sparse) |
| Parametros totales | no disponible (no declarado; estimable a partir de d=1024, 2 capas, vocab 4096) |
| Parametros activos | no disponible (no es MoE; la dispersidad es estructural en pesos, no de expertos) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dataset SimpleStories, presumiblemente ingles; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.bin (PyTorch state_dict) + config.json |
| Capas | 2 |
| Dimension del modelo | 1024 |
| Dimension de cabeza | 16 |
| Tamano de vocabulario | 4096 |
| Dispersidad en pesos | Si (target L0 fraction 0.01) |
| Dispersidad en activaciones | Si |
| Tokens de entrenamiento | 125.000.000 |
| Dataset | jacobcd52/simplestories-tokenized |
| Tokenizador | SimpleStories/SimpleStories-1.25M |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 2 capas con dimension de modelo 1024 y dimension de cabeza 16, lo que implica 64 cabezas de atencion por capa. El modelo incorpora dispersidad tanto en los pesos como en las activaciones, con una fraccion L0 objetivo de 0.01 (es decir, aproximadamente el 1% de los pesos activos). El procedimiento de entrenamiento sigue la metodologia de Gao et al. (2025), orientada a estudiar como se comporta el escalado de la tasa de aprendizaje cuando se imponen restricciones de dispersidad estructural.

El entrenamiento utilizo 125 millones de tokens del dataset SimpleStories tokenizado, un corpus de historias cortas sinteticas de baja complejidad linguistica, con un vocabulario de solo 4096 tokens. La tasa de aprendizaje empleada fue 0.0007 con semilla 0. La nomenclatura del repositorio sugiere variantes en la configuracion de las capas MLP (mlpsigned, strong5, inert0.2), probablemente relacionadas con el esquema de enmascaramiento o inicializacion de la dispersidad. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion; es un modelo de preentrenamiento puro sobre un corpus limitado.

## Capacidades

- Generacion de texto a nivel de continuacion de historias cortas, limitada al dominio y vocabulario del dataset SimpleStories.
- Modelado de lenguaje autoregresivo basico con contexto de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el vocabulario de 4096 tokens y el corpus sugieren un unico idioma (presumiblemente ingles).
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Su valor funcional es el de un banco de pruebas para estudiar dispersidad y escalado de learning rate, no el de un modelo de uso general.

## Casos de uso

- Investigacion sobre dispersidad en pesos: el modelo sirve para reproducir y analizar el efecto de una fraccion L0 de 0.01 sobre la calidad del modelado, comparando con variantes densas del mismo tamano.
- Estudio de escalado de la tasa de aprendizaje: la codificacion lr0.0007 en el nombre permite trazar barridos de learning rate bajo regimenes dispersos y correlacionar con curvas de perdida (el run de W&B esta enlazado).
- Experimentos de eficiencia computacional: al tener solo 2 capas y pesos dispersos, es util para medir el ahorro real de kernels dispersos frente a densos en GPUs pequenas.
- Docencia y divulgacion: ejemplo minimo y reproducible de un transformer disperso entrenado de principio a fin con un pipeline simple (state_dict + config.json).
- Base para ablaciones controladas: punto de partida para variar el target L0, la inicializacion de las MLP (mlpsigned, strong5, inert0.2) y la semilla sin reentrenar desde cero.
- Validacion de metodologias de pruning: permite contrastar tecnicas de poda post-entrenamiento contra dispersidad nativa durante el entrenamiento sobre un corpus pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (perplejidad, MMLU, HumanEval, GSM8K ni similares); solo se enlaza el run de W&B del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 2 capas, d=1024 y vocab 4096, el checkpoint en fp32 ocupa del orden de 0.3 GB (tamano del repositorio), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: al ser un state_dict de PyTorch con una clase de modelo personalizada (SparseGPT segun la model card), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI. Requiere cargar el codigo del repositorio y ejecutar `torch.load` sobre pytorch_model.bin.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (transformers dispersos de 2 capas entrenados sobre SimpleStories con fines de investigacion). Cualquier comparacion con modelos de proposito general (Llama, Qwen, Mistral) seria metodologicamente invalida por diferencias de tamano, datos y objetivo.

## Limitaciones y advertencias

- Modelo de investigacion con 2 capas y 125M tokens: su capacidad de generar texto coherente fuera del dominio SimpleStories es muy limitada.
- Contexto de solo 512 tokens, insuficiente para practicamente cualquier caso de uso en produccion.
- Vocabulario de 4096 tokens: cobertura lexica muy reducida, con alta fragmentacion en palabras poco frecuentes.
- Riesgo elevado de alucinacion y de degradacion gramatical fuera de las historias cortas sinteticas.
- Licencia no declarada: no se puede asumir permiso de uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Idiomas soportados no declarados; probablemente solo ingles y con registro muy acotado.
- Requiere codigo personalizado (clase SparseGPT) para cargar los pesos; no es plug-and-play con frameworks de inferencia estandar.
- Sesgos desconocidos: el corpus SimpleStories es sintetico y de baja diversidad, por lo que el modelo hereda sus patrones sin que se hayan documentado evaluaciones de sesgo.
- Sin garantias de soporte ni mantenimiento: 0 descargas, 0 likes y sin pipeline declarado en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d1024_L2_t125000000_s0_lr0.0007_mlpsigned_strong5inert0.2
- Run de entrenamiento en W&B: https://wandb.ai/asher577/scd_scaling/runs/72dx8wka
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia metodologica: Gao et al. (2025), citado en la model card (sin enlace directo disponible)
