# asher577/scaling_lr_plain_d512_L2_t250000000_s0_lr0.0007

## Resumen

El modelo `scaling_lr_plain_d512_L2_t250000000_s0_lr0.0007`, publicado por el usuario asher577 en Hugging Face, es un transformer con dispersión de pesos (weight-sparse) entrenado siguiendo el procedimiento descrito por Gao et al. (2025). Se trata de un experimento de investigación a pequeña escala: 2 capas, dimensión de modelo 512, contexto de 512 tokens y un vocabulario de 4096 tokens, entrenado sobre 250 millones de tokens del dataset SimpleStories.

Su relevancia es fundamentalmente metodológica. El nombre del repositorio codifica las variables del experimento (dimensión, número de capas, tokens de entrenamiento, semilla y tasa de aprendizaje 0,0007), lo que sugiere que forma parte de un barrido de escalado sobre cómo la tasa de aprendizaje interactúa con la dispersión de pesos. El objetivo declarado es una fracción L0 objetivo de 0,01, es decir, retener aproximadamente el 1 % de los pesos activos, junto con dispersión de activaciones.

No es un modelo pensado para uso en producción ni para tareas generales: es una pieza de un estudio empírico sobre eficiencia y dispersión en transformers. No se ha publicado información sobre licencia, idiomas soportados ni pipeline de inferencia, y el repositorio tiene un tamaño de 0 GB con cero descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con dispersión de pesos (weight-sparse), según procedimiento de Gao et al. (2025) |
| Parámetros totales | no disponible (derivable de la configuración: 2 capas, d=512, vocab=4096; el autor no lo declara) |
| Parámetros activos | no disponible (el autor declara fracción L0 objetivo de 0,01) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el tokenizador es específico de SimpleStories) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`) y `config.json`; requiere la clase de modelo SparseGPT del repositorio del autor |

Otros datos declarados en la model card: dimensión de cabeza 16, vocabulario de 4096 tokens, dispersión de activaciones activada, dataset `jacobcd52/simplestories-tokenized`, tokenizador `SimpleStories/SimpleStories-1.25M` y 250 000 000 tokens de entrenamiento.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 2 capas con dimensión de modelo 512 y dimensión de cabeza 16, lo que implica 32 cabezas de atención por capa. La innovación central no está en el bloque transformer en sí, sino en el régimen de dispersión: el modelo se entrena con dispersión de pesos y de activaciones simultáneamente, con una fracción L0 objetivo de 0,01. Esto lo sitúa en la línea de investigación sobre redes dispersas entrenadas desde cero, en contraste con la poda post-entrenamiento.

El entrenamiento utiliza 250 millones de tokens del corpus SimpleStories, un dataset de historias sintéticas simples diseñado para experimentos controlados de escalado. El tokenizador asociado tiene un vocabulario de solo 4096 tokens, coherente con un corpus de dominio restringido. No se documenta en la información disponible si hubo fases de RLHF, DPO u otro ajuste posterior; dado el carácter del experimento, es improbable. La tasa de aprendizaje de 0,0007 y la semilla 0 aparecen codificadas en el nombre del modelo, lo que confirma que se trata de un punto concreto de un barrido experimental más amplio.

## Capacidades

- Generación de texto a nivel de continuación de historias simples, limitada al dominio y registro del corpus SimpleStories.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; el tokenizador de 4096 tokens está entrenado sobre un corpus concreto y no se declaran idiomas.
- No se documenta modo thinking, visión, audio ni ninguna capacidad multimodal.
- Capacidad experimental: sirve como artefacto reproducible para estudiar el efecto de la dispersión de pesos y activaciones en un transformer pequeño.

## Casos de uso

- Reproducción de experimentos de dispersión: el modelo sirve como punto de referencia para validar el procedimiento de Gao et al. (2025) en configuraciones pequeñas, comparando la fracción L0 alcanzada frente a la objetivo de 0,01.
- Estudio de escalado de la tasa de aprendizaje: al estar la tasa 0,0007 codificada en el nombre, permite emparejarlo con otras ejecuciones del mismo barrido para analizar curvas de pérdida frente a learning rate.
- Investigación sobre eficiencia de inferencia: un modelo con dispersión de activaciones permite medir el ahorro real de cómputo en hardware que explote dicha dispersión, aunque a esta escala los resultados son indicativos.
- Docencia y divulgación: por su tamaño reducido y su configuración explícita, es útil para explicar conceptos de poda, dispersión y barridos de hiperparámetros con un ejemplo tangible.
- Generación de texto controlada en dominio sintético: puede producir continuaciones de historias simples para pruebas de pipelines de generación, siempre que se acepte su calidad limitada.
- Base para experimentos de destilación o comparación: sirve como modelo pequeño de referencia frente a variantes densas del mismo barrido para estudiar el impacto de la dispersión en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a una ejecución de Weights & Biases (`asher577/scd_scaling`, run `1c2gorrb`) que presumiblemente contiene curvas de entrenamiento, pero no se proporcionan métricas de evaluación en la información consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2 capas, d=512 y vocabulario de 4096, el número de parámetros es del orden de decenas de millones, por lo que la inferencia cabría holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para entrenamiento o reproducción del barrido, una GPU de gama media basta.
- Cabe en GPU consumer: sí, con amplio margen, aunque el autor no publica estimaciones formales.
- Opciones de despliegue: el repositorio solo proporciona `pytorch_model.bin` y `config.json`, y la carga requiere la clase de modelo SparseGPT del repositorio del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la ausencia de formato GGUF y de pipeline declarado hace improbable un despliegue directo en estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia experimental (transformers dispersos entrenados desde cero sobre SimpleStories) ni se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación a muy pequeña escala: 2 capas, contexto de 512 tokens y vocabulario de 4096; su calidad de generación será muy limitada y no es apto para tareas reales.
- Dominio restringido: entrenado exclusivamente sobre SimpleStories, un corpus de historias sintéticas; el comportamiento fuera de ese dominio es impredecible.
- Riesgo de alucinación: alto en cualquier uso fuera de la continuación de texto simple, dado el tamaño y los datos.
- Licencia no declarada: no se especifican términos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Idiomas no declarados: no hay garantía de soporte multilingüe y el tokenizador de 4096 tokens probablemente fragmenta de forma ineficiente texto fuera del dominio de entrenamiento.
- Dependencia de código externo: la carga requiere la clase SparseGPT del repositorio del autor, lo que añade fricción de reproducibilidad y riesgo de incompatibilidad con versiones futuras de PyTorch.
- Sin benchmarks publicados: no es posible evaluar su calidad de forma objetiva con los datos disponibles.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t250000000_s0_lr0.0007
- Ejecución de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/1c2gorrb
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia del procedimiento: Gao et al. (2025), citado en la model card; no se proporciona enlace directo en la información disponible.
