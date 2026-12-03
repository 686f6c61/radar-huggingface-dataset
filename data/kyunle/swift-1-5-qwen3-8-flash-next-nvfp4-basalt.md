# kyunle/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-basalt

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-NVFP4-basalt es un empaquetado en formato Basalt de los pesos cuantizados en NVFP4 del finetune Swift 1.5 de UkisAI sobre el modelo base Qwen3.8-Flash-Next. No se trata de un modelo nuevo: es una conversion de formato realizada por el usuario kyunle para poder cargar los pesos en el motor de inferencia Basalt, que solo funciona en GPUs Blackwell. El paquete ocupa 132.367.760.218 bytes (123,277 GiB) distribuidos en 18 secciones, y no es compatible con llama.cpp ni con el formato GGUF.

El modelo subyacente es un mixture-of-experts de la familia `qwen4_exp` con 119.602.003.859 parametros totales, entrenado para razonamiento y uso agentico, con capacidad de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion NVFP4 reduce el peso a 4 bits por parametro, lo que permite servir el modelo en una unica GPU de 96 GB (RTX PRO 6000 Blackwell) con una configuracion verificada de 2 slots de hasta 262.144 tokens de contexto cada uno y un pool KV elastico de 7,8 GiB.

La relevancia de esta ficha es doble: por un lado documenta un modelo de gran tamano (119,6B parametros) con contexto extremadamente largo (262.144 tokens por slot) y capacidades multimodales; por otro, ilustra el ecosistema emergente de motores de inferencia alternativos (Basalt) y formatos de cuantizacion especificos de hardware (NVFP4 en Blackwell), con las limitaciones de portabilidad que ello implica. La licencia es restrictiva para uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts `qwen4_exp` (transformer disperso) con drafter MTP |
| Parametros totales | 119.602.003.859 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por slot (2 slots, configuracion verificada) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato propietario de NVIDIA para Blackwell); KV cache en int8 |
| Idiomas soportados | en (ingles) |
| Licencia | Swift Open License v1.0 + Qwen Community License 1.0 (dual) |
| Formato de pesos | `.basalt` (formato de secciones del motor Basalt); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un mixture-of-experts de la familia `qwen4_exp` con 119.602.003.859 parametros totales. Incorpora un drafter MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa, lo que permite generar varios tokens por paso de verificacion. La capacidad de vision esta integrada en el pipeline `image-text-to-text`, con procesamiento de imagen dinamico (`vision: dynamic` en la configuracion de servicio). El finetune Swift 1.5 de UkisAI aplica post-entrenamiento orientado a razonamiento y comportamiento agentico sobre el base Qwen3.8-Flash-Next.

