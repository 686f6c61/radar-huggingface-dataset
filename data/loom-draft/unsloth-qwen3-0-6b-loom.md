# loom-draft/unsloth-Qwen3-0.6B-loom

## Resumen

`loom-draft/unsloth-Qwen3-0.6B-loom` es un paquete de despliegue para el runtime Loom de AMD que empaqueta el checkpoint GGUF `Qwen3-0.6B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-0.6B-GGUF`, es decir, el modelo Qwen3 de 0,6 mil millones de parametros en cuantizacion UD-Q4_K_XL. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato (programas `.loom` y una tarjeta `model.json`) generada con la herramienta `loom-port` a partir del GGUF original sin modificar.

El objetivo es ejecutar Qwen3-0.6B sobre hardware AMD mediante el stack `hrx-loom`/`loom-serve`, con presets específicos para el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y para GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). La model card incluye mediciones comparativas frente a llama.cpp ROCm en Strix Halo, con velocidades de decodificacion de hasta 290,9 tok/s en prompt corto y 8.616 tok/s de prefill en documentos de 1k tokens.

Su relevancia es de nicho: sirve para quien necesite servir Qwen3-0.6B en GPUs AMD con el runtime Loom y quiera un paquete listo para usar con `lemonade pull` o `loom-fetch`. Es un artefacto en estado de borrador ("draft runtime") y requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base, Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; la model card reporta mediciones con contextos de hasta 32k tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF cuantizado, empaquetado en formato Loom) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento. El artefacto publicado es un paquete de despliegue generado por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), con backports de runtime propios, a partir del GGUF `Qwen3-0.6B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-0.6B-GGUF`. No se ha realizado ningun ajuste fino: el checkpoint subyacente se mantiene sin modificar.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-serve` expone una API compatible con `/v1/chat/completions` y permite configurar parametros de dispositivo (`completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU), presupuesto de memoria (`--memory_bytes=15000000000` en gfx1201) y tamanos de slab para estado y pesos (`--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`). La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en las mediciones.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades del modelo base Qwen3-0.6B: no detalladas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion en hardware AMD especifico: presets para Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB.

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395: el paquete incluye un preset `chat` para gfx1151 que se sirve con `loom-serve` y expone una API HTTP en el puerto 8080, adecuada para prototipos de asistente conversacional en un equipo de escritorio con GPU integrada.
- Despliegue en estaciones con RX 9070 XT o RX 9070: el preset `chat-16gb` fija un presupuesto de memoria de 15 GB y slabs de 4 MiB (estado) y 64 MiB (pesos), pensado para GPUs de 16 GB donde el modelo de 0,6B ocupa una fraccion minima del presupuesto.
- Evaluacion de rendimiento del runtime Loom frente a llama.cpp ROCm: la model card publica una metodologia reproducible (mismos prompts, mismo runner, misma cuantizacion) que permite comparar decodificacion y prefill en Strix Halo.
- Integracion en Lemonade: con `lemonade pull loom-draft/unsloth-Qwen3-0.6B-loom` se descarga el paquete dentro del gestor de modelos de Lemonade, util para entornos que ya usan ese servidor.
- Pruebas de contexto largo: las mediciones cubren prompts de hasta 32k tokens (44,8 tok/s de decodificacion y 3.049,8 tok/s de prefill), lo que permite validar cargas de trabajo de documentos largos en el runtime.
- Banco de pruebas de cuantizacion UD-Q4_K_XL en GPUs AMD: al ser una conversion directa del GGUF de unsloth, sirve para comparar la calidad y velocidad de esa cuantizacion concreta en hardware Radeon.
- Desarrollo de pipelines de inferencia sobre `hrx-loom`: el paquete incluye `info.json` con datos brutos de throughput y techos de roofline, util para calibrar planificadores de capacidad.

## Benchmarks y rendimiento

Mediciones en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), limite de potencia 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1413` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 290,9 | +5 % |
| Decodificacion tok/s, contexto 2k | 232,3 | +12 % |
| Decodificacion tok/s, contexto 32k | 44,8 | -11 % |
| Prefill tok/s, documento 1k | 8616,0 | -30 % |
| Prefill tok/s, documento 2k | 8761,5 | -25 % |
| Prefill tok/s, documento 8k | 5548,7 | -27 % |
| Prefill tok/s, documento 16k | 4289,5 | -7 % |
| Prefill tok/s, documento 32k | 3049,8 | +8 % |
| 4 streams, decodificacion agregada tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: medianas de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; medicion realizada el 2026-12-20 en runners AMD DevLab Dispatch. En Radeon gfx1201 de 16 GB el paquete funciona pero el rendimiento no se ha medido. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset para gfx1201 usa un presupuesto de servicio de 15 GB (`--memory_bytes=15000000000`) con slabs de 4 MiB para estado y 64 MiB para pesos. Un modelo de 0,6B en Q4 ocupa del orden de cientos de MB, muy por debajo de ese presupuesto.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU consumer: si, en las Radeon gfx1201 de 16 GB listadas; no hay datos para otras GPUs consumer.
- Opciones de despliegue: `lemonade pull`, `loom-fetch` + `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), y compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks en Strix Halo; en gfx1201 no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-0.6B-loom` | 0,6B (Q4_K_XL) | no disponible (medido hasta 32k) | 290,9 tok/s decodificacion en Strix Halo | MIT | Hugging Face, runtime Loom |
| `unsloth/Qwen3-0.6B-GGUF` | 0,6B | no disponible | no disponible | no disponible en la informacion | Hugging Face, GGUF para llama.cpp y similares |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) con el mismo GGUF | 0,6B | 65.536 configurado en la comparativa | 277 tok/s aprox. en prompt corto (inferido del margen +5 %) | no aplica (motor) | Ampliamente disponible |

La comparativa se limita al mismo checkpoint servido por dos motores distintos; no hay datos de otros modelos de 0,6B en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- Compatibilidad de hardware restringida: solo se documentan Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay datos para otras GPUs.
- Rendimiento en gfx1201 no medido: la model card solo confirma que el paquete se sirve, sin cifras.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Prefill mas lento que llama.cpp en documentos de 1k a 8k (entre -25 % y -30 %), lo que penaliza cargas con prompts largos.
- El modelo base tiene 0,6B parametros: la informacion disponible no documenta sus sesgos, riesgo de alucinacion ni limitaciones idiomaticas, pero el tamano acota su capacidad de razonamiento y conocimiento factual.
- Licencia MIT para el paquete; la licencia del modelo base Qwen3 no se detalla en la informacion proporcionada y conviene verificarla antes de uso comercial.
- El contenido de la model card esta marcado como borrador y las mediciones provienen de runners de terceros (AMD DevLab Dispatch), con variacion entre sesiones.
- No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de mediciones DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50667704166
