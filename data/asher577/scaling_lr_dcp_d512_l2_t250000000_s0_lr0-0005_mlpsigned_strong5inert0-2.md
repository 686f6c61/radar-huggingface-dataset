# asher577/scaling_lr_dcp_d512_L2_t250000000_s0_lr0.0005_mlpsigned_strong5inert0.2

## Resumen

El modelo `scaling_lr_dcp_d512_L2_t250000000_s0_lr0.0005_mlpsigned_strong5inert0.2` es un transformer disperso en pesos (weight-sparse) de pequeno tamano entrenado por el usuario asher577 siguiendo el procedimiento descrito por Gao et al. (2025). Se trata de un artefacto de investigacion centrado en el estudio del escalado de la tasa de aprendizaje en regimenes de dispersidad estructural, no de un modelo de proposito general. Su nombre codifica los hiperparametros del experimento: dimension de modelo 512, 2 capas, 250 millones de tokens de entrenamiento, semilla 0, learning rate 0,0005 y una configuracion de dispersidad en las capas MLP con inercia 0,2.

Arquitectonicamente es un transformer convencional de solo 2 capas y dimension 512, con 16 dimensiones por cabeza de atencion, un vocabulario de 4096 tokens y una longitud de contexto de 512. La innovacion no reside en la arquitectura sino en el entrenamiento: aplica dispersidad en los pesos con un objetivo de fraccion L0 de 0,01 (es decir, aproximadamente el 1 % de los pesos activos) y dispersidad en las activaciones. El modelo se entrena sobre el dataset SimpleStories tokenizado, un corpus sintetico de historias cortas.

Su relevancia es exclusivamente para investigadores que estudien tecnicas de compresion, poda y dispersidad en transformers pequenos. No esta pensado para uso en produccion, no dispone de model card completa en cuanto a licencia o idiomas, y su utilidad practica fuera del contexto del experimento de escalado es nula. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (weight-sparse), 2 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE; dispersidad en pesos con L0 objetivo 0,01) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.bin (PyTorch state dict) + config.json |
| Dimension del modelo | 512 |
| Dimension de cabeza | 16 |
| Tamano de vocabulario | 4096 |
| Capas | 2 |
| Dispersidad en pesos | Si, fraccion L0 objetivo 0,01 |
| Dispersidad en activaciones | Si |
| Tokens de entrenamiento | 250.000.000 |
| Dataset | jacobcd52/simplestories-tokenized |
| Tokenizer | SimpleStories/SimpleStories-1.25M |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer estandar con 2 capas, dimension de modelo 512 y 16 dimensiones por cabeza de atencion, sobre un vocabulario de 4096 tokens y una ventana de contexto de 512. La particularidad es la aplicacion de dispersidad en los pesos con un objetivo de fraccion L0 de 0,01, lo que implica que solo alrededor del 1 % de los pesos de las capas MLP permanecen activos. El nombre del modelo indica una configuracion `mlpsigned` con `strong5` e `inert0.2`, parametros del procedimiento de Gao et al. (2025) que no se detallan en la model card. Tambien se aplica dispersidad en las activaciones.

El entrenamiento utiliza 250 millones de tokens del dataset SimpleStories tokenizado con el tokenizer SimpleStories-1.25M, un corpus sintetico de historias cortas generado para experimentos controlados de investigacion. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineamiento. El procedimiento de entrenamiento sigue la metodologia de Gao et al. (2025), orientada a estudiar como escalan las tasas de aprendizaje y otras hiperparametros en regimenes de alta dispersidad. El run de entrenamiento esta registrado en Weights & Biases.

## Capacidades

- Generacion de texto limitada al dominio del corpus SimpleStories (historias cortas sinteticas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el corpus de entrenamiento es sintetico y de dominio restringido.
- No dispone de modo thinking, vision ni audio.
- Su proposito es servir como artefacto de investigacion para estudiar dispersidad y escalado de learning rate, no como modelo generativo de uso general.

## Casos de uso

- Investigacion sobre dispersidad en transformers: el modelo permite reproducir y analizar el efecto de una fraccion L0 de 0,01 en un transformer de 2 capas, comparando con variantes del mismo experimento (el nombre codifica semilla, learning rate y configuracion de MLP).
- Estudio del escalado de la tasa de aprendizaje: sirve para analizar como se comporta un learning rate de 0,0005 en regimenes de alta dispersidad durante 250 millones de tokens.
- Experimentos de poda y compresion: al ser un modelo pequeno con pesos dispersos, es util como caso de prueba para tecnicas de poda, cuantizacion o comparacion de eficiencia entre arquitecturas densas y dispersas.
- Reproducibilidad de resultados academicos: el enlace al run de W&B y los hiperparametros codificados en el nombre permiten replicar el experimento de Gao et al. (2025) en un entorno controlado.
- Docencia e investigacion en mecanismos de atencion: con solo 2 capas y contexto de 512, es manejable para analizar mapas de atencion y activaciones en un entorno de laboratorio.
- Baseline para experimentos de scaling laws: al estar entrenado sobre un dataset sintetico fijo y con un numero de tokens conocido, puede emplearse como punto de referencia en estudios de leyes de escalado a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pero al tratarse de un modelo de 2 capas y dimension 512 con pesos dispersos, el repositorio ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). No requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La model card solo proporciona carga mediante `torch.load` y requiere la clase `SparseGPT` del repositorio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers dispersos de 2 capas entrenados sobre SimpleStories con el procedimiento de Gao et al. 2025). Las variantes del mismo autor con otros hiperparametros (distintas semillas, learning rates o configuraciones de MLP) serian los unicos terminos de comparacion directos, pero no se dispone de sus datos.

## Limitaciones y advertencias

- Modelo de investigacion sin model card completa: no se declara licencia, idiomas ni pipeline, lo que impide evaluar su uso comercial.
- Entrenado exclusivamente sobre SimpleStories, un corpus sintetico de historias cortas; su capacidad de generalizacion fuera de ese dominio es practicamente nula.
- Contexto muy limitado (512 tokens) y vocabulario de solo 4096 tokens, insuficiente para tareas reales de generacion o comprension.
- Riesgo elevado de alucinacion y de generar texto incoherente fuera del dominio de entrenamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos sinteticos no refleja la diversidad linguistica real.
- La carga requiere la clase `SparseGPT` del repositorio del autor; no es compatible directamente con `transformers` ni con herramientas estandar de inferencia.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de su calidad ni de su correcto funcionamiento.
- No apto para produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion practica real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d512_L2_t250000000_s0_lr0.0005_mlpsigned_strong5inert0.2
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/jgxt97rs
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizer: https://huggingface.co/SimpleStories/SimpleStories-1.25M
