# IteraCompute/IteraCoder-9B-v3-FP8

## Resumen

IteraCoder-9B-v3-FP8 es la publicacion cuantizada en FP8 de IteraCoder-9B-v3, un modelo de lenguaje y vision de 9.653 millones de parametros desarrollado por IteraCompute y derivado de Qwen/Qwen3.5-9B. Su proposito principal es el codigo y el uso de herramientas (tool-use) en entornos conversacionales y de agentes, con soporte de entrada de imagen y texto (pipeline image-text-to-text), y esta preparado para servirse con vLLM y SGLang.

La pieza diferencial de esta release es la cuantizacion por bloques de 128x128 en FP8, que reduce el peso a 11,54 GiB (un 35,8 % menos que el modelo en BF16) con un SQNR medido de 31,55 dB y un Pass@1 del 72,22 %, segun los datos declarados por el autor. Esto lo situa en un rango util para servidores con una o dos GPU de 24 GB, manteniendo calidad de inferencia cercana al modelo original.

Su relevancia ahora radica en que permite desplegar un coder con capacidad de Vision y tool-use con infraestructura modesta, algo obligado si se integra en pipelines de CI/CD o en un asistente local de escritorio. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, metadatos Hub: qwen3_5) |
| Parametros totales | 9.653.104.368 (9.653 millones) |
| Parametros activos | no aplica (no es un modelo Mixture-of-Experts) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques 128x128 (release FP8) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Repo | 12,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | IteraCompute/IteraCoder-9B-v3; Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5 y se encuentra dentro de un linaje de ajuste propio de IteraCompute. La model card no describe con detalle la configuracion interna del transformer de base (dimensiones, numero de capas ni atencion), por lo que no se detallan esos campos. El parametro de pesos completo es de 9.653 millones, lo que concuerda con un modelo denso de ~9B.

Sobre el proceso de entrenamiento, la informacion del repositorio solo apunta a la existencia de un pipeline de tres fases etiquetado como "SFT + ORPO + KL-RLVR" en los repositorios hermanos de la familia IteraCoder, y se menciona un conjunto de evaluacion determinista de 36 tareas. No se especifica en los datos disponibles el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros. La cuantizacion FP8 se aplica por bloques 128x128 con una calidad declarada de 31,55 dB de SQNR.

## Capacidades

- Generacion de codigo y ajuste de codigo en contextos de conversacion y agenticos.
- Soporte de tool calling / function calling, segun los tags del repositorio y la descripcion del ecosistema.
- Capacidad de entrada de imagen (pipeline image-text-to-text), orientada a tareas de programacion multimodal.
- Modo de razonamiento mediante etiquetas think, presente en la familia IteraCoder y optimizado para reduzir el uso de tokens de pensamiento.
- Uso en agentes y razonamiento multi-paso, con acceso a herramientas y seguimiento de conversaciones multi-turno.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.
- Compatibilidad con endpoints OpenAI/Anthropic de la plataforma IteraCompute (no probada en este repositorio en particular).

## Casos de uso

- Asistencia de programacion en IDE: el modelo recibe el codigo y una pregunta del desarrollador y puede proponer parches o completados, con la capacidad añadida de analizar capturas de errores o diagramas por su entrada de imagen.
- Pipelines de CI/CD: como paso de revision automatica de pull requests, puede aplicar tool calling para consultar ficheros, ejecutar pruebas o leer logs y proponer arreglos.
- Atencion al cliente tecnica sobre productos de software: se usa en conversaciones multi-turno con historial de incidencias, y puede consultar endpoints internos via function calling.
- Agentes autonomos de escritorio: encaja en un asistente local (por ejemplo, IteraBot) con ejecucion de herramientas y aprobacion humana en línea, prescindiendo de GPU de gran capacidad.
- Generacion y correccion de código en entornos de investigación: investigar la calidad de modelos cuantizados y validar metricas deterministas de codigo con el harness público de EvalPlus/BFCL/LiveCodeBench.
- Extraccion de informacion de documentacion tecnica ilustrada: al soportar imagen y texto, permite procesar manuales, capturas de terminal o esquemas y devolver codigo equivalente.
- Prototipado rápido de backends de chat: al ser FP8 y compatible con vLLM y SGLang, se usa como backend de un endpoint compatible con la API de OpenAI para experimentacion o demos.

## Benchmarks y rendimiento

La model card declara un único resultado de evaluación propio, no desglosado en benchmarks públicos completos:

| Metrica | Valor |
|---|---|
| Pass@1 | 72,22 % |
| SQNR de cuantizacion FP8 | 31,55 dB |
| Tamaño de pesos frente a BF16 | 11,54 GiB (-35,8 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de suite de benchmarks comparable en la informacion disponible. La model card indica que existen 36 tareas de evaluacion determinista, pero no se detallan sus resultados.

## Requisitos de hardware

- VRAM de inferencia: 11,54 GiB solo en pesos; con activaciones, cache de contexto y overhead de servidor se recomienda margen adicional. vLLM puede requerir por encima de 16 GB para configuraciones normales de servido.
- GPU recomendadas: H100, A100 40/80 GB o L40S para despliegue de alto throughput; una RTX 4090 de 24 GB puede acomodar el peso y cache de contexto corto.
- Consumer GPU: si, en RTX 4090, RTX 4080 Super y GPU de 24 GB o superiores, siempre con cuantizacion FP8 y el toolstack de vLLM; modelos de 16 GB de VRAM generan riesgo de OOM con longitudes medias.
- Despliegue: vLLM (el comando de la model card es `vllm serve IteraCompute/IteraCoder-9B-v3-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`) y SGLang; el repositorio no publica versiones GGUF para este release.
- Latencia y throughput: no disponibles; no se han publicado metricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-v3-FP8 | 9,65B | no disponible | Pass@1 72,22 % (dato del autor) | Apache 2.0 | FP8 128x128, 11,54 GiB |
| IteraCoder-4B-v4 | ~4B | no disponible | no disponible | Apache 2.0 | Variante ligera; release GGUF 2,62 GiB |
| IteraCoder-27B-v4 | ~27B | no disponible | no disponible | Apache 2.0 | Variante flagship; FP8, BF16 y GGUF 15,84 GiB |
| Qwen3.5-9B | ~9B | no disponible | no disponible | a verificar | Modelo base de la familia; aquí solo figura como ancestor |

La comparativa de rendimiento con alternativas externas no esta disponible a partir de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce perdida numerica; el SQNR de 31,55 dB indica calidad alta pero no identica al modelo BF16.
- Riesgo de alucinacion de codigo y de APIs inexistentes: el modelo no valida por si mismo sus salidas y necesitara harness de pruebas.
- La ventana de contexto no esta documentada en el repositorio; no asumir mas de lo que el model card comunica.
- Los idiomas soportados no estan disponibles; no se garantiza calidad en castellano ni en lenguas minoritarias.
- No se especifica el conjunto de datos de entrenamiento ni los filtros cosmeticos, por lo que el sesgo y la contaminacion de datos no se pueden auditar.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero debe revisarse el repositorio base heredado y cumplir sus avisos de terceros.
- En produccion, usar unicamente este release con un servidor de inferencia compatible con FP8 (vLLM, SGLang); los runtimes que no soportan el tipo de cuantizacion cargaran incorrectamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Ancestor: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Colección cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organización IteraCompute: https://huggingface.co/IteraCompute
- Plataforma/API: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- Herramienta de cuantizacion (repositorio): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
