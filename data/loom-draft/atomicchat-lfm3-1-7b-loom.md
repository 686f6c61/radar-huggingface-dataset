# loom-draft/AtomicChat-LFM3-1.7B-loom

## Resumen

AtomicChat-LFM3-1.7B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-draft a partir del checkpoint GGUF AtomicChat/LFM3-1.7B-GGUF, concretamente el fichero `LFM3-1.7B-AD-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de despliegue generado con la herramienta loom-port (sin LLM en el bucle) para ejecutar el modelo base sobre GPUs AMD mediante el runtime hrx-system/loom-serve.

El modelo subyacente pertenece a la familia LFM3 de 1.7B parametros de LiquidAI, orientada a ejecucion local en hardware modesto. El paquete anade una capa de servicio compatible con la API OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset.

Su relevancia es acotada pero tecnica: documenta el rendimiento de un motor alternativo a llama.cpp sobre AMD Strix Halo (decode de 146,8 tok/s en prompt corto y 114,8 tok/s con 32k de contexto), aunque el propio autor lo marca como runtime en borrador y sin evidencia de correccion en las puertas de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 1,7B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | AtomicChat/LFM3-1.7B-GGUF (`LFM3-1.7B-AD-Q4_K_M.gguf`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un paquete de ejecucion: programas `.loom` y una tarjeta `model.json` generados por loom-port (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`), con backports de runtime propios. El checkpoint GGUF subyacente se usa sin modificar. No se documenta en la informacion disponible la arquitectura interna del modelo LFM3-1.7B, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: un motor de inferencia para AMD (Strix Halo) con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete expone un servidor con API estilo OpenAI y soporte de `loom-fetch` para descargar el modelo desde Hugging Face. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con esquema OpenAI.
- Contexto largo: 40.960 tokens por peticion, con prefill medido hasta 32k documentos.
- Tool calling / function calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado.
- Razonamiento multi-paso y agentes: no disponible.
- Vision: no aplicable (sin entrada de imagen).
- Audio: no aplicable (sin entrada ni salida de audio).
- Multilingue: no disponible; no se declaran idiomas soportados.
- Sampling: estado "not determined".
- Decodificacion especulativa: no aplicable (sin drafter).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Chat local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde en formato OpenAI, lo que permite sustituir un endpoint en desarrollo sin reescribir el cliente.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y prefill de 1.034,8 tok/s a 32k, es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye metodologia reproducible frente a llama.cpp ROCm `b1410` sobre los mismos prompts, util para medir el estado de Loom en hardware AMD.
- Prototipado de asistentes conversacionales de baja latencia: decode de 146,8 tok/s en prompt corto permite respuestas casi inmediatas en un unico flujo.
- Integracion en pipelines de CI para validar kernels y runtime: las puertas `kernel_tests`, `golden`, `compare` y `kl` sirven como marco de verificacion de correctitud del motor.
- Despliegue en entornos con restricciones de licencia permisiva: al ser MIT tanto el paquete como el modelo base, se puede incorporar en productos internos sin obligaciones copyleft.
- Pruebas de inferencia en un solo usuario: al limitar a 1 peticion concurrente, encaja en escenarios de escritorio o estacion de trabajo individual, no en servicios multiinquilino.

## Benchmarks y rendimiento

Mediciones del autor frente a llama.cpp ROCm `b1410`, mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, mediana de 6 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 146,8 | +0 % | — |
| Decode tok/s, contexto 2k | 143,7 | +2 % | — |
| Decode tok/s, contexto 32k | 114,8 | +3 % | — |
| Prefill tok/s, documento 1k | 5279,3 | -3 % | — |
| Prefill tok/s, documento 2k | 4612,5 | -9 % | — |
| Prefill tok/s, documento 8k | 2948,4 | -41 % | — |
| Prefill tok/s, documento 16k | 1844,0 | -59 % | — |
| Prefill tok/s, documento 32k | 1034,8 | -74 % | — |
| 4 streams, decode agregado | no medido | no medido | — |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: Loom se sirve con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ningun motor. Un margen dentro de +-3 % se considera empate. Roofline no calculado. Medicion del 2026-12-17 en runner X2-LA03-S03-D05.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,7B parametros en Q4_K_M el peso ronda el orden de 1 GB, pero el autor no publica cifra de VRAM.
- GPU recomendadas: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D05) es el unico hardware con mediciones publicadas; el backend es `amdgpu://`.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system, no se menciona soporte para NVIDIA ni Apple.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port con bazel), Lemonade (`lemonade pull loom-draft/AtomicChat-LFM3-1.7B-loom`) y descarga con `loom-fetch`.
- Latencia y throughput: decode de 146,8 tok/s en prompt corto y 114,8 tok/s a 32k de contexto; prefill de 5279,3 tok/s a 1k y 1034,8 tok/s a 32k, segun las mediciones del autor.
- Requisito de compilacion: hasta que exista una release de hrx-loom con la revision, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-LFM3-1.7B-loom | 1,7B | 40.960 tokens | 146,8 tok/s decode (Strix Halo) | MIT | Paquete Loom en Hugging Face |
| AtomicChat/LFM3-1.7B-GGUF | 1,7B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| LFM3-1.7B (LiquidAI) | 1,7B | no disponible | no disponible | no disponible | Modelo base referenciado en la peticion de ejemplo |
| llama.cpp ROCm `b1410` ejecutando el mismo GGUF | 1,7B | 65.536 (configurado con `-c 65536`) | Base de comparacion (margenes de la tabla anterior) | MIT (herramienta) | Open source |

La comparativa de rendimiento se limita al mismo GGUF sobre dos motores; no hay datos de calidad frente a otros modelos de 1,7B en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generan con loom-port `c78994a957`; las versiones publicadas hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y requieren compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificacion token a token frente a la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion; no apto para servicios multiinquilino sin cambios.
- Maximo de 4.096 tokens de salida por peticion segun el preset.
- Prefill degradado en contextos largos: -41 % a 8k, -59 % a 16k y -74 % a 32k frente a llama.cpp.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, lo que limita el throughput maximo.
- Capacidades sin determinar: tool calling, razonamiento y sampling figuran como "not determined"; no asumir soporte en produccion.
- Idiomas no declarados; riesgo de comportamiento deficiente fuera del idioma principal del modelo base, que no se especifica.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos ni tasas de alucinacion del modelo base.
- Licencia MIT declarada en el paquete; la licencia del modelo base LFM3-1.7B no se detalla en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- Repositorio con 0,0 GB declarados y 85 descargas: el paquete no incluye los pesos en el propio repo, se resuelven via `loom-fetch`.
- Mediciones de un unico tipo de hardware (AMD Strix Halo a 85 W); no son extrapolables a otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/LFM3-1.7B-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 49987073188): https://github.com/loom-fun/loom-port/actions/runs/49987073188
