# loom-draft/unsloth-Qwen3.5-0.8B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-0.8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-0.8B-GGUF`, en su variante `Qwen3.5-0.8B-UD-Q4_K_XL.gguf`. El autor del repositorio es `loom-draft` y el modelo base es un Qwen3.5 de 0,8B de parametros, por lo que no se trata de un modelo nuevo ni de un fine-tune: es un empaquetado de inferencia optimizado para hardware AMD concreto.

El objetivo es servir el modelo en GPUs AMD mediante el runtime `hrx-loom` / `loom-serve` (y a traves de Lemonade), con presets especificos para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y para la clase Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Es relevante ahora porque publica mediciones de rendimiento frente a llama.cpp ROCm `b1411` sobre el mismo GGUF y el mismo runner, con ganancias de hasta +25 % en prefill y +11 % en decodificacion en Strix Halo.

La ficha se apoya en la model card del autor y en los metadatos de Hugging Face. El pipeline declarado en el Hub es `image-text-to-text`, aunque la informacion disponible no detalla capacidades de vision ni la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 de 0,8B; la model card no describe la arquitectura) |
| Parametros totales | 0,8B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los benchmarks cubren hasta 32k tokens de contexto |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |
| Modelo base | unsloth/Qwen3.5-0.8B-GGUF |
| Pipeline declarado | image-text-to-text |
| Tamano del repo | 0,0 GB (segun el Hub) |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-18 |
| Descargas / likes | 65 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-0.8B en la documentacion proporcionada (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO). Lo unico verificable es que el checkpoint de partida es `Qwen3.5-0.8B-UD-Q4_K_XL.gguf`, una cuantizacion dinamica Q4_K_XL de Unsloth, y que el paquete Loom no modifica los pesos.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, y se ejecutan con `loom-serve` construido contra ROCm/hrx-system `4804a0259e`. El paquete incluye presets diferenciados por GPU (`chat` para gfx1151 y `chat-16gb` para gfx1201 con presupuesto de memoria de 15.000.000.000 bytes) y opciones de servicio como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva previa del pool de memoria). La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- El pipeline declarado en el Hub es `image-text-to-text`, lo que sugiere soporte multimodal, pero la model card no lo detalla ni lo confirma.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub no esta relleno).
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion multi-stream: la model card menciona una fila de benchmark con 4 peticiones paralelas, pero el valor no fue registrado.

## Casos de uso

