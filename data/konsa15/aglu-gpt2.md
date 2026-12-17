# konsa15/aglu-gpt2

## Resumen

aglu-gpt2 es un conjunto de checkpoints de GPT-2 publicados por el usuario de Hugging Face konsa15 como material suplementario del articulo de IEEE TPAMI "Adaptive Parametric Activation: Unifying and Generalising Activation Functions Across Tasks". El repositorio recoge los modelos finales (paso 19.072, semilla 0) de cuatro tamanos de GPT-2 (small, medium, large y xl) entrenados sobre aproximadamente 10.000 millones de tokens de FineWeb-Edu, comparando la activacion GELU de linea base con la Adaptive Generalised Linear Unit (AGLU) en todas las capas MLP.

El objetivo no es ofrecer un modelo listo para produccion, sino permitir la reproducibilidad del estudio experimental: cada tamano dispone de una variante con AGLU y otra con GELU, de modo que investigadores puedan verificar las diferencias de rendimiento atribuidas a la funcion de activacion. La relevancia actual es metodologica, ya que sirve como referencia publica para evaluar el impacto de sustituir GELU por una activacion parametrica adaptativa en arquitecturas transformer estandar.

El repositorio ocupa 22,5 GB, no tiene descargas ni likes registrados, y los pesos se distribuyen como ficheros `.pt` de PyTorch (state dict completo con configuracion incluida), no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) con activacion AGLU en capas MLP |
| Parametros totales | 124M (small), 350M (medium), 774M (large), 1558M (xl) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (GPT-2 estandar: 1024 tokens) |
| Tipos de cuantizacion | no disponible (solo checkpoints en punto flotante `.pt`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (dict con `model`, `config`, `step`, `val_loss`) |

## Arquitectura y entrenamiento

Se trata de GPT-2 en sus cuatro configuraciones clasicas (124M, 350M, 774M y 1558M parametros), con la particularidad de que la funcion de activacion GELU de las capas MLP se sustituye por AGLU (Adaptive Generalised Linear Unit), una activacion parametrica adaptativa propuesta en el paper asociado. El resto de la arquitectura sigue el diseno estandar de GPT-2.

El entrenamiento se realizo sobre aproximadamente 10.000 millones de tokens de FineWeb-Edu, hasta el paso 19.072, con semilla 0. Para cada tamano existen dos variantes: `aglu` y `gelu`, lo que permite comparaciones controladas. El repositorio incluye tambien ficheros `core.json` con los resultados por tarea de las tres semillas del paper. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; el entrenamiento es de preentrenamiento de lenguaje autoregresivo.

## Capacidades

- Generacion de texto autoregresiva (modelo de lenguaje base).
- Razonamiento y tareas de comprension evaluadas mediante el benchmark CORE del paper.
- Capacidad multilingue: no documentada; el entrenamiento se realizo sobre FineWeb-Edu, predominantemente en ingles.
- Tool calling / function calling: no soportado de forma nativa.
- Uso en agentes o razonamiento multi-paso: no documentado.
- Capacidades especiales: ninguna adicional; el interes reside en la sustitucion de GELU por AGLU.

## Casos de uso

- Reproduccion de investigacion: cargar los checkpoints `aglu` y `gelu` de un mismo tamano para replicar las comparativas del paper IEEE TPAMI sobre el efecto de la funcion de activacion.
- Estudio de funciones de activacion: usar el par de modelos como linea base controlada al evaluar nuevas activaciones parametricas frente a AGLU y GELU.
- Evaluacion con el benchmark CORE: ejecutar `gpt2/eval_core.py` sobre los checkpoints para obtener las metricas por tarea y contrastarlas con `core.json`.
- Experimentos de fine-tuning comparativo: partir de las variantes small o medium (124M y 350M) para tareas downstream y medir si la ventaja de AGLU se mantiene tras el ajuste.
- Docencia y formacion: emplear los modelos small y medium como ejemplo practico de modificacion de una arquitectura transformer conocida.
- Analisis de escalado: comparar el comportamiento de AGLU frente a GELU en los cuatro tamanos (124M a 1558M) para estudiar si el beneficio escala con el numero de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados por tarea del benchmark CORE para las tres semillas se encuentran en los ficheros `{size}_{act}_s{seed}/core.json` del repositorio, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en punto flotante (fp32): aproximadamente 0,5 GB (small), 1,4 GB (medium), 3,1 GB (large) y 6,2 GB (xl) solo para pesos, mas memoria para activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutar small y medium; large y xl requieren al menos 8-12 GB de VRAM en fp32 o cuantizacion manual.
- Cabe en GPU consumer: si, para todos los tamanos si se aplica cuantizacion o se usa fp16/bf16; xl en fp32 puede requerir GPU de gama alta.
- Opciones de despliegue: los checkpoints son `.pt` con state dict, por lo que la carga se realiza con PyTorch y el codigo del repositorio GitHub (`gpt2/eval_core.py` o `gpt2/train_gpt2.py`). No se proporcionan pesos en formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aglu-gpt2 | 124M-1558M | no disponible | GPT-2 con activacion AGLU | MIT | Hugging Face (checkpoints `.pt`) |
| GPT-2 original (OpenAI) | 124M-1558M | 1024 tokens | GPT-2 con GELU | MIT | Hugging Face (safetensors) |
| GPT-2 con GELU (variante del repo) | 124M-1558M | no disponible | Linea base del mismo estudio | MIT | Incluida en el mismo repositorio |

La comparativa mas directa es con el GPT-2 original de OpenAI y con la variante GELU del propio repositorio, que comparten arquitectura y datos de entrenamiento (FineWeb-Edu en el caso de las variantes del estudio). No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni documentado para uso en produccion.
- Riesgo de alucinacion: inherente a un modelo de lenguaje base de 124M-1558M parametros sin alineacion.
- Sesgos conocidos: no documentados; el entrenamiento sobre FineWeb-Edu puede heredar sesgos del corpus web filtrado.
- Limitaciones de idioma: no se documenta soporte multilingue; el entrenamiento es predominantemente en ingles.
- Restricciones de licencia: MIT, permite uso comercial con atribucion, pero el modelo no ofrece garantias de calidad para produccion.
- Formato de pesos no estandar: los checkpoints son `.pt` con state dict y configuracion embebida, lo que requiere el codigo del repositorio GitHub para cargarlos; no son directamente compatibles con herramientas de inferencia habituales.
- Longitud de contexto no documentada en la informacion proporcionada.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/konsa15/aglu-gpt2
- Repositorio GitHub (codigo de entrenamiento y evaluacion): https://github.com/kostas1515/AGLU
- Paper asociado: "Adaptive Parametric Activation: Unifying and Generalising Activation Functions Across Tasks", IEEE TPAMI (no se proporciona enlace directo en la informacion disponible).
