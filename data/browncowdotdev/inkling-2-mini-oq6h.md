# browncowdotdev/Inkling-2-Mini-oQ6h

## Resumen

Inkling-2-Mini-oQ6h es una cuantizacion mixta del modelo Inkling-2-Mini, publicada por el usuario browncowdotdev mediante la herramienta oQ de oMLX (version v0.8.6rc2). El checkpoint resultante pesa 17,6 GB en disco y emplea un esquema de precision mixta que combina NVFP4, Trellis de 6 bits, Affine de 8 bits, BF16 y FP32 para lograr un promedio efectivo de 5,279 bits por peso, lo que reduce drasticamente el espacio ocupado frente a los pesos originales en BF16. El objetivo es ofrecer una version compacta y ejecutable en hardware Apple Silicon mediante MLX, manteniendo la mayor parte de la capacidad del modelo original.

El modelo subyacente, Inkling-2-Mini, es un transformer multimodal con un componente de vision de 0,318B parametros y un language model de 26,388B parametros logicos. La suma de pesos logicos asciende a 26,707B, aunque el safetensors reporta 23,078B parametros totales, una discrepancia que probablemente refleja el empaquetado de pesos cuantizados en lugar del conteo nominal. La cuantizacion se distribuye de forma no uniforme: el 76,3% de los pesos usa NVFP4 con grupo 16, mientras que capas mas sensibles conservan Trellis de 6 bits, Affine de 8 bits o incluso BF16/FP32.

La relevancia de esta ficha es acotada: se trata de una publicacion reciente (diciembre de 2026) sin descargas ni likes, sin model card detallada sobre el modelo base, sin licencia declarada y sin informacion sobre el pipeline. Es un artefacto de cuantizacion para la comunidad MLX, no un lanzamiento oficial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (language model + vision encoder); detalles no disponibles |
| Parametros totales | 23.078.646.560 (safetensors); 26.707B pesos logicos segun model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16 (4,50 bits/peso), Trellis 6-bit row scale (6,02), Affine 8-bit grupo 64 (8,50), BF16 (16,00), FP32 (32,00); promedio 5,279 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 17,6 GB (16,411 GiB de almacenamiento de tensores) |
| Componente vision | 0,318B pesos logicos, 0,593 GiB |
| Componente language model | 26,388B pesos logicos, 15,819 GiB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Inkling-2-Mini. Se sabe que es multimodal, con un language model de 26,388B parametros logicos y un encoder de vision de 0,318B parametros. No se especifica si el language model es un transformer denso, un MoE o una arquitectura hibrida. La model card solo documenta el proceso de cuantizacion, no el entrenamiento del modelo original.

El proceso de cuantizacion aplicado por oQ (oMLX v0.8.6rc2) es de precision mixta y asigna formatos distintos segun la sensibilidad de cada tensor. La mayor parte de los pesos (20,384B, 76,3%) se almacena en NVFP4 con grupo de 16, lo que sugiere que esas capas toleran bien la cuantizacion de 4 bits. Un 15,3% (4,077B) se conserva en Trellis de 6 bits con escala por fila, un 5,9% en Affine de 8 bits con grupo 64, y un 2,4% permanece en BF16 mas un 0,13% en FP32, probablemente capas de normalizacion o embeddings criticos. No hay informacion sobre datos de entrenamiento, tokens procesados, RLHF/DPO ni innovaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento: derivadas del language model base, aunque no se documentan capacidades especificas.
- Procesamiento de vision: el checkpoint incluye un encoder visual de 0,318B parametros, por lo que se espera soporte de entrada de imagenes, si bien no se detalla en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y pesa 17,6 GB, por lo que puede ejecutarse en Macs con memoria unificada de 24 GB o mas, usando el runtime de MLX. Es el caso de uso principal de esta publicacion.
- Prototipado de aplicaciones multimodales en local: al incluir encoder de vision, permite experimentar con tareas imagen-texto sin depender de la nube, siempre que se valide el comportamiento real del modelo base.
- Evaluacion de tecnicas de cuantizacion mixta: util para investigadores que quieran medir el impacto de NVFP4 + Trellis 6-bit frente a otras recetas de cuantizacion en un modelo de ~26B parametros logicos.
- Despliegue en entornos con memoria limitada: la reduccion a 5,279 bits/peso permite cargar un modelo de esta escala en hardware donde BF16 no cabria, a costa de posible perdida de calidad no cuantificada.
- Experimentacion con pipelines MLX: integrable en scripts de MLX para generacion de texto o procesamiento de imagenes, segun las capacidades reales del modelo base.
- Base para comparativas de rendimiento: sirve como referencia para medir throughput y latencia de un checkpoint cuantizado en MLX frente a versiones GGUF o BF16 del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano de almacenamiento, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: 17,6 GB de pesos en disco; en memoria unificada se requiere al menos esa cifra mas overhead de runtime, por lo que se recomienda un minimo de 24 GB.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1/M2/M3/M4 con memoria unificada suficiente). No se documenta soporte para CUDA.
- Cabe en consumer GPU: si, en Macs con 24 GB o mas de memoria unificada. En GPUs NVIDIA consumer no se garantiza compatibilidad al ser un checkpoint MLX.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ6h | 23,078B (safetensors) / 26,707B logicos | no disponible | Mixta 5,279 bits/peso | no disponible | safetensors (MLX) |
| Inkling-2-Mini (original) | no disponible | no disponible | BF16 presumiblemente | no disponible | no disponible |
| Alternativas de ~25-30B en MLX | no disponible | no disponible | variable | variable | safetensors (MLX) |

No se dispone de informacion sobre modelos comparables especificos en la documentacion proporcionada. La comparativa con el modelo original queda limitada al tamano: el checkpoint cuantizado ocupa 16,411 GiB frente a los aproximadamente 53 GB que ocuparia en BF16 (26,707B x 2 bytes), una reduccion de en torno al 69%.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Sin model card del modelo base: se desconoce el comportamiento real, los sesgos y las capacidades del Inkling-2-Mini original.
- Perdida de calidad por cuantizacion: el promedio de 5,279 bits/peso implica degradacion potencial en tareas sensibles; no se han publicado evaluaciones que la cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para este checkpoint.
- Idiomas no declarados: no se puede garantizar soporte de castellano ni de otros idiomas.
- Dependencia de MLX: el checkpoint no es portable a otros runtimes sin conversion, lo que limita su uso fuera del ecosistema Apple.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Fecha de publicacion futura (diciembre de 2026): verificar la integridad y procedencia del artefacto antes de usarlo.
- Discrepancia entre parametros reportados (23,078B) y pesos logicos (26,707B): puede afectar a estimaciones de memoria y rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/browncowdotdev/Inkling-2-Mini-oQ6h
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Inkling-2-Mini: no disponible
- Paper, blog o demo: no disponible
