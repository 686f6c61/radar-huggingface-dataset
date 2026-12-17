# loom-draft/HauhauCS-Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-loom

## Resumen

`loom-draft/HauhauCS-Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf`, publicado por el usuario HauhauCS. No es un modelo nuevo ni un fine-tuning adicional: es un artefacto de portabilidad que traduce un GGUF ya existente a un runtime específico para GPUs AMD (ROCm/hrx-system), orientado a hardware Strix Halo (gfx1151).

El modelo subyacente pertenece a la familia Gemma 4, con nomenclatura 26B-A4B que sugiere una arquitectura Mixture-of-Experts de aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, aunque estos datos no están confirmados en la información disponible. Se trata de una variante "uncensored" y "balanced" del checkpoint base, es decir, un ajuste que reduce los filtros de rechazo del modelo original.

Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es 0.0 GB y la fecha de creación es 2026-12-17, lo que indica un artefacto experimental o borrador. Está dirigido a desarrolladores que quieran ejecutar el GGUF en GPUs AMD mediante el stack Loom/Lemonade, no a usuarios que busquen un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida de la nomenclatura A4B; no confirmada en la informacion disponible) |
| Parametros totales | 26B (segun el nombre del modelo; no confirmado) |
| Parametros activos | A4B, aproximadamente 4B activos (segun el nombre; no confirmado) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom` para el runtime Loom) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Modelo base | HauhauCS/Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint sugiere una arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y unos 4.000 millones activos, pero no se aporta confirmacion tecnica.

Lo que si se documenta es la capa de empaquetado: el paquete Loom se genera con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`), sin intervencion de un LLM en el bucle de generacion. Incluye programas `.loom` compilados, un `tokenizer.json`, un `llm_config.json`, un `info.json` con mediciones y un `REPORT.md` con la metodologia. El runtime expone una API compatible con OpenAI (`/v1/chat/completions`). La model card advierte que es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Soporte de concurrencia limitado a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo (temperature, top_k, semilla): estado "no determinado".
- Capacidades multilingues: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no verificadas; la model card incluye gates `agent` y `agent_think_off` pero sin mediciones registradas.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta disenado especificamente para gfx1151 (Ryzen AI Max+ 395). Un desarrollador puede servir el modelo con `loom-serve` y consumirlo via API OpenAI desde una aplicacion local, aprovechando la memoria unificada de ese SoC.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens de ventana permiten procesar documentos extensos o historiales de conversacion largos en una sola peticion, util para pruebas de concepto en entornos de desarrollo.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como caso de prueba para validar `loom-port`, `loom-fetch` y `loom-serve` en un flujo real de generacion de codigo a partir de un GGUF, incluyendo la verificacion de los gates de correctitud.
- Integracion con Lemonade: una vez que una version de hrx-loom incluya el commit necesario, el paquete se puede instalar con `lemonade pull` y usar como backend local en aplicaciones que ya hablan con la API de Lemonade.
- Investigacion sobre modelos sin censura: la variante "uncensored" resulta relevante para estudios sobre comportamiento de rechazo y sesgos en modelos ajustados, siempre que se respete la licencia MIT y se documenten los riesgos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre hardware AMD, el modelo evita enviar datos a servicios en la nube, adecuado para prototipos con datos sensibles en estaciones de trabajo con Strix Halo.
- Benchmarking de runtimes: los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) permiten comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo "not yet re-measured" y que todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con cuantizacion Q4_K_M y 26B parametros totales, el peso del modelo ronda los 14-16 GB, pero es una estimacion basada en el tamano nominal, no un dato del repositorio.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No se documentan soportes para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 16 GB o mas de VRAM o en sistemas con memoria unificada como Strix Halo, aunque no hay mediciones que lo confirmen.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port), Lemonade (pendiente de soporte en version publicada) y `loom-fetch` para descargar el paquete. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; la model card indica que no se han re-medido.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa, ya que no se dispone de benchmarks ni de especificaciones confirmadas del modelo base. Se ofrece una comparativa estructural con el checkpoint original y con el runtime de referencia:

| Aspecto | Este paquete Loom | GGUF original (HauhauCS) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | loom-serve / Lemonade | llama.cpp y derivados | llama.cpp |
| Contexto | 40.960 tokens | no disponible | no disponible |
| Vision / audio | No soportado en Loom | Soportado por el modelo upstream | Soportado si el runtime lo implementa |
| Tool calling | No determinado | no disponible | no disponible |
| Licencia | MIT | MIT (segun el paquete) | MIT |
| Estado | Borrador, 0 descargas | Publicado por HauhauCS | Referencia de correctitud |

## Limitaciones y advertencias

- Es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en los metadatos, lo que sugiere que los archivos pueden no estar subidos o que el paquete esta incompleto.
- No hay mediciones de rendimiento ni de correctitud registradas; todos los gates figuran como "not yet re-measured".
- La variante "uncensored" reduce los filtros de rechazo del modelo original, lo que incrementa el riesgo de generar contenido inapropiado o danoso; requiere evaluacion propia antes de cualquier uso en produccion.
- Vision y audio no estan soportados por Loom aunque el modelo upstream si los tenga, por lo que las capacidades multimodales del checkpoint base se pierden en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas de trabajo con varios usuarios en paralelo.
- Tool calling, razonamiento y muestreo figuran como "no determinado", por lo que no se puede asumir su funcionamiento en pipelines de agentes.
- No hay informacion sobre idiomas soportados; no se puede garantizar un buen rendimiento en castellano.
- El modelo esta orientado a GPUs AMD con ROCm; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- La licencia MIT del paquete no exime de las obligaciones de la licencia del modelo base, que no se detalla en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-loom
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, no al runtime Loom para IA; no se han encontrado enlaces adicionales relevantes al modelo.
