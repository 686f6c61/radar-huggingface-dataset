# gpustack/Inkling-2-Mini-MLX-8bit-dynamic

## Resumen

Inkling-2-Mini-MLX-8bit-dynamic es una cuantizacion de 8 bits con precision dinamica del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y publicado bajo licencia Apache 2.0. Esta version la mantiene el equipo de GPUStack y esta pensada especificamente para Apple Silicon mediante la libreria MLX y el paquete mlx-vlm (version 0.8.1 o superior). El modelo resuelve el problema de ejecutar un modelo de vision-lenguaje de 26.388 millones de parametros en hardware de Apple con una perdida de calidad minima, gracias a una cuantizacion afin con group_size igual a 64 que mantiene en BF16 las partes mas sensibles (embeddings, lm_head, torre de vision, normas, routers y controladores de bucle).

La arquitectura es de tipo inkling2_loop, un transformer con mezcla de expertos (MoE) que incorpora bucles internos de computo, segun los tags del repositorio. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto. El repositorio incluye ademas un drafter de decodificacion especulativa, Inkling-2-Mini-DFlash2, cuantizado en FP8 por bloques y empaquetado en el subdirectorio speculator/, lo que permite acelerar la generacion en Apple Silicon sin necesidad de cargar un segundo modelo aparte.

La relevancia actual radica en que permite desplegar un modelo multimodal de casi 27.000 millones de parametros en equipos con memoria unificada de Apple, algo que con los pesos en BF16 (alrededor de 53 GB) resulta inviable en la mayoria de Macs. Con aproximadamente 27,23 GiB de pesos cuantizados, el modelo cabe en configuraciones de gama alta de Apple Silicon y mantiene, segun el autor, una calidad casi sin perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bucles internos (inkling2_loop), multimodal vision-lenguaje |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin dinamica (Q8G64, group_size 64); BF16 sin cuantizar en embeddings, lm_head, vision_tower, normas, routers, controladores de bucle y convoluciones cortas; drafter en FP8 por bloques |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, ~27,23 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora un mecanismo de bucle (loop) identificado en el tag inkling2_loop, orientado a reutilizar bloques de computo para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. La torre de vision se mantiene en BF16 en esta version cuantizada, lo que preserva la calidad de la codificacion de imagenes. Las proyecciones de atencion y los expertos enrutados de la MoE se cuantizan a 8 bits con empaquetado afin estandar de MLX (mode affine, group_size 64) en el layout de mlx-vlm 0.8.1 o superior, incluyendo la division de mlp.switch_mlp en gate_proj, up_proj y down_proj.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica destacable de este repositorio es doble: por un lado, la cuantizacion dinamica mixta que deja en BF16 los modulos criticos y cuantiza solo las proyecciones de atencion y los expertos; por otro, la inclusion del drafter DFlash2 en FP8 por bloques dentro de speculator/, que habilita decodificacion especulativa integrada para reducir la latencia de generacion en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y tareas multimodales de imagen y texto.
- Razonamiento y generacion de codigo, segun el ejemplo de uso de la model card (funcion Fibonacci en Python).
- Decodificacion especulativa integrada mediante el drafter DFlash2 empaquetado, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes visuales en local para Mac: el modelo permite describir imagenes y responder preguntas sobre ellas directamente en un equipo Apple Silicon, sin enviar datos a la nube, gracias a su torre de vision en BF16 y a los pesos cuantizados que caben en memoria unificada.
- Generacion de codigo en el escritorio: con mlx-vlm se puede invocar el modelo para escribir funciones y fragmentos de codigo (por ejemplo, una funcion Fibonacci en Python) en flujos de trabajo de desarrollo locales, aprovechando la decodificacion especulativa para reducir la latencia.
- Prototipado de aplicaciones multimodales: investigadores pueden validar pipelines image-text-to-text en hardware de Apple antes de escalar a GPUs, usando la misma API de mlx-vlm y los pesos cuantizados.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados mediante el pipeline image-text-to-text, manteniendo los datos en el dispositivo.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia para estudiar el impacto de la cuantizacion dinamica mixta (Q8G64 con modulos en BF16) frente al modelo original en BF16.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al requerir aproximadamente 27,23 GiB de pesos, encaja en Mac Studio y MacBook Pro de gama alta para inferencia continua sin GPU dedicada.
- Investigacion sobre decodificacion especulativa: el drafter DFlash2 en FP8 por bloques permite medir ganancias de throughput en MLX con respecto a la generacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 27,23 GiB de pesos cuantizados en 7 shards; se necesita memoria unificada suficiente para pesos mas cache KV y activaciones, por lo que se recomienda un minimo practico de 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX y mlx-vlm 0.8.1 o superior; no esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer GPU: no aplica, ya que el formato es MLX para Apple Silicon; en Macs de gama alta (M2/M3/M4 Max y Ultra, Mac Studio) es viable segun la memoria disponible.
- Opciones de despliegue: mlx-vlm (comando python -m mlx_vlm generate), con soporte de entrada de imagen mediante el flag --image; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la presencia del drafter DFlash2 sugiere mejoras de latencia mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Inkling-2-Mini-MLX-8bit-dynamic | ~26,4 mil millones | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face (119 descargas) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (drafter) | no disponible | FP8 por bloques | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits, aunque el autor la describe como casi sin perdida, puede introducir degradaciones en tareas sensibles comparado con el modelo en BF16.
- El modelo esta limitado a Apple Silicon y a la libreria MLX; no es desplegable en CUDA ni en entornos sin mlx-vlm 0.8.1 o superior.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion del modelo original.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con conversaciones o documentos largos.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones de los modelos base originales de Thinking Machines e incoai.
- El drafter especulativo empaquetado en speculator/ debe cargarse con la version correcta de mlx-vlm para evitar incompatibilidades de layout.
- No hay datos publicados de benchmarks que permitan validar el rendimiento real en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpustack/Inkling-2-Mini-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
