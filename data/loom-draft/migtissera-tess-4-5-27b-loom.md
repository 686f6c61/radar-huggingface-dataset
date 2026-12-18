# loom-draft/migtissera-Tess-4.5-27B-loom

## Resumen

`loom-draft/migtissera-Tess-4.5-27B-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF no modificado `migtissera/Tess-4.5-27B-GGUF` en su variante `Q4_K_M`. No es un modelo nuevo: es un artefacto de portabilidad generado con la herramienta `loom-port` (commit `c78994a957`), que produce programas `.loom` y una tarjeta `model.json` para ejecutar el modelo sobre GPUs AMD, en concreto los aceleradores Strix Halo (APUs con memoria unificada).

El interes practico del paquete es que ofrece una alternativa de inferencia al stack habitual (llama.cpp ROCm) con mediciones publicadas en hardware Strix Halo a 85 W: mejor prefill (hasta +45 % en documentos de 8k tokens) y decode practicamente empatado (+2 % en contexto corto, -5 % en 32k). El paquete esta marcado explicitamente como *draft runtime*: requiere compilar `loom-serve` desde el mismo commit de `loom-port`, porque la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo.

Al tratarse de un artefacto de portabilidad, la informacion disponible se centra en el runtime y sus benchmarks, no en la arquitectura o el entrenamiento del modelo base, que no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Tess-4.5-27B, de migtissera) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Tess-4.5-27B (tipo de transformer, numero de capas, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa) en la informacion proporcionada. El paquete Loom no modifica el checkpoint: sirve el GGUF `Tess-4.5-27B-Q4_K_M.gguf` tal cual, traduciendo su grafo de computo a programas `.loom` mediante `loom-port`.

Lo que si documenta la model card es la capa de ejecucion: `loom-serve` expone una API compatible con OpenAI, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` (formato OpenAI).
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por preset.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / thinking mode: no determinado.
- Razonamiento con esfuerzo configurable (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta, segun la model card).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter ni cabezal MTP).
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete permite servir un modelo de 27B cuantizado en Q4_K_M aprovechando la memoria unificada del chip, con una API compatible con OpenAI que cualquier cliente existente puede consumir.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 377-501 tok/s medido en Strix Halo, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens sin salir del equipo.
- Evaluacion comparativa de runtimes AMD: el paquete incluye benchmarks frente a llama.cpp ROCm `b1411` con la misma GPU, el mismo GGUF y los mismos prompts, lo que lo convierte en una referencia reproducible para medir el rendimiento de Loom en cargas de prefill y decode.
- Prototipado de aplicaciones sobre ROCm: al exponer una API estilo OpenAI, se puede integrar en pipelines de desarrollo que ya hablan ese protocolo y migrar despues a otro backend sin cambiar el codigo cliente.
- Inferencia de un solo usuario en escritorio o estacion de trabajo: la configuracion de 1 peticion concurrente y 4.096 tokens de salida encaja con escenarios de uso individual (chat, redaccion asistida, analisis de codigo puntual) mas que con servicios multiusuario.
- Base para portar otros checkpoints GGUF a Loom: el flujo `loom-port` + `loom-fetch` + `loom-serve` documentado aqui sirve de plantilla para empaquetar y servir otros modelos GGUF en el mismo runtime.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para AMD Strix Halo (DevLab Dispatch, limite de 85 W), comparando Loom frente a llama.cpp ROCm `b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 478,1 | +43 % |
| Prefill tok/s, documento 2k | 497,1 | +44 % |
| Prefill tok/s, documento 8k | 501,6 | +45 % |
| Prefill tok/s, documento 16k | 444,5 | +33 % |
| Prefill tok/s, documento 32k | 377,0 | +22 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, 1 para el resto); sin barrido de ajuste en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecucion estimado en +-3 %. Medicion del 17-12-2026 en runner X2-LA03-S04-D08. Roofline no calculado. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un 27B en Q4_K_M, por lo que el peso ronda el rango de ~15-17 GB, pero la model card no publica la cifra exacta ni el consumo del pool de Loom.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete esta generado contra `ROCm/hrx-system`.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`), o Lemonade mediante `lemonade pull loom-draft/migtissera-Tess-4.5-27B-loom` (con la advertencia de que la version publicada de hrx-loom 0.3.0 no puede servirlo todavia).
- Latencia y throughput: 13,4 tok/s de decode en contexto corto y 478-501 tok/s de prefill en documentos de 1k-8k, medidos a 85 W en Strix Halo.
- Memoria: opcion `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/migtissera-Tess-4.5-27B-loom | 27B (Q4_K_M) | 40.960 tokens | 13,4 tok/s decode; 478-501 tok/s prefill en Strix Halo | MIT | Paquete Loom (draft runtime) |
| migtissera/Tess-4.5-27B-GGUF (modelo base) | 27B | no disponible | no disponible | MIT | GGUF en Hugging Face |
| Mismo GGUF en llama.cpp ROCm b1411 | 27B (Q4_K_M) | 65.536 configurado en la comparativa | Decode ~igual (+-2 %); prefill 22-45 % inferior | MIT | Runtime ampliamente disponible |

No se dispone de datos de otros modelos comparables de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas generados requieren `loom-serve` compilado desde el commit `c78994a957` de `loom-port`; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos todavia.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter para este modelo.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida por preset.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la soporte.
- Tool calling, razonamiento y muestreo: no determinados; no asumir su funcionamiento en produccion sin validacion previa.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad multilingue.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible.
- Licencia MIT: permisiva para uso comercial, pero el estado draft del runtime y la ausencia de pruebas de correctitud desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/migtissera-Tess-4.5-27B-loom
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-27B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50177241815
