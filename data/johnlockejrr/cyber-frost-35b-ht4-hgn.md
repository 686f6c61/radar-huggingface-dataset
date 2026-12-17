# johnlockejrr/Cyber-Frost-35B-ht4-HGN

## Resumen

Cyber-Frost-35B-ht4-HGN es un paquete de pesos cuantizados en formato nativo Halogen (`.hgn`) del modelo Cyber-Frost-35B, una variante de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, con 1M de contexto) derivada por Blackfrost-AI mediante modificacion de pesos de dominio (Domain Weight Modification, DWM) orientada a ciberseguridad. El paquete lo publica el usuario johnlockejrr en Hugging Face y esta pensado especificamente para servidores AMD Strix Halo (`gfx1151`) que ejecuten `halogen-flash-server`.

La relevancia de este artefacto es que ofrece un modelo MoE de 35B en un unico checkpoint de 18,4 GB (HT4, 4 bits por peso, codebook `pk16`), acompanado de una tabla n-gram de 20,5 GB, un cabezal de borrador de 510 MB para decodificacion especulativa y una torre de vision opcional de 893 MB. Esto permite ejecutar un modelo de contexto largo en hardware de consumo con memoria unificada (Ryzen AI / Radeon) sin depender de GPU NVIDIA ni de formatos como GGUF o safetensors.

