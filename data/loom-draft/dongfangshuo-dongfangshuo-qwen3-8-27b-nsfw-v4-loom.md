# loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom

## Resumen

`loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF Q4_K_M del modelo `dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4`. No es un modelo nuevo: es un artefacto de empaquetado para el runtime Loom de AMD (ROCm/hrx-system), orientado a GPUs Strix Halo, que permite servir el GGUF sin modificarlo.

El modelo subyacente pertenece a la familia Qwen3.8-27B, un transformer denso de aproximadamente 27 mil millones de parametros, afinado por el autor `dongfangshuo` con un ajuste NSFW (contenido para adultos). El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

Su relevancia es fundamentalmente de infraestructura: demuestra el rendimiento de Loom frente a llama.cpp ROCm en hardware AMD Strix Halo, con mejoras de prefill de entre el 21 % y el 46 % segun la longitud del documento, y un decode practicamente equivalente. Es un artefacto en estado de borrador (*draft runtime*), no apto todavia para produccion sin compilar `loom-serve` desde el commit exacto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), no disponible el detalle exacto |
| Parametros totales | ~27B (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer denso de la familia Qwen3.8 con ~27B de parametros, afinado por `dongfangshuo` con la variante NSFW v4. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias.

El artefacto publicado no modifica los pesos: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF `Dongfangshuo-Qwen3.8-27B-NSFW-v4-Q4_K_M.gguf` contra ROCm/hrx-system (`4804a0259e`), sin LLM en el bucle de generacion. El runtime Loom ejecuta kernels generados especificamente para el hardware de destino (AMD Strix Halo) y expone un servidor compatible con OpenAI. La tarjeta indica que el preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (memoria reservada de antemano).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con 4.096 tokens maximos de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea en el preset publicado.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (*reasoning effort*): no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` o via Lemonade (`lemonade pull ...`) exponiendo una API compatible con OpenAI, util para prototipos en equipos con memoria unificada de gran capacidad.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) con el mismo GGUF y las mismas prompts, lo que lo hace adecuado para validar el rendimiento de Loom en un entorno controlado.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 378-508 tok/s en documentos de 8k a 32k tokens, es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Generacion de contenido para adultos en entornos controlados: el ajuste NSFW del modelo base esta pensado para este proposito; el despliegue local evita enviar prompts sensibles a servicios en la nube.
- Integracion en pipelines de investigacion sobre cuantizacion: al ser un GGUF Q4_K_M sin modificar, sirve para estudiar el impacto de la cuantizacion de 4 bits en un modelo de ~27B en hardware de memoria unificada.
- Pruebas de infraestructura de inferencia en ROCm: el paquete documenta el commit exacto de `loom-port` y `hrx-system` necesarios, lo que permite reproducir el entorno y validar la cadena de compilacion (`bazel build ... loom-serve`).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D04, limite de 85 W, Linux, 2026-12-17) frente a llama.cpp ROCm `b1410` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 486,2 | +44 % |
| Prefill tok/s, documento 2k | 506,1 | +46 % |
| Prefill tok/s, documento 8k | 508,0 | +45 % |
| Prefill tok/s, documento 16k | 448,3 | +32 % |
| Prefill tok/s, documento 32k | 378,0 | +21 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp ROCm `-ngl 99 -cram 0 -c 65536 -np 1`. Las diferencias dentro de +-3 % se consideran empate. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de ~27B, por lo que se espera un consumo en el entorno de los 15-17 GB de pesos mas cache KV para 40.960 tokens de contexto.
- GPU recomendadas: AMD Strix Halo (memoria unificada), unico hardware validado en las mediciones publicadas.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni otras GPU NVIDIA; el runtime Loom esta orientado a ROCm/AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilacion desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el preset.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto y hasta 508 tok/s de prefill en documentos de 8k, segun las mediciones del autor.
- Advertencia de despliegue: el paquete es un *draft runtime*; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia sin compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom (este) | ~27B | 40.960 | 13,4 tok/s decode; 378-508 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF (104 descargas) |
| dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4 (base) | ~27B | no disponible | no disponible | MIT | GGUF en HF |
| Qwen3.8-27B (familia original) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta afinado para contenido para adultos; la tarjeta incluye la etiqueta `not-for-all-audiences`. No es adecuado para entornos sin control de acceso.
- Estado de borrador: el paquete proviene de un runtime draft (`loom-port c78994a957`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y muestreo no estan determinados.
- Entrada de imagen no soportada por Loom aunque el modelo original la soporte.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Repositorio vacio: el tamano del repo figura como 0,0 GB, lo que sugiere que los artefactos pueden descargarse por otra via o que el repo no contiene los pesos directamente.
- Licencia MIT: permite uso comercial, pero el contenido NSFW puede estar sujeto a restricciones legales segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50068286646
