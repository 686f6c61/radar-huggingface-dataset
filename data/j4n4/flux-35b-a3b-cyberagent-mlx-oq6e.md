# j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e

## Resumen

Flux-35B-A3B-CyberAgent-MLX-oQ6e es una distribucion cuantizada en formato MLX del modelo j4n4/Flux-35B-A3B-CyberAgent, un fine-tune de Qwen4-35B-A3B orientado a ciberseguridad y a la ejecucion autonoma de herramientas (tool calling). El modelo base parte de una arquitectura MoE con 56,82B de parametros totales y 3B activos por token, e incorpora componentes adicionales: una tabla N-gram tipo Engram de 20,48B parametros, una torre de vision de 0,45B y una cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa. Esta variante concreta ha sido convertida y cuantizada por el usuario j4n4 mediante oMLX v0.8.5 con el esquema oQ6e de precision mixta.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano en hardware Apple Silicon con requisitos de memoria contenidos: gracias al offload de la tabla N-gram a SSD NVMe, el modelo residente en RAM se reduce a unos 28,71 GiB en lugar de los 45,40 GiB del checkpoint completo. El checkpoint ocupa 48,75 GB en disco, distribuido en 10 shards de safetensors y 3260 tensores, con una precision efectiva de 6,859 bits por peso (6,665 bpw en el backbone de lenguaje).

Se trata de un modelo multimodal (image-text-to-text) con licencia Apache 2.0, pensado para despliegues locales en Mac con chips de la familia M. La model card reporta velocidades de 200,3 tok/s en prefill y 43,2 tok/s en generacion sobre un M1 Max de 64 GB, ademas de verificacion de tool calling y del modo dual de operacion (off/high).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla N-gram Engram, torre de vision y cabeza MTP |
| Parametros totales | 56,82B (35,04B backbone MoE + 20,48B tabla N-gram + 0,45B vision + 0,86B MTP) |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precision mixta: affine 6-bit g=64, N-gram affine 6-bit g=32, affine 8-bit g=64 y g=128, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 3260 tensores |

## Arquitectura y entrenamiento

El modelo base combina un backbone transformer con mezcla de expertos (MoE) de 35,04B parametros y 3B activos por token, con una tabla de N-gram tipo Engram de 20,48B parametros que actua como memoria asociativa y puede mapearse desde SSD. A esto se suma una torre de vision de 0,45B (mantenida en BF16 en esta cuantizacion) que habilita la entrada de imagenes, y una cabeza de prediccion multi-token (Lightning MTP) de 0,86B utilizada para decodificacion especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta variante es el esquema de cuantizacion oQ6e de oMLX v0.8.5, que combina asignacion de bits por sensibilidad de capa, una imatrix calculada en streaming sobre pesos reales (1024x512), reajuste de escalas y sesgos por minimos cuadrados ponderados (WLS) y refinamiento de codigos mediante informacion de Hessian. El resultado es una precision efectiva de 6,859 bpw global (6,665 bpw en el backbone de lenguaje) que preserva los componentes nativos: backbone MoE, tabla PLE/Engram, torre de vision y cabeza MTP. El offload de la tabla N-gram a SSD permite reducir la RAM residente de 45,4 GiB a aproximadamente 28,71 GiB.

## Capacidades

