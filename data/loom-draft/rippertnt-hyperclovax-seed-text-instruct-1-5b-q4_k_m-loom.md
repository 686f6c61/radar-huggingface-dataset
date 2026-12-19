# loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom

## Resumen

`loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con `loom-port` a partir del checkpoint GGUF sin modificar `rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF`. No es un modelo entrenado por el autor de esta ficha: es un artefacto de portabilidad que empaqueta los pesos cuantizados en Q4_K_M de un modelo HyperCLOVAX-SEED-Text-Instruct de 1.5B (de la familia de Naver, segun la nomenclatura del checkpoint base) para su ejecucion en GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`.

El paquete esta marcado explicitamente como "draft runtime": los programas provienen de un commit concreto de `loom-port` (`c78994a957`) construido contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime, y ni la version publicada `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavia; hasta que exista una release que incluya esa revision, es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

Su relevancia es acotada pero concreta: sirve como banco de pruebas de rendimiento de Loom frente a llama.cpp ROCm sobre hardware AMD Strix Halo a 85 W, con mediciones publicadas de decode y prefill hasta 32k de contexto. No incluye datos de entrenamiento, benchmarks de calidad ni capacidades adicionales mas alla de la generacion de texto por API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base HyperCLOVAX-SEED-Text-Instruct-1.5B; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 1.5B (segun nombre del checkpoint) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

Otros datos tecnicos del paquete:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Runtime requerido | `hrx-loom` build desde `loom-port` `c78994a957` (hrx-system `4804a02`) |
| Dispositivo objetivo | AMD GPU (`amdgpu://`), probado en Strix Halo |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 57 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada: la model card de este repositorio solo describe el proceso de empaquetado (generacion con `loom-port` sin LLM en el bucle, a partir de un GGUF sin modificar) y las instrucciones de ejecucion. No se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento.

La innovacion tecnica del artefacto no esta en el modelo sino en el runtime: los programas `.loom` se compilan contra el sistema `hrx-system` y se sirven con `loom-serve`, con dos opciones relevantes documentadas: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: la model card indica que el GGUF no tiene cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con rendimiento medido en prefill y decode hasta 32k.
- Soporte de tool calling: no aplicable segun la tabla de features del paquete.
- Modo de razonamiento / thinking: no aplicable.
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado" en la model card.
- Capacidades multilingues: no disponibles como dato verificado; el nombre del checkpoint base sugiere origen en la familia HyperCLOVAX de Naver, pero no se documenta el conjunto de idiomas soportados.

## Casos de uso