- Inferencia local en Strix Halo: el preset `chat` permite servir el modelo en un Ryzen AI Max+ 395 con `loom-serve` y una API compatible con OpenAI, util para asistentes personales o prototipos sin GPU dedicada.
- Despliegue en GPU de escritorio AMD: el preset `chat-16gb` con `--memory_bytes=15000000000` encaja en RX 9070 XT o RX 9070 de 16 GB, adecuado para aplicaciones de chat local en estaciones de trabajo.
- Sustitucion de llama.cpp en pipelines existentes: al exponer la misma ruta `/v1/chat/completions`, un cliente que ya hable con llama.cpp puede apuntar a `loom-serve` y obtener hasta +25 % de prefill en documentos de 1k tokens segun las mediciones del autor.
- Procesado de documentos de hasta 32k tokens: los benchmarks muestran 5484,8 tok/s de prefill y 159,1 tok/s de decodificacion con 32k de contexto en Strix Halo, util para resumen o preguntas sobre documentos largos.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner, mismas prompts) y enlaces a la ejecucion de DevLab Dispatch, lo que sirve para replicar o auditar las cifras frente a llama.cpp.
- Integracion con Lemonade: mediante `lemonade pull loom-draft/unsloth-Qwen3.5-0.8B-loom` el modelo se incorpora a un servidor local gestionado, util para equipos que ya usan Lemonade como capa de servicio.
- Banco de pruebas de cuantizacion: al fijar la cuantizacion `UD-Q4_K_XL` y el modelo base, sirve para medir el efecto del runtime (Loom frente a llama.cpp ROCm) sin variar los pesos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Strix Halo (gfx1151), AMD DevLab Dispatch, limite de potencia de 85 W, frente a llama.cpp ROCm `b1411` con los mismos prompts y el mismo GGUF. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 245,8 | +11 % |
| Decode tok/s, contexto 2k | 229,8 | +3 % |
| Decode tok/s, contexto 32k | 159,1 | +1 % |
| Prefill tok/s, documento 1k | 10282,0 | +25 % |
| Prefill tok/s, documento 2k | 10534,5 | +18 % |
| Prefill tok/s, documento 8k | 9596,2 | +10 % |
| Prefill tok/s, documento 16k | 7929,5 | +15 % |
| Prefill tok/s, documento 32k | 5484,8 | -1 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia del autor: valores medianos de 6 sesiones (mediana de muestras por sesion: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; margenes dentro de ±3 % se consideran empate; medicion del 2026-12-18 en runner X2-LA03-S01-D01. La model card indica que la roofline no fue calculada.

Para Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070) la model card solo confirma que el paquete se sirve en esa clase de GPU; no se publican cifras de rendimiento para ese caso en la informacion disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset para gfx1201 fija un presupuesto de servicio de 15.000.000.000 bytes (unos 15 GB), lo que indica que el paquete esta dimensionado para GPUs de 16 GB. Para Strix Halo (memoria unificada) no se indica presupuesto explicito.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No se mencionan GPUs NVIDIA ni otras arquitecturas AMD.
- Cabe en GPU de consumo: si, en RX 9070 XT y RX 9070 de 16 GB, y en equipos Strix Halo con memoria unificada.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`, o Lemonade (`lemonade pull`). La model card advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y que hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado en Strix Halo: 245,8 tok/s de decode en prompt corto, 159,1 tok/s con 32k de contexto y entre 5484,8 y 10534,5 tok/s de prefill segun longitud del documento.
- Latencia: no disponible de forma explicita; las cifras anteriores son de throughput.
- Ajustes de servicio relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU), `--pool_backing=fixed`, `--memory_bytes`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.

## Comparativa con modelos similares

| Aspecto | Qwen3.5-0.8B (paquete Loom) | Qwen3.5-0.8B GGUF (unsloth) | llama.cpp ROCm b1411 sobre el mismo GGUF |
|---|---|---|---|
| Parametros | 0,8B | 0,8B | 0,8B |
| Contexto | no disponible (benchmarks hasta 32k) | no disponible | no disponible (configurado `-c 65536` en los benchmarks) |
| Formato | `.loom` + `model.json` | GGUF `UD-Q4_K_XL` | GGUF `UD-Q4_K_XL` |
| Licencia | MIT | MIT (heredada del modelo base) | MIT (heredada del modelo base) |
| Hardware soportado | Strix Halo gfx1151 y gfx1201 16 GB | Generico (segun backend) | ROCm y Vulkan |
| Rendimiento relativo | +11 % decode corto, +25 % prefill 1k en Strix Halo | no aplica (es el punto de partida) | linea base de la comparativa |
| Madurez del runtime | borrador: requiere `loom-serve` compilado desde un commit concreto | ampliamente soportado | ampliamente soportado |

No se dispone de datos para comparar con otros modelos de 0,8B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `c78994a957`; la model card afirma que hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia, por lo que hay que compilar `loom-serve` desde ese commit.
- Compatibilidad de hardware muy restringida: solo se documentan Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte declarado para NVIDIA ni para otras GPUs AMD.
- El paquete no modifica el modelo: cualquier sesgo, riesgo de alucinacion o limitacion linguistica del Qwen3.5-0.8B base aplica igual, y no se documentan en la informacion disponible.
- El pipeline declarado es `image-text-to-text`, pero no hay documentacion que confirme ni describa capacidades de vision; no debe asumirse su funcionamiento.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, segun la model card.
- El margen frente a llama.cpp en prefill de 32k es de -1 %, dentro del ruido de ±3 % declarado por el autor; las ganancias no son uniformes en todos los regimenes.
- Los benchmarks se midieron en runners de AMD DevLab Dispatch que varian entre sesiones, con 85 W de limite de potencia y sin barrido de ajuste en ninguno de los motores.
- Licencia MIT: permite uso comercial, pero el repositorio no incluye terminos adicionales ni garantias; el modelo base es de terceros y conviene verificar sus condiciones.
- Repositorio con 65 descargas y 0 likes, creado y actualizado en diciembre de 2026: sin validacion de la comunidad.
- El tamano del repo figura como 0,0 GB en el Hub, lo que no permite estimar el peso real de los artefactos descargados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-0.8B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50335042469
- `info.json` con throughput bruto y fuentes de medicion: referenciado en la model card como `info.json` del repositorio
