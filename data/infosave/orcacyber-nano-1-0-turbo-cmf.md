# infosave/OrcaCyber-Nano-1.0-Turbo-cmf

## Resumen

OrcaCyber-Nano-1.0-Turbo-cmf es una cuantización de 4 bits (esquema q4tp) del modelo OrcaCyber-Nano-1.0 de OrcaRouter, un modelo de 27 000 millones de parámetros orientado a seguridad defensiva construido sobre la arquitectura Qwen3.8-27B. El paquete lo publica el usuario infosave en formato CMF, un contenedor propio del motor de inferencia cortiq (Rust, sin Python ni frameworks de ML), e incorpora una cabecera "turbo" que mantiene la memoria de dispositivo fija en prompts largos.

La relevancia de esta variante está en la gestión de memoria: según la model card, en una tarjeta de 16 GB lee prompts de 64 000 tokens ocupando 14,8 GB de VRAM y decodifica a 26 tok/s, mientras que el fichero estándar agota la memoria a partir de 16 000 tokens en esa misma tarjeta. Además aprovecha la cabeza MTP (multi-token prediction) del modelo base para decodificación especulativa, con aproximadamente el doble de velocidad en código, y ofrece un drafter DFlash opcional.

El modelo está etiquetado para inglés, ruso y chino, con contexto configurable hasta 131 072 tokens mediante `CMF_MAX_SEQ`, y se distribuye bajo licencia "other" con nombre "qwen" enlazada al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.8-27B, según model card) |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131 072 tokens configurables (`CMF_MAX_SEQ`); 32 768 por defecto en servidor |
| Tipos de cuantizacion | 4-bit q4tp (CMF); drafter DFlash 2 también en 4-bit |
| Idiomas soportados | en, ru, zh |
| Licencia | other (license_name: qwen) |
| Formato de pesos | CMF (contenedor de cortiq); fichero principal 14,3 GB, drafter DFlash 1,3 GB |
| Tamano del repo | 15,6 GB |
| Libreria | cortiq |
| Modelo base | orcarouter/OrcaCyber-Nano-1.0 |

## Arquitectura y entrenamiento

La model card indica que los pesos provienen de OrcaCyber-Nano-1.0, un modelo de 27B de OrcaRouter para trabajo de seguridad defensiva con arquitectura Qwen3.8-27B. Esta publicación es una cuantización de 4 bits en formato CMF, no un reentrenamiento: no se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible.

La innovación técnica destacable es la cabecera "turbo", que mantiene la memoria de dispositivo en su sitio durante prompts largos (evitando el crecimiento de VRAM que sufre el fichero estándar), junto con el uso de la cabeza MTP del propio modelo para generar tokens borrador y acelerar la decodificación. Opcionalmente se puede añadir un drafter DFlash 2 (1,3 GB) para CUDA, descrito como algo más rápido en código. El motor cortiq implementa además un servidor compatible con la API de OpenAI y soporte para Vulkan, DX12, Metal y CUDA.

## Capacidades

- Generación de texto con modo de razonamiento: por defecto el modelo razona antes de responder; `--no-think` o `enable_thinking: false` solicitan respuesta directa.
- Decodificación especulativa mediante la cabeza MTP integrada (activa con `temperature: 0` o `--greedy`), con aproximadamente el doble de velocidad en código según la model card.
- Soporte de tool calling en el endpoint `/v1/chat/completions` (campo `tools`).
- Streaming de respuestas (`stream: true`).
- Contexto largo: hasta 131 072 tokens con `CMF_MAX_SEQ`, con gestión de memoria fija en prompts largos gracias a la cabecera turbo.
- Multilingüe en inglés, ruso y chino.
- Orientación específica a seguridad defensiva (ciberseguridad), según la descripción del modelo base.
- Continuación de texto mediante `/v1/completions`.

## Casos de uso

- Análisis de incidentes de seguridad: el modelo está especializado en seguridad defensiva y admite prompts largos (hasta 131 072 tokens), por lo que puede procesar informes de incidentes, volcados de logs o alertas completas en una sola pasada con `--prompt-file incident.txt`.
- Triaje de alertas SIEM en local: con el servidor compatible con OpenAI, se puede integrar en un pipeline que envíe alertas y reciba resúmenes o clasificaciones sin salir de la máquina, algo relevante cuando los datos son sensibles.
- Revisión de código con velocidad mejorada: la decodificación especulativa con MTP duplica la velocidad en código (111–117 tok/s en RTX 3090 con drafts), lo que lo hace adecuado para revisión de parches o generación de código en entornos CUDA.
- Despliegue en estaciones de trabajo con GPU de 16 GB: la cabecera turbo permite trabajar con documentos de decenas de miles de tokens en tarjetas como la RTX 2000 Ada, donde el fichero estándar agota la VRAM a partir de 16 000 tokens.
- Asistente conversacional multi-turno local: el servidor mantiene el modelo cargado (frente a los ~8 s de recarga de `cortiq run`) y solo relee lo nuevo en turnos que continúan la conversación, lo que reduce latencia en chats largos.
- Documentación y resúmenes multilingües: con soporte de inglés, ruso y chino, puede resumir informes técnicos en esos idiomas (el ejemplo de la model card es precisamente resumir un informe).
- Automatización con herramientas: el soporte de `tools` en la API permite construir agentes que invoquen funciones externas (por ejemplo, consultas a un SIEM o a un gestor de tickets) desde un servidor local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de rendimiento de inferencia en una NVIDIA RTX 2000 Ada (16 GB, 70 W) con Vulkan, mediante `cortiq bench --core`, con 60 tokens generados tras un prompt de la longitud indicada:

