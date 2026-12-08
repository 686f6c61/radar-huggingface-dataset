# LoNebula/Nebula-2-mqa

## Resumen

Nebula-2-mqa es un checkpoint candidato de Nebula 2.0, un modelo de lenguaje base bilingue japones-ingles de aproximadamente 79 millones de parametros desarrollado por LoNebula (Nebou Rocket). Se trata de un decoder estilo Qwen3 con QK-norm, 24 capas, dimension oculta de 448 y un vocabulario de 64.000 tokens, entrenado desde cero sobre unos 8.000 millones de tokens. Es relevante por su caracter de modelo pequeno (small language model) de codigo abierto con licencia Apache 2.0, orientado a experimentacion con arquitecturas compactas y a entornos con recursos limitados.

El checkpoint forma parte de una familia de tres candidatos arquitectonicos (deep, wide y mqa) entrenados bajo un plan pre-registrado documentado en el repositorio. La seleccion del modelo final se realiza tras una evaluacion de 14 tareas, por lo que este checkpoint aun no dispone de resultados de benchmarks publicados. Su ventana de contexto es de 2.048 tokens y su entrenamiento combina datos web educativos, matematicas y Wikipedia, con un fuerte sesgo hacia el japones (65% de los tokens).

La publicacion es reciente (diciembre de 2026) y no registra descargas ni interacciones, lo que indica que se trata de un artefacto de investigacion mas que de un modelo listo para produccion. Su interes principal reside en la transparencia del proceso de entrenamiento y en la posibilidad de reproducir o auditar un modelo bilingue de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 con QK-norm, RMSNorm y activacion silu |
| Parametros totales | 78.930.368 (aproximadamente 79M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Qwen3 con 24 capas, dimension oculta de 448, 7 cabezas de atencion con una sola cabeza KV (atencion multi-query, MQA), dimension de cabeza 64 y tamano de FFN de 1.216. Emplea RMSNorm con QK-norm, activacion silu y embeddings de vocabulario atados (tied) de 64.000 tokens. El entrenamiento se realizo desde cero sobre una pasada de 8.000 millones de tokens del blend Nebula-1.5 D2 (con sesgo hacia el japones), en 15.265 pasos con batch de 256 y 2.048 tokens por secuencia.

El optimizador fue AdamW con LR pico de 0,003, schedule WSD (1% warmup, 20% decay) y weight decay de 0,1. La funcion objetivo combina entropia cruzada de siguiente token con destilacion de logits desde el checkpoint v15_jaheavy (alpha 0,5, temperatura 2,0), una tecnica de destilacion que busca transferir el comportamiento de un modelo previo de la familia. La composicion del corpus es 30% fineweb-edu en ingles, 2% finemath, 2% Wikipedia en ingles, 55% fineweb-2-edu-japanese y 10% Wikipedia en japones. La perdida de validacion sobre 40,26 millones de tokens reservados es de 2,981 global, 3,114 en ingles y 2,909 en japones.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable sin fine-tuning posterior.
- Razonamiento basico y continuacion de texto sobre dominios educativos y enciclopedicos.
- Capacidad matematica limitada, reforzada parcialmente por el 2% de finemath en el corpus.
- Soporte de tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues limitadas a japones e ingles.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica con arquitecturas compactas: el modelo sirve como punto de partida reproducible para estudiar el efecto de MQA, QK-norm y destilacion de logits en modelos de menos de 100M de parametros.
- Fine-tuning para tareas de clasificacion o extraccion en japones: con 79M de parametros cabe en una sola GPU consumer y puede ajustarse para analisis de sentimiento o etiquetado en corpus japoneses.
- Generacion de texto asistida en entornos con recursos muy limitados: su tamano permite inferencia en CPU o GPU de gama baja, adecuado para prototipos y demos.
- Investigacion sobre destilacion de modelos pequenos: la receta documentada (alpha 0,5, temperatura 2,0) permite replicar y comparar el efecto de la destilacion en modelos de 79M.
- Base para modelos especializados en dominios japoneses: el sesgo del corpus hacia japones (65%) lo hace util como inicializacion para fine-tuning en dominios como noticias o documentacion tecnica en japones.
- Evaluacion comparativa de candidatos arquitectonicos: junto con Nebula-2-deep y Nebula-2-wide, permite analizar el compromiso entre profundidad, anchura y atencion multi-query en el mismo regimen de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no tiene numeros de benchmark y que la suite de 14 tareas se ejecutara antes de la decision de release. Unicamente se documenta la perdida de validacion:

| Split | Loss |
|---|---:|
| all | 2,981 |
| en | 3,114 |
| ja | 2,909 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos; en fp16/bf16, unos 0,16 GB. El uso real de memoria depende del runtime y del tamano del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 sobran ampliamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Nebula-2-mqa | 79M | 2.048 | ja, en | Apache 2.0 | No |
| Nebula-2-deep | No disponible | No disponible | ja, en | Apache 2.0 | No |
| Nebula-2-wide | No disponible | No disponible | ja, en | Apache 2.0 | No |

No se dispone de datos de rendimiento ni de especificaciones completas de los checkpoints hermanos en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse directamente en produccion como asistente conversacional.
- Sin benchmarks publicados: el rendimiento real en tareas downstream es desconocido.
- Entrenado solo con 8.000 millones de tokens, lo que limita la factualidad en entradas largas y de baja representacion.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura linguistica restringida a japones e ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion y de reproducir sesgos presentes en fineweb-edu, finemath y Wikipedia.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint candidato de investigacion conviene verificar la version final antes de desplegarlo.
- Sin cuantizaciones oficiales publicadas ni soporte documentado en runtimes de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/Nebula-2-mqa
- Checkpoint Nebula-2-deep: https://huggingface.co/LoNebula/Nebula-2-deep
- Checkpoint Nebula-2-wide: https://huggingface.co/LoNebula/Nebula-2-wide
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
