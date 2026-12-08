# asher577/scaling_lr_dcp_d512_L2_t125000000_s0_lr0.0005_mlpsigned_strong5inert0.2

## Resumen

`scaling_lr_dcp_d512_L2_t125000000_s0_lr0.0005_mlpsigned_strong5inert0.2` es un transformer de pesos dispersos (weight-sparse) de pequeno tamano entrenado por el usuario asher577 siguiendo el procedimiento descrito por Gao et al. (2025). No es un modelo de proposito general ni un asistente conversacional: se trata de un artefacto de investigacion disenado para estudiar como la dispersion estructural en los pesos y en las activaciones afecta al entrenamiento y al rendimiento de modelos transformer a distintas escalas de learning rate.

El modelo consta de 2 capas, una dimension de modelo de 512, una longitud de contexto de 512 tokens, dimension de cabeza de 16 y un vocabulario de 4096 tokens. Se entreno sobre 125 millones de tokens del dataset SimpleStories (jacobcd52/simplestories-tokenized) con el tokenizador SimpleStories-1.25M, un corpus de historias sinteticas simples pensado para experimentos controlados de escalado.

Su relevancia es exclusivamente experimental: permite reproducir y analizar el efecto de la dispersion de pesos (objetivo L0 del 0,01) y de activaciones sobre un modelo diminuto, con un run de Weights & Biases publico. No debe evaluarse como un modelo de produccion, sino como una pieza dentro de un estudio de escalado de learning rate y regularizacion de dispersion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer weight-sparse (procedimiento de Gao et al., 2025) |
| Parametros totales | no disponible (2 capas, d_model=512, vocab=4096; no se publica el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.bin (PyTorch state_dict) + config.json |

## Arquitectura y entrenamiento

Se trata de un transformer de 2 capas con dimension de modelo 512, dimension de cabeza 16 (lo que implica 32 cabezas de atencion) y vocabulario de 4096 tokens. La caracteristica definitoria es la doble dispersion: dispersion en los pesos (weight sparsity activada, con una fraccion L0 objetivo de 0,01, es decir, aproximadamente el 1 % de los pesos no nulos) y dispersion en las activaciones. El nombre del checkpoint codifica hiperparametros del experimento: `d512` (dimension), `L2` (capas), `t125000000` (tokens de entrenamiento), `lr0.0005` (learning rate), y sufijos `mlpsigned_strong5inert0.2` que probablemente describen la configuracion de la mascara o regularizacion de dispersion en las capas MLP.

El entrenamiento se realizo sobre 125 millones de tokens del dataset SimpleStories tokenizado con el tokenizador SimpleStories-1.25M, un corpus de historias sinteticas de estructura controlada. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion; es un modelo de preentrenamiento puro. El run de entrenamiento esta registrado en Weights & Biases (scd_scaling/sc80m43l), lo que permite inspeccionar curvas de perdida y configuracion exacta, aunque esos datos no se recogen en la ficha.

## Capacidades

- Generacion de texto a nivel de continuacion de historias sinteticas simples, limitada al dominio de SimpleStories.
- Modelado de lenguaje autoregresivo basico con contexto de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el corpus de entrenamiento es sintetico y en ingles.
- No dispone de modo thinking, vision ni audio.
- Su interes reside en ser un banco de pruebas para estudiar dispersion de pesos y activaciones, no en sus capacidades funcionales.

## Casos de uso

- Investigacion sobre dispersion de pesos: el modelo sirve para reproducir el procedimiento de Gao et al. (2025) y medir el impacto de una fraccion L0 de 0,01 en la calidad del modelado, comparando con variantes densas del mismo tamano.
- Estudio de escalado de learning rate: el nombre del checkpoint incluye `lr0.0005` y forma parte de una familia de runs (`scd_scaling`), por lo que se usa para trazar curvas de perdida frente a learning rate en modelos pequenos.
- Analisis de dispersion de activaciones: al tener activation sparsity activada, permite instrumentar que neuronas se activan y como afecta al flujo de informacion en solo 2 capas.
- Reproducibilidad de experimentos academicos: con el run de W&B publico y el state_dict en PyTorch, un investigador puede reentrenar o inspeccionar el checkpoint para validar resultados.
- Docencia y formacion: modelo diminuto (repo de 0,1 GB) adecuado para explicar mecanismos de atencion, tokenizacion y regularizacion de dispersion en un entorno de recursos limitados.
- Pruebas de infraestructura de evaluacion: sirve como modelo de humo para validar pipelines de carga de state_dict, logging en W&B y evaluacion de perplejidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano del repo (0,1 GB) y la arquitectura de 2 capas con d_model 512.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: al requerir la clase `SparseGPT` del repositorio del autor y cargarse via `torch.load` sobre `pytorch_model.bin`, no es compatible de forma directa con vLLM, llama.cpp, Ollama ni TGI sin adaptacion. El uso previsto es scripts de PyTorch.
- Latencia y throughput: no disponibles; por el tamano, la latencia seria de milisegundos en GPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scaling_lr_dcp_d512_L2 (este) | 2 capas, d_model 512, vocab 4096 | 512 | no disponible | Hugging Face, PyTorch |
| Modelos densos de referencia tipo GPT-2 small | ~124M | 1024 | MIT (segun variante) | Amplia, formatos multiples |
| Variantes SimpleStories de referencia | ~1M-10M | variable | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables para este checkpoint, por lo que la comparativa se limita a dimensiones estructurales. No disponible para benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion.
- Vocabulario de solo 4096 tokens y contexto de 512, muy limitados frente a modelos actuales.
- Entrenado unicamente sobre SimpleStories, un corpus sintetico; el riesgo de alucinacion y de generar texto incoherente fuera de ese dominio es alto.
- Sesgos conocidos: no documentados, pero heredados del corpus sintetico de entrenamiento.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Requiere la clase `SparseGPT` del repositorio del autor para cargar el state_dict, lo que anade friccion de integracion.
- Sin soporte documentado de tool calling, agentes ni multilinguismo.
- La dispersion de pesos con L0 objetivo de 0,01 puede degradar la calidad respecto a una variante densa equivalente; no se publican metricas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d512_L2_t125000000_s0_lr0.0005_mlpsigned_strong5inert0.2
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/sc80m43l
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
