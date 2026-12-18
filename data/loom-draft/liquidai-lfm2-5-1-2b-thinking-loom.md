# loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom

## Resumen

LiquidAI-LFM2.5-1.2B-Thinking-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-1.2B-Thinking-GGUF` (concretamente la cuantizacion Q4_K_M). El modelo subyacente es LFM2.5-1.2B-Thinking, un modelo de 1.200 millones de parametros desarrollado por LiquidAI, orientado a razonamiento con modo de pensamiento. Este paquete no es un fine-tune ni una modificacion de pesos: es un port del GGUF original al runtime Loom, generado automaticamente con la herramienta `loom-port` (sin LLM en el bucle).

La relevancia de esta publicacion es de infraestructura mas que de modelado: permite ejecutar el modelo en GPUs AMD mediante el runtime hrx-loom, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y con mediciones de rendimiento frente a llama.cpp ROCm sobre hardware Strix Halo. Es un paquete en estado de borrador (draft runtime): requiere una revision concreta de hrx-loom que aun no esta incluida en la release publicada 0.3.0, por lo que no puede servirse con las versiones estandar de hrx-loom ni con Lemonade sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 1.2B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset Loom); el benchmark de llama.cpp usa `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El paquete Loom no modifica los pesos: sirve el GGUF `LFM2.5-1.2B-Thinking-Q4_K_M.gguf` tal cual, traducido a programas `.loom` mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del runtime. No hay datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Como innovacion tecnica destacable, el paquete incluye un preset de ejecucion con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El modelo base es de tipo "Thinking", es decir, con modo de razonamiento, aunque la propia tarjeta del paquete marca el soporte de razonamiento como "not determined" en su tabla de caracteristicas.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento ("Thinking") presente en el modelo base, aunque el paquete Loom no lo verifica explicitamente (estado "not determined").
- Contexto de hasta 40.960 tokens por peticion en el preset servido.
- Salida maxima de 4.096 tokens (limite `max_tokens` del preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto).
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta optimizado y medido para AMD DevLab Dispatch Strix Halo, con 226 tok/s de decodificacion en prompt corto y hasta 9.939 tok/s de prefill en documentos de 8k tokens, lo que lo hace adecuado para prototipos de IA local en APUs de AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 7.382 tok/s en documentos de 16k tokens, es viable resumir o extraer informacion de documentos extensos en una sola peticion.
- Asistente conversacional de un solo usuario: el preset soporta 1 peticion concurrente y salidas de hasta 4.096 tokens, suficiente para un chat personal o un asistente de linea de comandos.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm (b1411) con el mismo GGUF y las mismas prompts, con metodologia documentada (mediana de 6 sesiones).
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes que hablen ese protocolo sin adaptadores adicionales.
- I+D en portabilidad de modelos: util para desarrolladores que quieran evaluar el generador `loom-port` y el ecosistema Loom sobre modelos pequenos de 1.2B antes de portar checkpoints mayores.
- Razonamiento ligero en entornos con recursos limitados: un modelo de 1.2B en Q4_K_M ocupa poco espacio y puede ejecutarse en hardware de gama media, aunque las mediciones publicadas son solo para Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y las mismas prompts (mediana de 6 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 226,0 | -4 % |
| Decode tok/s, contexto 2k | 216,5 | -1 % |
| Decode tok/s, contexto 32k | 126,4 | -19 % |
| Prefill tok/s, documento 1k | 9.136,3 | +17 % |
| Prefill tok/s, documento 2k | 8.999,8 | +15 % |
| Prefill tok/s, documento 8k | 9.939,1 | +40 % |
| Prefill tok/s, documento 16k | 7.382,0 | +24 % |
| Prefill tok/s, documento 32k | 3.228,7 | -34 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 1.2B, lo que en la practica supone del orden de 1 GB o menos para los pesos, mas el pool de memoria del preset (no cuantificado en la informacion).
- GPU recomendadas: AMD Strix Halo (unica plataforma medida; DevLab Dispatch runner X2-LA03-S03-D02). El paquete usa `--device=amdgpu://`, por lo que esta orientado a GPUs AMD con ROCm.
- Compatibilidad con GPU consumer: no confirmada; no hay datos para NVIDIA ni para GPUs AMD discretas de consumo.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade via `lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom` (aunque la tarjeta advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo).
- Latencia y throughput: 226,0 tok/s de decode en prompt corto, 126,4 tok/s a 32k de contexto, y entre 3.228,7 y 9.939,1 tok/s de prefill segun tamano del documento, medidos en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-1.2B-Thinking-loom (este paquete) | 1.2B | 40.960 tokens (preset Loom) | 226 tok/s decode (Strix Halo); sin benchmarks de calidad publicados | MIT | Paquete `.loom` en HF; requiere runtime draft |
| LiquidAI/LFM2.5-1.2B-Thinking-GGUF (modelo base) | 1.2B | no disponible en la informacion | Referencia de comparacion en el benchmark (llama.cpp ROCm) | MIT (heredada) | GGUF publico en HF |
| Otros modelos de ~1.2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al propio paquete.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision de hrx-loom (`4804a0259e`) no incluida en la release 0.3.0; las versiones publicadas de hrx-loom y Lemonade no pueden servirlos todavia.
- Correccion no verificada: las cuatro puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Tool calling y modo de razonamiento marcados como "not determined"; no asumir su funcionamiento en produccion sin verificacion propia.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP ni existe drafter publicado para este modelo.
- Solo medido en AMD Strix Halo; el rendimiento en otras GPUs o en CPU no esta documentado.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la documentacion proporcionada; al ser un modelo de 1.2B, la fiabilidad en tareas complejas sera limitada.
- Idiomas soportados no disponibles; no asumir multilingue.
- La licencia MIT del paquete permite uso comercial, pero conviene verificar la licencia del modelo base LiquidAI por separado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50128237084
