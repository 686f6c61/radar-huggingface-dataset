# goodmai/Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX

## Resumen

Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX es una versión cuantizada del modelo baidu/Unlimited-SVG, publicada por el usuario goodmai. Se trata de un checkpoint de 3.338.657.984 parámetros (aproximadamente 3,34 mil millones) convertido al formato MLX para su ejecución en Apple Silicon, mediante la herramienta de cuantización PV-MACaQ del propio autor (repositorio goodmai/basalt). El modelo base es un modelo de visión-lenguaje de Baidu con arquitectura deepseek_vl_v2, orientado a la generación de gráficos vectoriales SVG.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo multimodal especializado en SVG, una cuantización agresiva a 4 bits con un SQNR medio declarado de 21,72 dB, y un runtime nativo para Mac (MLX). El resultado es un checkpoint de 2,54 GB que puede ejecutarse en equipos con memoria unificada de Apple, algo que el modelo original en precisión completa no permitiría con comodidad.

No obstante, la información publicada es muy escasa: no hay model card descriptiva del funcionamiento, ni licencia declarada, ni idiomas soportados, ni benchmarks. Esta ficha refleja únicamente lo que puede deducirse de los metadatos, los tags y la información del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (vision-lenguaje, tag `deepseek_vl_v2`; requiere `custom_code`) |
| Parametros totales | 3.338.657.984 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos y en capas densas, `group_size=64`, `hadamard_block=64` (PV-MACaQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-SVG, emplea la arquitectura deepseek_vl_v2, un diseño de visión-lenguaje que combina un codificador visual con un modelo de lenguaje y un proyector multimodal. El tag `custom_code` indica que la carga requiere código personalizado del repositorio original, no cubierto por transformers de forma estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este checkpoint concreto es la cuantización PV-MACaQ aplicada por el autor: 4 bits tanto en los módulos de expertos como en las capas densas, con tamaño de grupo 64 y bloques Hadamard de 64. El autor declara un SQNR medio de 21,72 dB sobre 117 módulos PV-MACaQ, lo que da una medida objetiva de la degradación introducida por la cuantización. El checkpoint final ocupa 2,54 GB. No se detalla si el modelo base es un transformer denso o una mezcla de expertos; el término "expertos" en la model card sugiere componentes tipo MoE, pero no se confirma el número de parámetros activos.

## Capacidades

- Generación de gráficos vectoriales SVG a partir de instrucciones en lenguaje natural, según se deduce del nombre y del modelo base Unlimited-SVG.
- Procesamiento multimodal visión-lenguaje, dado que la arquitectura deepseek_vl_v2 integra un codificador visual.
- Ejecución nativa en Apple Silicon mediante MLX, con pesos ya convertidos y cuantizados.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Generación de iconos y logotipos vectoriales: el modelo puede recibir una descripción textual y producir código SVG editable, adecuado para pipelines de diseño que necesitan activos escalables sin rasterizar.
- Automatización de ilustraciones técnicas: diagramas, esquemas y gráficos simples generados como SVG se integran directamente en documentación o interfaces web sin pérdida de calidad al escalar.
- Prototipado rápido en equipos Mac: al estar en formato MLX y ocupar 2,54 GB, permite iterar localmente en un MacBook con memoria unificada sin depender de GPUs dedicadas ni de servicios en la nube.
- Edición y transformación de SVG existentes: con capacidades visión-lenguaje, podría emplearse para interpretar una imagen de referencia y generar el vector correspondiente, útil en flujos de conversión raster a vector.
- Generación de activos para aplicaciones web: SVG ligeros y accesibles generados de forma programática reducen el peso de las páginas y mejoran la accesibilidad frente a imágenes bitmap.
- Investigación en cuantización: el checkpoint sirve como caso de estudio reproducible de PV-MACaQ a 4 bits con métrica SQNR declarada, útil para comparar técnicas de compresión en modelos multimodales.
- Despliegue en entornos con recursos limitados: al caber en memoria de un equipo de consumo Apple, permite experimentar con un modelo de visión-lenguaje de 3,3 mil millones de parámetros sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento objetivo es el SQNR medio de 21,72 dB declarado por el autor para la cuantización, que mide la fidelidad de los pesos cuantizados respecto a los originales, no la calidad de la tarea.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint pesa 2,54 GB en disco; en inferencia se necesita memoria adicional para activaciones y caché KV, por lo que se recomienda al menos 6-8 GB de memoria unificada disponible.
- GPU recomendadas: equipos Apple Silicon con MLX (series M1, M2, M3, M4 y superiores). No está pensado para GPUs NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada suficiente (8 GB o más, preferiblemente 16 GB).
- Opciones de despliegue: MLX (librería `mlx`) y el stack goodmai/basalt; requiere `custom_code` para cargar la arquitectura deepseek_vl_v2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría. El modelo base baidu/Unlimited-SVG sería el comparable más directo, pero no se han publicado sus especificaciones en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| goodmai/Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX | 3.338.657.984 | no disponible | no disponible | MLX safetensors 4 bits |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | no disponible |
| Alternativas de generación SVG | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de calidad; el SQNR medio de 21,72 dB es una métrica de fidelidad de pesos, no garantiza que la calidad de generación SVG se mantenga respecto al modelo original.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; conviene consultar la licencia del modelo base baidu/Unlimited-SVG antes de cualquier despliegue en producción.
- La model card no documenta sesgos, idiomas soportados ni limitaciones de contexto; se desconoce el comportamiento fuera del dominio SVG.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; en generación de SVG puede producir código inválido, mal formado o con elementos no solicitados.
- Requiere `custom_code` y la librería MLX: no es portable a otros runtimes sin conversión adicional, lo que limita su uso fuera del ecosistema Apple.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se han publicado benchmarks de tarea, por lo que no puede afirmarse su calidad en generación SVG frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Unlimited-SVG-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de la herramienta de cuantización: https://github.com/goodmai/basalt (referenciado como `goodmai/basalt` en la model card; no verificado)
