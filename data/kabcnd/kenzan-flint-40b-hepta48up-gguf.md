# kabcnd/Kenzan-Flint-40B-Hepta48Up-GGUF

## Resumen

Kenzan-Flint-40B-Hepta48Up es una cuantización GGUF especializada del modelo Flint-40B-A2.5B-abliterated, publicada por el usuario kabcnd. Se trata de un Mixture-of-Experts (MoE) de 39.785.287.456 parámetros totales (unos 39,79B) con 2,54B de parámetros activos por token, distribuidos en 256 expertos enrutados más un experto compartido con enrutamiento top-8. El modelo está diseñado explícitamente para ejecutarse en Apple Silicon con 16 GB de memoria unificada, concretamente en un Mac mini M6, combinando expertos ternarios de 1,75 bits por peso (PTQ1_0) con un backbone de alta precisión.

La innovación principal reside en la mezcla de cuantizaciones: los expertos usan pesos ternarios empaquetados, mientras que embeddings (Q8_0), cabeza de salida (Q6_K) y atención/experto compartido (Q5_K/IQ4_XS) mantienen mayor precisión. Siete capas concretas más un tensor adyacente a la salida se anclan en Q4_0 con transformada rápida de Walsh-Hadamard de bloque 512 (FWHT_512), técnica que reduce el error de cuantización rotando la base antes de redondear.

Es relevante porque demuestra que un MoE de 40B puede caber en 16 GB de RAM con contexto de hasta 262.144 tokens y velocidades de generación de 72-94 t/s, algo inédito en ese rango de memoria. El precio es una dependencia total de un runtime parcheado (PrismML-Eng/llama.cpp) que no existe en el llama.cpp upstream, lo que limita su uso fuera del ecosistema Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 256 expertos enrutados + 1 compartido, top-8 routing |
| Parametros totales | 39.785.287.456 (~39,79B) |
| Parametros activos | ~2,54B por token |
| Longitud de contexto | 262.144 tokens (configurado en el launch de referencia) |
| Tipos de cuantizacion | Híbrida: PTQ1_0 ternario (1,75 bpw) en expertos, Q4_0 + FWHT_512 en capas ancla, Q8_0 embeddings, Q6_K output head, Q5_K/IQ4_XS atención y experto compartido |
| Idiomas soportados | en, ru, zh |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (archivo Kenzan-Flint-40B-Hepta48Up-Q4_0-M6-16G.gguf, 9,768 GiB) |

## Arquitectura y entrenamiento

El modelo base es dima6312/Flint-40B-A2.5B-abliterated, un MoE de 40B con 2,5B activos. La versión Kenzan no reentrena el modelo: aplica una cuantización post-entrenamiento (PTQ) muy agresiva sobre los expertos, llevándolos a ternario de 1,75 bpw, y preserva precisión en las partes críticas (embeddings, cabeza de salida, atención y experto compartido). La técnica FWHT_512 aplica una transformada de Walsh-Hadamard de bloque 512 antes de cuantizar a Q4_0 en las capas ancla, lo que rota la base y reduce el error de redondeo. Las capas ancla son las 8, 12, 20, 40, 44, 46 y 48 en down_exps, más blk.48.ffn_up_exps.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, si hubo RLHF/DPO) más allá de que el modelo base es una variante "abliterated", lo que implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original. El autor menciona "semanas de cirugía Hadamard" para estabilizar la cuantización, lo que sugiere un proceso iterativo de calibración por capas. El runtime parcheado incluye kernels Metal específicos para PTQ1_0, gather-MV fusionado para expertos y popcnt SIMD por hardware.

## Capacidades

- Generación de texto conversacional en inglés, ruso y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), con terminación natural mediante --reasoning-budget -1.
- Generación de código, según la model card ("code cleanly").
- Capacidades de agente y tool calling: no confirmadas explícitamente en la información disponible.
- Contexto largo: hasta 262.144 tokens con caché KV cuantizada q4_0/q4_0.
- Decodificación especulativa mediante ngram-map-k (3x4) integrada en el runtime.
- Enrutamiento de expertos con router propio (kenzan-router) y puerto de servicio en 11434/11435.
- Modelo "abliterated": sin mecanismos de rechazo en las respuestas.

## Casos de uso

- Asistente conversacional local en Mac mini de 16 GB: el modelo cabe en ~12,5 GiB de RSS con contexto completo de 262k tokens, lo que permite mantener conversaciones multi-turno muy largas sin salir del equipo.
- Procesamiento de documentos extensos en local: con 262.144 tokens de contexto se pueden analizar libros, expedientes o bases de código completas en una sola pasada, sin fragmentar.
- Generación de código en estaciones de trabajo Apple Silicon: útil para autocompletado y refactorización en entornos sin GPU dedicada, con velocidades de 72-94 t/s que hacen viable la interacción en tiempo real.
- Investigación sobre cuantización extrema: el modelo sirve como banco de pruebas para estudiar el impacto de PTQ ternario + FWHT en calidad (PPL de 25,06 en WikiText-2 frente a la línea base HeptaCore).
- Despliegue de agentes con razonamiento largo: el modo think con presupuesto ilimitado y la decodificación especulativa permiten cadenas de razonamiento extensas con latencia controlada.
- Traducción y procesamiento multilingüe en/ru/zh: útil para pipelines de documentación técnica en esos tres idiomas, aunque sin garantías fuera de ellos.
- Prototipado de MoE en hardware de consumo: permite validar arquitecturas de 256 expertos en un equipo de sobremesa sin cloud.