- Generacion de texto y razonamiento general sobre el backbone MoE de Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision preservada.
- Tool calling y function calling verificados segun la model card.
- Capacidades de agente y razonamiento multi-paso, orientadas a tareas de ciberseguridad.
- Modo dual de operacion (off/high) verificado, presumiblemente para alternar entre razonamiento extendido y respuesta directa.
- Decodificacion especulativa mediante la cabeza Lightning MTP.
- Especializacion en dominios de ciberseguridad derivada del fine-tune CyberAgent.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad asistido por agente: el modelo puede encadenar llamadas a herramientas (escaneo, parseo de logs, consulta de bases de datos de vulnerabilidades) en flujos multi-paso gracias a su soporte verificado de tool calling.
- Triaje de alertas en un SOC local: con el modo dual y la ventana de contexto del modelo base, se puede procesar y clasificar telemetria sin enviar datos a servicios externos, algo relevante para entornos con requisitos de confidencialidad.
- Asistente de respuesta a incidentes en estaciones de trabajo Mac: el despliegue via oMLX permite ejecutar el modelo en un M1 Max de 64 GB con unos 28,7 GiB de RAM residente, sin GPU dedicada.
- Analisis de capturas de pantalla o diagramas de red: la torre de vision permite interpretar imagenes junto a texto, util para revisar configuraciones o interfaces.
- Generacion y revision de scripts de automatizacion de seguridad: el backbone de codigo de Qwen4 combinado con el fine-tune CyberAgent facilita la produccion de utilidades de analisis y hardening.
- Prototipado de agentes autonomos en local: la cabeza MTP acelera la generacion (43,2 tok/s en M1 Max), lo que hace viable iterar sobre bucles de agente sin coste de API.
- Evaluacion comparativa de cuantizaciones: la familia ofrece variantes oQ4e, oQ5e, oQ6e, oQ8e y BF16, lo que permite medir el impacto de la precision en tareas de seguridad concretas.

## Benchmarks y rendimiento

La model card unicamente reporta metricas de rendimiento local en Apple Silicon (M1 Max 64 GB con offload de N-gram a SSD):

| Metrica | Valor |
|---|---|
| Prefill en caliente | 200,3 tok/s |
| Generacion (decode) | 43,2 tok/s |
| Pico de memoria Metal | 28,45 GiB |
| RAM residente con offload | ~28,71 GiB |
| Precision efectiva global | 6,859 bpw |
| Precision efectiva backbone | 6,665 bpw |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM residente: aproximadamente 28,71 GiB con offload de la tabla N-gram a SSD NVMe; 45,40 GiB si se carga el checkpoint completo en memoria.
- Almacenamiento: 48,75 GB para los 10 shards de safetensors, mas espacio para el offload de la tabla N-gram (16,69 GiB).
- GPU: exclusivamente Apple Silicon (chips M1, M2, M3, M4 y variantes Max/Ultra). No es compatible con CUDA ni ROCm al estar en formato MLX.
- Configuracion verificada: M1 Max con 64 GB de RAM unificada.
- Despliegue: servidor oMLX (`omlx serve ... --port 8000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: 200,3 tok/s en prefill y 43,2 tok/s en decode sobre M1 Max 64 GB; el rendimiento en otros chips no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-MLX-oQ6e | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion oQ6e, offload N-gram, vision y MTP |
| Flux-35B-A3B-CyberAgent-MLX-oQ8e | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Mayor precision, mayor huella de memoria |
| Flux-35B-A3B-CyberAgent-MLX-bf16 | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Sin perdida, mayor requisito de RAM |
| Flux-35B-A3B-CyberAgent (Transformers BF16 + MTP) | 56,82B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Version original para Transformers, no especifica para Apple Silicon |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU convencional sin conversion.
- Dependencia de oMLX: el offload de N-gram y la decodificacion MTP requieren la libreria oMLX; otros runtimes no aprovecharan estas optimizaciones.
- Rendimiento de generacion modesto: 43,2 tok/s en M1 Max es adecuado para uso interactivo pero limitado para cargas de alta concurrencia.
- La cuantizacion oQ6e introduce perdida de precision respecto a BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion en tareas de ciberseguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en dominios de seguridad donde una recomendacion erronea puede tener consecuencias operativas.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El fine-tune esta orientado a ciberseguridad; su comportamiento fuera de ese dominio puede ser menos fiable que el del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 subyacente antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 2026-12-06, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Variante MLX BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- Variante MLX oQ8e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- Variante MLX oQ5e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- Variante MLX oQ4e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
