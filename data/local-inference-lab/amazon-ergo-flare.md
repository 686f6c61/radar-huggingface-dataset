# local-inference-lab/Amazon-Ergo-FLARE

## Resumen

Amazon Ergo para Flare es un paquete de inferencia firmado del modelo Amazon Ergo, un transformer de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token. Lo publica `local-inference-lab` a partir de los pesos base de `Amazon-FMR/Ergo` y del cabezal de borrador especulativo `Amazon-FMR/Ergo-dspark`, y no es un modelo nuevo: es una distribucion preparada para el runtime Flare de NVIDIA, escrito en Rust, que ejecuta pesos y kernels precompilados directamente en GPU sin Python ni compilacion en tiempo de ejecucion.

El paquete resuelve un problema concreto: los formatos habituales (Transformers, vLLM, SGLang, llama.cpp) no pueden cargar este artefacto, por lo que la unica via de despliegue es Flare sobre hardware NVIDIA GB300 (SM103) en Linux ARM64. Incluye pesos cuantizados en MXFP4, kernels compilados, grafos de ejecucion capturados y metadatos con firma del publicador, que el runtime verifica antes de cargar.

La relevancia actual esta en su contexto contractual de hasta 1.048.576 tokens y en la decodificacion especulativa Ergo-dspark con hasta 7 tokens de borrador, que permite servir el modelo con una API compatible con OpenAI. La model card no aporta evaluaciones de precision del modelo, solo metricas de rendimiento medidas en un unico GB300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con decodificacion especulativa Ergo-dspark |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) de contexto contractual |
| Tipos de cuantizacion | MXFP4 en los pesos publicados; el paquete declara soporte de MXFP4, MXFP8 y NVFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (licencia propietaria, `license: other`) |
| Formato de pesos | Safetensors dentro de paquetes firmados de Flare (70 archivos, shard maximo de 10,07 GB / 9,375 GiB); no compatible con GGUF ni con el formato de Transformers |

## Arquitectura y entrenamiento

La informacion disponible confirma una arquitectura MoE con 1,1T de parametros totales y 55B activos, cuantizada en MXFP4 para el paquete `gb300`. El modelo incorpora Ergo-dspark, un mecanismo de decodificacion especulativa con hasta 7 tokens de borrador por paso, y separacion nativa del razonamiento respecto de la respuesta final. El paquete de Flare anade capas propias del runtime: kernels precompilados para SM103, grafos de ejecucion capturados, verificacion de firma del publicador y una cache de prefijos en memoria host (opcion `--prefix-cache-memory 64G`, cache Selene) que complementa los 147.456 tokens de KV en GPU.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones de atencion mas alla de la decodificacion especulativa. La model card indica explicitamente que no se ha ejecutado una evaluacion exhaustiva de precision sobre este nucleo preparado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento separado de la respuesta (etiquetas think gestionadas de forma nativa por el runtime).
- Generacion de codigo, con orientacion declarada hacia tareas de programacion (tag `coding`).
- Tool calling y function calling verificados: la model card documenta una llamada `get_weather` con argumentos JSON validos y `finish_reason: tool_calls`.
- Decodificacion especulativa con hasta 7 tokens de borrador mediante Ergo-dspark, con verificacion adaptativa controlada por `--mtp-adaptive-verification-alpha`.
- Contexto largo de hasta 1M tokens, con cache de prefijos en GPU y en memoria host para reutilizacion de prompts.
- Servicio mediante API compatible con OpenAI en `/v1`, con el identificador de modelo `Amazon-Ergo`.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir arboles de codigo extensos y responder preguntas de arquitectura o dependencias sin trocear el material, apoyandose en la cache de prefijos para consultas repetidas sobre el mismo repositorio.
- Asistentes de codigo en IDE o CI: el tool calling verificado y la generacion de codigo permiten integrarlo en pipelines que invocan funciones externas (ejecutar tests, consultar APIs) y devuelven resultados estructurados en JSON.
- Agentes multi-paso con herramientas: la combinacion de razonamiento separado, function calling y contexto largo es adecuada para agentes que acumulan historial de acciones y observaciones durante muchas iteraciones.
- Procesamiento de documentacion tecnica extensa: contratos, especificaciones o manuales de cientos de miles de tokens pueden procesarse en una sola ventana; la cache de prefijos reduce el TTFT de 8,08 s en frio a 19,0 ms en caliente sobre 16.988 tokens.
- Servicio de chat con API compatible con OpenAI: el runtime expone `/v1`, de modo que aplicaciones existentes pueden apuntar al endpoint sin cambiar de SDK, con decodificacion a 147,37 tok/s en flujo unico para respuestas sin razonamiento.
- Generacion de codigo en produccion con latencia controlada: los 67,24 tok/s en modo prosa-pensamiento-1024 y los 78,95 tok/s en pensamiento-prosa-512 permiten estimar tiempos de respuesta para tareas de completado largas.
- Evaluacion interna de modelos a gran escala: util para equipos con acceso a un GB300 que necesiten comparar un MoE de 1,1T frente a alternativas mas pequenas en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros); indica que no se ha ejecutado una evaluacion exhaustiva de precision sobre este nucleo. Si se documentan metricas de rendimiento medidas en un unico GB300 (SM103, TP1, 256 GiB HBM3e, 147.456 tokens de KV en GPU, `--mtp-adaptive-verification-alpha 0.4`, `--prefix-cache-memory 64G`, T=1.0, top_p=0.99):

