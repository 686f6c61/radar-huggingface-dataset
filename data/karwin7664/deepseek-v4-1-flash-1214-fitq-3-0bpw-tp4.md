# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4 es un checkpoint cuantizado del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664 mediante el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization). El modelo base es multimodal de tipo image-text-to-text, orientado a conversacion y a tareas que combinan vision e instrucciones de texto.

La cuantizacion reduce el peso a 3,00 bits por parametro (bpw), con un tamano de repositorio de 266,95 GB, pensado para ejecutarse en configuraciones de 4 GPUs de 64 GiB (256 GiB totales) con KV cache en bf16 y una ventana de contexto objetivo de 128k. El formato .fitq es hardware-neutral, por lo que el mismo archivo funciona en CUDA sm_70+ (Volta, Ampere, Ada, Hopper, Blackwell) y en Metal de Apple sin reconversion.

Es relevante porque demuestra un flujo de cuantizacion de muy bajo bitrate sobre un modelo multimodal de gran tamano, con verificacion de integridad SHA-256 y portabilidad entre arquitecturas. Su principal caveat es que el repositorio omite las tablas Engram n-gram del modelo original (unos 203 GB en FP8), que deben descargarse por separado del repositorio upstream para poder inferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo de calidad del checkpoint cuantizado) |
| Tipos de cuantizacion | FITQ 1.0, trellis quantization, 3,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .fitq (formato propietario FITQ 1.0); el modelo base usa safetensors |

Datos adicionales del checkpoint: tamano de 266,95 GB, presupuesto de VRAM de 4x64 GiB (256 GiB totales) con KV en bf16, modo de calidad `--quality fast`, verificacion `fitq verify PASS` con SHA-256 `e316d267a09c07c62fdeba34...`, publicado el 2026-12-16 a las 12:52:14 UTC.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, si es Mixture of Experts, numero de capas, dimensiones o mecanismo de atencion). El nombre del modelo sugiere que pertenece a la familia DeepSeek V4.1 en variante Flash, pero no hay datos en la informacion proporcionada que confirmen detalles como parametros totales, parametros activos o composicion del dataset de entrenamiento.

Lo que si se documenta es el proceso de cuantizacion: la conversion se realizo en la EPYC2 FITQ Model Factory con el fork publico fitq-Volta (derivado de Morrowmake/fitq, Apache-2.0) y se verifico con `fitq verify`. La calibracion y captura de activaciones se hicieron usando las tablas Engram originales del modelo base, de modo que la cuantizacion es sin perdida en ese paso. El checkpoint resultante es deterministico y hardware-neutral: el mismo archivo .fitq se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y en Metal sin reconvertir, y solo el presupuesto de VRAM, el contexto y el dtype de KV determinan la asignacion de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado image-text-to-text.
- Procesamiento de imagenes y texto combinados (vision-lenguaje), aunque no se detallan tareas concretas soportadas.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Modo de pensamiento (etiquetas think), audio u otras capacidades especiales: no disponible.
- Uso de tablas Engram n-gram externas: el modelo requiere las tablas del repositorio upstream para funcionar correctamente.

## Casos de uso

- Asistente conversacional multimodal: el checkpoint puede gestionar dialogos que combinan imagenes y texto gracias a su pipeline image-text-to-text y a una ventana de contexto de 128k, adecuada para conversaciones largas con historial extenso.
- Analisis de documentos con imagenes: en escenarios de extraccion de informacion de capturas, formularios o graficos, el modelo procesa la imagen junto con instrucciones de texto en una misma pasada.
- Despliegue en infraestructura de 4 GPUs de 64 GiB: el checkpoint esta dimensionado exactamente para 4x64 GiB con KV en bf16, por lo que encaja en nodos con 4x A100 80GB o 4x H100 80GB sin necesidad de reconvertir.
- Portabilidad entre entornos CUDA y Apple Silicon: al ser un formato hardware-neutral, el mismo archivo .fitq puede ejecutarse en un servidor Hopper y en un Mac con Metal, lo que simplifica la distribucion de un unico artefacto.
- Investigacion sobre cuantizacion de muy bajo bitrate: el checkpoint sirve como referencia reproducible (SHA-256 verificado) para estudiar el impacto de 3,00 bpw en modelos multimodales grandes.
- Evaluacion comparativa de formatos de cuantizacion: al ser un derivado documentado de un modelo base publico, permite comparar FITQ 1.0 frente a otras tecnicas de cuantizacion sobre el mismo modelo original.
- Prototipado de pipelines de vision-lenguaje en entornos de investigacion: el modo `--quality fast` y el contexto de 128k permiten iterar rapidamente en tareas de descripcion de imagenes o respuesta a preguntas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 256 GiB totales (4x 64 GiB) segun el presupuesto declarado, con KV cache en bf16.
- GPU recomendadas: configuracion de 4 GPUs de 64 GiB o mas; el formato soporta CUDA sm_70+ (Volta V100), sm_80 (A100), sm_86, sm_89 (RTX 40), sm_90 (H100), sm_100 y sm_120 (RTX 50), ademas de Apple Metal.
- Cabe en consumer GPU: no en una sola GPU consumer; requiere al menos 4x 64 GiB, lo que excluye tarjetas de 24-32 GB salvo configuraciones multi-GPU muy especificas no documentadas.
- Opciones de despliegue: runtime FITQ 1.0 (libreria `fitq`), con soporte CUDA y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Requisito adicional de almacenamiento: unos 203 GB adicionales para las tablas Engram del modelo upstream (shards 47 y 48 en FP8), que deben descargarse por separado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion objetiva.

## Limitaciones y advertencias

- El repositorio no incluye las tablas Engram n-gram (layers.1.engram.embed.weight y layers.14.engram.embed.weight, unos 203 GB en FP8); sin descargarlas del repositorio upstream el modelo no puede inferir correctamente.
- El formato .fitq es propietario de FITQ 1.0 y requiere su runtime especifico; no es compatible directamente con herramientas estandar como llama.cpp, Ollama, vLLM o TGI.
- La cuantizacion a 3,00 bpw con `--quality fast` implica una degradacion de calidad no cuantificada en la informacion disponible; no hay benchmarks que midan la perdida respecto al modelo base.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingue.
- Restricciones de licencia: licencia MIT heredada del modelo base, sin restricciones comerciales conocidas, pero se recomienda revisar el archivo LICENSE del repositorio.
- El checkpoint fue publicado por un usuario individual (karwin7664) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad ni del equipo de DeepSeek.
- La fecha de publicacion (2026-12-16) y la naturaleza del modelo base (DeepSeek-V4.1-Flash-1214) no se han podido verificar con fuentes independientes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
