# BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic

## Resumen

Dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic es una variante podada del modelo Dream-org/Dream-v0-Instruct-7B, publicada por el usuario BashCache en Hugging Face. El modelo conserva la arquitectura Dream original, basada en un transformer de tipo diffusion de texto (modelo de lenguaje por difusion de tokens), con 6.396.124.672 parametros totales. La poda se ha realizado buscando un objetivo de esparsidad del 20 % en los pesos de atencion y de las MLP, mediante puntuaciones K-FAC ponderadas por SNR y calibracion con WikiText-2. Las matrices q/k/v se puntuan por filas y la matriz o por columnas, y la puntuacion de cada canal MLP es la media armonica de las puntuaciones de gate, up y down. El resultado son MLP con anchos por capa distintos, lo que exige aplicar los parches de compatibilidad (dream_compat_patches) antes de cargar el modelo con el codigo estandar de Dream. Es relevante para quienes investigan modelos de difusion de texto y tecnicas de compresion estructurada, aunque el modelo carece de licencia declarada, de benchmarks y de datos de uso, por lo que debe tratarse como un artefacto experimental.

No se trata de un modelo entrenado desde cero ni de un fine-tune completo, sino de un checkpoint de pesos podados derivado del modelo base. Incluye tambien un adaptador LoRA asociado, publicado en un repositorio aparte. El autor no proporciona informacion sobre el proceso de poda mas alla de la descripcion de la puntuacion y del objetivo de esparsidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de texto (Dream); poda estructurada de pesos de atencion y MLP al 20 % de esparsidad |
| Parametros totales | 6.396.124.672 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (con codigo personalizado; requiere dream_compat_patches) |

## Arquitectura y entrenamiento

El modelo parte de Dream-v0-Instruct-7B, un modelo de lenguaje por difusion de tokens que genera texto refinando simultaneamente una secuencia de tokens máscara. La variante publicada aplica poda estructurada con un objetivo de esparsidad del 20 % sobre los pesos de atencion y de las MLP. La puntuacion de importancia se obtiene mediante K-FAC ponderado por SNR, calibrado con el conjunto WikiText-2. En las proyecciones de atencion, las filas de q/k/v y las columnas de o se puntuan de forma individual; en las MLP, la puntuacion de cada canal es la media armonica de las puntuaciones de gate, up y down. Como consecuencia, cada capa MLP puede tener un ancho de intermedia distinto, almacenado en la lista `intermediate_sizes` de config.json.

El codigo estandar de Dream no carga esos anchos variables, por lo que es obligatorio aplicar primero `dream_compat_patches` (disponible en utils/dream_utils.py del codigo de poda del autor). El repositorio tambien incluye un adaptador LoRA separado (BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Dream-v0-Instruct-7B, con el posible deterioro derivado de la poda del 20 %.
- Generacion de codigo y matematicas: capacidades propias de los modelos instruct, no verificadas en esta variante podada.
- Soporte de instrucciones multi-turno: el modelo base es de tipo Instruct, aunque no hay evaluacion disponible de esta variante.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo think, vision, audio): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos de difusion de texto: el checkpoint permite comparar el efecto de la poda estructurada al 20 % sobre un modelo de difusion de tokens frente al modelo base sin podar, usando WikiText-2 como conjunto de calibracion.
- Estudio de tecnicas K-FAC con ponderacion SNR: sirve como referencia reproducible para validar puntuaciones de canal por media armonica en proyecciones MLP y por filas/columnas en atencion.
- Experimentacion con anchos variables por capa: permite probar pipelines de carga de modelos con `intermediate_sizes` no homogeneos y parches de compatibilidad en codigo de Dream.
- Evaluacion de adaptadores LoRA sobre checkpoints podados: junto con el adaptador publicado, se puede analizar si un LoRA compensa la perdida de calidad tras la poda.
- Prototipado de generacion de texto con modelos de difusion en entornos con memoria limitada, aprovechando la reduccion de parametros frente al modelo base de 7B.
- Desarrollo de herramientas de evaluacion de esparsidad: los pesos podados permiten generar estudios de ablacion sobre atencion frente a MLP y sobre tipos de proyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13-14 GB en float16/bfloat16 para los 6.396 millones de parametros, mas memoria para el contexto y los estados intermedios.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para ejecucion en precision completa; GPUs con 16 GB o mas para bfloat16.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y en GPUs con 16 GB, aunque no en tarjetas de 8-12 GB sin cuantizacion adicional.
- Opciones de despliegue: no hay conversion a GGUF ni soporte documentado en vLLM, Ollama o TGI; la carga requiere el codigo personalizado de Dream y aplicar `dream_compat_patches` antes de instanciar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-org/Dream-v0-Instruct-7B (base) | 7B aprox. | no disponible | no disponible | no disponible | publico en Hugging Face |
| Este checkpoint podado (20 % de esparsidad) | 6.396 M | no disponible | no disponible | no disponible | publico en Hugging Face |
| Adaptador LoRA asociado | no disponible | aplicable al mismo modelo | no disponible | no disponible | publico en Hugging Face |

No se dispone de datos de benchmarks ni de otras variantes podadas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda al 20 % puede degradar la calidad de generacion respecto al modelo base; no hay evaluacion publicada que cuantifique la perdida.
- Es obligatorio aplicar `dream_compat_patches` para cargar los anchos MLP por capa; sin ellos, el codigo estandar de Dream no funcional.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas y contexto no declarados; cualquier uso multilingue o de contexto largo requiere verificacion.
- Riesgo de alucinacion propio de los modelos de lenguaje instruct, sin medicion especifica.
- Artefacto experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- El adaptador LoRA se distribuye en otro repositorio y su compatibilidad exacta con el checkpoint podado no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic
- Adaptador LoRA: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
