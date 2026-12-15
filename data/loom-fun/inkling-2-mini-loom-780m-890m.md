# loom-fun/Inkling-2-Mini-Loom-780M-890M

## Resumen

Inkling-2-Mini-Loom-780M-890M es un paquete de despliegue para el motor Loom (del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf`, derivado de `unsloth/Inkling-2-Mini-GGUF`, en formato de programas `.loom` y una tarjeta `model.json`. Lo publica el usuario `loom-fun` y esta orientado a la GPU integrada AMD Radeon 890M (arquitectura gfx1150), con soporte de decodificacion especulativa mediante el modelo borrador DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`).

El modelo base es multimodal de tipo image-text-to-text, con una ventana de contexto nativa de 1.048.576 tokens y licencia MIT. El paquete no modifica los pesos: solo adapta el GGUF a la pila de ejecucion Loom y publica mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo hardware. Su relevancia es que documenta una alternativa de inferencia local en GPUs AMD integradas, con datos de throughput, aceptacion de borradores y limites de memoria GTT.

La ficha se centra en lo que la informacion disponible permite afirmar; los datos de arquitectura interna, entrenamiento y benchmarks academicos del modelo base no estan publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | no disponible (el identificador del repo sugiere un rango de 780M-890M, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 65.536 tokens por peticion con `--memory_bytes=25000000000` en Radeon 890M |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); borrador DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas ni composicion del dataset). Lo unico verificable es que el checkpoint es multimodal de entrada imagen-texto y salida texto, y que se distribuye sin modificar respecto al GGUF de `unsloth/Inkling-2-Mini-GGUF` en cuantizacion UD-Q4_K_XL.

El valor tecnico anadido del paquete esta en la capa de ejecucion: presets de `model.json` para gfx1150 con `context_capacity` de 65.536 y `prefill_capacity` de 2.048, decodificacion especulativa con DSpark (profundidad de borrador 7 en Loom frente a `--spec-draft-n-max 3` en llama.cpp) y una puerta de drafting que decide cuando redactar borradores en cargas de 4 flujos. No se documenta si el modelo base recibio RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Entrada de imagen y texto (pipeline `image-text-to-text`), segun los tags del repo.
- Modo de razonamiento opcional controlado con `enable_thinking` en `chat_template_kwargs`; el ejemplo de la model card lo desactiva.
- Decodificacion especulativa con modelo borrador DSpark, con un 78 % de tokens aceptados en un flujo y un 58 % en cuatro flujos.
- Servicio concurrente: el preset soporta 4 flujos paralelos con 41,8 tok/s agregados en Radeon 890M.
- Contexto largo: hasta 65.536 tokens por peticion en el preset gfx1150 y 1.048.576 nativos.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en portatil con GPU AMD integrada: el paquete arranca con `loom-serve` sobre Radeon 890M y sirve un endpoint OpenAI-compatible, adecuado para prototipos sin GPU dedicada.
- Procesamiento de documentos largos: con 65.536 tokens por peticion en el preset gfx1150 y 705-813 tok/s de prefill en documentos de 1k a 32k, permite resumir o consultar contratos, informes o codebases extensos en local.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Evaluacion de motores de inferencia: las tablas comparativas frente a llama.cpp ROCm b1394 sirven para decidir entre Loom y llama.cpp en hardware gfx1150 con las mismas condiciones.
- Servicio multiusuario ligero: 4 flujos paralelos con 41,8 tok/s agregados cubren un pequeno equipo interno o un entorno de pruebas con varias sesiones simultaneas.
- Razonamiento con modo thinking desactivable: el parametro `enable_thinking` permite alternar entre respuestas rapidas y respuestas con etiquetas think segun la latencia requerida.
- Despliegue reproducible en CI: los archivos `.loom` son identicos en todas las GPU y el preset se selecciona en `model.json`, lo que facilita fijar versiones de motor (`hrx-loom==0.3.0`) y pesos.

## Benchmarks y rendimiento

