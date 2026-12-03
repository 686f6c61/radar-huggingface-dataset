# mandarin123/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario mandarin123 bajo licencia Apache 2.0. Se trata de un modelo especializado, no de propósito general: su tarea concreta es generar el resumen de nueve encabezados (nine heading summary) de una sesión larga de agente, dentro del entorno de evaluación Microtensor denominado `ctx_compress-3b-120k`. El modelo conserva la arquitectura y el tamaño del modelo base de IBM, con 3.191.396.096 parámetros reales según los pesos en safetensors.

El ajuste se realizó mediante LoRA de rango 64 aplicado sobre todas las capas lineales, con posterior fusión de los adaptadores en los pesos base en precisión bfloat16. El entrenamiento utilizó el split de entrenamiento del dataset público `microtensor-io/ctx-compress-3b-120k`. El repositorio ocupa 6,4 GB e incluye, además de los pesos, un registro de entrenamiento bajo el directorio `training/` con el fichero `recipe.json`.

Su relevancia es acotada pero clara: sirve como referencia reproducible para experimentos de compresión de contexto en sesiones de agente de larga duración, sobre una base MoE híbrida de IBM. No está pensado como modelo generalista ni dispone de datos publicados de rendimiento más allá de su propósito declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (MoE híbrida, según tag del repo); heredada de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador del arena menciona 120k, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde), una arquitectura etiquetada como granitemoehybrid, es decir, una mezcla de expertos con componentes híbridos según la nomenclatura del repositorio. Sobre esa base se aplicó un ajuste LoRA de rango 64 en todas las capas lineales, cuyos adaptadores se fusionaron posteriormente en los pesos del modelo base, almacenados en bfloat16. El detalle exacto de la receta consta en `training/recipe.json` dentro del repositorio.

El entrenamiento se realizó exclusivamente con el split de entrenamiento del dataset público `microtensor-io/ctx-compress-3b-120k`, orientado a la tarea de resumir sesiones largas de agente en un formato de nueve encabezados. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio ajuste LoRA fusionado.

## Capacidades

- Generación de resúmenes estructurados de sesiones largas de agente en formato de nueve encabezados, su tarea principal.
- Compresión de contexto: sintetiza el contenido de una sesión extensa en un resumen manejable.
- Carga directa con `AutoModelForCausalLM` desde la raíz del repositorio.
- Herencia de las capacidades del modelo base granite-4.0-h-micro (generación de texto, razonamiento, código), aunque el ajuste está orientado a una tarea concreta y no se documenta su preservación.
- Soporte de tool calling: no disponible en la información proporcionada para este ajuste.
- Soporte de agentes multi-paso: no disponible como capacidad documentada; el modelo resume sesiones de agente, no se declara como agente autónomo.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Compresión de contexto en agentes de larga duración: el modelo resume una sesión extensa en nueve encabezados, lo que permite reducir el histórico antes de pasarlo a un modelo mayor o de reinyectarlo en la ventana de contexto.
- Evaluación reproducible de técnicas de compresión de contexto: sirve como referencia dentro del arena `ctx_compress-3b-120k` para comparar métodos de resumen sobre una base común.
- Investigación sobre ajuste LoRA en arquitecturas MoE híbridas: el repositorio incluye la receta de entrenamiento, lo que facilita replicar o extender el experimento.
- Generación de actas resumidas de interacciones agente-herramienta: útil en pipelines donde se registra una traza larga y se necesita un resumen legible por humanos o por otro modelo.
- Prototipado de memoria episódica en asistentes: el resumen de nueve encabezados puede almacenarse como memoria comprimida de la sesión y recuperarse en turnos posteriores.
- Base para experimentos de destilación de contexto: al ser un modelo pequeño (3,19 mM de parámetros) y de licencia permisiva, puede desplegarse en entornos de investigación con recursos limitados para probar variantes del formato de resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 8-10 GB para contextos moderados.
- En cuantización de 8 bits, la huella de pesos bajaría a unos 3,2 GB; en 4 bits, a unos 1,6 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) e incluso en modelos con 12-16 GB en cuantización; para bfloat16 completo, una RTX 3090/4090 o una A10/A100 resultarían holgadas.
- Despliegue: al cargar con `AutoModelForCausalLM`, es compatible con frameworks estándar como Transformers, vLLM o TGI, siempre que soporten la arquitectura granitemoehybrid. No se documenta soporte específico en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mM | no disponible | Resumen de sesiones de agente (9 encabezados) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible en esta ficha | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos especializados en compresión de contexto de tamaño similar | no disponible | no disponible | Resumen/compresión | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (modelos pequeños especializados en compresión de contexto) no está disponible en la información proporcionada. El único punto de referencia claro es su modelo base, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la tarea de resumen de nueve encabezados no está documentado y probablemente sea inferior al del modelo base en tareas generales.
- Sesgos conocidos: no disponibles; al derivar de granite-4.0-h-micro, podría heredar los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de resumen de trazas largas, existe riesgo de omitir o inventar detalles de la sesión.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados ni la longitud de contexto efectiva del ajuste; el "120k" del identificador no está confirmado como ventana real.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base y del dataset de entrenamiento.
- Trazabilidad: el repositorio tiene muy pocas descargas y ninguna interacción social, y no incluye resultados de evaluación publicados; para producción conviene validarlo contra un conjunto propio.
- Al ser un LoRA fusionado, no es posible separar los adaptadores del modelo base sin recurrir al registro de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mandarin123/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Repositorio de Microtensor (referencia del arena): no disponible
