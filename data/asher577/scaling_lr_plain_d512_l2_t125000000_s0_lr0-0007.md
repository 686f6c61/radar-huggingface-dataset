# asher577/scaling_lr_plain_d512_L2_t125000000_s0_lr0.0007

## Resumen

`scaling_lr_plain_d512_L2_t125000000_s0_lr0.0007` es un transformer de pesos dispersos (weight-sparse) de escala experimental, publicado por el usuario asher577 en Hugging Face. Segun la model card, sigue el procedimiento de entrenamiento descrito por Gao et al. (2025) y esta pensado como artefacto de investigacion sobre escalado de learning rate y esparsidad estructural, no como modelo de proposito general.

El modelo es muy pequeno: 2 capas, dimension de modelo 512, dimension de cabeza 16, vocabulario de 4096 tokens y longitud de contexto de 512. Se entreno sobre el dataset `jacobcd52/simplestories-tokenized` con el tokenizador `SimpleStories/SimpleStories-1.25M` durante 125 millones de tokens. La nomenclatura del identificador codifica los hiperparametros del run: d=512, L=2, t=125M tokens, seed 0 y learning rate 0.0007.

Su relevancia es acotada y estrictamente metodologica: sirve para reproducir o comparar estudios de esparsidad en pesos y activaciones (target L0 fraction de 0.01) en regimenes de baja escala. No dispone de pipeline declarado, no tiene descargas ni likes, el repositorio pesa 0.0 GB y la licencia no esta especificada, lo que limita cualquier uso fuera del analisis de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con esparsidad en pesos y activaciones |
| Parametros totales | no disponible (no declarado; estimable solo a partir de capas y dimension) |
| Parametros activos | no disponible (no es un MoE declarado) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles) |
| Licencia | no disponible |
| Formato de pesos | `pytorch_model.bin` (PyTorch state dict) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 2 capas con dimension de modelo 512 y dimension de cabeza 16, lo que implica 32 cabezas de atencion por capa. El vocabulario es de 4096 tokens y la ventana de contexto de 512. La caracteristica diferencial es la esparsidad: el modelo declara weight sparsity activada con una fraccion L0 objetivo de 0.01 (aproximadamente un 1 por ciento de pesos no nulos) y activation sparsity tambien activada, siguiendo el procedimiento de Gao et al. (2025).

El entrenamiento consumio 125 millones de tokens del dataset `jacobcd52/simplestories-tokenized`, tokenizado con `SimpleStories/SimpleStories-1.25M`. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o ajuste supervisado posterior, ni la composicion exacta del dataset mas alla de su origen en SimpleStories. El identificador del run sugiere un barrido de learning rate (lr 0.0007) con semilla 0, orientado a estudiar el escalado de la tasa de aprendizaje en funcion del tamano del modelo y de la esparsidad.

## Capacidades

- Generacion de texto a nivel de continuacion de historias cortas, limitada al dominio sintetico de SimpleStories.
- Razonamiento basico y modelado de secuencias cortas dentro de una ventana de 512 tokens.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles: el vocabulario de 4096 tokens y el corpus de entrenamiento apuntan a un unico dominio en ingles sintetico.
- No dispone de modo thinking, vision ni audio.
- No se declara soporte de plantillas de chat ni de tokens especiales de instruccion.

## Casos de uso

- Reproduccion de experimentos de esparsidad: el modelo sirve como punto de control para replicar el procedimiento de Gao et al. (2025) y medir el efecto de la fraccion L0 de 0.01 en un transformer de 2 capas.
- Estudio de escalado de learning rate: el identificador y el run de W&B permiten comparar curvas de perdida frente a otros runs del mismo barrido con distinto lr, tamano o semilla.
- Analisis de activaciones dispersas: al declarar activation sparsity, es util para instrumentar que neuronas se activan en cada capa con entradas de SimpleStories y validar metricas de esparsidad.
- Docencia y divulgacion: un modelo de 2 capas y contexto 512 es manejable para explicar mecanismos de atencion, esparsidad y tokenizacion en un aula o tutorial.
- Pruebas de infraestructura de carga: el formato `pytorch_model.bin` con clases propias del repositorio permite validar pipelines de carga de state dicts no estandar.
- Baseline negativo en evaluaciones: util como referencia de baja calidad para contrastar con modelos mayores en tareas de generacion de historias y demostrar el efecto de la escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano declarado (2 capas, d=512, vocab 4096) el modelo es del orden de decenas de millones de parametros como maximo, por lo que cabria en cualquier GPU consumer con pocos GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien CPU para inferencia de prueba.
- Cabe en GPU consumer: si, con margen amplio, aunque el dato exacto de parametros no esta declarado.
- Opciones de despliegue: al requerir la clase `SparseGPT` del repositorio del autor, no es compatible de forma directa con vLLM, llama.cpp, Ollama o TGI sin adaptacion; el uso previsto es via `torch.load` y el codigo del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| asher577/scaling_lr_plain_d512_L2_t125000000_s0_lr0.0007 | no disponible (2 capas, d=512) | 512 | no disponible | Hugging Face, 0 descargas | Transformer disperso experimental |
| Modelos de SimpleStories (familia SimpleStories-1.25M) | ~1.25M | no disponible | no disponible | Hugging Face | Mismo dominio y tokenizador, sin esparsidad declarada |
| GPT-2 small | 124M | 1024 | MIT | Amplia | Referencia generalista, no comparable en dominio |
| Pythia-70M | 70M | 2048 | Apache 2.0 | Amplia | Baseline de investigacion con contexto mayor |

La comparacion es imperfecta: el modelo de asher577 es un artefacto de un barrido de esparsidad, no un modelo de proposito general, y carece de licencia y de evaluaciones publicadas que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Modelo de investigacion a muy baja escala: 2 capas y 125M tokens de entrenamiento no producen capacidades generales utiles en produccion.
- Dominio restringido a SimpleStories, corpus sintetico de historias; el comportamiento fuera de ese dominio sera degenerado.
- Contexto de solo 512 tokens, insuficiente para la mayoria de casos de uso reales.
- Vocabulario de 4096 tokens, muy limitado, con cobertura lexica pobre y sin soporte multilingue.
- Riesgo alto de alucinacion y de generacion incoherente fuera de la distribucion de entrenamiento.
- Licencia no especificada: no hay autorizacion explicita para uso comercial ni para redistribucion; debe tratarse como no licenciado hasta consultar al autor.
- Requiere codigo propietario del repositorio (clase `SparseGPT`) para cargar los pesos, lo que complica la integracion en stacks estandar.
- No se declaran sesgos evaluados ni filtros de seguridad; no apto para aplicaciones orientadas a usuarios.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de que el checkpoint cargue o funcione correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t125000000_s0_lr0.0007
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/g1w30ors
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia metodologica: Gao et al. (2025), citado en la model card (enlace al paper no disponible)
