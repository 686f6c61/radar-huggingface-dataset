# loom-fun-staging/Inkling-2-Mini-Loom-gfx1150

## Resumen

Inkling-2-Mini-Loom-gfx1150 es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por `loom-fun-staging` para el checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF`, en su variante `Inkling-2-Mini-UD-Q4_K_XL.gguf`. No es un modelo entrenado desde cero, sino un artefacto de empaquetado y optimizacion de inferencia generado con el flujo `loom-skills` sobre una GPU integrada AMD Radeon 890M (gfx1150).

El modelo subyacente es multimodal de tipo image-text-to-text y el paquete anade decodificacion especulativa (DSpark/`dflash`) y presets de servicio para `loom-serve` sobre ROCm. Su relevancia practica es que demuestra que un modelo de contexto nativo de 1.048.576 tokens puede servirse en hardware de consumo con memoria unificada (GTT), con mejoras medidas frente a llama.cpp ROCm en decodificacion y prefill.

La ficha describe el paquete tal como se publica: la arquitectura interna, el numero de parametros y los datos de entrenamiento del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos en GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; preset `chat-gfx1150` limitado a 65.536 tokens por peticion en Radeon 890M con `--memory_bytes=25000000000` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (checkpoint base); borrador especulativo `dspark-Inkling-2-Mini-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura del transformer subyacente ni sobre el proceso de entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la capa de inferencia: `loom-serve` con `hrx-loom 0.3.0` sobre ROCm, con decodificacion especulativa mediante un modelo borrador DSpark (profundidad de borrador 7 en Loom, frente a `--spec-draft-n-max 3` en llama.cpp) y una compuerta de drafting que decide dinamicamente cuando aplicar la especulacion.

El checkpoint base es `unsloth/Inkling-2-Mini-GGUF` en cuantizacion `UD-Q4_K_XL`, sin modificar. El preset `chat-gfx1150` fija `context_capacity` en 65.536 tokens y `prefill_capacity` en 2.048 para el presupuesto de memoria de la Radeon 890M; los programas, pesos y tokenizador son identicos en cualquier GPU. La memoria de esta GPU se asigna desde RAM del sistema via GTT, por lo que el presupuesto de 25.000.000.000 bytes requiere un GTT de al menos 24 GiB (maquina de 32 GB).

## Capacidades

- Generacion de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Entrada multimodal image-text-to-text (etiqueta `vision` en el paquete).
- Modo de razonamiento opcional controlado por `chat_template_kwargs` (`enable_thinking`), desactivado por defecto en el ejemplo de la tarjeta.
- Decodificacion especulativa con borrador DSpark y aceptacion medida del 78 % de tokens redactados.
- Servicio multi-stream: 4 peticiones en paralelo con decodificacion agregada.
- Contexto largo: hasta 65.536 tokens por peticion en el preset de gfx1150, con contexto nativo de 1.048.576 tokens.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en portatil con GPU integrada: el preset `chat-gfx1150` con 65.536 tokens de contexto permite mantener historiales largos en una maquina de 32 GB con Radeon 890M, sin GPU dedicada.
- Procesamiento de documentos extensos: el prefill medido de 705,5 tok/s con prompts de 32k tokens hace viable resumir o extraer informacion de documentos largos en hardware de consumo.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir, etiquetar o responder preguntas sobre imagenes dentro de la misma ventana de contexto.
- Servicio multiusuario ligero: con 4 streams en paralelo y 41,8 tok/s agregados, es adecuado para un pequeno equipo interno que comparta un unico nodo.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1394`, util para decidir el motor de despliegue en AMD.
- Prototipado de agentes con razonamiento opcional: el interruptor `enable_thinking` permite activar razonamiento solo en consultas que lo requieran, ahorrando tokens en el resto.
- Despliegue reproducible en entornos ROCm: los programas `.loom` y `model.json` fijan presupuesto de memoria, slabs de estado y pesos, lo que reduce la variabilidad entre maquinas.

## Benchmarks y rendimiento

Mediciones del paquete en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1 LTS, frente a llama.cpp ROCm `llamacpp-rocm/b1394` con el mismo GGUF y los mismos prompts:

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
| 4 streams, decode agregado tok/s | 41,8 | +84 % | 5 % |
| Tokens redactados aceptados | 78 % | n/a | n/a |

Metodologia: mediana de 3 sesiones (4 muestras en `decode_2k`), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajuste en ninguno de los dos motores. En 4 streams, la compuerta de drafting de Loom acepto el 58 % de los tokens redactados. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el preset de referencia usa `--memory_bytes=25000000000` (unos 23,3 GiB) sobre memoria unificada GTT; requiere GTT de al menos 24 GiB, es decir, una maquina de 32 GB de RAM.
- GPU medidas: AMD Radeon 890M Graphics (gfx1150) en Ryzen AI 9 HX 375; es el unico dispositivo con mediciones publicadas.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta etiquetado para gfx1150.
- Despliegue: `hrx-loom[hf]==0.3.0`, `loom-fetch` para descargar el preset `chat-gfx1150` y `loom-serve` con `--device=amdgpu://`, `--state_slab_bytes=8mib`, `--weight_slab_bytes=64mib` y `completion_spin_ns=4294967295` para espera activa.
- Latencia y throughput: 27,2 tok/s en decode corto, 19,8 tok/s con 32k de contexto y 705,5 a 813,6 tok/s en prefill segun longitud del documento.
- Alternativa de motor: llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1` y borrador DSpark Q8_0.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Loom-gfx1150 | Inkling-2-Mini-GGUF (unsloth) | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 65.536 en preset gfx1150 (nativo 1.048.576) | no disponible | 65.536 configurado |
| Decode corto (tok/s) | 27,2 | n/a | ~10 (inferido del margen +172 %) |
| Prefill 32k (tok/s) | 705,5 | n/a | ~106 (inferido del margen +564 %) |
| Licencia | MIT | MIT | MIT (pesos) |
| Formato | `.loom` + `model.json` | GGUF | GGUF |

Los valores de llama.cpp son estimaciones derivadas de los margenes publicados, no cifras medidas directamente en la informacion disponible. No se dispone de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete esta optimizado y medido unicamente para gfx1150 (Radeon 890M); el rendimiento en otras GPU no esta documentado.
- El contexto efectivo en el preset `chat-gfx1150` es de 65.536 tokens, muy inferior al contexto nativo de 1.048.576 tokens, por el limite de memoria del dispositivo.
- Requiere configurar el GTT a 24 GiB (`sudo amd-ttm --set 24` y reinicio); sin ello el preset no arranca.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Las mediciones proceden de una unica maquina nombrada, no de un runner de DevLab, y llama.cpp no se volvio a medir para este paquete.
- No hay datos sobre sesgos, tasas de alucinacion, idiomas soportados ni calidad en benchmarks.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base `unsloth/Inkling-2-Mini-GGUF`.
- El repo tiene 0,0 GB y 67 descargas: es un artefacto de staging, sin garantia de mantenimiento.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Inkling-2-Mini-Loom-gfx1150
- Checkpoint base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
