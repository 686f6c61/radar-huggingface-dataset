# loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue en formato `.loom` (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf` de `ggml-org` para GPUs AMD de la clase Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), dentro del ecosistema Loom de ROCm/hrx-system.

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un modelo multimodal de 7.000 millones de parametros con capacidad de vision y lenguaje, cuantizado a Q4_K_M para caber en GPU de consumo y semiprofesionales de 16 GB. La relevancia de este paquete concreto no es el modelo en si (ya disponible en GGUF), sino la via de ejecucion optimizada para hardware AMD: el autor publica mediciones frente a llama.cpp ROCm en Strix Halo, con mejoras de hasta +27 % en decodificacion a 32k de contexto y penalizaciones de entre -25 % y -81 % en prefill segun longitud.

Es un artefacto experimental (runtime en borrador, 2 descargas, 0 likes) orientado a quienes quieran probar el stack Loom en GPUs AMD antes de que haya una release estable de `hrx-loom` que lo sirva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen2.5-VL-7B-Instruct; empaquetado Loom sobre GGUF |
| Parametros totales | 7B (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de llama.cpp de referencia (`-c 65536`); contexto nativo del modelo base no detallado en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint: sirve el GGUF `Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf` de `ggml-org` mediante el runtime Loom de ROCm/hrx-system. El modelo base Qwen2.5-VL-7B-Instruct es un transformer multimodal de 7B parametros que procesa imagenes y texto en un unico espacio de tokens, con pipeline `image-text-to-text`. La cuantizacion Q4_K_M reduce el peso a aproximadamente 4,5-5 GB, lo que permite cargarlo en GPUs de 16 GB junto con el estado de inferencia.

Los programas `.loom` se generan con `loom-port` (commit `40c6eb6cf9`), compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime propios. El autor advierte que la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas; hasta que una release incluya esa revision hay que compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). No se detallan datos de entrenamiento, composicion del dataset ni si el modelo base uso RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes y texto combinados (entrada multimodal).
- Capacidad de vision-lenguaje heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions` en `http://127.0.0.1:8080`).
- Soporte de tool calling / function calling: no detallado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no detallado en la informacion disponible.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- **Despliegue local en GPUs AMD de consumo y semiprofesionales**: el paquete esta disenado para Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070), con presets de memoria especificos (`--memory_bytes=15000000000`, slabs de estado y pesos). Es adecuado para desarrolladores que quieran ejecutar un VLM de 7B en hardware AMD sin depender de CUDA.
- **Atencion al cliente automatizada con contexto largo**: el servidor se configura con `-c 65536` en la comparativa de referencia y el modelo mantiene decodificacion a 43,8 tok/s con 2k de contexto y 27,6 tok/s con 32k en Strix Halo, lo que permite conversaciones multi-turno con historial extenso.
- **Procesamiento de documentos con imagenes**: al ser `image-text-to-text`, puede alimentarse con capturas, escaneos o diagramas acompanados de preguntas en texto; el prefill a 1k es de 1040,9 tok/s, adecuado para documentos de una pagina, aunque cae a 174,8 tok/s en 32k.
- **Prototipado de pipelines de vision-lenguaje en ROCm**: util para validar integraciones antes de migrar a una release estable de `hrx-loom`, usando la API OpenAI-compatible con `curl` o cualquier cliente compatible.
- **Evaluacion comparativa de motores de inferencia**: el paquete incluye mediciones frente a llama.cpp ROCm b1408 en el mismo runner, por lo que sirve para reproducir y comparar rendimiento de motores en hardware AMD.
- **Inferencia con multiples streams**: la metodologia contempla 4 peticiones paralelas con agregado de tokens por segundo (aunque el valor no se registro en la tabla publicada), util para servidores con varios usuarios concurrentes.
- **Integracion con Lemonade**: el flujo `lemonade pull loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom` esta documentado, aunque el autor advierte que la version actual de Lemonade aun no sirve estos programas.

## Benchmarks y rendimiento

