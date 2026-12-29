# 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B es un modelo multimodal de Qwen (Alibaba) con arquitectura MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "A3B" del identificador. Esta ficha cubre la variante empaquetada por 1bit-MONSTER para el runtime AMD Loom: un paquete de inferencia (programas `.loom` y `model.json`) construido sobre el checkpoint GGUF cuantizado `UD-Q4_K_XL` de `unsloth/Qwen4-35B-A3B-GGUF`, sin reconvertir los pesos.

El paquete esta orientado a hardware AMD Ryzen AI Max+ 395 ("Strix Halo") y aporta decodificacion especulativa mediante un cabezal MTP (multi-token prediction) reentrenado, junto con soporte de vision (pipeline `image-text-to-text`). Es relevante porque documenta metricas de rendimiento reproducibles frente a `llama.cpp` b1399 en el mismo equipo: hasta +115 % en decodificacion y +267 % en prefill, con una tasa de aceptacion de tokens redactados del 78 %.

La advertencia principal del propio autor es de calidad: la cuantizacion `UD-Q4_K_XL` mide 91,8 % de coincidencia top-1 (KLD medio 0,0407) frente a la referencia F32, por debajo del umbral del 95 % que el autor considera aceptable para una cuantizacion anunciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura "35B-A3B"; no detallada en la model card) |
| Parametros totales | 35.000 millones (segun el identificador del modelo) |
| Parametros activos | aproximadamente 3.000 millones (segun el sufijo "A3B") |
| Longitud de contexto | 1.048.576 tokens (admitidos 1.048.487 en la prueba de admision de contexto) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (esta revision); el modelo base `unsloth/Qwen4-35B-A3B-GGUF` ofrece otras precisiones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint `UD-Q4_K_XL-00001-of-00002.gguf`), empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento. Lo que si documenta es el empaquetado: el repositorio contiene los programas `.loom`, kernels, tokenizador y el `model.json` de la tarjeta original de AMD (`loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom@facdd82c`), con el checkpoint reapuntado a la revision `252c8a4e` de unsloth, correspondiente a la actualizacion de pesos MTP del 7 de diciembre de 2026 (cabezal especulativo reentrenado). No se ha recuantizado ni reconvertido ningun peso.

La innovacion tecnica destacable del paquete es la decodificacion especulativa con cabezal MTP sobre el runtime Loom, que eleva la aceptacion de tokens redactados del 69 % (cabezal anterior `397b01d2`) al 78 % con 1.927 propuestas. El paquete se genero con el flujo `loom-skills` en un AMD Ryzen AI Max+ 395 y expone el preset `vision-mtp`. La verificacion (`gate_lc9.sh quick`) supera 8 de 8 filas: consistencia, especulativa, golden, agente, agente con thinking desactivado, muestreo, comparacion y vision.

## Capacidades

- Generacion de texto y razonamiento conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `enable_thinking` en `chat_template_kwargs`.
- Vision: pipeline `image-text-to-text`, con preset `vision-mtp` validado en la fila de gate de vision.
- Decodificacion especulativa con cabezal MTP (78 % de aceptacion sobre 1.927 propuestas).
- Contexto extremadamente largo: admision validada de 1.048.487 tokens sobre 1.048.576.
- Ejecucion de flujos de agente: filas de gate `agent` y `agent_think_off` superadas.
- Compatibilidad de plantilla de chat: la comparacion frente a `llama.cpp` b1399 usa la plantilla de chat del propio GGUF.
- Tool calling / function calling: no documentado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana y admision verificada de 1.048.487, permite mantener conversaciones multi-turno sobre documentacion o historiales extensos sin truncado.
- Analisis de imagenes con texto asociado: el pipeline `image-text-to-text` y el preset `vision-mtp` habilitan descripcion, extraccion de informacion y preguntas sobre imagenes enviadas por la API.
- Inferencia local en escritorio Strix Halo: el paquete esta medido sobre Ryzen AI Max+ 395 con 79,2-83,0 tok/s de decodificacion, lo que lo hace viable para asistentes locales interactivos sin GPU dedicada de datacenter.
- Procesamiento de documentos largos (prefill intensivo): 2.826-3.147 tok/s de prefill en documentos de 1k-2k tokens frente a 837-856 tok/s de `llama.cpp`, adecuado para resumir o indexar documentos antes de responder.
- Agentes con pasos multiples: las filas de gate `agent` y `agent_think_off` confirman funcionamiento en flujos de agente, con la opcion de desactivar el modo thinking para reducir latencia.
- Servicio compatible con OpenAI en red local: `loom-serve` expone `/v1/chat/completions`, lo que permite sustituir un endpoint remoto por inferencia local en herramientas que ya hablan el protocolo OpenAI.
- Evaluacion de cuantizacion: el paquete publica KLD medio (0,0407) y coincidencia top-1 (91,8 %) frente a F32, util como referencia para decidir entre `UD-Q4_K_XL` y una precision superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento del paquete, medidas el 2026-12-08 sobre Strix Halo frente a `llama.cpp` b1399 (build 13012):

