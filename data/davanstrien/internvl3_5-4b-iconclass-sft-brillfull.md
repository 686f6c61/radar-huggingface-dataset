# davanstrien/internvl3_5-4b-iconclass-sft-brillfull

## Resumen

`davanstrien/internvl3_5-4b-iconclass-sft-brillfull` es un adaptador LoRA sobre el modelo vision-language `OpenGVLab/InternVL3_5-4B-HF`, publicado por el usuario davanstrien (Hugging Face). No se trata de un modelo base entrenado desde cero, sino de un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: la clasificación de imagenes segun el sistema Iconclass, una taxonomia jerarquica estandarizada para describir el contenido tematico de obras de arte y material visual.

El adaptador se entrena con la libreria ms-swift sobre el dataset `davanstrien/iconclass-vlm-brillfull` (86 216 filas de entrenamiento, configuracion `sft`), con una sola epoca, learning rate de 1e-4, rango LoRA 8 y alpha 32, torre de vision congelada y una longitud maxima de 2560 tokens con hasta 6 tiles de imagen (1 003 520 pixeles). El resultado es un checkpoint de aproximadamente 0,1 GB que requiere cargar el modelo base InternVL3.5-4B para funcionar.

Su relevancia es acotada pero clara: demuestra un flujo reproducible de ajuste fino de un VLM de 4 000 millones de parametros para una taxonomia especializada, ejecutable en GPUs de consumo medio mediante Hugging Face Jobs (flavor `a10g-large`). Es una pieza de investigacion aplicada al patrimonio cultural, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer vision-language InternVL3.5 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (segun su denominacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2560 tokens de longitud maxima durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA / alpha | 8 / 32 |
| Dataset de entrenamiento | davanstrien/iconclass-vlm-brillfull (86 216 filas, config `sft`) |
| Epocas | 1,0 |
| Learning rate | 0,0001 |
| Batch efectivo | 16 (batch 2, grad accum 8) |
| Max tiles / pixeles | 6 tiles / 1 003 520 pixeles |
| Torre de vision | Congelada |
| Loss de entrenamiento final | 0,4829 |
| Loss de evaluacion | 0,4838 |
| Tiempo de entrenamiento | 1023,1 minutos |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `OpenGVLab/InternVL3_5-4B-HF`, un modelo vision-language de la familia InternVL3.5 de OpenGVLab. InternVL combina una torre de vision (encoder de imagenes con division en tiles) con un modelo de lenguaje de tipo transformer causal; en este ajuste la torre de vision permanece congelada y solo se entrenan los modulos LoRA insertados en el componente linguistico. El pipeline de entrenamiento utiliza ms-swift y el recipe `swift-vlm-sft.py` de uv-scripts, ejecutado en Hugging Face Jobs con flavor `a10g-large`.

El entrenamiento consistio en una unica epoca de SFT sobre 86 216 filas del dataset `iconclass-vlm-brillfull`, con longitud maxima de 2560 tokens, hasta 6 tiles de imagen por muestra (1 003 520 pixeles), batch efectivo de 16 y evaluacion sobre el 0,5 % de los datos (`eval-ratio 0.005`). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La loss final de entrenamiento (0,4829) y la de evaluacion (0,4838) son practicamente identicas, lo que sugiere ausencia de sobreajuste apreciable en una sola epoca, aunque tambien un margen limitado de mejora.

## Capacidades

- Clasificacion de imagenes segun la taxonomia Iconclass: el adaptador esta especializado en asignar codigos Iconclass a partir del contenido visual de una imagen.
- Comprension visual general heredada del modelo base InternVL3.5-4B, incluyendo descripcion de imagenes y respuesta a preguntas visuales, aunque el ajuste puede degradar el rendimiento fuera de dominio.
- Procesamiento de imagenes de alta resolucion gracias al esquema de tiles (hasta 6 tiles, ~1M pixeles) del modelo base.
- Generacion de texto condicionada a imagen, con el modelo base actuando como decodificador.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende del modelo base y no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles (no se especifican idiomas del adaptador ni del dataset).
- Modo thinking, vision adicional o audio: no documentados.

## Casos de uso

- Catalogacion automatizada de fondos de arte: el adaptador asigna codigos Iconclass a imagenes de colecciones digitalizadas, reduciendo el trabajo manual de documentacion en museos y bibliotecas. Es adecuado porque el entrenamiento se ha realizado especificamente sobre pares imagen-etiqueta Iconclass.
- Enriquecimiento de metadatos en repositorios patrimoniales: integrado en un pipeline de ingesta, el modelo puede preetiquetar lotes de imagenes antes de la revision por documentalistas, aprovechando la ventana de 2560 tokens para incluir contexto textual junto a la imagen.
- Busqueda visual semantica en archivos historicos: los codigos Iconclass generados permiten indexar y filtrar imagenes por tema iconografico, habilitando busquedas del tipo "representaciones de la Anunciacion" sin metadatos previos.
- Investigacion en humanidades digitales: clasificacion a escala de corpus visuales para estudios de iconografia comparada, con la ventaja de que el adaptador es ligero (0,1 GB) y se puede versionar junto al modelo base.
- Prototipado rapido en proyectos de vision-language especializados: sirve como referencia reproducible (recipe de uv-scripts, Hugging Face Jobs) para equipos que quieran adaptar InternVL3.5-4B a sus propias taxonomias.
- Educacion y demostraciones de ajuste fino de VLMs: el flujo completo (dataset, hiperparametros, script de entrenamiento) es replicable en una GPU A10G en aproximadamente 17 horas, lo que lo hace util como caso de estudio docente.
- Clasificacion asistida en aplicaciones de archivo fotografico o documental: con revision humana posterior, para preclasificar material no catalogado y priorizar el trabajo de especialistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la loss de entrenamiento (0,4829) y la loss de evaluacion (0,4838) sobre una particion del 0,5 % del dataset, sin comparacion con otros modelos ni metricas de exactitud de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,1 GB, pero requiere cargar el modelo base InternVL3.5-4B. En precision bf16/fp16 se estiman en torno a 8-9 GB solo para los pesos del LLM, mas el encoder de vision y las activaciones de imagen, lo que situa el total tipico por encima de 12 GB.
- GPU recomendadas: A10G (24 GB) o superiores para entrenamiento; A100 o H100 para mayor throughput en produccion. El entrenamiento documentado se ejecuto en `a10g-large` en 1023 minutos.
- GPU de consumo: es viable en RTX 4090 (24 GB) en bf16 con margen ajustado, y en RTX 3090 (24 GB) con cuantizacion. En GPUs de 16 GB o menos probablemente sea necesario cuantizar el modelo base.
- Opciones de despliegue: ms-swift (`swift infer` con `--adapters`), transformers + PEFT, y previsiblemente vLLM o TGI cargando el adaptador sobre el modelo base (no verificado en la informacion disponible). llama.cpp/Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento (1023 min para 1 epoca sobre ~86k filas en A10G) da una idea del orden de magnitud del coste computacional, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davanstrien/internvl3_5-4b-iconclass-sft-brillfull | 4B (base) + LoRA r=8 | 2560 tokens (entrenamiento) | Clasificacion Iconclass | no disponible | Hugging Face |
| OpenGVLab/InternVL3_5-4B-HF | 4B | no disponible | Vision-language general | no disponible | Hugging Face |
| Otros adaptadores Iconclass sobre VLMs | no disponible | no disponible | Clasificacion Iconclass | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada; la comparacion se limita a parametros y proposito.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado unicamente para Iconclass; su uso como VLM generalista puede degradar el rendimiento respecto al modelo base.
- Una sola epoca y rango LoRA bajo (8): la capacidad de adaptacion es limitada y la loss de evaluacion (0,4838) apenas difiere de la de entrenamiento, lo que no permite concluir sobre la calidad real de clasificacion.
- Evaluacion insuficiente: no se reportan metricas de exactitud, F1 ni comparaciones con baselines, por lo que no se puede afirmar su calidad en produccion.
- Sesgos conocidos: no documentados; el dataset de entrenamiento (Iconclass) tiene un sesgo intrinseco hacia iconografia de la tradicion artistica occidental.
- Riesgo de alucinacion: inherente al modelo base; en clasificacion puede generar codigos Iconclass plausibles pero incorrectos, especialmente en imagenes ambiguas o fuera de la distribucion del dataset.
- Limitaciones de contexto e idioma: la longitud maxima de entrenamiento es 2560 tokens; no se especifican idiomas soportados ni se garantiza un rendimiento multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base y del dataset antes de cualquier despliegue productivo.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y requiere descargar InternVL3.5-4B, con los requisitos de hardware y las condiciones de licencia asociadas.
- Fecha de creacion futura en los metadatos (2026-08-26): conviene verificar la integridad y vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/internvl3_5-4b-iconclass-sft-brillfull
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B-HF
- Dataset de entrenamiento: https://huggingface.co/datasets/davanstrien/iconclass-vlm-brillfull
- ms-swift (libreria de entrenamiento): https://github.com/modelscope/ms-swift
- Recipe de entrenamiento: https://huggingface.co/datasets/uv-scripts/finetune/raw/main/swift-vlm-sft.py
- uv-scripts: https://huggingface.co/uv-scripts
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