| Metrica | Valor |
|---|---|
| Prompt de 64 000 tokens, VRAM pico | 14,8 GB (turbo) |
| Decodificacion en 16 GB a 64 000 tokens | 26,0 tok/s (turbo) |
| Prompt maximo en 16 GB, fichero estandar | agota memoria desde 16 000 tokens |
| RTX 3090, CUDA, decodificacion plana | 49 tok/s |
| RTX 3090, CUDA, con drafts MTP en codigo | 111–117 tok/s |
| Lectura de prompts (cortiq 0.8.64+) | 98–112 tok/s |
| Carga del modelo en GPU | ~8 s para 14 GB |

La tabla comparativa estándar frente a turbo aparece como imagen en el repositorio (`assets/compare_en.png`); los valores completos de la columna turbo no están disponibles en el texto extraído.

## Requisitos de hardware

- VRAM estimada: el fichero principal pesa 14,3 GB en 4 bits, por lo que requiere al menos ~15 GB de VRAM para cargarse completo en GPU; la model card demuestra funcionamiento en una tarjeta de 16 GB con 64 000 tokens de prompt (14,8 GB pico).
- GPU recomendadas: NVIDIA RTX 2000 Ada (16 GB) validada con Vulkan; RTX 3090 validada con CUDA (49 tok/s plana, 111–117 tok/s con drafts en código). No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (validado en RTX 2000 Ada y RTX 3090). No hay datos sobre tarjetas de 8 o 12 GB.
- Opciones de despliegue: motor cortiq (Rust) con `cortiq run` y `cortiq serve` (API compatible con OpenAI); backends Vulkan, DX12, Metal y CUDA (`--features cuda`, cortiq 0.8.69 o posterior). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~8 s de carga del modelo; lectura de prompts a 98–112 tok/s (cortiq 0.8.64+); decodificación de 26 tok/s en 16 GB con 64 000 tokens de contexto y de 49 a 117 tok/s en RTX 3090 según uso de drafts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| OrcaCyber-Nano-1.0-Turbo-cmf | 27B | hasta 131 072 | other (qwen) | CMF / cortiq | Cabecera turbo, MTP, 4 bits |
| OrcaCyber-Nano-1.0 (estandar, mismo formato) | 27B | no disponible | other (qwen) | CMF / cortiq | Agota VRAM en 16 GB desde 16 000 tokens |
| OrcaCyber-Nano-1.0 (modelo base original) | 27B | no disponible | qwen | no disponible | Pesos sin cuantizar de OrcaRouter |
| Qwen3.8-27B (arquitectura de referencia) | 27B | no disponible | no disponible | no disponible | Solo se cita como arquitectura; sin datos de comparación |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de lenguaje generativo es aplicable la advertencia habitual, especialmente en dominios de seguridad donde los errores pueden tener consecuencias graves.
- Idiomas: solo se declaran inglés, ruso y chino; el rendimiento en castellano no está verificado.
- Licencia: "other" con nombre "qwen"; las condiciones exactas remiten al enlace del modelo base. Es necesario revisar los términos antes de uso comercial.
- El servidor `cortiq serve` no comprueba API key y por defecto escucha en todas las interfaces; hay que usar `--host 127.0.0.1` para mantenerlo local.
- El modo de razonamiento está activado por defecto y consume tokens adicionales; con `--max-tokens` por defecto de 256 puede truncar respuestas si no se ajusta.
- `CMF_MAX_SEQ` vale 32 768 por defecto; si se necesitan documentos más largos hay que configurarlo explícitamente.
- Pasado el "sello" de un documento largo, un turno nuevo relee la conversación completa, lo que aumenta la latencia.
- El ecosistema es propietario (formato CMF y motor cortiq en Rust): no hay integración documentada con vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El drafter DFlash solo está disponible en CUDA.
- El modelo está orientado a seguridad defensiva; no hay información sobre salvaguardas frente a usos ofensivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/OrcaCyber-Nano-1.0-Turbo-cmf
- Modelo base: https://huggingface.co/orcarouter/OrcaCyber-Nano-1.0
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Variante relacionada citada (Qwen3.8-27B Turbo): https://huggingface.co/infosave/Qwen3.8-27B-Turbo-cmf
