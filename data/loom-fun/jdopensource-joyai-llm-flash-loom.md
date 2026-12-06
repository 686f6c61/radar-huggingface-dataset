# loom-fun/jdopensource-JoyAI-LLM-Flash-loom

## Resumen

JoyAI-LLM-Flash es un modelo de lenguaje publicado por el usuario `jdopensource` en Hugging Face, distribuido originalmente en formato GGUF. Sobre ese checkpoint, el usuario `loom-fun` ha generado un paquete empaquetado para el runtime Loom, un motor de inferencia orientado a GPUs AMD (en concreto, la APU Ryzen AI Max+ 395 "Strix Halo", gfx1151). El resultado es `loom-fun/jdopensource-JoyAI-LLM-Flash-loom`, que no introduce cambios en los pesos: es una envoltura en forma de programas `.loom` y un `model.json` que permiten servir el GGUF mediante `loom-serve` o a través de Lemonade.

El interés de este artefacto no reside en el modelo en sí, sino en el motor: la model card documenta comparativas de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware. Según esas mediciones, Loom alcanza 90,6 tok/s en decodificación de prompt corto (+24 % frente a llama.cpp), 51,9 tok/s a 32k de contexto (+47 %) y hasta 2608,9 tok/s en prefill de 2k documentos (+244 %).

La información pública sobre el modelo base (arquitectura, número de parámetros, datos de entrenamiento) no está disponible en la documentación proporcionada; la model card del paquete Loom solo describe el formato de despliegue, las métricas de rendimiento y las capacidades expuestas por la API. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona que es un modelo de mezcla de expertos, "mixture-of-experts", al describir el techo de roofline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por petición |
| Tipos de cuantizacion | IQ4_XS (GGUF `JoyAI-LLM-Flash-IQ4_XS.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base JoyAI-LLM-Flash (número de capas, dimensión de atención, tipo de atención, composición del dataset, tokens de entrenamiento, si hubo RLHF o DPO). La única referencia técnica en la documentación es la mención a que se trata de un modelo de mezcla de expertos, incluida en la explicación del techo de roofline para cuatro flujos concurrentes, donde se asume que los cuatro flujos enrutan a los mismos expertos.

El paquete Loom sí documenta detalles de su propio pipeline de generación: el checkpoint GGUF se procesa con el flujo `loom-skills` sobre una APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y se sirve con `loom-serve` 0.3.0. La model card indica que el GGUF no incluye cabeza MTP ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. La verificación de correctitud se realiza contra una referencia generada con llama.cpp sobre el mismo GGUF, comparando tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k a 32k tokens.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con el esquema `tools` y `tool_calls` de OpenAI.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Contexto de 131.072 tokens por petición.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Modo de razonamiento / thinking: no aplicable según la model card.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no determinado.
- Entrada/salida de audio: no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de chat sobre hardware AMD integrado: el paquete está pensado para ejecutarse en una APU Strix Halo con 228 GB/s de ancho de banda, sin necesidad de GPU dedicada, lo que permite montar un servidor de chat local con contexto de 128k tokens.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y 2608,9 tok/s de prefill en documentos de 2k tokens (2369,9 tok/s a 8k), es adecuado para resumir contratos, informes técnicos o expedientes completos en una sola pasada.
- Asistentes con tool calling: la API expone `tools` y `tool_calls` al estilo OpenAI, de modo que se puede integrar en orquestadores de agentes existentes (LangChain, LlamaIndex, SDK de OpenAI) sin adaptadores personalizados.
- Servicio multiinquilino ligero: con 4 peticiones concurrentes y 153,6 tok/s agregados en decodificación, sirve para pequeños equipos internos o demos sin infraestructura de GPU dedicada.
- Prototipado y evaluación de modelos en entornos AMD: al estar empaquetado como programas `.loom`, permite comparar el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo checkpoint y hardware, útil para decidir el motor de inferencia en producción.
- Integración en Lemonade: el comando `lemonade pull loom-fun/jdopensource-JoyAI-LLM-Flash-loom` permite desplegar el modelo en un servidor local compatible con la API de OpenAI, útil para entornos de desarrollo con restricciones de conectividad.

## Benchmarks y rendimiento

Las métricas publicadas comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1386` sobre el mismo GGUF y el mismo tipo de runner (AMD DevLab Dispatch, Strix Halo). Los valores son la mediana de 3 sesiones (2 para el caso de 4 flujos).

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 90,6 | +24 % | 71 % |
| Decode, contexto 2k | 83,0 | +24 % | 68 % |
| Decode, contexto 32k | 51,9 | +47 % | 74 % |
| Prefill, documento 1k | 2387,5 | +184 % | 34 % |
| Prefill, documento 2k | 2608,9 | +244 % | 40 % |
| Prefill, documento 8k | 2369,9 | +449 % | 50 % |
| Prefill, documento 16k | 1718,1 | +548 % | 49 % |
| Prefill, documento 32k | 1167,8 | +693 % | 51 % |
| 4 flujos, decode agregado | 153,6 | +12 % | 31 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- VRAM estimada: no disponible en la documentación; depende del tamaño total del GGUF IQ4_XS, que no se especifica.
- GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB): explícitamente fuera del alcance de este paquete; el kernel MLA de decodificación no compila para RDNA4 con el SDK 0.3.0.
- Cabe en GPU de consumo: sí, en APUs Strix Halo; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://` y `--pool_backing=fixed`) o Lemonade (`lemonade pull`).
- Latencia y throughput: 90,6 tok/s de decodificación en prompt corto; 2608,9 tok/s de prefill en documentos de 2k; 153,6 tok/s agregados con 4 flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|
| JoyAI-LLM-Flash (Loom) | no disponible | 131.072 | MIT | Loom, GGUF IQ4_XS | Objeto de esta ficha |
| JoyAI-LLM-Flash (llama.cpp ROCm) | no disponible | 65.536 en la comparación (`-c 65536`) | MIT | llama.cpp ROCm b1386, GGUF IQ4_XS | Referencia de rendimiento: 24 % menos en decode corto, hasta 693 % menos en prefill de 32k |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La documentación no describe el modelo base: se desconocen arquitectura, parámetros, datos de entrenamiento y sesgos, lo que impide evaluar su calidad real.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8G u otros); las únicas métricas son de rendimiento del motor.
- El paquete está atado a hardware AMD Strix Halo (gfx1151); en RDNA4 (R9700) el kernel MLA no compila con el SDK 0.3.0.
- Solo se sirve una cuantización (IQ4_XS); no hay variantes en otros formatos ni en precisión completa.
- Límite de 4.096 tokens de salida por petición y de 4 peticiones concurrentes con el preset incluido.
- Sin decodificación especulativa: no hay cabeza MTP ni drafter publicado para este modelo.
- No se ha determinado el soporte de imagen ni de audio.
- Las mediciones comparativas se tomaron en sesiones distintas (llama.cpp el 2026-11-24, Loom el 2026-12-01) y con runners que difieren entre sesiones, según admite la propia model card.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `jdopensource/JoyAI-LLM-Flash-GGUF`, que no se detalla en la documentación.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-fun/jdopensource-JoyAI-LLM-Flash-loom
- Modelo base GGUF: https://huggingface.co/jdopensource/JoyAI-LLM-Flash-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución DevLab de referencia para llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/45330254276
- Ejecución DevLab de referencia para Loom: https://github.com/loom-fun/loom-skills/actions/runs/46729645701