## Benchmarks y rendimiento

Datos medidos por el autor en Mac mini M6, 16 GB de memoria unificada, con -ngl 99 --no-host -fa on -c 262144 --cache-type-k q4_0 --cache-type-v q4_0 y decodificación especulativa ngram-map-k (3x4):

| Métrica | Valor | Notas |
|---|---|---|
| Tamaño del GGUF | 9,768 GiB (10.487.781.312 B) | Cabe en 16 GB de memoria unificada |
| RSS del proceso (-c 262144) | ~12,5 GiB (74,5% de RAM) | Contexto completo de 262.144 tokens activo |
| PPL WikiText-2 Dev (c512) | 25,0629 ± 0,7085 | -0,2295 frente a HeptaCore (z = -4,21) |
| PPL WikiText-2 Holdout (c512) | 23,6362 ± 0,6664 | -0,3683 frente a HeptaCore (z = -8,14) |
| PPL artículo NLP (c256) | 7,9485 ± 1,0448 | -0,2221 frente a HeptaCore (z = -2,87) |
| Throughput de generación (tg) | 72,3 – 82,3 t/s (pico 94,2 t/s) | Router en vivo, puerto 11434 |
| Ingesta de prompt (pp) | 438 – 448 t/s (pico 669,5 t/s) | Metal FlashAttention + batching 512 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: ~12,5 GiB de RSS con contexto completo de 262k tokens y caché KV q4_0; el archivo GGUF ocupa 9,768 GiB.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (Mac mini M6 según el autor); requiere GPU Metal.
- No cabe en GPU consumer con menos de 12 GB de VRAM efectiva; en Apple Silicon M-series de 16 GB o más es donde está validado.
- Despliegue: exclusivamente mediante el runtime parcheado PrismML-Eng/llama.cpp (prism-b12128-d7b2896 o superior) con parche de arquitectura Flint y whitelist Hadamard. El llama.cpp upstream no puede cargar los pesos PTQ1_0 ni los metadatos prism.hadamard.*.
- Variables de entorno obligatorias: GGML_METAL_PTQ1_MULTICOL=1, GGML_METAL_FUSE_GATHER_MV=1, GGML_METAL_TENSOR_ENABLE=1, GGML_METAL_SHARED_BUFFERS_ENABLE=1, GGML_METAL_Q1_0_POPCNT=1.
- Throughput medido: 72-94 t/s en generación y 438-669 t/s en ingesta de prompt en Mac mini M6.
- No hay soporte documentado para vLLM, TGI, Ollama estándar ni llama.cpp sin parchear.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Flint-40B-Hepta48Up | 39,79B | ~2,54B | 262.144 | other | GGUF + runtime parcheado Apple Silicon |
| Flint-40B-A2.5B-abliterated (base) | ~40B | ~2,5B | no disponible | no disponible | safetensors en HF |
| HeptaCore (línea base de PPL) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros MoE de tamaño similar (Mixtral, Qwen-MoE, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica de un runtime parcheado no oficial: sin PrismML-Eng/llama.cpp y los kernels Metal específicos, el modelo no carga. Esto rompe la portabilidad y complica el despliegue en producción.
- Solo validado en Apple Silicon (Metal); no hay soporte documentado para CUDA, ROCm ni CPU.
- Idiomas limitados a en, ru, zh; el rendimiento en castellano no está garantizado.
- Modelo "abliterated": carece de mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado sin filtro.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización ternaria agresiva de los expertos puede incrementar la degradación en tareas de razonamiento fino (PPL de 25 en WikiText-2 es alta frente a modelos de precisión completa).
- Licencia "other" sin términos detallados: es necesario verificar las condiciones de uso comercial antes de desplegar.
- La model card incluye peticiones al lector (likes, reportes, donaciones) que no deben interpretarse como instrucciones técnicas.
- El contexto de 262k tokens con caché q4_0 puede degradar la calidad en las posiciones más lejanas; no hay evaluación publicada de aguja en pajar.
- El tamaño del repo (11,1 GB) y las descargas (785) indican una comunidad muy reducida; el soporte y la validación externa son escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Flint-40B-Hepta48Up-GGUF
- Modelo base: https://huggingface.co/dima6312/Flint-40B-A2.5B-abliterated
- Runtime parcheado: https://github.com/PrismML-Eng/llama.cpp
- Donaciones del autor: https://ko-fi.com/kabcpc
- Discusiones del modelo: https://huggingface.co/kabcnd/Kenzan-Flint-40B-Hepta48Up-GGUF/discussions
