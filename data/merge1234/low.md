# Merge1234/Low

## Resumen

Merge1234/Low es un adaptador LoRA de tipo PEFT (formato `template:sd-lora`) para el modelo de difusion `black-forest-labs/flux-3-image-klein-base`, entrenado con la herramienta simpletuner. El adaptador está orientado a la generación de texto a imagen y a la edición imagen a imagen, y se distribuye como un repositorio de 0,1 GB con pesos cargables mediante la librería `diffusers`.

Su relevancia es acotada pero útil: permite especializar el modelo base en un concepto concreto sin reentrenar la red completa. Tal como indica la model card, el encoder de texto no se ha entrenado, de modo que el encoder del modelo base se reutiliza durante la inferencia y solo se añaden los pesos LoRA de baja graduación (rango 32) sobre el transformer.

El adaptador se ha entrenado durante 480 pasos sobre 48 imágenes y se ha validado con el *prompt* de referencia "lpsq, the uppercase letter A in bright blue with gold bevelled edges, isolated on a white background". La etiqueta `not-for-all-audiences` sugiere contenido sensible en el dataset o en las capacidades del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo de difusion del tipo `flux3_image`; el adaptador se aplica al transformer del modelo base |
| Parametros totales | no disponible (no se detalla el recuento de parámetros; tamaño del repo: 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de difusion condicionado por prompt, no un LLM) |
| Tipos de cuantizacion | No se cuantizó durante el entrenamiento; la model card sugiere cuantización opcional a `qint8` con `optimum.quanto` en el transformer del modelo base durante la inferencia |
| Idiomas soportados | no disponible |
| Licencia | `other` (requiere consultar los términos de la licencia del modelo base y del adaptador) |
| Formato de pesos | pesos LoRA cargables con `diffusers` (`pipeline.load_lora_weights`); no se detallan formatos GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar con rango 32, alfa 32,0 y dropout 0,0, inicialización por defecto y aplicación sobre el transformer del modelo base `flux3_image`. La predicción es de tipo `flow_matching` y el scheduler usado en la validación es `FlowMatchEulerDiscreteScheduler`. El entrenamiento se realizó en BF16 puro, con optimizador `adamw_bf16`, tasa de aprendizaje `1e-4` con esquema `constant_with_warmup` y 25 pasos de calentamiento, `max_grad_norm` de 1,0, batch efectivo de 2 (micro-batch 2, acumulación 1), checkpointing de gradientes activado y una sola GPU. Se registran 480 pasos de entrenamiento y 0 epochs, y la precisión del modelo base permaneció sin cambios.

Los datos de entrenamiento proceden de un dataset principal (`training-512`) con 48 imágenes, repetidas 99 veces, sin recorte y a una resolución de 0,262144 megapíxeles (512x512). Como regularización se emplearon tres datasets sintéticos (`synthetic-regularisation-512-512x512`, `synthetic-regularisation-512-384x672` y `synthetic-regularisation-512-672x384`), cada uno con 834 imágenes, 3 repeticiones y la misma resolución de 0,262144 megapíxeles, marcados como datos de regularización. El *caption dropout* fue del 0,0 %. La configuración de validación fue CFG 3,5, CFG rescale 0,0, 50 pasos, semilla 42 y resolución 512x512.

## Capacidades

- Generación de imagen a partir de texto (*text-to-image*) mediante `diffusers` y la pipeline `Flux3ImagePipeline` de simpletuner.
- Edición condicionada de imagen (*image-to-image*), según las etiquetas del repositorio.
- Aplicación de un concepto o estilo especializado a través del token `lpsq` usado en los prompts de validación.
- Integración directa con `diffusers` mediante `load_lora_weights`, reutilizando el encoder de texto del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; no aplican a este tipo de modelo.
- No se documentan capacidades de vídeo ni de audio.

## Casos de uso