Datos medidos el 2026-12-14 en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1, frente a llama.cpp ROCm `llamacpp-rocm/b1394` con el mismo GGUF. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 27,2 | +172 % | 36 % |
| Decode tok/s, contexto 2k | 22,7 | +53 % | 32 % |
| Decode tok/s, contexto 32k | 19,8 | +89 % | 32 % |
| Prefill tok/s, documento 1k | 807,1 | +349 % | 15 % |
| Prefill tok/s, documento 2k | 813,6 | +332 % | 16 % |
| Prefill tok/s, documento 8k | 811,7 | +341 % | 17 % |
| Prefill tok/s, documento 16k | 788,6 | +394 % | 17 % |
| Prefill tok/s, documento 32k | 705,5 | +564 % | 16 % |
| 4 flujos, decode agregado tok/s | 41,8 | +84 % | 5 % |
| Tokens borrador aceptados (1 flujo) | 78 % | n/a | n/a |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no se indica un valor de VRAM dedicada; el paquete usa memoria de sistema via GTT. El preset de ejemplo fija `--memory_bytes=25000000000` (unos 23,3 GiB), lo que exige un GTT de al menos 24 GiB.
- Memoria del sistema: 32 GB de RAM como minimo practico para el preset documentado; se configura con `sudo amd-ttm --set 24` y reinicio.
- GPU objetivo: AMD Radeon 890M Graphics (gfx1150), integrada en Ryzen AI 9 HX 375. Los archivos del paquete son los mismos en cualquier GPU, pero solo hay mediciones para gfx1150.
- GPU consumer: si cabe en iGPU AMD Radeon 890M; no hay datos para NVIDIA ni para GPU dedicadas AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el preset y `loom-serve` para servir. Alternativa medida: llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1` y borrador DSpark.
- Slabs de memoria: `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib` en el ejemplo.
- Latencia y throughput: 27,2 tok/s de decode en prompt corto, 19,8 tok/s con 32k de contexto, 705-813 tok/s de prefill y 41,8 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini (Loom, gfx1150) | llama.cpp ROCm b1394 (mismo GGUF) | Inkling-2-Mini-GGUF (unsloth) |
|---|---|---|---|
| Formato | `.loom` + `model.json` | GGUF directo | GGUF |
| Contexto servido | 65.536 por peticion (preset) | 65.536 (`-c 65536`) | 1.048.576 nativos |
| Decode, prompt corto | 27,2 tok/s | ~10 tok/s (inferido del +172 %) | no disponible |
| Prefill, 32k | 705,5 tok/s | ~106 tok/s (inferido del +564 %) | no disponible |
| Decodificacion especulativa | DSpark, profundidad 7, 78 % aceptacion | DSpark, `--spec-draft-n-max 3` | no disponible |
| Licencia | MIT | MIT (hereda) | MIT |
| Hardware medido | Radeon 890M (gfx1150) | Radeon 890M (gfx1150) | no disponible |

No hay datos publicados de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni calidad del modelo base; no hay evaluaciones de alucinacion.
- El contexto efectivo en Radeon 890M queda limitado a 65.536 tokens por el preset, muy por debajo de los 1.048.576 nativos.
- El despliegue depende de GTT: sin al menos 24 GiB de GTT el preset de ejemplo no arranca; en Linux el valor por defecto es la mitad de la RAM.
- `completion_spin_ns=4294967295` activa espera activa y consume CPU mientras hay trabajo en GPU; las mediciones usan ese ajuste.
- Solo hay mediciones en gfx1150 y con `hrx-loom 0.3.0`; el rendimiento en otras GPU no esta verificado.
- Los margenes frente a llama.cpp comparan ejecuciones de jobs distintos y llama.cpp no se volvio a medir para este paquete; diferencias dentro de +-3 % se consideran empate.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB en el momento de la consulta; conviene verificar la integridad de los archivos antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero no hay garantias ni soporte del autor.
- La cuantizacion UD-Q4_K_XL implica perdida de precision frente a pesos sin cuantizar; no se publican metricas de degradacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/Inkling-2-Mini-Loom-780M-890M
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Borrador DSpark: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/main/dspark-Inkling-2-Mini-Q8_0.gguf
