# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el autor karwin7664. El objetivo de esta conversión es ofrecer una versión del modelo base de 30B que quepa en una GPU de consumo de 24 GiB de VRAM (referencia declarada: NVIDIA GeForce RTX 3090, arquitectura Ampere sm_86), manteniendo una ventana de contexto de 32k y cuantización del KV cache en q8.

El checkpoint resultante ocupa 21,95 GB con una tasa efectiva de 5,50 bits por peso (bpw) y se distribuye junto a un drafter especulativo DFlash-2 en formato GGUF (5 capas, B=16, 1,49 GB) para decodificación especulativa sin pérdida con los runtimes AmpereXceed-Dense y VoltaXceed-Dense. La relevancia práctica radica en que permite ejecutar un modelo de 30B con capacidades de imagen-a-texto en hardware de gama alta de consumo, sin necesidad de GPUs de datacenter, gracias a un formato declarado como hardware-neutral entre CUDA sm_70+ y Apple Metal.

La verificación de integridad se realizó mediante `fitq verify PASS` con hash SHA-256, y el repositorio hereda la licencia Apache 2.0 del modelo upstream. El modelo fue convertido el 22 de diciembre de 2026 y cuenta con 112 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se describe como multimodal, pipeline image-text-to-text; no se detalla la arquitectura interna) |
| Parametros totales | 2.772.159.744 parametros de peso completos segun metadatos del Hub (el nombre del modelo indica 30B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (objetivo declarado para la asignacion de cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 con trellis quantization a 5,50 bpw; KV cache en q8; drafter especulativo DFlash-2 en GGUF (VTQ_T4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored) |
| Formato de pesos | `.fitq` (FITQ 1.0) y `.gguf` para el drafter especulativo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (transformer denso, MoE o hibrida) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se especifica es que el pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada de imagen y texto, y que la conversion a FITQ 1.0 emplea trellis quantization con una asignacion determinista basada en presupuesto de VRAM (24 GiB), contexto (32k) y tipo de dato del KV cache (q8).

La innovacion tecnica destacable de esta publicacion es el formato FITQ 1.0, descrito como hardware-neutral y determinista: el mismo archivo `.fitq` se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi como en Apple Metal, sin reconversion especifica por arquitectura. La conversion se realizo en el "EPYC2 FITQ Model Factory" usando hasta 6 Tesla V100-SXM2 sm_70 en modo auto-escalado elastico, a traves del fork publico wjsghk7664/fitq-Volta derivado de Morrowmake/fitq. Ademas, el repositorio incluye un drafter especulativo DFlash-2 entrenado para decodificacion especulativa sin perdida (`--no-relax`) con los runtimes AmpereXceed-Dense (axd) y VoltaXceed-Dense (vxd), compatible tanto con el checkpoint original como con la variante uncensored.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text segun el pipeline declarado.
- Decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido (compatible con axd y vxd).
- Ejecucion en contexto de hasta 32k con KV cache en q8.
- El modelo base es una variante "Uncensored" del Muse-Glimmer-1.5-30B, lo que implica una menor aplicacion de filtros de rechazo en las respuestas; no se detallan las implicaciones concretas.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision detallada, audio u otras capacidades especiales: no disponibles (solo se confirma el pipeline image-text-to-text).

## Casos de uso

- Asistente conversacional multimodal en local: el checkpoint permite ejecutar un modelo image-text-to-text de 30B en una RTX 3090 de 24 GiB, manteniendo contexto de 32k, lo que lo hace adecuado para atención al cliente con historial largo y entradas de imagen en entornos donde no se desea enviar datos a la nube.
- Generacion de codigo asistida en estaciones de trabajo: con la decodificacion especulativa DFlash-2 y `--no-relax`, se obtiene aceleracion sin perdida, util para autocompletado o generacion de funciones (el ejemplo de la model card muestra una busqueda binaria iterativa en Python).
- Prototipado de aplicaciones image-text-to-text en investigación: el formato FITQ 1.0 es hardware-neutral entre CUDA y Metal, lo que permite mover el mismo archivo entre un servidor Ampere/A100 y un portatil Apple Silicon sin reconversion.
- Evaluacion de modelos sin censura en entornos de investigación: la variante Uncensored permite estudiar comportamientos del modelo fuera de los filtros habituales, siempre bajo la licencia Apache 2.0.
- Despliegue en pipelines de generacion de contenido con restricciones de VRAM: 21,95 GB de pesos mas KV q8 caben en 24 GiB, lo que facilita servir el modelo en una unica GPU de consumo sin cuantizaciones agresivas que degraden la calidad.
- Benchmarking de cuantizaciones trellis: investigadores que comparan FITQ 5,5 bpw frente a GGUF o AWQ pueden usar este checkpoint como referencia reproducible por su verificacion SHA-256 y su caracter determinista.
- Uso educativo y demostraciones de decodificacion especulativa: el drafter DFlash-2 incluido permite ilustrar en practicas la tecnica de speculative decoding sin perdida con runtimes open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GiB, con presupuesto de contexto de 32k y KV cache en q8; el archivo principal ocupa 21,95 GB, mas 1,49 GB del drafter DFlash-2.
- GPU de referencia declarada: NVIDIA GeForce RTX 3090 24GB (sm_86). El formato admite CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, ademas de Apple Metal.
- Cabe en GPU de consumo: si, en tarjetas de 24 GiB o superiores (RTX 3090, RTX 4090, RTX 5090 si se cumple el presupuesto de 24 GiB); no cabe en GPUs de 16 GiB sin reducir contexto o reallocar la cuantizacion.
- Opciones de despliegue: runtime FITQ (AmpereXceed-Dense `axd` y VoltaXceed-Dense `vxd`) con el drafter GGUF incluido; compatible con runtimes CUDA y Metal segun la especificacion FITQ 1.0. Soporte directo en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el drafter habilita decodificacion especulativa sin perdida, sin cifras concretas.
- La conversion se realizo sobre 6 Tesla V100-SXM2 sm_70 en modo elastico, lo que confirma viabilidad en Volta con el fork fitq-Volta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw | 2.772.159.744 segun Hub (nombre indica 30B) | 32k | FITQ 1.0 + GGUF (drafter) | Apache 2.0 | Cuantizado a 5,5 bpw para 24 GiB, hardware-neutral |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | No disponible | Apache 2.0 | Modelo base upstream sin cuantizar |
| Muse-Glimmer-1.5-30B (variante original) | No disponible | No disponible | No disponible | No disponible | Mencionado como compatible con el mismo drafter DFlash-2 |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa mas alla de la tabla anterior.

## Limitaciones y advertencias

- El modelo base es una variante "Uncensored": puede producir contenido que otros modelos rechazarian, lo que exige revisiones y politicas de uso en produccion.
- Riesgo de alucinacion: no se documenta ningun proceso de mitigacion especifico en la model card; como en cualquier LLM de este tamano, es esperable en tareas factuales.
- Discrepancia de parametros: el nombre indica 30B pero los metadatos del Hub reportan 2.772.159.744 parametros de peso completos; debe verificarse el tamano real antes de dimensionar infraestructura.
- Idiomas soportados no disponibles: no se garantiza un comportamiento consistente fuera del ingles, ya que la model card esta redactada en ingles y coreano y no lista idiomas del modelo.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo upstream; conviene revisar el archivo LICENSE incluido en el repositorio.
- El formato FITQ 1.0 requiere runtimes especificos (axd, vxd o implementaciones conformes a la especificacion); no es un GGUF estandar ni un safetensors convencional, por lo que no se cargara directamente en vLLM, llama.cpp u Ollama segun la informacion disponible.
- La decodificacion especulativa sin perdida requiere el flag `--no-relax`; sin el, la compatibilidad con el drafter puede no ser exacta.
- El contexto declarado de 32k es el objetivo de la asignacion de cuantizacion; no hay datos de rendimiento a esa longitud en la informacion proporcionada.
- El repositorio tiene solo 112 descargas y 1 like: es un checkpoint reciente (publicado el 22 de diciembre de 2026) sin validacion amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ Volta: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
