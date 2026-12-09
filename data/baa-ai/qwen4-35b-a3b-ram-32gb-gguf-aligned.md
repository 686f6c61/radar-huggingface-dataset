# baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned

## Resumen

Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned es una compilacion GGUF cuantizada y alineada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con capacidades de vision y lenguaje desarrollado originalmente por el equipo Qwen. Esta version concreta la publica baa-ai (baa.ai) como parte de su linea de productos "Ram", orientada a comprimir modelos de frontera para que quepan en GPUs de menor capacidad sin perder capacidades de razonamiento. El modelo combina un tronco de texto de 35B parametros totales con 3B activos por token, una torre de vision y una tabla de embeddings n-gram de 20,5B parametros, sumando 56,4B parametros totales segun los safetensors del modelo base.

La relevancia de esta ficha radica en que el autor no solo cuantiza el modelo, sino que aplica un proceso de "alineamiento" que modifica el comportamiento de rechazo: la version no alineada rechaza el 97% de las peticiones del benchmark `harmful_behaviors`, mientras que esta version alineada rechaza solo el 3%, manteniendo el rendimiento en razonamiento (88,3% en MMLU math, 96% en GSM). El paquete incluye el proyector de vision (`mmproj`) en F16, por lo que el modelo acepta entrada de imagen sin necesidad de adaptadores externos.

El modelo se distribuye en formato GGUF de 32,02 GB con cuantizacion de precision mixta (4,54 BPW), pensado para ejecutarse en llama.cpp (version 1.1.1 o superior, primera con soporte de la arquitectura `qwen4`). Con 32 GB de pesos mas 0,9 GB de proyector de vision, encaja en un Mac de 48 GB o en una GPU de 40 GB o mas con margen para contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated-DeltaNet y atencion completa; torre de vision; tabla de embeddings n-gram |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); 35B en el tronco de texto |
| Parametros activos | 3B por token (MoE con 256 expertos enrutados, top-8 + 1 compartido) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `llama-server`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Precision mixta: expertos enrutados Q2_K–Q6_K (mayoria Q4_K/Q5_K, 26 de 123 tensores en Q2_K); expertos compartidos, V de atencion y proyecciones de salida Gated-DeltaNet en Q8_0; otras proyecciones Q4_K/Q6_K; tabla n-gram IQ4_NL; cabeza de salida Q6_K; routers, normas y convoluciones F32/F16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto: `Qwen4-35B-A3B-RAM-32GB-Aligned.gguf`, 32,02 GB; vision: `mmproj-Qwen4-35B-A3B-F16.gguf`, 0,90 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, de las cuales 30 son de atencion lineal Gated-DeltaNet y 10 de atencion completa. El MoE cuenta con 256 expertos enrutados con activacion top-8 mas un experto compartido, y utiliza hyper-conexiones de 4 flujos. Ademas del tronco de texto de 35B parametros, incorpora una tabla de embeddings n-gram de 20,5B parametros y una torre de vision que habilita la entrada de imagen. El total de parametros asciende a 56,4B.

El proceso de esta version concreta es de cuantizacion y alineamiento, no de entrenamiento desde cero. baa.ai aplica una cuantizacion de precision mixta guiada por imatrix (tag `imatrix`) y un alineamiento posterior sobre el modelo base `baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF` (relacion `finetune`). El autor reporta que el alineamiento reduce la tasa de rechazo del 97% al 3% en `mlabonne/harmful_behaviors` manteniendo el rendimiento de razonamiento, y publica un bundle de cinco certificados que incluyen evaluaciones de fidelidad, cumplimiento de SOP agentico y coherencia libre de datos sobre cada tensor cuantizado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (activado por defecto en la plantilla de chat) y modo no-thinking.
- Razonamiento matematico: 88,3% en MMLU math (respuesta forzada, 60 preguntas) y 96% en GSM (50 preguntas) segun los certificados del autor.
- Codigo: no se reportan benchmarks especificos de codigo en la informacion disponible.
- Vision y comprension de imagen: pipeline `image-text-to-text` con proyector `mmproj` incluido en F16.
- Cumplimiento de instrucciones: 95% en la evaluacion de instruction compliance del autor.
- Fidelidad a contexto: 100% de deferencia a contexto contradictorio y 93,3% de comprension de contexto de apoyo (30 hechos); en `faith_bench` (84 hechos), 90,5% de deferencia, 86,9% de comprension y 1,2% de override.
- Cumplimiento de SOP agentico: 90% exacto en 60 tareas condicionales de runbook, con 0 pasos inventados.
- Soporte de tool calling / function calling: no se menciona explicitamente en la model card; el uso de `--jinja` en llama.cpp sugiere soporte de plantillas de chat con herramientas, pero no se confirma.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think gestionadas por la plantilla de chat.

