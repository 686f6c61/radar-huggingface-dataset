# moltherm2/zen6-mlx

## Resumen

Zen 6 (27B) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Hanzo AI y Zen LM, distribuido en formato nativo de Apple Silicon MLX con cuantizacion ternaria de 2 bits en base Hadamard. El modelo combina una torre de vision en FP16 con pesos de lenguaje post-entrenados mediante QAT (quantization-aware training) con STE (straight-through estimator), orientados a preservar la identidad de Zen 6 y las capacidades agenticas de llamada a herramientas MCP (Model Context Protocol) de Hanzo. Se publica bajo licencia Apache-2.0 y se distribuye como un repositorio MLX de 8,6 GB para ejecucion en chips Apple Silicon (M1, M2, M3 y M4 Max).

La relevancia del modelo reside en su enfoque de compresion agresiva (2 bits ternarios con transformada de Hadamard) pensada para reducir huella de memoria en equipos de consumo con Apple Silicon, manteniendo a la vez capacidades multimodales y de uso de herramientas para flujos agenticos. La model card no detalla la arquitectura base, el numero de tokens de entrenamiento ni el origen del modelo subyacente, por lo que varios apartados tecnicos quedan como no disponibles.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con una fecha de creacion y actualizacion del 23 de diciembre de 2026. El recuento de parametros no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto-a-texto con torre de vision FP16 y pesos de lenguaje en MLX; arquitectura base no disponible |
| Parametros totales | 27B (segun el autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario affine con base Hadamard (STE QAT); torre de vision en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se distribuye como artefacto MLX con pesos safetensors que contienen parametros ternarios de 2 bits en base Hadamard, obtenidos mediante QAT con STE aplicado en post-entrenamiento. Incluye una torre de vision en FP16 para entrada de imagenes, asi como un directorio `runtime/` con utilidades compatibles con Hadamard para carga y ejecucion del modelo multimodal en Apple Silicon. La ficha del autor indica que los pesos preservan la identidad de Zen 6 y las capacidades agenticas de llamada a herramientas MCP de Hanzo, etiquetas think incluidas mediante la convencion `<tool_call>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la arquitectura del modelo subyacente. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion ternaria con base Hadamard y la integracion del runtime MLX para vision y texto.

## Capacidades

- Generacion de texto y conversacion multimodal imagen-texto-a-texto mediante la torre de vision en FP16.
- Soporte de tool calling y function calling con el formato `<tool_call>` de Hanzo MCP.
- Capacidades agenticas con integracion del Model Context Protocol (MCP).
- Razonamiento multimodal a partir de imagenes y texto en un unico pipeline.
- Cuantizacion ternaria de 2 bits con base Hadamard para ejecucion en Apple Silicon.
- Capacidades multilingues: no disponible.
- Capacidades de vision: si, con torre de vision en FP16.
- Capacidades de audio, razonamiento matematico especifico o codigo: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistentes agenticos locales en macOS: el modelo puede ejecutarse en Apple Silicon via MLX y exponer llamadas a herramientas mediante MCP, lo que permite construir agentes que orquestan APIs y servicios locales sin depender de la nube.
- Procesamiento de documentos con imagenes en escritorio: la torre de vision en FP16 permite extraer informacion de capturas, formularios o diagramas dentro de flujos de automatizacion personal en equipos Mac.
- Automatizacion de escritorio con tool calling: el formato `<tool_call>` y la integracion MCP facilitan que el modelo invoque herramientas del sistema en pipelines de agentes de un solo paso o multi-paso.
- Prototipado rapido de aplicaciones multimodales en portatiles Apple: el formato MLX nativo y los scripts de quickstart permiten cargar modelo, procesador y configuracion con pocas lineas para validar ideas.
- Investigacion sobre cuantizacion ternaria de 2 bits con Hadamard: el artefacto sirve como caso practico para estudiar el impacto de QAT con STE en modelos multimodales de 27B.
- Evaluacion comparativa de inferencia local en chips M1 a M4 Max: el runtime especifico para Apple Silicon permite medir latencia y consumo de memoria en modelos cuantizados de gran tamano.
- Despliegue de asistentes conversacionales offline: al no requerir GPU dedicada y funcionar en MLX, encaja en escenarios con requisitos de privacidad donde los datos no deben salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma verificada; el repositorio ocupa 8,6 GB y la cuantizacion es de 2 bits ternarios, pero el autor advierte de que el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 Max, segun la model card; no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en chips Apple Silicon de la familia M; el fabricante no detalla requisitos minimos de memoria unificada.
- Opciones de despliegue: libreria MLX con `hf download` y `quickstart.py`, ademas de carga programatica mediante `vision_artifact.load_vl_model` desde el directorio `runtime/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones suficientes para comparar Zen 6 (27B) MLX 2-bit con alternativas de la misma categoria. Comparativa: no disponible.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: el propio autor advierte de que los 27B no estan confirmados y de que no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- Arquitectura base, contexto e idiomas no documentados: la model card no detalla la arquitectura subyacente, la ventana de contexto ni los idiomas soportados, lo que dificulta evaluar su idoneidad en produccion.
- Ausencia de benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales que permitan estimar el rendimiento real.
- Riesgo de alucinacion: al no haber evaluaciones publicadas, el riesgo de alucinacion en tareas agenticas y multimodales no puede cuantificarse.
- Dependencia de Apple Silicon: el formato MLX y el runtime asociado limitan el despliegue a entornos Apple; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero deben conservarse los avisos de `LICENSE` y `NOTICE` del repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; conviene validar el artefacto antes de adoptarlo en produccion.
- Cuantizacion ternaria agresiva: los pesos de 2 bits con STE QAT pueden degradar tareas sensibles a precision numerica, aunque no se aportan datos que lo confirmen o descarten.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moltherm2/zen6-mlx
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
