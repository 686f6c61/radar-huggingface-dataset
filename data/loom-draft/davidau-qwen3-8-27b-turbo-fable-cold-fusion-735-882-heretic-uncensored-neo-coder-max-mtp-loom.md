# loom-draft/DavidAU-Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-loom

## Resumen

`loom-draft/DavidAU-Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) para el checkpoint GGUF cuantizado Q4_K_M del modelo base `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF`, un fine-tune de la familia Qwen3 de 27B orientado a generación de código y con ajustes de censura ("uncensored"). El paquete no modifica los pesos: los programas `.loom` se generan automáticamente con `loom-port` (sin LLM en el bucle) para servir el mismo GGUF a través del runtime `hrx-loom` de AMD/ROCm.

Su relevancia es de infraestructura más que de modelado: demuestra la ejecución de un GGUF de 27B sobre GPU integrada AMD Strix Halo (límite de 85 W) con una API compatible con OpenAI, y publica una comparativa frente a `llama.cpp` ROCm en la que Loom gana en prefill de documentos de 1k–16k tokens (hasta +20 %) pero pierde en decode (3,6–3,8 tok/s frente a ~11–12 tok/s de llama.cpp, es decir, un 66–69 % por debajo).

El proyecto está en estado de borrador: el runtime publicado (`hrx-loom` 0.3.0 y Lemonade) todavía no puede servir estos programas y hay que compilar `loom-serve` desde un commit concreto de `loom-port`. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (fine-tune de DavidAU); detalles internos del checkpoint base no disponibles en la información proporcionada |
| Parametros totales | 27B (según el nombre del modelo; no se publica desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición en el preset de Loom (el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (único publicado en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programa Loom `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete Loom no contiene pesos nuevos: referencia y sirve el GGUF `Qwen3.8-27B-TurboFCFusion-735-882-Here-Uncen-NEO-CODER-MAX-Q4_K_M.gguf` del repositorio de DavidAU, un fine-tune de un modelo de la familia Qwen3 de 27B. Por el nombre del checkpoint se deduce que el fine-tune está orientado a código ("NEO-CODER"), con ajustes de estilo ("TURBO", "Cold Fusion", "735-882") y un proceso de eliminación de rechazos ("Heretic-Uncensored"). No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineamiento.

La innovación técnica del paquete es el propio runtime: `loom-port` genera programas `.loom` a partir del GGUF y `hrx-loom` los ejecuta sobre ROCm/AMD Strix Halo con una API `/v1/chat/completions` de estilo OpenAI. El preset activa espera activa de finalización de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). La decodificación especulativa no está disponible: el GGUF no incluye cabeza MTP utilizable y no hay drafter publicado para este modelo exacto, por lo que la comparativa se hizo sin drafting en ambos motores.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Generación de código: el checkpoint base está etiquetado como "NEO-CODER" y "CODER-MAX".
- Contexto de hasta 40.960 tokens por petición en el preset; la comparativa con llama.cpp usa 65.536 tokens de ventana.
- Concurrencia limitada a 1 petición simultánea en el preset.
- Salida máxima de 4.096 tokens (`max_tokens` del preset).
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking y esfuerzo de razonamiento: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Audio: no aplica.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Procesamiento de documentos largos en local: el prefill de Loom alcanza 357,8–416,6 tok/s entre 1k y 8k tokens (hasta +20 % frente a llama.cpp ROCm), lo que lo hace adecuado para resumir o indexar documentos de decenas de miles de tokens en un equipo Strix Halo de 85 W.
- Asistencia de código en estación de trabajo AMD: el fine-tune está orientado a código y se sirve con API OpenAI, por lo que puede conectarse a extensiones de editor o scripts de generación de código sin GPU discreta.
- Evaluación de stacks de inferencia ROCm: el paquete incluye metodología reproducible (medianas de 3 sesiones, mismo runner y prompts, comparativa con `llamacpp-rocm/b1412`) y sirve como banco de pruebas para medir prefill y decode en Strix Halo.
- Prototipado de agentes conversacionales de un solo usuario: la API compatible con OpenAI y el contexto de 40.960 tokens permiten conversaciones multi-turno largas, aunque con un único slot concurrente.
- Generación de texto sin filtros editoriales: el ajuste "Heretic-Uncensored" del checkpoint base apunta a casos donde se necesita evitar rechazos por contenido, con la advertencia de que no hay evaluación de seguridad publicada.
- Integración en Lemonade: el paquete se instala con `lemonade pull`, lo que facilita desplegarlo en entornos que ya usan Lemonade como servidor local (con la salvedad de que la versión publicada aún no soporta estos programas).

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D08), límite de 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 3,8 | -69 % |
| Decode tok/s, contexto 2k | 3,8 | -68 % |
| Decode tok/s, contexto 32k | 3,6 | -66 % |
| Prefill tok/s, documento 1k | 357,8 | +7 % |
| Prefill tok/s, documento 2k | 393,5 | +14 % |
| Prefill tok/s, documento 8k | 416,6 | +20 % |
| Prefill tok/s, documento 16k | 365,7 | +9 % |
| Prefill tok/s, documento 32k | 269,4 | -13 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa, tokens aceptados | No aplica | No aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El roofline no se calculó ("not computed").

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un Q4_K_M de 27B, que en la práctica ronda los 16–17 GB de pesos, pero la model card no publica el dato.
- GPU objetivo: AMD Strix Halo (GPU integrada), medido en runners DevLab Dispatch con límite de 85 W.
- Compatibilidad con GPU consumer: el paquete está pensado para Strix Halo vía ROCm; no se indica soporte para NVIDIA ni para RTX 4090.
- Despliegue: `hrx-loom` 0.3.0 (`loom-fetch` + `loom-serve`) o Lemonade (`lemonade pull`). Requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` porque la versión publicada de hrx-loom 0.3.0 y Lemonade aún no sirven estos programas.
- Latencia y throughput: decode de 3,6–3,8 tok/s y prefill de 269,4–416,6 tok/s según longitud del documento, con espera activa de GPU y pool fijo; concurrencia de 1 petición.
- No se publican requisitos de CPU, RAM del sistema ni tamaño del pool de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom + GGUF Q4_K_M de DavidAU) | 27B | 40.960 tokens (preset) | Decode 3,6–3,8 tok/s; prefill 269,4–416,6 tok/s en Strix Halo | MIT | Publicado, runtime en estado borrador |
| Mismo GGUF en llama.cpp ROCm `b1412` | 27B | 65.536 tokens (`-c 65536`) | Decode ~11–12 tok/s (implícito en el margen de -66/-69 %); prefill inferior a Loom en 1k–16k | MIT (según el paquete) | Disponible |
| Checkpoint base `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF` | 27B | No disponible | No disponible | MIT | Disponible en Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros fine-tunes de Qwen3 de 27B) en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` provienen de `loom-port` `85a695125d` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Rendimiento de decode muy bajo: 3,6–3,8 tok/s, un 66–69 % por debajo de llama.cpp ROCm en el mismo hardware, lo que limita su uso interactivo.
- Concurrencia de 1 petición y salida máxima de 4.096 tokens en el preset.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y parámetros de muestreo sin determinar en la model card.
- Riesgo de alucinación y sesgos: no se publican evaluaciones de seguridad, sesgo ni calidad; el ajuste "Heretic-Uncensored" implica ausencia de filtros de rechazo, lo que exige moderación propia en producción.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base de DavidAU antes de uso comercial.
- Medido únicamente en Strix Halo a 85 W con runners DevLab; los runners varían entre sesiones y el margen de ruido es de ±3 %.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50515342689