- Evaluacion de rendimiento de runtimes AMD: el paquete existe para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts; es adecuado para reproducir las cifras publicadas (decode 113,0 tok/s en prompt corto, prefill 6.326,6 tok/s en documento de 1k) en un Strix Halo a 85 W.
- Servicio local de chat de baja latencia en hardware AMD: con 1.5B en Q4_K_M y un contexto de 40.960 tokens, el modelo cabe en GPUs integradas o de gama media y puede exponerse como endpoint compatible con OpenAI en una estacion de trabajo.
- Procesamiento de documentos largos en local: el prefill medido a 16k (4.520,9 tok/s) y a 32k (1.862,3 tok/s) permite resumir o extraer informacion de documentos extensos sin salir del equipo, siempre que la calidad del modelo base sea suficiente para la tarea.
- Integracion en pipelines de desarrollo con Lemonade: el paquete se instala con `lemonade pull` y se consume por HTTP, lo que facilita incorporarlo a scripts de automatizacion o prototipos de asistentes internos.
- Banco de pruebas para portabilidad de modelos: util para desarrolladores que quieran validar el flujo `loom-fetch` + `loom-serve` con un modelo pequeno antes de portar checkpoints mayores.
- Prototipado de asistentes conversacionales de un solo flujo: con concurrencia de 1 peticion y maximo de 4.096 tokens de salida, encaja en demos y pruebas de concepto de un usuario, no en servicios con trafico concurrente.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), mismo GGUF y mismos prompts, mediana de 6 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 113,0 | -31 % |
| Decode tok/s, contexto 2k | 127,3 | -8 % |
| Decode tok/s, contexto 32k | 49,6 | -1 % |
| Prefill tok/s, documento 1k | 6.326,6 | +10 % |
| Prefill tok/s, documento 2k | 7.053,5 | +34 % |
| Prefill tok/s, documento 8k | 4.115,5 | -1 % |
| Prefill tok/s, documento 16k | 4.520,9 | +35 % |
| Prefill tok/s, documento 32k | 1.862,3 | -23 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; un margen dentro de +-3 % se considera empate; llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; medicion del 2026-12-18 en el runner X2-LA03-S04-D07; techo roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada; un checkpoint de 1.5B en Q4_K_M ocupa del orden de 1 GB de pesos, pero la model card no da el consumo total del runtime ni del pool de memoria.
- GPU recomendadas: el unico dispositivo documentado y medido es AMD Strix Halo (GPU integrada de AMD) en runners DevLab Dispatch a 85 W; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el paquete esta orientado a `amdgpu://` via ROCm/hrx-system; no se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` `c78994a957` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade una vez que una release de `hrx-loom` incluya esa revision. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks; decode de 49,6 a 127,3 tok/s segun longitud de contexto y prefill de 1.862,3 a 7.053,5 tok/s segun tamano del documento, en el hardware y ajustes indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (HyperCLOVAX-SEED-Text-Instruct-1.5B Q4_K_M, Loom) | 1.5B | 40.960 tokens (preset) | Decode 113,0 tok/s (prompt corto) en Strix Halo; sin benchmarks de calidad publicados | MIT | Hugging Face (57 descargas), runtime draft |
| `rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF` (checkpoint base) | 1.5B | no disponible | Mismo GGUF; ejecutable con llama.cpp ROCm, referencia de la comparativa | no disponible | Hugging Face |
| llama.cpp ROCm `b1411` sirviendo el mismo GGUF | 1.5B | 65.536 (`-c 65536`) | Hasta +31 % en decode con prompt corto frente a Loom; -35 % en prefill de 16k | no aplica (motor) | Publico |

No se dispone de datos para comparar con otros modelos de 1.5B de la misma categoria (por ejemplo, variantes de instruct de 1-2B) porque la informacion proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Runtime en estado draft: los programas no pueden servirse con `hrx-loom 0.3.0` publicado ni con Lemonade; requieren compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. No es apto para produccion sin ese paso.
- Correctness sin evidencia: las puertas `kernel_tests` (tests unitarios de kernels frente a referencias) y `golden` (tokens greedy y top-5 log-probs de referencia de llama.cpp sobre el mismo GGUF) figuran como "no evidence"; la puerta `compare` aparece truncada en la documentacion disponible. No hay garantia publicada de equivalencia numerica con llama.cpp.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones similares, por lo que no se puede valorar la calidad del modelo base a partir de esta ficha.
- Concurrencia limitada a 1 peticion y maximo de 4.096 tokens de salida por preset: inadecuado para cargas concurrentes sin reconfigurar.
- Sin tool calling, sin modo thinking, sin vision ni audio: no sirve para flujos de agentes con herramientas ni para tareas multimodales.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo; no asumir multilingue sin verificar en el checkpoint base.
- Licencia MIT declarada en los metadatos del paquete, pero la licencia del checkpoint base y del modelo original no se detalla en la informacion proporcionada; conviene verificar antes de uso comercial.
- Riesgo de alucinacion: inherente a un modelo de 1.5B cuantizado a 4 bits; no hay evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no disponibles.
- El rendimiento publicado corresponde a un hardware concreto (Strix Halo a 85 W) y a un ajuste concreto (espera activa de GPU); no extrapolar a otras GPUs o configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom
- Checkpoint base GGUF: https://huggingface.co/rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF
- Repositorio de `loom-port`: https://github.com/loom-fun/loom-port
- Commit usado para el build: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50254638120
- `info.json` con throughput bruto y fuentes de medicion: referenciado en la model card (archivo del repositorio)