Mediciones publicadas en Strix Halo (gfx1151, AMD DevLab Dispatch, limite de 85 W), comparadas con llama.cpp ROCm b1408 sobre el mismo GGUF, mismo runner y mismos prompts. Margen frente al mejor llama.cpp (ROCm/Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 46,7 | +0 % |
| Decode tok/s, contexto 2k | 43,8 | +0 % |
| Decode tok/s, contexto 32k | 27,6 | +27 % |
| Prefill tok/s, documento 1k | 1040,9 | -25 % |
| Prefill tok/s, documento 2k | 926,2 | -35 % |
| Prefill tok/s, documento 8k | 518,1 | -60 % |
| Prefill tok/s, documento 16k | 313,6 | -73 % |
| Prefill tok/s, documento 32k | 174,8 | -81 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, una para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna fila (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto); argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`; roofline no calculado; medido el 2026-12-15 en runner X2-LA03-S04-D02.

Los resultados para Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) aparecen en la model card pero el contenido proporcionado se corta antes de mostrar la tabla.

## Requisitos de hardware

- **VRAM estimada**: el paquete esta pensado para GPUs de 16 GB; el preset de gfx1201 fija `--memory_bytes=15000000000` (15 GB), con slabs de estado de 4 MiB y de pesos de 64 MiB. El checkpoint Q4_K_M ocupa aproximadamente 4,5-5 GB, dejando margen para KV cache y estado.
- **GPU recomendadas**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 16 GB (RX 9070 XT, RX 9070). No se mencionan GPUs NVIDIA ni otras AMD.
- **Cabida en GPU de consumo**: si, en GPUs AMD de 16 GB de la clase gfx1201; no hay datos para GPUs de menos VRAM.
- **Opciones de despliegue**: `loom-serve` (con presets `chat` para Strix Halo y `chat-16gb` para gfx1201), Lemonade (flujo documentado, aunque la version actual no sirve estos programas), y como referencia comparativa llama.cpp ROCm b1408. No se documenta vLLM, Ollama ni TGI para este paquete.
- **Latencia y throughput**: en Strix Halo, decode de 46,7 tok/s con prompt corto, 43,8 tok/s a 2k y 27,6 tok/s a 32k; prefill de 1040,9 tok/s a 1k y 174,8 tok/s a 32k. Para gfx1201 no hay datos en la informacion proporcionada.
- **Requisito de runtime**: hace falta compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` hasta que una release de `hrx-loom` incluya esa revision; `hrx-loom 0.3.0` y Lemonade no sirven estos programas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (GGUF `ggml-org`) | 7B | 65.536 (config. servidor) | GGUF Q4_K_M | MIT | Checkpoint base sin empaquetar; se sirve con llama.cpp, Ollama u otros |
| `loom-draft/...-loom` (este paquete) | 7B | 65.536 (config. servidor) | `.loom` + GGUF | MIT | Presets para Strix Halo y gfx1201; runtime en borrador |
| Alternativas de VLM de 7B en GGUF | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la informacion disponible |

No se dispone de comparativas con otros VLM de tamano similar (por ejemplo, Llama 3.2 Vision 11B o Pixtral 12B) en la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas provienen de `loom-port 40c6eb6cf9` con backports de runtime; `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` manualmente con Bazel.
- **Penalizacion en prefill**: frente a llama.cpp, Loom es entre un 25 % y un 81 % mas lento procesando prompts largos (de 1k a 32k), lo que afecta a cargas con documentos extensos o imagenes de alta resolucion.
- **Sin decodificacion especulativa**: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que no se puede acelerar la decodificacion con drafting.
- **Cobertura de hardware limitada**: solo se documentan Strix Halo (gfx1151) y Radeon gfx1201 16 GB; no hay soporte ni mediciones para NVIDIA, otras AMD o GPUs con menos de 16 GB.
- **Sesgos y alucinacion**: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; al ser un VLM de 7B cuantizado a Q4_K_M, cabe esperar degradacion respecto al modelo en precision completa, aunque no hay datos que lo cuantifiquen.
- **Idiomas**: no se especifican los idiomas soportados en la ficha de Hugging Face ni en la model card.
- **Licencia**: MIT, permisiva para uso comercial, pero el paquete depende de componentes de ROCm/hrx-system y Loom cuyas condiciones no se detallan.
- **Madurez del artefacto**: 2 descargas y 0 likes; creado y actualizado el 2026-12-15, sin senales de mantenimiento posterior.
- **Benchmarks parciales**: los resultados de gfx1201 no aparecen completos en la informacion proporcionada; el valor de 4 streams no se registro y la roofline no se calculo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/49486112024
