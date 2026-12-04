# 1bit-MONSTER/qwen3.5-4b-mtp-loom

## Resumen

Qwen3.5-4B-MTP-loom es un paquete de despliegue en formato Loom para el checkpoint GGUF Qwen3.5-4B-MTP, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada que incluye programas `.loom` y una tarjeta `model.json` para servir el GGUF original de Unsloth (`Qwen3.5-4B-UD-Q4_K_XL.gguf`) sobre hardware AMD, concretamente en una APU Ryzen AI Max+ 395 "Strix Halo" con grafica Radeon 8060S. El modelo subyacente es un transformer multimodal de 4 mil millones de parametros con soporte de vision y decodificacion especulativa mediante MTP (multi-token prediction).

La relevancia del paquete radica en su enfoque de rendimiento sobre GPU integrada AMD: el autor publica comparativas frente a llama.cpp ROCm con mejoras de hasta el 89 % en prefill y del 24 % en decodificacion con contexto de 2k tokens, empleando el runtime Loom (hrx-loom). El modelo base Qwen3.5-4B-MTP esta orientado a generacion de texto, razonamiento, codigo y entrada de imagenes, con una ventana de contexto declarada de 262.144 tokens por peticion.

La licencia es MIT y el pipeline declarado es image-text-to-text. El paquete esta pensado para desarrolladores que quieran ejecutar el modelo en hardware AMD consumer con un servidor compatible con la API de OpenAI, incluyendo tool calling, modo thinking y decodificacion especulativa activada por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B-MTP), con MTP para decodificacion especulativa; empaquetado como runtime Loom |
| Parametros totales | 4 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint empaquetado); otros tipos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-4B-UD-Q4_K_XL.gguf) + proyector mmproj-F16.gguf; paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 4B parametros con capacidades multimodales (entrada de imagen mediante proyector `mmproj-F16.gguf`) y un cabezal MTP (multi-token prediction) que habilita decodificacion especulativa con profundidad 3, activada por defecto en el preset de Loom. El paquete no modifica los pesos: el autor indica explicitamente que se trata del checkpoint GGUF "unmodified" de Unsloth, generado con el flujo loom-skills sobre una maquina Strix Halo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card del paquete no los detalla. La innovacion tecnica destacable del empaquetado es el uso del runtime Loom con espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que segun las mediciones del autor supera a llama.cpp ROCm en decodificacion y prefill sobre la misma maquina.

## Capacidades

- Generacion de texto y razonamiento: modo thinking activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada de imagenes: soporta partes `image_url` al estilo OpenAI a traves del proyector multimodal.
- Tool calling: compatible con `tools` y `tool_calls` al estilo OpenAI.
- Decodificacion especulativa: MTP con profundidad 3, activada por defecto.
- Concurrencia: hasta 4 peticiones simultaneas segun el preset.
- Salida maxima: 4.096 tokens por respuesta (preset `max_tokens`).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: no soportado (marcado como no aplicable).
- Razonamiento con esfuerzo configurable: no aplicable en este preset.

## Casos de uso

- Asistente conversacional local en hardware AMD: el modelo puede servirse con `loom-serve` en una APU Strix Halo y atender peticiones via API OpenAI, adecuado para prototipos y demos sin GPU dedicada.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por peticion, permite analizar contratos, informes o bases de codigo extensas en una sola pasada, aunque el prefill medido ronda los 2.000-2.900 tok/s en esta maquina.
- Analisis de imagenes con texto: gracias a la entrada multimodal, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos de soporte o documentacion.
- Automatizacion con tool calling: integrable en agentes que invocan funciones externas (APIs, bases de datos) mediante el esquema `tools` de OpenAI.
- Generacion de codigo asistida en local: el modelo base Qwen3.5 esta orientado a codigo; el paquete permite desplegarlo en un equipo AMD sin depender de la nube.
- Evaluacion de runtimes de inferencia: util para investigadores que comparan Loom frente a llama.cpp ROCm en la misma maquina con el mismo GGUF y los mismos prompts.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y decodificacion agregada de ~214 tok/s, puede atender pequenos equipos o entornos de pruebas.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,5 | 82,7 | +13 % | 76,5 | 108 % |
| Decode tok/s, contexto 2k | 63,2 | 78,3 | +24 % | 74,9 | 105 % |
| Decode tok/s, contexto 32k | 62,3 | 74,1 | +19 % | 56,6 | 131 % |
| Prefill tok/s, documento 1k | 1657,0 | 2783,4 | +68 % | 5882,0 | 47 % |
| Prefill tok/s, documento 2k | 1566,6 | 2810,2 | +79 % | 5830,7 | 48 % |
| Prefill tok/s, documento 8k | 1554,3 | 2876,6 | +85 % | 5540,6 | 52 % |
| Prefill tok/s, documento 16k | 1377,2 | 2598,0 | +89 % | 5196,0 | 50 % |
| Prefill tok/s, documento 32k | 1176,2 | 2083,8 | +77 % | 4621,2 | 45 % |
| 4 streams, decode agregado tok/s | 169,2 | 214,0 | +26 % | 303,0 | 71 % |
| Tokens especulativos aceptados | — | — | — | n/a | n/a |