La cadena de linaje es: `Qwen/Qwen3.8-Flash-Next` → `ukisai/Swift1.5-Qwen3.8-Flash-Next` (revision `18aeb913`) → `ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4` (revision `3ff05202`) → este paquete `.basalt`. El empaquetado no realizo reentrenamiento, ni re-cuantizacion a otro formato, ni merging: es una conversion de contenedor. Segun la model card, existe una unica re-codificacion con perdida documentada en `CHANGES.md`, y algunas secciones del paquete no provienen de este finetune concreto (detallado en `PROVENANCE.md`). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso (el finetune incluye post-entrenamiento especifico para razonamiento).
- Capacidad de vision: pipeline `image-text-to-text`, con soporte de resolucion dinamica de imagen.
- Comportamiento agentico: el modelo esta entrenado para uso en agentes, segun los tags `agentic` y `reasoning`.
- Decodificacion especulativa mediante drafter MTP integrado.
- Contexto muy largo: hasta 262.144 tokens por slot, con 2 slots concurrentes en la configuracion verificada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (los tags indican `agentic`, pero no se detalla el mecanismo).
- Capacidades multilingues: limitadas a ingles (`language: en`).
- Modo thinking: la model card no menciona etiquetas think de forma explicita; no disponible.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto por slot, el modelo puede procesar libros tecnicos completos, expedientes legales o bases de codigo de gran tamano en una sola pasada, sin necesidad de chunking ni recuperacion externa.
- Agentes autonomos de larga duracion: el post-entrenamiento agentico y el contexto extendido permiten mantener el estado de una tarea multi-paso (investigacion web, edicion de codigo, operaciones sobre ficheros) durante miles de turnos sin perder el hilo.
- Procesamiento multimodal de documentos: al ser `image-text-to-text`, puede extraer informacion de capturas, diagramas, formularios escaneados y figuras tecnicas combinadas con texto, util en digitalizacion de archivos y auditoria documental.
- Razonamiento sobre codigo en produccion: el modelo puede revisar repositorios completos, generar parches y razonar sobre dependencias; su naturaleza MoE y la cuantizacion NVFP4 lo hacen viable en una unica GPU Blackwell de 96 GB.
- Asistente de investigacion tecnica: con contexto largo y capacidad de vision, sirve para resumir papers, comparar figuras y tablas, y mantener conversaciones de varias horas sobre un corpus cientifico.
- Servicio de inferencia de alta concurrencia: la configuracion verificada de 2 slots × 262.144 tokens con KV int8 y pool elastico de 7,8 GiB permite atender dos sesiones largas simultaneas en una RTX PRO 6000 Blackwell, adecuado para equipos pequenos o prototipos internos.
- Evaluacion y benchmarking de motores alternativos: como paquete Basalt reproducible (con checksums y registro de construccion), sirve para comparar el rendimiento del motor frente a vLLM o TGI en hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "this pack makes no quality or speed claim of its own" y remite a la card del finetune original para cifras de calidad. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 124 GiB para los pesos; el motor mantiene en RAM del sistema lo que no cabe en VRAM (gestion elastica).
- GPU requerida: Blackwell (sm_120) o DGX Spark. El formato NVFP4 y el motor Basalt son exclusivos de esta generacion.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell de 96 GB, con pool KV elastico de 7,8 GiB.
- No cabe en GPUs de consumo (RTX 4090, 5090): el requisito de arquitectura Blackwell y el volumen de pesos lo impiden.
- Opciones de despliegue: exclusivamente el motor Basalt (libreria `basalt`); no es compatible con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- Configuracion de servicio verificada (`serve-config.swift15.json`): 2 slots × 262.144 contexto, `kv: int8`, `parallel: 2`, `vision: dynamic`, `fit-max-tokens: true`, sin vector de control ESP (el vector de proyeccion de velocidad de Flash-Next esta entrenado para el modelo base, no para este finetune).
- Latencia y throughput: no disponibles.
- Comprobaciones de servicio superadas: `/health` 200 con `max_context: 262144`, `/v1/models` lista el alias, smoke test de 2 casos con resultado 2/0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-NVFP4-basalt (este) | 119,6B (MoE) | 262.144 por slot | `.basalt` / Basalt | Swift Open 1.0 + Qwen Community 1.0 | Hugging Face, 40 descargas |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4 (modelo base de este pack) | 119,6B (MoE) | no disponible | NVFP4 | Swift Open 1.0 + Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base original) | no disponible | no disponible | safetensors (presumible) | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con cifras verificables en la informacion proporcionada. La comparativa se limita al linaje directo.

## Limitaciones y advertencias

- Portabilidad nula: el paquete solo carga en el motor Basalt sobre GPUs Blackwell (sm_120); no funciona en llama.cpp, Ollama, vLLM ni TGI, ni en GPUs Ampere, Hopper o Ada.
- Unica re-codificacion con perdida: `CHANGES.md` documenta una re-codificacion lossy; leerlo antes de usar.
- Secciones no verificadas: `PROVENANCE.md` indica que algunas secciones del paquete no provienen de este finetune y detalla lo que no se verifico.
- Licencia dual restrictiva: Swift Open License 1.0 limita el uso comercial a entidades con ingresos brutos inferiores a 1 millon de USD en el ejercicio fiscal anterior; por encima se requiere licencia Enterprise de UkisAI. La Qwen Community License 1.0 anade obligacion de mostrar el nombre para productos con mas de 100M usuarios activos mensuales o 20M USD de ingresos mensuales, y licencia separada para Model-as-a-Service y asistentes de IA.
- Solo ingles: `language: en`; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo tiene post-entrenamiento de razonamiento, pero no se aportan tasas de error.
- Sesgos: no documentados en la informacion proporcionada.
- Tamano del repositorio: 132,4 GB; requiere descarga completa y verificacion de checksum (`SHA256SUMS.txt`) antes de usar.
- Sin garantia de calidad ni velocidad: la model card declara explicitamente que el pack no hace afirmaciones de rendimiento; las cifras de calidad deben consultarse en la card del finetune original.
- Fecha de creacion: 2026-12-01; el ecosistema Basalt es muy reciente, con solo 40 descargas, lo que implica poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyunle/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-basalt
- Modelo base del pack: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4
- Finetune original: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://basalt.jgulfo.com
- Licencia Swift Open 1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Ficheros de trazabilidad en el repo: `CHANGES.md`, `PROVENANCE.md`, `NOTICE`, `NOTICE-upstream.txt`, `LICENSE-SWIFT.txt`, `LICENSE-QWEN.txt`, `converter-plebf16.patch`, `serve-config.swift15.json`, `SHA256SUMS.txt`