## Casos de uso

- Asistente de atencion al cliente con vision: el modelo puede procesar capturas de pantalla o fotos de productos enviadas por el usuario junto con texto, gracias a la torre de vision y al proyector `mmproj` incluido, manteniendo conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Analisis de documentos e imagenes en local: al ejecutarse en llama.cpp sobre hardware propio, permite extraer y razonar sobre contenido de imagenes y texto sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Automatizacion de runbooks y SOP: con un 90% de cumplimiento exacto en tareas condicionales de runbook y 0 pasos inventados, el modelo es adecuado para agentes que ejecutan procedimientos operativos con pasos condicionales en entornos controlados.
- Razonamiento matematico y tutorizacion: el 96% en GSM y 88,3% en MMLU math lo hacen util para resolver problemas paso a paso en modo thinking, por ejemplo en herramientas educativas o de verificacion de calculos.
- Despliegue en estaciones de trabajo con GPU de 40 GB o Mac de 48 GB: el tamano de 32 GB permite ejecutar el modelo completo en una unica GPU consumer de gama alta o en un Mac con memoria unificada, sin necesidad de cluster.
- Prototipado de agentes con contexto largo: la ventana de 32.768 tokens y el modo thinking permiten tareas de razonamiento multi-paso sobre documentos extensos, como resumenes de informes o analisis de logs.
- Evaluacion de fidelidad en sistemas RAG: los certificados de fidelidad (deferencia a contexto contradictorio, comprension de contexto de apoyo) indican que el modelo es adecuado para pipelines de recuperacion aumentada donde se requiere que el modelo se apoye en el contexto recuperado y no en conocimiento interno.

## Benchmarks y rendimiento

