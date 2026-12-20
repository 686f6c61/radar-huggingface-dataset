# loom-draft/DavidAU-Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-loom

## Resumen

`loom-draft/DavidAU-Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX/ROCm de AMD) que empaqueta el checkpoint GGUF `Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-Q4_K_M.gguf`, un fine-tune de 9B parámetros de la familia Qwen3.5 publicado por DavidAU. No es un modelo nuevo: es una conversión de formato (programas `.loom` y un `model.json`) generada con la herramienta `loom-port` a partir del GGUF original, orientada a ejecutarse en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade.

El interés del paquete es doble. Por un lado, permite ejecutar un modelo de 9B cuantizado en Q4_K_M sobre hardware AMD integrado (Strix Halo) con una API compatible con OpenAI (`/v1/chat/completions`). Por otro, publica mediciones reproducibles frente a llama.cpp ROCm en el mismo equipo, lo que lo convierte en un banco de pruebas para evaluar el rendimiento del runtime Loom más que el del modelo en sí.

El modelo base es un fine-tune "uncensored" de Qwen3.5-9B con 40.960 tokens de contexto configurados en el preset. El paquete está marcado como borrador: requiere una revisión concreta de `loom-port` y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-9B; el paquete no la documenta) |
| Parametros totales | 9B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente. Por el nombre del checkpoint base (`Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP`) se infiere que se trata de un transformer de 9B parámetros derivado de Qwen3.5, con un fine-tune de DavidAU orientado a eliminar restricciones de contenido ("uncensored") y con la etiqueta MTP en el nombre. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación.

La contribución técnica de este repositorio concreto es el pipeline de portado: `loom-port` (commit `85a695125d`) genera los programas `.loom` y el `model.json` a partir del GGUF sin intervención de un LLM en el bucle. El paquete se construyó contra ROCm/hrx-system `cffb8e5e85` con backports del runtime de `loom-port`. El preset habilita espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI.
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Decodificación especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación de rendimiento de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm sobre el mismo GGUF, el mismo runner y los mismos prompts, lo que permite comparar motores de inferencia en Strix Halo con metodología reproducible.
- Despliegue local en hardware AMD integrado: con `loom-serve` o Lemonade se sirve un modelo de 9B en Q4_K_M sobre una GPU Strix Halo a 85 W, adecuado para prototipos y desarrollo en equipos sin GPU dedicada de datacenter.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten analizar contratos, informes o código fuente extensos en una sola petición, aunque la ventana efectiva depende de la calidad del modelo base.
- Asistentes conversacionales de un solo usuario: la concurrencia de 1 petición encaja con escenarios de escritorio o estación de trabajo individual, no con servicios multiusuario.
- Experimentación con fine-tunes sin censura: para investigadores que quieran estudiar el comportamiento de variantes "uncensored" de Qwen3.5-9B en tareas de generación abierta, con la advertencia de que el paquete no documenta el proceso de fine-tune.
- Integración en pipelines con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir clientes existentes de OpenAI por el servidor local sin cambiar el código de cliente, útil para pruebas de regresión y entornos aislados.
- Banco de pruebas de cuantización Q4_K_M: permite medir la degradación de calidad y el rendimiento de esta cuantización concreta sobre el modelo base en hardware AMD.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores en tokens por segundo; margen calculado como (Loom / mejor llama.cpp - 1) × 100 %, con ±3 % considerado empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 6,3 | -80 % |
| Decode tok/s, contexto 2k | 6,3 | -80 % |
| Decode tok/s, contexto 32k | 6,1 | -78 % |
| Prefill tok/s, documento 1k | 867,4 | -17 % |
| Prefill tok/s, documento 2k | 1.023,0 | -6 % |
| Prefill tok/s, documento 8k | 1.122,7 | +1 % |
| Prefill tok/s, documento 16k | 1.025,2 | -4 % |
| Prefill tok/s, documento 32k | 833,1 | -14 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto). Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Medido el 2026-12-19 en un runner X2-LA03-S04-D01. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos, más overhead de contexto y pool de memoria fijo.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), probado en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete está construido para el runtime Loom sobre ROCm/HRX.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con Bazel) y Lemonade (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: decode de 6,1-6,3 tok/s y prefill de 833-1.123 tok/s en Strix Halo a 85 W según las mediciones anteriores.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar en lugar de crecer de forma elástica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento documentado |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.5-9B fine-tune) | 9B | 40.960 | MIT | `.loom` + GGUF Q4_K_M, Loom | 6,1-6,3 tok/s decode, 833-1.123 tok/s prefill en Strix Halo |
| Mismo GGUF en llama.cpp ROCm b1412 | 9B | 65.536 (`-c 65536`) | MIT | GGUF, llama.cpp | Decode ~80 % superior a Loom; prefill entre -17 % y +1 % |
| Qwen3.5-9B base (no disponible en la información) | 9B | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante no es entre modelos sino entre motores de inferencia sobre el mismo checkpoint: llama.cpp ROCm supera a Loom en decode por un margen amplio (~80 %) y empata o queda ligeramente por debajo en prefill. No se dispone de datos de otros modelos de 9B comparables en la información proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador: requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven.
- Rendimiento de decode muy inferior a llama.cpp ROCm (-80 %), lo que limita su uso en cargas interactivas o de generación larga.
- Concurrencia de 1 petición: no apto para servicios multiusuario sin escalado horizontal.
- El modelo base es un fine-tune "uncensored": cabe esperar menor adherencia a salvaguardas de contenido; no se documenta el proceso de fine-tune ni los datos empleados.
- Riesgo de alucinación no evaluado: no hay benchmarks de calidad publicados en la información disponible.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en producción sin pruebas propias.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Idiomas soportados no documentados.
- Licencia MIT declarada, pero la información no detalla las condiciones del checkpoint base de Qwen3.5 ni del fine-tune de DavidAU; conviene verificar la licencia upstream antes de uso comercial.
- Tamaño de repo reportado como 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos no están almacenados en este repositorio o que los metadatos están incompletos.
- El preset limita la salida a 4.096 tokens, por debajo de lo que muchos casos de uso con contexto de 40k requerirían.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Runtime HRX/ROCm: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50515340926): https://github.com/loom-fun/loom-port/actions/runs/50515340926
