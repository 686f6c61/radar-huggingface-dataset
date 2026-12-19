# brainworkup/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ4e es una cuantizacion mixta de precision del modelo Muse-Glimmer-1.5-30B en su variante "Uncensored", publicada por el usuario brainworkup en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.7) del proyecto omLX, que aplica cuantizacion de precision mixta por grupos de 64 pesos y produce un formato nativo para el framework MLX de Apple.

El modelo combina un componente de lenguaje de 27.855 mil millones de parametros logicos con un componente de vision de 1.922 mil millones, lo que da un total de 29.777 mil millones de parametros logicos. El checkpoint completo ocupa 20.558 GB (19.147 GiB) en disco y tiene una media efectiva de 5.523 bits por peso, resultado de mezclar bloques en 4, 5 y 6 bits con un 6.459% de los pesos mantenidos en BF16.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de ~30B en hardware Apple Silicon con memoria unificada mediante MLX, a costa de una perdida de precision controlada y documentada en la propia model card. No obstante, la ficha del modelo no aporta informacion sobre el modelo base, la licencia, los idiomas ni los datos de entrenamiento, lo que limita su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint contiene un componente de lenguaje y un componente de vision; no se detalla el tipo de transformer) |
| Parametros totales | 29.777B logicos (27.855B lenguaje + 1.922B vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64 (70.019% de los pesos), affine 5-bit grupo 64 (18.983%), affine 6-bit grupo 64 (4.539%) y BF16 (6.459%); media efectiva 5.523 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 20.6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: no se especifica si el componente de lenguaje es un transformer denso, un MoE o una arquitectura hibrida, ni se detalla el mecanismo de atencion o la integracion del componente de vision. Lo unico verificable es la descomposicion de pesos: 27.855B en el modulo de lenguaje y 1.922B en el modulo de vision, con un total de 29.777B parametros logicos.

Tampoco hay informacion sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre el proceso que dio lugar a la variante "Uncensored". La unica innovacion tecnica documentada es la propia cuantizacion: oQ (oMLX v0.8.7) asigna precision variable por bloques de 64 pesos, manteniendo en BF16 el 6.459% de los pesos (1.923B) y comprimiendo el resto a 4, 5 o 6 bits, lo que reduce el almacenamiento a 19.147 GiB frente a los aproximadamente 59.5 GiB que ocuparia el mismo modelo en BF16.

## Capacidades

- Generacion de texto y razonamiento: el componente de lenguaje de 27.855B parametros logicos esta disenado para tareas generativas, aunque no se documentan capacidades concretas.
- Vision: el checkpoint incluye un modulo de vision de 1.922B parametros, lo que indica soporte multimodal de entrada de imagenes; no se detalla la resolucion, el tipo de encoder ni las tareas soportadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 20.558 GB, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con chip M-series de gama alta) usando la libreria mlx y mlx-lm. Es el caso de uso principal de esta publicacion.
- Prototipado de aplicaciones multimodales en local: el modulo de vision permite experimentar con tareas de imagen a texto sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.
- Evaluacion de cuantizacion: el checkpoint sirve para medir el impacto de la precision mixta oQ (5.523 bits/peso efectivos) frente al modelo base en BF16, comparando calidad de generacion y consumo de memoria.
- Investigacion sobre modelos sin censura: la variante "Uncensored" puede emplearse en estudios sobre sesgos, seguridad y comportamiento de modelos sin filtros de rechazo, siempre que se respeten las condiciones legales aplicables.
- Generacion de texto en portatiles con memoria limitada: con 19.147 GiB de pesos, el modelo cabe en configuraciones de 24-32 GB de memoria unificada, algo inviable para el modelo en BF16.
- Fine-tuning o adaptacion con LoRA sobre MLX: al estar en formato MLX y safetensors, el checkpoint puede servir de base para adaptaciones ligeras en el ecosistema de Apple, aunque la cuantizacion limita la precision del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 19.147 GiB (20.558 GB). Con la cache KV y los buffers de ejecucion, se recomienda un minimo de 24 GB de memoria unificada y, de forma comoda, 32 GB.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra). No es directamente compatible con GPUs NVIDIA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o mas. En GPUs NVIDIA de consumo (por ejemplo, RTX 4090 con 24 GB) requeriria conversion y una cuantizacion adicional, no incluida en este repo.
- Opciones de despliegue: mlx y mlx-lm (libreria declarada en el repo), oMLX. No se proporcionan pesos GGUF para llama.cpp ni Ollama, ni safetensors estandar para vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e | 29.777B logicos (5.523 bits/peso efectivos) | no disponible | MLX safetensors | no disponible | Hugging Face (0 descargas, 0 likes) |
| Modelo base Muse-Glimmer-1.5-30B en BF16 | ~30B | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas cuantizadas en MLX de ~30B | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas: la informacion proporcionada no identifica el modelo base ni sus caracteristicas, y no se han encontrado referencias a modelos comparables en la busqueda.

## Limitaciones y advertencias

- La model card no declara licencia. Sin licencia explicita, no se puede asumir permiso para uso comercial ni redistribucion; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- La variante "Uncensored" implica que el modelo puede no aplicar filtros de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la cuantizacion mixta a 4-6 bits puede degradar la precision respecto al modelo en BF16, especialmente en tareas de razonamiento y matematicas.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, por lo que no se puede garantizar un comportamiento adecuado en escenarios multilingues o con contextos largos.
- El checkpoint es exclusivo para MLX: no incluye pesos GGUF ni safetensors estandar, lo que limita su uso a hardware Apple Silicon o requiere conversion adicional.
- El repositorio tiene 0 descargas y 0 likes, y se creo y actualizo en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM; los datos de almacenamiento proceden de la model card.
- La cuantizacion de precision mixta con un 6.459% de pesos en BF16 sugiere que algunas capas criticas se han mantenido en alta precision, pero no se detalla cuales ni con que criterio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brainworkup/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- No se han encontrado otros enlaces (paper, blog, demo o repositorio del modelo base) en la informacion proporcionada.
