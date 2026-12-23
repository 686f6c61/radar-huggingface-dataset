# loom-draft/unsloth-Qwen3.5-0.8B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-0.8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-0.8B-GGUF`, en su variante `Qwen3.5-0.8B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta orientado a GPUs AMD de clase 16 GB: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las Radeon gfx1201 16 GB (RX 9070 XT y RX 9070). Se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El interes practico del paquete no esta en el modelo en si (un Qwen3.5 de 0,8B cuantizado en Q4_K_XL, ya disponible en GGUF), sino en el runtime: Loom, un motor de inferencia para GPUs AMD dentro del ecosistema ROCm/hrx-system, que segun la model card supera a llama.cpp ROCm en prefill (hasta +26 % en documentos de 1k tokens) y empata o mejora ligeramente en decode en Strix Halo a 85 W.

Es un artefacto experimental: el propio autor lo etiqueta como "draft runtime", requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade. El pipeline declarado en Hugging Face es `image-text-to-text`, aunque la model card no documenta capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 0,8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens configurados en el servidor llama.cpp de referencia (`-c 65536`); el paquete incluye preset `chat-16gb` con presupuesto de 15.000.000.000 bytes para gfx1201 16 GB |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant); el paquete Loom sirve ese unico checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json` para Loom) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura ni el entrenamiento del modelo base: es un envoltorio de despliegue sobre `Qwen3.5-0.8B-UD-Q4_K_XL.gguf`, cuantizado en Q4_K_XL con el esquema de cuantizacion dinamica de unsloth. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

La innovacion tecnica relevante esta en el runtime Loom: motor de inferencia para GPUs AMD (Strix Halo gfx1151 y gfx1201) integrado en ROCm/hrx-system, con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo), `pool_backing=fixed` (reserva fija del pool de memoria) y slabs de memoria configurables (`state_slab_bytes`, `weight_slab_bytes`). El paquete incluye dos presets: `chat` para Strix Halo y `chat-16gb` para gfx1201 16 GB. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no se aplica (`n/a` en la tabla de rendimiento).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080 de `loom-serve`).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-0.8B; no se detallan en la model card.
- Capacidades multilingues: no documentadas.
- Vision: el pipeline de Hugging Face declara `image-text-to-text`, pero la model card no describe ni documenta ninguna capacidad multimodal; debe tratarse como no verificada.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Inferencia con contexto largo: el preset de referencia de llama.cpp usa 65.536 tokens y la tabla de rendimiento mide decode con 32k de contexto y prefill de documentos de hasta 32k.

## Casos de uso

- Evaluacion de rendimiento de runtimes AMD: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts en Strix Halo o gfx1201 16 GB, usando los datos de la model card (decode 250,5 tok/s en prompt corto, prefill 10.640,9 tok/s en documento de 1k) como referencia reproducible.
- Prototipado de asistentes conversacionales ligeros en local: el modelo de 0,8B en Q4 ocupa muy poca VRAM y permite servir un endpoint OpenAI-compatible con `loom-serve` y consumirlo con `curl` o cualquier cliente compatible.
- Procesamiento de documentos largos en GPU integrada: el prefill de 5.792,8 tok/s a 32k tokens y el decode de 159,3 tok/s a 32k hacen viable resumir o extraer informacion de documentos de decenas de miles de tokens en un Ryzen AI Max+ 395 a 85 W.
- Servicio de varias peticiones concurrentes: la model card incluye una fila de 4 streams en agregado (sin valores registrados), pensada para cargas de chat multi-sesion sobre una unica GPU de 16 GB.
- Banco de pruebas de cuantizacion Q4_K_XL: al servir un unico GGUF UD-Q4_K_XL, sirve para medir la calidad y velocidad de esa cuantizacion concreta frente a otras variantes de unsloth.
- Integracion en pipelines de investigacion sobre ROCm/hrx-system: el paquete permite validar cambios de `loom-port` o `hrx-system` contra un modelo pequeno y un benchmark conocido antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151), AMD DevLab Dispatch, limite de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 250,5 | +6 % |
| Decode tok/s, contexto 2k | 238,5 | +5 % |
| Decode tok/s, contexto 32k | 159,3 | +0 % |
| Prefill tok/s, documento 1k | 10.640,9 | +26 % |
| Prefill tok/s, documento 2k | 10.836,2 | +20 % |
| Prefill tok/s, documento 8k | 9.804,2 | +15 % |
| Prefill tok/s, documento 16k | 8.222,4 | +18 % |
| Prefill tok/s, documento 32k | 5.792,8 | +3 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificacion especulativa | n/a | n/a |

Metodologia: mediana de 6 sesiones; Loom servido con espera activa y preset del paquete, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20 en un runner X2-LA03-S01-D01. Los margenes dentro de +-3 % se consideran empate. Para gfx1201 16 GB la model card solo indica que el paquete sirve, sin cifras de rendimiento. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) o Radeon gfx1201 con 16 GB (RX 9070 XT, RX 9070).
- Presupuesto de memoria en gfx1201 16 GB: `--memory_bytes=15000000000` (15 GB), con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- En Strix Halo se usa `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado.
- No cabe en GPUs consumer NVIDIA ni en GPUs AMD sin soporte ROCm/hrx-system: el paquete `.loom` es especifico de gfx1151 y gfx1201.
- Despliegue: `loom-serve` (compilado con Bazel desde el commit `85a695125d` de `loom-port` sobre `hrx-system` `cffb8e5e85`), o `lemonade pull loom-draft/unsloth-Qwen3.5-0.8B-loom` (aunque la model card advierte de que Lemonade todavia no puede servir estos programas).
- Alternativa portable: el GGUF original `Qwen3.5-0.8B-UD-Q4_K_XL.gguf` de unsloth puede servirse con llama.cpp ROCm, que es precisamente la referencia contra la que se compara.
- Throughput esperado en Strix Halo: 250,5 tok/s decode en prompt corto, 159,3 tok/s a 32k, prefill entre 5.792,8 y 10.836,2 tok/s segun longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-0.8B-loom | 0,8B | hasta 65.536 (preset llama.cpp de referencia) | 250,5 tok/s decode en Strix Halo (Loom) | MIT | Paquete Loom para gfx1151 y gfx1201 16 GB |
| unsloth/Qwen3.5-0.8B-GGUF (modelo base) | 0,8B | no disponible | Referencia llama.cpp ROCm: hasta 250,5/1,06 = ~236 tok/s decode en prompt corto | MIT (heredada) | GGUF universal, sirve en llama.cpp, Ollama y otros |
| llama.cpp ROCm `b1413` sirviendo el mismo GGUF | 0,8B | 65.536 configurado | Base de comparacion: margenes de Loom de +0 % a +26 % | MIT (del modelo) | Runtime generico para GPUs AMD |

No se dispone de comparativas con otros modelos de 0,8B (por ejemplo, variantes de Qwen3 o Llama de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` y `hrx-system` `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Hay que compilar `loom-serve` desde ese commit con Bazel.
- Dependencia de hardware muy concreta: solo gfx1151 (Strix Halo) y gfx1201 16 GB; no hay soporte documentado para otras GPUs.
- El modelo base es de 0,8B: capacidad de razonamiento, codigo y conocimiento limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion alto en tareas abiertas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad; no debe asumirse un comportamiento multilingue solido.
- El pipeline declarado (`image-text-to-text`) no esta respaldado por documentacion de vision en la model card; no asumir capacidades multimodales.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter para este modelo.
- El rendimiento se midio con espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU; en entornos con CPU limitada el rendimiento puede degradarse.
- Los runners de benchmark varian entre sesiones y el margen de ruido es de +-3 %; los margenes de +3 % a +6 % deben interpretarse con cautela.
- Licencia MIT del paquete; verificar las condiciones del modelo base Qwen3.5 y de la cuantizacion de unsloth antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-0.8B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50674325144