Es importante advertir que estos pesos no cargan en Transformers, vLLM ni llama.cpp: solo funcionan con `halogen-flash-server` (0.22.0+, y 0.22.4+ para el draft head v2). El modelo base conserva MTP y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP y vision preservados |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | HT4 (4 bits por peso, trellis-coded, codebook id 3 / pk16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (checkpoint principal, n-gram, drafter v2, vision) |
| Tamano del repo | 40,3 GB |
| Libreria de inferencia | halogen (`halogen-flash-server`) |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B (derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, ventana de contexto de 1M tokens y soporte de prediccion multi-token (MTP). Sobre esa base, Blackfrost-AI aplico Domain Weight Modification (DWM) en BF16 con un proceso denominado "zero-Gemini xhigh cyber-healed", orientado a tareas de ciberseguridad. La model card indica que el modelo base conserva MTP y vision.

La conversion a Halogen HT4 se realizo con la herramienta `bf16-to-hgn 0.1.0` (CUDA) bajo el perfil `ht4` y la politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El tronco y los expertos enrutados se codifican con trellis a 4 bits por peso; la tabla n-gram (PLE de capa 1) se lee a traves de cache de ficheros y no se mantiene residente. El diseno incluye decodificacion especulativa mediante un cabezal de borrador MTP (`drafter-v2`), donde el borrador propone y el modelo principal verifica. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo `reasoning_effort="xhigh"` (segun las evaluaciones del autor del modelo base).
- Razonamiento matematico y STEM: el autor reporta 90,46% en STEM-922 (834/922) y mejoras sobre el modelo stock en AIME, MATH-500, HumanEval, SecEval y GPQA.
- Generacion de codigo y evaluacion de seguridad de codigo (HumanEval, SecEval).
- Ciberseguridad aplicada: 10/10 en el conjunto Cyber-10 ANS+OPER segun el autor.
- Vision: torre de vision opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB) preservada del modelo base.
- Decodificacion especulativa con cabezal MTP (`drafter-v2`).
- Contexto largo de hasta 1M tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de seguridad de codigo en local: el modelo puede revisar fragmentos de codigo y senalar patrones de vulnerabilidad (tipo SecEval) sin enviar codigo propietario a la nube, gracias a que corre en un unico host Strix Halo con 18,4 GB de checkpoint.
- Asistencia en operaciones de ciberseguridad: clasificacion y explicacion de comandos, scripts y artefactos (conjunto Cyber-10 ANS+OPER reportado por el autor), usando el modo `reasoning_effort="xhigh"` para tareas de analisis.
- Razonamiento STEM y matematicas de nivel avanzado: resolucion de problemas tipo AIME y MATH-500 con 90,46% en STEM-922, adecuado para tutoria tecnica o generacion de soluciones verificables.
- Generacion de codigo asistida en entornos air-gapped: al no requerir GPU NVIDIA ni acceso a red, encaja en estaciones de trabajo AMD Ryzen AI para autocompletado y refactorizacion.
- Procesamiento de documentos largos: con 1M de contexto puede resumir o consultar repositorios, logs extensos o informes tecnicos completos en una sola pasada.
- Analisis de imagenes tecnicas: con la torre de vision opcional puede interpretar capturas, diagramas o interfaces para tareas de soporte y documentacion.
- Despliegue en servidor de inferencia local con decodificacion especulativa: usando `halogen-flash-server` 0.22.4+ y el drafter v2 para reducir latencia en generacion interactiva.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base (Blackfrost-AI/Cyber-Frost-35B) y no se han re-medido sobre este paquete HGN:

| Benchmark | Cyber-Frost-35B (BF16, autor) | Notas |
|---|---|---|
| STEM-922 | 90,46% (834/922) | Reportado por el autor |
| Cyber-10 ANS+OPER | 10/10 | Reportado por el autor |
| AIME | Mejora sobre stock | Sin cifra concreta en la informacion disponible |
| MATH-500 | Mejora sobre stock | Sin cifra concreta en la informacion disponible |
| HumanEval | Mejora sobre stock | Sin cifra concreta en la informacion disponible |
| SecEval | Mejora sobre stock | Sin cifra concreta en la informacion disponible |
| GPQA | Mejora sobre stock | Sin cifra concreta en la informacion disponible |

No se han publicado resultados de benchmarks especificos para esta cuantizacion HT4 HGN en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: checkpoint principal de 18,4 GB; tabla n-gram de 20,5 GB (no residente, via cache de ficheros); drafter v2 de 510 MB; torre de vision opcional de 893 MB. El repo completo ocupa 40,3 GB.
- GPU objetivo: AMD Strix Halo (`gfx1151`, Ryzen AI / Radeon) con ROCm; el formato `.hgn` esta disenado para esta plataforma.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este formato; los pesos no cargan en vLLM, llama.cpp ni Transformers.
- Opciones de despliegue: exclusivamente `halogen-flash-server` (version 0.22.0+, y 0.22.4+ para el draft head v2), tipicamente en contenedor Podman. Se recomienda descargar con `hf download johnlockejrr/Cyber-Frost-35B-ht4-HGN --local-dir ~/halogen-models-cyber-frost`.
- Latencia y throughput: no disponible en la informacion proporcionada. La decodificacion especulativa con drafter v2 esta pensada para mejorar la velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-ht4-HGN (este) | 35B MoE / 3B activos | 1M | Halogen `.hgn` HT4 | Apache-2.0 | Hugging Face, solo halogen-flash-server |
| Blackfrost-AI/Cyber-Frost-35B | 35B MoE / 3B activos | 1M | BF16 safetensors | Apache-2.0 | Hugging Face, stack Basalt/SGLang/vLLM |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | 1M | safetensors | Apache-2.0 | Hugging Face, amplio soporte |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B MoE / 3B activos | 1M | Halogen `.hgn` HT4 | Apache-2.0 | Hugging Face, halogen-flash-server |

La diferencia clave frente a las alternativas es el formato: este paquete solo es utilizable en el ecosistema Halogen sobre Strix Halo, mientras que el BF16 original y el modelo stock de Qwen ofrecen compatibilidad con el stack estandar (Transformers, vLLM, SGLang). Frente al pack stock de peonist, este incorpora la modificacion de dominio de ciberseguridad de Blackfrost.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas equivalentes; requieren `halogen-flash-server` 0.22.0+ (0.22.4+ para drafter v2).
- Plataforma restringida: disenado para AMD Strix Halo (`gfx1151`) con ROCm; no hay soporte documentado para GPU NVIDIA.
- El drafter incluido es el MTP de peonist (`drafter-v2`), no el DFlash2 BF16 de Blackfrost, que no es compatible con el servidor Halogen actual para Qwen4.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad especificas para esta cuantizacion; la cuantizacion a 4 bits puede degradar ligeramente el rendimiento respecto al BF16.
- El autor del modelo base reporta un "residual refusal floor" en algunos conjuntos de red-team, por lo que recomienda controles de politica a nivel de aplicacion.
- Las cifras de benchmarks corresponden al modelo BF16 original y no se han re-medido en este paquete HGN.
- No se dispone de informacion sobre sesgos conocidos ni sobre el conjunto de idiomas soportados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y del modelo stock de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-ht4-HGN
- Modelo base (Blackfrost): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo stock (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Halogen stock de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
