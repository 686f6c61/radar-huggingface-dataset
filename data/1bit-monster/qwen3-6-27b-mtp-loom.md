# 1bit-MONSTER/qwen3.6-27b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.6-27b-mtp-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` de Unsloth, correspondiente al modelo Qwen3.6-27B en su variante MTP (multi-token prediction). No es un modelo entrenado desde cero, sino una distribucion lista para ejecutar en GPU AMD mediante `loom-fetch` y `loom-serve`, generada en un AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151).

Su relevancia radica en que demuestra inferencia de un modelo de 27B cuantizado en Q4_K_XL sobre hardware consumer de AMD con un rendimiento superior a llama.cpp ROCm en el mismo equipo y con el mismo GGUF: hasta +45 % en decodificacion a 2k de contexto y +73 % en prefill de 1k tokens. Ademas, activa por defecto decodificacion especulativa DFlash con profundidad 3 usando el drafter `Anbeeld/Qwen3.6-27B-DFlash-GGUF`.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporte de tool calling, modo de razonamiento activado por defecto y una ventana de contexto de 166.912 tokens por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6-27B con multi-token prediction, MTP); detalles internos no disponibles |
| Parametros totales | 27B (segun nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 166.912 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth dynamic quant) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-27B en su variante MTP, distribuido por Unsloth en GGUF con cuantizacion dinamica UD-Q4_K_XL. La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, atencion, composicion del dataset de entrenamiento ni si hubo RLHF/DPO); solo se confirma que procede del checkpoint `unsloth/Qwen3.6-27B-MTP-GGUF` sin modificar.

La innovacion tecnica del paquete reside en el runtime Loom, no en el modelo: soporta decodificacion especulativa DFlash con profundidad 3 (drafter `Anbeeld/Qwen3.6-27B-DFlash-GGUF`), espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y ejecucion en iGPU AMD via IREE. El paquete incluye un preset de servido con esos parametros ya configurados.

## Capacidades

- Generacion de texto conversacional via API OpenAI-compatible (`/v1/chat/completions`).
- Modo de razonamiento (thinking) activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa DFlash (profundidad 3) activada por defecto con el drafter de Anbeeld.
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de 4.096 tokens de salida por peticion (preset).
- Entrada de imagen: no soportada en Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: el modelo atiende peticiones con hasta 166.912 tokens de contexto y 4 peticiones concurrentes, adecuado para uso personal o de equipo pequeno sin GPU dedicada.
- Generacion de codigo con tool calling: la API OpenAI-compatible permite integrarlo en pipelines existentes que ya usan ese esquema, con soporte de `tools` y `tool_calls` para invocar funciones externas.
- Analisis de documentos largos: el prefill de 32k tokens rinde 426 tok/s en Loom, lo que permite procesar contratos, informes o codebases de decenas de miles de tokens en pocos segundos.
- Razonamiento multi-paso: el modo thinking activado por defecto es util para tareas de matematicas, planificacion y depuracion donde el modelo necesita cadenas de razonamiento antes de responder.
- Servidor local de inferencia para desarrollo: `loom-serve` expone un endpoint HTTP en `127.0.0.1:8080` que se puede consumir desde aplicaciones, scripts o entornos de desarrollo sin depender de servicios en la nube.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye mediciones comparativas frente a llama.cpp ROCm, util para equipos que quieran reproducir o validar el rendimiento en gfx1151 antes de adoptar Loom.
- Despliegue en entornos con memoria unificada: al ejecutarse sobre Strix Halo con memoria compartida, permite servir un 27B en Q4 sin GPU dedicada de 24 GB o mas.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, mismo GGUF y mismas prompts, Loom con espera activa frente a llama.cpp ROCm. Medianas de 1 sesion; 4 streams es mediana de 1.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,1 | 25,7 | +42 % | 13,3 | 193 % |
| Decode tok/s, contexto 2k | 15,4 | 22,4 | +45 % | 13,2 | 170 % |
| Decode tok/s, contexto 32k | 14,4 | 18,7 | +30 % | 11,8 | 158 % |
| Prefill tok/s, documento 1k | 294,1 | 509,0 | +73 % | 880,4 | 58 % |
| Prefill tok/s, documento 2k | 295,0 | 498,8 | +69 % | 876,9 | 57 % |
| Prefill tok/s, documento 8k | 303,9 | 509,7 | +68 % | 856,7 | 59 % |
| Prefill tok/s, documento 16k | 286,6 | 477,3 | +67 % | 831,1 | 57 % |
| Prefill tok/s, documento 32k | 261,3 | 426,0 | +63 % | 784,3 | 54 % |
| 4 streams, decode agregado tok/s | 38,4 | 46,7 | +22 % | 52,9 | 88 % |
| Tokens aceptados en decodificacion especulativa | — | — | — | n/a | n/a |

Notas metodologicas relevantes: Loom usa DFlash profundidad 3 en las filas de 1 stream y llama.cpp ROCm sin drafting (no es la misma eleccion en ambos motores); los 4 streams se miden con drafting desactivado en ambos. El roofline estima 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Los valores por encima del 100 % del roofline se deben a que el modelo de roofline es una estimacion. No se publicaron benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es Q4_K_XL de 27B, lo que tipicamente ronda 15-17 GB de pesos, pero el autor no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo). El paquete esta etiquetado con `strix-halo` y usa `--device=amdgpu://`.
- GPU consumer: cabe en la iGPU de Strix Halo con memoria unificada; no hay datos de compatibilidad con otras GPU AMD o NVIDIA.
- Despliegue: `loom-fetch` + `loom-serve` (runtime Loom/HRX, IREE). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Latencia y throughput: ver tabla de benchmarks (25,7 tok/s decode en prompt corto, 509 tok/s prefill a 1k, 46,7 tok/s agregados con 4 streams).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.6-27b-mtp-loom | 27B (Q4_K_XL) | 166.912 tokens | 25,7 tok/s decode en Strix Halo (Loom) | Apache 2.0 | Hugging Face, runtime Loom |
| unsloth/Qwen3.6-27B-MTP-GGUF | 27B (GGUF) | no disponible | no disponible (checkpoint base) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B servido en llama.cpp ROCm | 27B (Q4_K_XL) | no disponible | 18,1 tok/s decode en el mismo equipo | Apache 2.0 | llama.cpp |

La comparativa se limita al mismo checkpoint y al mismo hardware; no hay datos de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta orientado y medido exclusivamente en AMD Strix Halo (gfx1151); el rendimiento en otras GPU no esta documentado.
- La entrada de imagen no esta soportada en Loom aunque el modelo upstream si la soporte.
- El limite de salida del preset es de 4.096 tokens; peticiones mas largas requieren ajustar la configuracion.
- La decodificacion especulativa DFlash depende de un drafter externo (`Anbeeld/Qwen3.6-27B-DFlash-GGUF`); si no se descarga o no es compatible, el rendimiento cae al modo sin drafting.
- Las mediciones son medianas de una sola sesion y con una unica maquina; la reproducibilidad estadistica es limitada.
- Los valores de roofline son estimaciones y algunos resultados de decode superan el 100 % del techo modelado, lo que indica que el modelo de roofline no es exacto.
- Los argumentos del servidor llama.cpp ROCm no se registraron, por lo que la comparativa no es completamente reproducible.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de calidad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6 puede tener terminos adicionales que conviene revisar en su model card original.
- El paquete tiene 79 descargas y 0 likes; es un artefacto reciente (creado el 2026-12-02) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-mtp-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.6-27B-MTP-GGUF
- Drafter de decodificacion especulativa: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