| Metrica | Condicion | Resultado |
|---|---|---|
| Prefill en frio | Fragmentos de 4.096 tokens, prompt de 33.881 tokens | 2.104,1 tok/s (TTFT 16,10 s) |
| Prefill en frio | Prompt de 2.199 tokens | 1.614,1 tok/s |
| Prefill en frio | Prompt de 4.577 tokens | 1.854,9 tok/s |
| TTFT con cache de prefijos caliente | 16.988 tokens | 19,0 ms (frente a 8,08 s en frio) |
| Decodificacion DSpark, flujo unico | `noThink-Python-512` | 147,37 tok/s |
| Decodificacion DSpark, flujo unico | `Think-Prose-512` | 78,95 tok/s |
| Decodificacion DSpark, flujo unico | `Prose-Think-1024` | 67,24 tok/s |
| Tool calling | Llamada `get_weather` | Verificado, JSON valido, `finish_reason: tool_calls` |

## Requisitos de hardware

- GPU: una NVIDIA GB300 (SM103) con 252-256 GiB de HBM3e; el paquete `gb300` ocupa 552,19 GiB en disco.
- Plataforma: Linux ARM64 (`aarch64`) con memoria host coherente Grace via NVLink-C2C.
- VRAM: los pesos MXFP4 no caben en ninguna GPU de consumo; el despliegue esta disenado para un unico GB300 con TP1.
- KV cache: 147.456 tokens en GPU (7,8 GiB con C=8) mas una cache de prefijos opcional de 64 GiB en memoria host.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare download`, `flare run`), instalado desde `https://ppa.local-inference-lab.ai`; no es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: los medidos en la tabla anterior; no hay datos para otras configuraciones de hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks de precision ni modelos comparables de la misma categoria, y el formato de paquete firmado de Flare no tiene equivalente directo en otros runtimes, por lo que una comparacion rigurosa exigiria datos que no se han publicado.

## Limitaciones y advertencias

- No se ha ejecutado una evaluacion exhaustiva de precision; no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Solo soporta ingles segun los metadatos; no se debe asumir calidad en castellano u otros idiomas.
- El formato es propietario del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang, llama.cpp ni Ollama, lo que limita la portabilidad y crea dependencia de un unico proveedor de runtime.
- Requiere hardware GB300 (SM103) en Linux ARM64; no hay soporte documentado para otras GPU, incluida la gama consumer.
- La licencia Amazon Ergo Open Weight License es propietaria y puede imponer restricciones al uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-04): no hay historial de uso ni validacion comunitaria.
- Riesgo de alucinacion no cuantificado; al no haber evaluaciones de precision, conviene validar las salidas en dominios criticos.
- El contexto de 1M tokens es contractual, pero el KV cache en GPU se limita a 147.456 tokens; los prompts mas largos dependen de la cache de prefijos en host y de la gestion del runtime.
- La firma del publicador se verifica antes de cargar, pero la cadena de confianza depende de la infraestructura de `local-inference-lab` y de la instalacion del paquete Flare desde su PPA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/Amazon-Ergo-FLARE
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo de borrador especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Configuracion de la revision gb300: https://huggingface.co/local-inference-lab/Amazon-Ergo-FLARE/blob/gb300/README.md
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Repositorio de paquetes Flare: https://ppa.local-inference-lab.ai