- Personalización de marca en generación de imágenes: el adaptador permite incorporar un concepto concreto (`lpsq`) con los ajustes de inferencia documentados (CFG 3,5, 50 pasos, 512x512) sobre el modelo base, reduciendo el coste frente a reentrenar.
- Generación de iconos y logotipos concretos: el prompt de validación produce una letra "A" mayúscula en azul brillante con bordes dorados biselados sobre fondo blanco, escenario típico de generación de activos gráficos aislados.
- Prototipado rápido de conceptos visuales: con 480 pasos de entrenamiento y 48 imágenes, el flujo de entrenamiento con simpletuner permite iterar estilos con coste muy bajo (una GPU, micro-batch 2).
- Edición imagen a imagen para retoques temáticos: aplicar el estilo aprendido sobre una imagen existente cuando se necesita consistencia visual con el concepto entrenado.
- Integración en pipelines con `diffusers`: el código de la model card permite cargar el LoRA, mover la pipeline a CUDA o MPS y generar con semilla reproducible, útil para pruebas automatizadas.
- Ensayos académicos sobre adaptación PEFT de modelos de difusión: la configuración completa (rango, alfa, dataset de regularización, hiperparámetros) está documentada y sirve como referencia reproducible.
- Flujos de trabajo con cuantización para reducir VRAM: la model card propone `optimum.quanto` con `qint8` en el transformer, útil cuando se despliega enGPUs con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica de forma explícita. La carga en BF16 del modelo base con la pipeline de `diffusers` y la cuantización opcional a `qint8` del transformer sugieren que el requisito viene determinado por `flux-3-image-klein-base`, no por el adaptador (0,1 GB de repo).
- GPU recomendadas: no disponibles en la información proporcionada. El código de la model card contempla aceleración por CUDA o MPS.
- Compatibilidad con GPU de consumo: no se documenta.
- Opciones de despliegue: `diffusers` con `Flux3ImagePipeline` de `simpletuner.helpers.models.flux3_image`; cuantización opcional mediante `optimum.quanto`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de difusión).
- Latencia y throughput: no disponibles. El único dato de inferencia son los ajustes de validación (50 pasos, CFG 3,5, resolución 512x512, semilla 42).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merge1234/Low | LoRA sobre `flux-3-image-klein-base` (`flux3_image`) | no disponible (repo 0,1 GB) | no aplica | `other` | Hugging Face |
| `black-forest-labs/flux-3-image-klein-base` | Modelo base de difusion `flux3_image` | no disponible | no aplica | no disponible | Hugging Face (modelo base referenciado) |

No se dispone de información sobre otros adaptadores LoRA comparables del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (48 imágenes) pese a las 99 repeticiones y a los tres conjuntos sintéticos de regularización; el riesgo de sobreajuste y de generalización pobre es alto.
- El *caption dropout* es del 0,0 %, lo que puede limitar la capacidad del adaptador de funcionar sin el token disparador.
- La etiqueta `not-for-all-audiences` indica contenido sensible; conviene revisar los términos de uso antes de desplegar en productos orientados al público general.
- La licencia es `other`: es necesario consultar los términos concretos del repositorio y los del modelo base `black-forest-labs/flux-3-image-klein-base` antes de cualquier uso comercial.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de imagen.
- No hay información sobre idiomas soportados ni sobre sesgos; los prompts están en inglés.
- El adaptador no entrena el encoder de texto, por lo que cualquier concepto que no se capture en los pesos LoRA depende únicamente del modelo base.
- El modelo es de difusión: no soporta razonamiento, tool calling ni contexto conversacional; cualquier evaluación de "contexto" no aplica.
- La cuantización a `qint8` propuesta es opcional y no se validó durante el entrenamiento; pueden aparecer degradaciones de calidad no cuantificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Merge1234/Low
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Librería `diffusers`: https://huggingface.co/docs/diffusers
- Herramienta de entrenamiento simpletuner: https://github.com/bghira/SimpleTuner
- Cuantización con `optimum.quanto`: https://github.com/huggingface/optimum-quanto