Notas metodologicas del autor: misma maquina y sesion, mismos prompts, mediana de una sola sesion; Loom con espera activa y MTP profundidad 3 en las filas de un solo stream, llama.cpp ROCm sin drafting; la carga de la maquina era de 3,7 al inicio y 6,67 al final sobre 32 nucleos, por lo que los valores se consideran un suelo. El roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Los valores marcados con ‡ superan el techo modelado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es UD-Q4_K_XL, lo que en un modelo de 4B sugiere un peso en torno a 2,5-3 GB, pero el autor no lo confirma. El paquete esta medido sobre memoria unificada de una APU, no sobre VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo); es el hardware de referencia de las mediciones.
- GPU dedicadas: no se documenta soporte ni rendimiento en A100, H100 o RTX 4090.
- GPU consumer: el modelo base de 4B en Q4 cabria en GPUs consumer con 8 GB o mas, pero el paquete Loom esta orientado a AMD y no se confirma su funcionamiento en NVIDIA.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`; en hosts con memlock de 8 MiB hay que lanzar `loom-serve` mediante `systemd-run` o subir `ulimit -l`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Latencia y throughput: decode de 74-83 tok/s en un stream; prefill de 2.083-2.877 tok/s segun longitud; 214 tok/s agregados con 4 streams (datos del autor en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTP-loom (este) | 4B | 262.144 | Si (imagen) | MIT | GGUF + Loom (AMD) |
| Qwen3.5-4B-MTP-GGUF (Unsloth) | 4B | no disponible en esta ficha | Si (imagen, segun base) | no disponible en esta ficha | GGUF (llama.cpp y otros) |
| llama.cpp ROCm con el mismo GGUF | 4B | mismo checkpoint | Si | MIT (runtime) | GGUF |

La comparativa relevante que publica el autor es frente a llama.cpp ROCm ejecutando el mismo checkpoint: Loom obtiene entre un 13 % y un 24 % mas de decodificacion y entre un 68 % y un 89 % mas de prefill en la maquina de referencia. No se dispone de comparaciones con otros modelos de 4B (por ejemplo, variantes de Llama, Gemma o Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es una distribucion de despliegue, no un modelo nuevo: cualquier limitacion del checkpoint Qwen3.5-4B-MTP de Unsloth se hereda sin cambios.
- Las mediciones provienen de una unica sesion y una unica maquina, con carga concurrente (load average hasta 6,67 en 32 nucleos); el propio autor las califica de suelo, no de cifras de maquina en reposo.
- La comparacion frente a llama.cpp no equilibra las tecnicas: Loom usa MTP profundidad 3 y llama.cpp ROCm no usa drafting en las filas de un solo stream, lo que favorece a Loom en decodificacion.
- Varios valores de decodificacion superan el techo roofline modelado (marcados con ‡), lo que indica incertidumbre en el modelo de rendimiento.
- El soporte esta centrado en AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en NVIDIA u otras GPU en la informacion disponible.
- En hosts con memlock bajo (8 MiB) es necesario un lanzamiento especial con `systemd-run` o ajustar `ulimit -l`, lo que complica el despliegue en produccion.
- La salida maxima esta limitada a 4.096 tokens por el preset, muy por debajo de la ventana de contexto de 262.144 tokens.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; deben evaluarse empiricamente antes de un uso en produccion.
- La licencia MIT se declara para el paquete; conviene verificar la licencia del checkpoint base de Unsloth y de Qwen antes de uso comercial.
- El modelo tiene solo 29 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-mtp-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