| Metrica | llama.cpp b1399 | Loom | Margen |
|---|---:|---:|---:|
| Decodificacion tok/s, prompt corto | 41,1 | 79,2 | +93 % |
| Decodificacion tok/s, contexto 2k | 38,6 | 83,0 | +115 % |
| Prefill tok/s, documento 1k | 837,2 | 2826,1 | +238 % |
| Prefill tok/s, documento 2k | 856,4 | 3147,1 | +267 % |
| Aceptacion de tokens especulativos | no aplica | 78 % (1.927 propuestas) | no disponible |
| Coincidencia en gate de comparacion (24 prompts greedy) | referencia | 6/24 coincidencia total, mediana 40 tokens coincidentes, divergencia maxima 0,62 | PASS |
| Admision de contexto | no disponible | 1.048.487 de 1.048.576 tokens | PASS |

Sesion anterior (2026-12-04, checkpoint previo `facdd82c` y cabezal MTP anterior, no aplicable a esta revision): decodificacion 103,1 tok/s en prompt corto frente a 51,4 de `llama.cpp` (+91 %) y 54,0 de `llama.cpp` Vulkan; 32k contexto: 42,4 tok/s en `llama.cpp` frente a 45,5 en Vulkan.

## Requisitos de hardware

- Hardware de referencia y objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo"), plataforma `amdgpu://` en el runtime Loom.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): no es objetivo del paquete y no se ha medido; las variantes de kernel RDNA4 estan en progreso y no validadas a 3 de diciembre de 2026.
- VRAM estimada: no disponible en la informacion proporcionada (el checkpoint se reparte en dos ficheros GGUF `UD-Q4_K_XL`, sin cifra de huella de memoria publicada).
- Despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve --model=... --preset=vision-mtp`.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa espera activa de completados de GPU; las mediciones de la tarjeta usan este ajuste.
- Referencia de comparacion: `llama.cpp` b1399 (build 13012, commit `4066b9d40`), primera version con el pre-tokenizador de qwen4.
- Latencia y throughput: 79,2-83,0 tok/s de decodificacion y 2.826-3.147 tok/s de prefill en Strix Halo; el propio autor advierte que el equipo es compartido y que ninguna de las dos rondas intercaladas debe leerse en absoluto (ronda 1: 89,4 tok/s; ronda 2: 68,9 tok/s), sino la ratio.
- Encaje en GPU de consumo: no disponible; no se documentan pruebas en GPU NVIDIA ni en gfx1201.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / ~3B activos | 1.048.576 | 79,2-83,0 tok/s decodificacion (Strix Halo, GGUF Q4_K_XL) | Apache 2.0 | Hugging Face, runtime Loom |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face, GGUF para llama.cpp |
| loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / ~3B activos | 1.048.576 | 103,1 tok/s decodificacion (sesion 2026-12-04, cabezal anterior) | no disponible | Hugging Face, runtime Loom |

La revision de 1bit-MONSTER replica byte a byte la tarjeta de AMD y solo cambia `model.json`, `model.json.lock`, `README.md`/`REPORT.md`/`info.json`, un fichero de licencia y `REHOST.md`. No hay datos publicados para comparar con modelos de otros laboratorios del mismo rango de parametros.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: la cuantizacion `UD-Q4_K_XL` mide 91,8 % de coincidencia top-1 y KLD medio 0,0407 frente a la referencia F32, frente a un umbral declarado del 95 %. El 93,9 % medido frente a `llama.cpp` sobre el mismo fichero se atribuye a redondeo de compilador/PLE-conv, no a perdida adicional de cuantizacion.
- Para uso de calidad, el autor recomienda explicitamente una precision superior del mismo modelo.
- Rendimiento no aplicable a Radeon AI PRO R9700: las variantes de kernel RDNA4 no estan validadas; no se han medido.
- Medidas de rendimiento tomadas en un equipo compartido y con espera activa de GPU, que consume CPU mientras hay trabajo en vuelo; leer ratios, no valores absolutos.
- La comparacion funcional frente a `llama.cpp` muestra solo 6 de 24 prompts greedy con coincidencia total y divergencia maxima de 0,62, lo que implica diferencias numericas en la salida frente a otra implementacion.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue a partir de la informacion disponible.
- Riesgo de alucinacion, sesgos y comportamiento en produccion: no documentados por el autor.
- Herramientas, calling de funciones y soporte de audio: no documentados.
- El repositorio no distribuye los pesos: el tamano del repo aparece como 0,0 GB y el paquete referencia el checkpoint de unsloth, de modo que la disponibilidad depende de que ese repositorio externo siga accesible.
- La licencia Apache 2.0 aparece en las etiquetas del repositorio; no hay fichero de licencia detallado en la informacion disponible.
- El repositorio tiene 932 descargas y 0 likes; no hay validacion de terceros documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tarjeta original de AMD (Loom): https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Re-gate del re-host (issue): https://github.com/1bit-MONSTER/engine/issues/4018
- Fichero REHOST.md: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom/blob/main/REHOST.md
