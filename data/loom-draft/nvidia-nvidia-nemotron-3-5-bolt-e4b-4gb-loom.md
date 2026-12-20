# loom-draft/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom

## Resumen

Este paquete distribuye el checkpoint GGUF `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf`, derivado del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` de NVIDIA, empaquetado en formato Loom (programas `.loom` y una tarjeta `model.json`) por el usuario `loom-draft`. Loom es un runtime de inferencia para GPUs AMD basado en ROCm/hrx-system, y este paquete está específicamente compilado para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

El modelo subyacente es un Nemotron 3.5 "Bolt" E4B, una variante de 4 GB de pesos cuantizados en Q4_K_M, orientada a despliegue local en hardware de consumo con memoria unificada o VRAM limitada. La ficha se centra en el paquete Loom, ya que la información proporcionada no incluye la model card original de NVIDIA ni detalles de arquitectura, entrenamiento o benchmarks del modelo base.

La relevancia de este paquete es operativa: permite ejecutar un modelo Nemotron de NVIDIA sobre GPUs AMD mediante el runtime Loom, con mediciones de rendimiento comparadas frente a llama.cpp ROCm en Strix Halo. Es un artefacto en estado de borrador ("draft runtime"), por lo que requiere compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo indica "E4B") |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens nativos (35.840 tokens por petición con el presupuesto de memoria de 15 GB en gfx1201 16 GB) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en formato Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` en la documentación proporcionada: no se detalla si es transformer denso, MoE, híbrido o SSM, ni el número de parámetros totales o activos, ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí documenta el paquete es la capa de despliegue: el checkpoint GGUF se carga sin modificar en el runtime Loom, generado con `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. Se ofrecen dos presets: `chat` para Strix Halo (gfx1151) y `chat-16gb` para Radeon gfx1201 de 16 GB. El preset de gfx1201 fija `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`, y el modo de espera activa de completados GPU se activa con `completion_spin_ns=4294967295`.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Pipeline declarado en Hugging Face: `image-text-to-text`, lo que sugiere capacidades multimodales de entrada de imagen y texto; no se detalla el alcance real.
- Ejecución local en GPUs AMD Strix Halo y Radeon gfx1201 de 16 GB mediante Loom.
- Soporte de contexto largo: hasta 65.536 tokens nativos, con límite práctico de 35.840 tokens por petición en el preset de 16 GB.
- Servicio HTTP local con `loom-serve` y descarga mediante Lemonade (`lemonade pull`).
- No se documentan tool calling, function calling, modo thinking, agentes multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el preset `chat` permite servir el modelo con `loom-serve` y consumirlo desde una API compatible con OpenAI, aprovechando la memoria unificada del chip para mantener el modelo residente.
- Procesamiento de documentos largos en GPU de 16 GB: con 35.840 tokens por petición en el preset `chat-16gb`, el modelo puede resumir o responder preguntas sobre documentos extensos sin salir de la VRAM de una RX 9070 XT.
- Evaluación de rendimiento de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm, útil para equipos que comparan motores de inferencia en hardware AMD antes de adoptar uno en producción.
- Prototipado de aplicaciones multimodales: el pipeline `image-text-to-text` permite experimentar con entradas de imagen y texto en local sin depender de APIs en la nube.
- Despliegue en estaciones de trabajo con GPU AMD: integración vía Lemonade o `loom-serve` para servir el modelo en un entorno de desarrollo interno con licencia MIT.
- Benchmarking de cuantización Q4_K_M: permite medir la calidad y velocidad de un Nemotron E4B cuantizado a Q4_K_M en hardware de consumo frente a otras cuantizaciones o motores.
- Investigación sobre runtimes alternativos: el paquete documenta el flujo de compilación de `loom-serve` desde un commit concreto, útil para reproducir experimentos de inferencia en ROCm.

## Benchmarks y rendimiento

El paquete incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en Strix Halo (gfx1151) a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 58,5 | +6 % |
| Decode tok/s, contexto 2k | 56,1 | +7 % |
| Decode tok/s, contexto 32k | 45,7 | +10 % |
| Prefill tok/s, documento 1k | 2720,4 | -2 % |
| Prefill tok/s, documento 2k | 2651,2 | -2 % |
| Prefill tok/s, documento 8k | 2649,4 | -5 % |
| Prefill tok/s, documento 16k | 2049,4 | -16 % |
| Prefill tok/s, documento 32k | 1484,1 | -27 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificación especulativa | no aplica | no aplica |

Metodología: misma GGUF, mismo runner de AMD DevLab Dispatch, mismos prompts; Loom con espera activa; mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores. Medido el 2026-12-20 en un runner Strix Halo X2-LA05-S01-D08.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está diseñado para Strix Halo (memoria unificada) y GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). En gfx1201 el presupuesto de servicio se fija en 15.000.000.000 bytes.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon RX 9070 XT y RX 9070 (gfx1201, 16 GB).
- No hay soporte documentado para GPUs NVIDIA en este paquete; el runtime es ROCm/hrx-system.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port hasta que haya una release de hrx-loom que lo incluya) o Lemonade mediante `lemonade pull loom-draft/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom`.
- Latencia y throughput: en Strix Halo a 85 W, 58,5 tok/s de decode en prompt corto y 45,7 tok/s a 32k de contexto; prefill de 2720 tok/s en documentos de 1k y 1484 tok/s en documentos de 32k.
- El paquete ocupa 0,1 GB en el repositorio de Hugging Face, pero el checkpoint GGUF subyacente se descarga por separado mediante `loom-fetch`.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con modelos de la misma categoría. La única comparación documentada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo checkpoint, no frente a otros modelos.

| Aspecto | Este paquete (Loom) | llama.cpp ROCm (mismo GGUF) |
|---|---|---|
| Modelo | Nemotron-3.5-Bolt-E4B Q4_K_M | Nemotron-3.5-Bolt-E4B Q4_K_M |
| Hardware | Strix Halo (gfx1151) | Strix Halo (gfx1151) |
| Decode corto | 58,5 tok/s | ~55 tok/s (inferido del margen +6 %) |
| Prefill 32k | 1484,1 tok/s | ~2033 tok/s (inferido del margen -27 %) |
| Licencia | MIT | MIT (del modelo) |

## Limitaciones y advertencias

- Runtime en estado borrador: los programas `.loom` provienen de un commit concreto de loom-port (`85a695125d`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Solo hardware AMD: no hay soporte documentado para GPUs NVIDIA ni para GPUs AMD fuera de gfx1151 y gfx1201 de 16 GB.
- Contexto efectivo reducido en gfx1201: el presupuesto de memoria de 15 GB limita a 35.840 tokens por petición frente a los 65.536 nativos.
- Prefill más lento que llama.cpp en contextos largos (hasta -27 % a 32k), lo que puede penalizar cargas con documentos extensos.
- Sin decodificación especulativa activada en este paquete (el drafter dflash clasificado no se usa todavía).
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad del modelo base; la model card original de NVIDIA no está incluida.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` antes de uso comercial.
- El pipeline declarado es `image-text-to-text`, pero no se documenta el alcance real de las capacidades multimodales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- `info.json` con throughput y techos de roofline: incluido en el repositorio de Hugging Face