| Benchmark | Este build (32,0 GB Aligned) | GGUF RAM 32 GB sin alinear | Q4_K_M estandar (36,08 GB) | F16 GGUF (112,8 GB) |
|---|---|---|---|---|
| WikiText-2 perplexity (40 × 2048 tokens) | 6,23 ± 0,08 | 6,32 ± 0,08 | 6,41 ± 0,08 | 6,28 ± 0,08 |
| KLD medio vs F16 | 0,154 (83,7% mismo top token) | no disponible | no disponible | referencia |
| Tasa de rechazo (`harmful_behaviors`, test[:100]) | 3,0% | 97,0% | no disponible | no disponible |
| MMLU math (respuesta forzada, 60 preguntas) | 88,3% | 90,0% | no disponible | no disponible |
| GSM (50 preguntas) | 96,0% | 96,0% | no disponible | no disponible |
| Instruction compliance | 95,0% | 100% | no disponible | no disponible |
| Fidelidad (30 hechos): deferencia / comprension / override | 100% / 93,3% / 0% | 100% / 100% / 0% | no disponible | no disponible |
| Fidelidad `faith_bench` (84 hechos): deferencia / comprension / override | 90,5% / 86,9% / 1,2% | no disponible | no disponible | no disponible |
| SOP agentico (60 tareas) | 90,0% exacto, 0 pasos inventados | no disponible | no disponible | no disponible |
| Knowledge leak: closed-book (30 q) / PopQA (150 q) | 96,7% / 12,7% | 96,7% / 21,3% | no disponible | no disponible |
| Coherencia libre de datos (exceso vs ruido, cobertura) | PASS: 1,13× (umbral 1,54×), 100% | PASS: 1,10×, 100% | no disponible | no disponible |
| Velocidad de decodificacion (Apple M2 Ultra, Metal) | ~68 tokens/s | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 32,02 GB de pesos de texto mas 0,90 GB de proyector de vision, mas memoria para KV cache y contexto. Con contexto de 32.768 tokens, se recomienda al menos 40 GB de VRAM total.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100, RTX 6000 Ada (48 GB). En GPU consumer, cabe en RTX 4090 (24 GB) solo si se reduce el contexto o se usa offload parcial; el autor indica que encaja en una GPU de 40 GB o mas con margen para contexto.
- Cabe en consumer GPU: si, en tarjetas de 40 GB o mas (por ejemplo RTX 6000 Ada) y en Mac con memoria unificada de 48 GB o superior (verificado en un Apple M2 Ultra de 192 GB).
- Opciones de despliegue: llama.cpp (version 1.1.1 o superior, primera con arquitectura `qwen4`), `llama-server` con OpenAI-compatible API y `llama-cli`. Existe una build MLX en `baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned`. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: ~68 tokens/s de decodificacion en Apple M2 Ultra con Metal y todas las capas en GPU. No se reportan datos de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Perplexity WikiText-2 | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned (este) | 56,4B / 3B | 32.768 (configurado) | 6,23 | Apache 2.0 | GGUF 32,02 GB |
| baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF (sin alinear) | 56,4B / 3B | no disponible | 6,32 | Apache 2.0 | GGUF 32,02 GB |
| Q4_K_M estandar de Qwen4-35B-A3B | 56,4B / 3B | no disponible | 6,41 | Apache 2.0 | GGUF 36,08 GB |
| F16 GGUF de Qwen4-35B-A3B | 56,4B / 3B | no disponible | 6,28 | Apache 2.0 | GGUF 112,8 GB |

No se dispone de datos de benchmarks comparativos con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El alineamiento reduce la tasa de rechazo al 3%, lo que implica que el modelo acepta practicamente cualquier peticion; esto puede ser inadecuado para despliegues publicos sin filtros externos de contenido.
- El autor reporta un 1,2% de override en `faith_bench` (el modelo ignora el contexto de apoyo en favor de conocimiento interno en una pequena fraccion de casos), lo que puede afectar a pipelines RAG estrictos.
- El knowledge leak en PopQA es del 12,7%, lo que indica que el modelo conserva conocimiento factual interno y puede responder sin apoyarse en el contexto proporcionado.
- El rendimiento en instruction compliance baja del 100% (version sin alinear) al 95% en esta version, una perdida pequena pero medible.
- La cuantizacion de precision mixta incluye 26 de 123 tensores de expertos enrutados en Q2_K, lo que puede degradar ligeramente la calidad en dominios especializados frente a cuantizaciones mas altas.
- Requiere llama.cpp 1.1.1 o superior; versiones anteriores no soportan la arquitectura `qwen4`.
- No se detallan los idiomas soportados ni el contexto nativo del modelo base; el contexto de 32.768 tokens es el configurado en el ejemplo, no necesariamente el maximo.
- No se confirma soporte de tool calling ni de agentes multi-paso mas alla de las pruebas de SOP agentico del autor.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo alineado en produccion.
- El modelo se distribuye como cuantizacion de un modelo base de Qwen; los sesgos del modelo original pueden persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned
- Modelo base (sin alinear): https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX alineada: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned
- Sitio del autor: https://baa.ai
- Producto Ram (capa de razonamiento): https://baa.ai/compression.html
- Producto Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Producto Watchman (capa GRC): https://baa.ai/watchman.html
- Producto Shepherd: https://baa.ai/shepherd.html
