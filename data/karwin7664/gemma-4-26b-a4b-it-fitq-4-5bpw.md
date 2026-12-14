# karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw

## Resumen

gemma-4-26B-A4B-it-FITQ-4.5bpw es una cuantizacion del checkpoint google/gemma-4-26B-A4B-it, un modelo multimodal de tipo image-text-to-text de la familia Gemma 4. La version aqui descrita ha sido generada por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion orientado a portabilidad de hardware y a un presupuesto de VRAM muy ajustado.

El objetivo declarado del checkpoint es permitir la ejecucion del modelo base en una GPU de consumo de 8 GiB de VRAM, tomando como referencia una NVIDIA GeForce RTX 3070 (sm_86), con una ventana de contexto objetivo de 64k y KV cache en q8. El resultado es un fichero de 15,95 GB a una tasa efectiva de 4,50 bits por peso (bpw), lo que constituye una compresion notable para un modelo de 26B parametros totales con arquitectura MoE (A4B indica 4B parametros activos).

El interes de esta ficha radica en que combina tres elementos poco habituales: un modelo base multimodal de gran tamano, una cuantizacion de muy bajo bitrate y un formato (.fitq) que se declara hardware-neutral entre distintos niveles de CUDA y Apple Metal. No obstante, la informacion publicada por el autor se limita a la ficha de conversion; no hay datos de evaluacion, idiomas ni rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (segun el nombre del modelo base: A4B, 4B parametros activos); detalles no disponibles |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | 4B (segun nombre del modelo base) |
| Longitud de contexto | 64k (objetivo de conversion declarado) |
| Tipos de cuantizacion | FITQ 1.0, 4,50 bpw, KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .fitq (FITQ 1.0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo base google/gemma-4-26B-A4B-it en la informacion proporcionada. El nombre del checkpoint sugiere una arquitectura Mixture of Experts con 26B parametros totales y 4B activos por token, y la etiqueta de pipeline image-text-to-text confirma capacidades multimodales de entrada imagen y texto.

La innovacion tecnica de este checkpoint concreto es el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), que segun el autor produce checkpoints deterministas y hardware-neutrales: el mismo fichero .fitq se ejecuta en runtimes CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi como en Apple Metal, sin reconversion especifica por arquitectura. La asignacion de cuantizacion viene determinada unicamente por el presupuesto de VRAM (8 GiB), el contexto (64k) y el dtype de KV (q8). La conversion se realizo en la denominada EPYC2 FITQ Model Factory usando un fork publico (wjsghk7664/fitq-Volta) derivado del proyecto Morrowmake/fitq bajo licencia Apache-2.0.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado explicitamente para este checkpoint, pero esperable en la familia Gemma; no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking, vision o audio: vision confirmada por el pipeline; thinking y audio no disponibles.
- Contexto extendido de hasta 64k tokens segun el objetivo de conversion.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 8 GiB: el checkpoint esta dimensionado para ejecutarse en una RTX 3070 8GB, lo que permite probar un modelo de 26B parametros totales en hardware de consumo sin recurrir a la nube.
- Prototipado de asistentes multimodales: al aceptar entrada imagen-texto, sirve para construir demos de descripcion de imagenes, extraccion de informacion de capturas o soporte visual en conversaciones.
- Analisis de documentos largos: la ventana de 64k tokens permite procesar informes, contratos o expedientes extensos en una sola pasada, util para resumen y extraccion de entidades.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este checkpoint como referencia de FITQ 4,5 bpw frente a otras cuantizaciones del mismo modelo base para medir la perdida de calidad.
- Desarrollo de pipelines de vision-lenguaje en local: integrable en flujos de clasificacion y anotacion de imagenes donde la privacidad impide enviar datos a APIs externas.
- Pruebas de portabilidad de hardware: al ser hardware-neutral, permite validar el mismo fichero en distintas GPUs (Ampere, Ada, Hopper, Blackwell) y en Apple Metal sin reconversion.
- Educacion e investigacion: util para estudiar el comportamiento de modelos MoE multimodales cuantizados en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GiB (presupuesto declarado por el autor), con KV cache en q8 y contexto de 64k.
- GPU de referencia: NVIDIA GeForce RTX 3070 8GB (sm_86).
- GPUs compatibles segun el autor: CUDA sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal.
- Cabe en GPU de consumo: si, en tarjetas de 8 GiB o mas (RTX 3070 y superiores).
- Opciones de despliegue: runtime FITQ (libreria fitq); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-FITQ-4.5bpw (este) | 26B totales / 4B activos | 64k | .fitq | apache-2.0 | Cuantizacion comunitaria, 15,95 GB, orientada a 8 GiB VRAM |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors (presumible) | apache-2.0 | Modelo base sin cuantizar; requiere bastante mas VRAM |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 26B totales / 4B activos | variable | GGUF, safetensors | apache-2.0 | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre estas alternativas.

## Limitaciones y advertencias

- La cuantizacion a 4,50 bpw puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El formato .fitq es poco comun y depende de un runtime especifico (libreria fitq), lo que limita la integracion con ecosistemas establecidos como vLLM, llama.cpp u Ollama.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del checkpoint.
- El autor del checkpoint es un usuario individual (karwin7664), no el equipo de Google; la verificacion de integridad se limita a un SHA-256 publicado, sin auditoria independiente conocida.
- Aunque la licencia declarada es apache-2.0, conviene verificar los terminos exactos del modelo base en su ficha original antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El objetivo de contexto de 64k esta declarado como parametro de conversion; no se confirma que el modelo mantenga calidad plena a esa longitud.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Especificacion del formato FITQ: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Fichero de sumas SHA-256: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw/blob/main/SHA256SUMS.txt
