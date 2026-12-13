# alexfromau/Laguna-S-2.1-iq4r-v4

## Resumen

Laguna-S-2.1-iq4r-v4 es una cuantizacion de 4 bits del modelo poolside/Laguna-S-2.1, un Mixture-of-Experts de 118B parametros totales y aproximadamente 8B activos, desarrollado por Poolside. Esta version concreta la publica el usuario alexfromau empaquetada en un unico contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El contenedor incluye ademas el drafter DFlash de Poolside para decodificacion especulativa, lo que permite acelerar la generacion sin cambiar el modelo objetivo.

La relevancia de esta ficha esta en que es un ejemplo de cuantizacion agresiva sobre un MoE grande: solo se cuantizan los expertos enrutados (el 96,6% de los parametros) mediante codigos trellis de 4 bits con rotacion Walsh-Hadamard y ajuste GPTQ, mientras el tronco (atencion, experto compartido, router, embeddings y lm_head) se mantiene en bf16. El resultado ocupa 64,23 GiB, aproximadamente el 29% del checkpoint original de 235 GB en bf16, con 4,69 bits por peso de media.

El modelo base declara 1.048.576 tokens de contexto entrenados, 48 capas, 256 expertos enrutados con top-10 mas un experto compartido, y 12 capas de atencion global junto a 36 de ventana deslizante. Esta pensado para generacion de texto con razonamiento intercalado y soporte de tool calling, y su licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas; 256 expertos enrutados top-10 + 1 compartido; 12 capas de atencion global y 36 de ventana deslizante) |
| Parametros totales | 118B (117,56B en el objetivo de cuantizacion) |
| Parametros activos | ~8B |
| Longitud de contexto | 1.048.576 tokens entrenados; la config de ejemplo limita a 16.384 |
| Tipos de cuantizacion | IQ4R-V4: expertos enrutados en codigos trellis de 4 bits (tcq=16, 128 filas, rotacion FWHT128, GPTQ); tronco en bf16; cache KV en int8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Contenedor `.rad` (radiance), 64,23 GiB; 4,69 bpw medios |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 48 capas. Cada capa enruta hacia 256 expertos con top-10 mas un experto compartido, lo que da unos 8B parametros activos sobre 118B totales. La atencion combina 12 capas globales con 36 capas de ventana deslizante, y el vocabulario es de 100.352 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta version cuantizada aplica una receta GPTQ sobre los pesos de los expertos enrutados (fused `gate_up` y `down`), tras una rotacion Walsh-Hadamard de 128 puntos, con una escala f32 por fila y por cada 128 columnas. Las activaciones se rotan y se almacenan en int8 (`w8a8_fwht128`). El drafter DFlash se fusiona en bf16 en el mismo contenedor: 6 capas de atencion deslizante (ventana 512, tamano de bloque 16) que capturan las capas 1, 10, 19, 29, 38 y 47 del objetivo, compartiendo embedding y lm_head, y se sirve con 7 tokens especulativos por bloque. La calibracion se hizo con un corpus de 72 documentos y 171.615 tokens.

## Capacidades

- Generacion de texto y razonamiento intercalado, con etiquetas think preservadas entre turnos.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI del servidor radiance.
- Razonamiento multi-paso y uso como agente, gracias al modo de razonamiento intercalado.
- Contexto largo de hasta 1.048.576 tokens en el modelo base (la config de ejemplo lo recorta a 16.384).
- Decodificacion especulativa integrada mediante el drafter DFlash (7 tokens por bloque).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y responder a peticiones con tool calling a traves de la API compatible con OpenAI, aprovechando el contexto largo para revisar repositorios completos.
- Analisis de documentos extensos: con hasta 1M tokens de contexto en el modelo base, es adecuado para resumir o extraer informacion de contratos, informes o bases de codigo de gran tamano.
- Agentes autonomos multi-paso: el razonamiento intercalado y el soporte de herramientas permiten encadenar llamadas a APIs y pasos de planificacion en tareas complejas.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y preservacion del razonamiento entre turnos para mantener coherencia.
- Despliegue en hardware AMD: el contenedor esta pensado para GPUs RDNA4 con ROCm (probado en 2x Radeon AI PRO R9700), lo que lo hace util en entornos que no disponen de GPUs NVIDIA.
- Prototipado e investigacion en local: con tiering de expertos en VRAM, RAM fijada y disco NVMe, permite ejecutar un MoE de 118B en un equipo de dos GPUs de 32 GB, aunque con latencia ligada al ancho de banda PCIe.
- Generacion aumentada por recuperacion (RAG): el contexto largo y la API estandar facilitan integrarlo en pipelines de busqueda y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "Quality: Coming soon." y no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM: el contenedor no cabe entero en dos tarjetas de 32 GB; el motor mantiene los expertos mas usados en VRAM y escalona el resto por un pool de host fijado (~62 GiB) y por disco.
- GPU probadas: 2x Radeon AI PRO R9700 (gfx1201, RDNA4). Requiere kernels RDNA4 (`libr4d`) y el plugin de arquitectura `laguna` (`laguna@0.1.0`, `w8a8_fwht128`) en una build de radiance que aun no esta en el arbol principal.
- Almacenamiento: se recomienda un NVMe rapido, ya que el contenedor (64,23 GiB) se sirve con tiering a disco.
- RAM del host: suficiente para el pool fijado de unos 63.000 MiB.
- Despliegue: motor radiance con servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: los pasos de prefill estan limitados por el enlace PCIe al transmitir expertos; la decodificacion lee solo los expertos enrutados. No se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Laguna-S-2.1 (bf16, base) | 118B totales / ~8B activos | 1.048.576 | OpenMDW-1.1 | Hugging Face (poolside) |
| Laguna-S-2.1-iq4r-v4 (esta ficha) | 118B totales / ~8B activos, 4,69 bpw | 1.048.576 (config 16.384) | OpenMDW-1.1 | Hugging Face (alexfromau) |
| Laguna-S-2.1-DFlash (drafter) | no disponible | no disponible | OpenMDW-1.1 | Hugging Face (poolside) |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no publica evaluacion de calidad ("Coming soon"), por lo que no hay garantias documentadas sobre la perdida de precision frente al modelo bf16.
- La cuantizacion afecta solo a los expertos enrutados; el tronco queda en bf16, lo que limita el ahorro y exige mas VRAM de la que sugiere el tamano del archivo.
- El despliegue depende de un plugin y kernels no integrados en el arbol principal de radiance, y de hardware AMD RDNA4 con ROCm; no es portable a otros motores sin conversion.
- El tiering a host y disco implica latencia ligada al ancho de banda PCIe y requisitos de RAM y NVMe que pueden ser prohibitivos en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia OpenMDW-1.1: conviene revisar los terminos del archivo LICENSE.md del modelo base antes de uso comercial.
- La fecha de creacion del repositorio (2026-12-09) y el reducido numero de descargas (0) sugieren que se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/alexfromau/Laguna-S-2.1-iq4r-v4
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Drafter DFlash: https://huggingface.co/poolside/Laguna-S-2.1-DFlash
- Licencia: https://huggingface.co/poolside/Laguna-S-2.1/blob/main/LICENSE.md
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
