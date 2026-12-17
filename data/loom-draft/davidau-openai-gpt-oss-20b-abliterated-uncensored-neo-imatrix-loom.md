# loom-draft/DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de ejecución en formato Loom (`.loom` y `model.json`) generado con `loom-port` a partir del checkpoint GGUF `OpenAI-20B-NEOPlus-Uncensored-Q8_0.gguf` de DavidAU, una variante "abliterated/uncensored" del modelo GPT-OSS-20B de OpenAI. El objetivo del paquete es permitir la inferencia de ese GGUF en GPUs AMD mediante el runtime Loom/hrx-system (ROCm), orientado específicamente a APUs Strix Halo (gfx1151), como alternativa a llama.cpp.

El modelo subyacente es un transformer de 20.000 millones de parámetros (según el nombre del checkpoint) con contexto configurado de 40.960 tokens por petición, cuantizado en Q8_0 con una matriz de importancia (Imatrix) y con las capas de rechazo eliminadas mediante la técnica de "abliteration". La relevancia práctica es acotada: es un paquete experimental (runtime "draft", sin mediciones de rendimiento ni gates de corrección re-medidos) con 0 descargas y 0 likes, publicado como borrador.

No hay información sobre arquitectura interna, datos de entrenamiento ni evaluación del modelo base en la documentación disponible; todos los datos proceden de la model card del paquete Loom y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible; derivado de GPT-OSS-20B) |
| Parametros totales | 20B (según nombre del checkpoint; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q8_0 con Imatrix (GGUF); el paquete Loom sirve ese checkpoint sin modificar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Esquema de card | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La documentación disponible no describe la arquitectura del modelo subyacente más allá de su origen: es una variante "abliterated" y "uncensored" del GPT-OSS-20B de OpenAI, producida por DavidAU y cuantizada en Q8_0 con Imatrix. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La técnica de abliteration implica la modificación de direcciones de activación para suprimir el comportamiento de rechazo, pero no se detalla el procedimiento en la información proporcionada.

El paquete Loom en sí no es un modelo entrenado, sino un artefacto de compilación: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF y de `llm_config.json`, sin LLM en el bucle. El runtime requiere una revisión concreta de `hrx-loom` (construida desde el commit de `loom-port`), ya que las versiones publicadas 0.3.0 y Lemonade todavía no pueden servir estos programas. Las innovaciones destacadas son de infraestructura, no de modelado: `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por preset.
- Tool calling / function calling: estado "no determinado" en la card.
- Razonamiento / thinking: marcado como "no aplicable" en la card.
- Decodificación especulativa: "no aplicable".
- Entrada de imagen y de audio: "no aplicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "no determinado".
- Capacidades multilingües: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Ejecución local de un LLM de 20B en APUs AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete está diseñado para servir el GGUF Q8_0 mediante `loom-serve` sobre ROCm, aprovechando la memoria unificada de la APU en lugar de depender de llama.cpp.
- Experimentación con modelos sin censura en investigación de seguridad: permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo en un modelo de 20B, siempre que se asuma que las métricas de calidad no están verificadas.
- Procesamiento de documentos largos de hasta ~40k tokens: análisis, resumen o extracción sobre textos extensos dentro de una única petición, con la limitación de 4.096 tokens de salida.
- Integración en prototipos con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir clientes existentes por `loom-serve` sin cambiar el código de aplicación, aunque con concurrencia de 1.
- Evaluación de la pila Loom frente a llama.cpp: el repositorio define gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) pensados para comparar fidelidad numérica y comportamiento, útiles para quien quiera reproducir o completar esas mediciones.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su incorporación en flujos internos, aunque el modelo base tiene su propia licencia que debe verificarse en el repositorio de DavidAU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "aún no se han vuelto a medir" y que todos los gates de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Para referencia, un checkpoint de 20B en Q8_0 ocupa aproximadamente 20-22 GB de pesos, pero no se ha confirmado en la documentación.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm; el paquete está etiquetado `strix-halo`.
- GPU NVIDIA: no soportado por este paquete (runtime basado en ROCm/hrx-system).
- Cabe en GPU de consumo: no confirmado; Strix Halo es una APU con memoria unificada, no una GPU discreta.
- Despliegue: `loom-serve` (requiere build desde el commit `c78994a957` de `loom-port`), `loom-fetch` para descarga, Lemonade (con la salvedad de que la versión publicada no sirve aún estos programas).
- Latencia y throughput: no disponibles (mediciones pendientes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (Loom, GPT-OSS-20B abliterated Q8_0) | 20B (según nombre) | 40.960 | `.loom` + GGUF Q8_0 | MIT | Borrador, 0 descargas, gates sin medir |
| DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf | 20B (según nombre) | no disponible | GGUF | no disponible en esta ficha | Checkpoint base del que deriva este paquete |
| GPT-OSS-20B (OpenAI) | 20B (según nombre) | no disponible | no disponible | no disponible | Modelo original; esta ficha no dispone de sus datos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado "draft": los programas se generaron contra una revisión concreta de `hrx-system` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Ningún gate de corrección ha sido re-medido en Strix Halo: no hay evidencia registrada de fidelidad numérica frente a llama.cpp, ni de consistencia en concurrencia, ni de comportamiento de tool calling.
- Tool calling, razonamiento, muestreo y decodificación especulativa figuran como "no determinado" o "no aplicable"; no asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens: poco adecuado para cargas de servicio concurrentes.
- Modelo "uncensored/abliterated": la supresión de rechazos incrementa el riesgo de generar contenido dañino o inapropiado; requiere filtros y políticas de uso en cualquier despliegue real.
- Riesgo de alucinación: no evaluado; sin benchmarks ni gates de calidad no hay evidencia de fiabilidad.
- Idiomas soportados: no disponibles; no se puede asumir buen rendimiento en castellano.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base (DavidAU y GPT-OSS-20B) deben verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en el mismo instante: artefacto sin validación comunitaria.
- La URL de la card mezcla nombres de checkpoint (`Huihui-gpt-oss-20b-BF16-abliterated` en el ejemplo de `loom-fetch` y en el `model` del curl) que no coinciden con el checkpoint declarado; posible inconsistencia de configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom
- Checkpoint base: https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
