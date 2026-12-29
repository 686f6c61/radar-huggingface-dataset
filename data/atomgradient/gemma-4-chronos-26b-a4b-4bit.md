# AtomGradient/Gemma-4-Chronos-26B-A4B-4bit

## Resumen
Gemma-4-Chronos-26B-A4B-4bit es un paquete de modelo `llm` lockless y un puente de manifold de rol continuo firmado (`256d`) desarrollado por AtomGradient para el framework Chronos v0.8.0. Se distribuye como una cuantizacion de 4 bits de un modelo base Gemma 4, orientado a despliegue on-device y a escenarios de aprendizaje continuo (continual learning).

El repositorio empaqueta artefactos de ingenieria cuantizados y puentes de manifold en formato `.v9rk` / `.v9pp` firmados, disenados para integrarse con las librerias `chronos-learn==0.8.0` y `chronos-infer==0.8.0`. La propuesta tecnica se centra en un enrutamiento `AUTO` en menos de 2 ms sobre multiples backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`), arbitraje Tier-2 `VSP1` sin texto y relay Path B.

Es relevante ahora porque propone un formato de empaquetado propio (no estandar entre ecosistemas como transformers o llama.cpp) y una licencia fuente disponible no OSI con una clausula explicita de exclusion para Anthropic y Claude, lo que condiciona fuertemente su adopcion en produccion y en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4`; no se detalla si es transformer denso o MoE) |
| Parametros totales | no disponible (la nomenclatura "26B" aparece en el nombre del repo, no verificada en la model card) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere MoE, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + No-Anthropic Addendum; source-available, no OSI) |
| Formato de pesos | safetensors (empaquetado Chronos con puentes `.v9rk` / `.v9pp`) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base (ni confirmacion de si es transformer denso o mixture-of-experts), ni del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Las etiquetas del repo (`gemma4`, `chronos`, `on-device`, `continual-learning`) y el nombre del modelo ("26B-A4B") indican un posible origen en la familia Gemma 4 y un patron de nomenclatura compatible con MoE, pero esto no esta verificado en la informacion proporcionada.

La parte especifica de Chronos v0.8.0 descrita en la model card incluye un modelo `llm` "lockless" y un puente de manifold de rol continuo firmado de 256 dimensiones. El paquete soporta enrutamiento `AUTO` con latencia inferior a 2 ms en multiples backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`), un mecanismo de arbitraje Tier-2 `VSP1` sin texto y un esquema de relay denominado Path B. No se detalla el algoritmo de cuantizacion aplicado a los pesos en 4 bits ni el procedimiento de firma de los puentes.

## Capacidades
- Generacion de texto: no se detallan capacidades especificas mas alla de la etiqueta `llm`.
- Razonamiento, codigo, matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales declaradas por el autor: despliegue on-device, aprendizaje continuo (`continual-learning`), enrutamiento `AUTO` entre backends con latencia < 2 ms, arbitraje `VSP1` Tier-2 sin texto y relay Path B.
- Formato de ejecucion propio: requiere instalacion de `chronos-learn==0.8.0` y `chronos-infer==0.8.0`; no se documenta compatibilidad con `transformers`, `vLLM`, `llama.cpp` u otros runtimes habituales.

## Casos de uso
- Despliegue on-device con enrutamiento automatico entre backends: el paquete incluye enrutamiento `AUTO` con latencia inferior a 2 ms que selecciona entre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, lo que permitiria ejecutar inferencia local en portatiles y equipos con GPU discreta o integrada sin un servicio centralizado.
- Prototipado de aprendizaje continuo: la combinacion de los puentes `.v9rk` / `.v9pp` firmados y `chronos-learn==0.8.0` esta orientada explicitamente a flujos de continual learning, lo que resulta adecuado para experimentos academicos o de investigacion con actualizaciones incrementales del modelo.
- Investigacion sobre representaciones de rol: el puente de manifold de rol continuo de 256 dimensiones firmado proporciona un artefacto verificable para estudiar representaciones de rol en LLM, aunque no se documenta su uso fuera del ecosistema Chronos.
- Experimentacion con arbitraje basado en texto cero (`VSP1` Tier-2): la propuesta permite validar rutas de decision sin texto intermediario, util en escenarios de control de flujo o enrutamiento de tareas.
- Integracion en pipelines de investigacion que requieran pesos cuantizados a 4 bits en formato safetensors: el repo de 14,3 GB y cuantizacion de 4 bits facilitan la carga en entornos de investigacion con almacenamiento y VRAM limitados (siempre que se use el runtime Chronos).
- Evaluacion comparativa bajo licencia source-available: util para equipos que evaluan modelos con restricciones de uso frente a Anthropic/Claude, aunque la clausula de exclusion condiciona el alcance de la comparacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repo (14,3 GB) y la cuantizacion a 4 bits son los unicos datos objetivos, pero el alcance del recuento de parametros no esta verificado y no debe inferirse VRAM a partir del nombre "26B".
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor declara compatibilidad con backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`.
- Cabida en GPU consumer: no disponible de forma explicita; el empaquetado en 4 bits y el enfoque on-device sugieren viabilidad en GPUs consumer, pero no se cuantifica.
- Opciones de despliegue: exclusivamente `chronos-learn==0.8.0` y `chronos-infer==0.8.0`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el unico dato declarado es una latencia de enrutamiento `AUTO` inferior a 2 ms, no latencia de inferencia. Throughput no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no identifica modelos comparables de la misma familia o tamano con los que establecer una comparacion fiable (ni se confirma la arquitectura base Gemma 4).

## Limitaciones y advertencias
- Dependencia de runtime propietario: requiere `chronos-learn==0.8.0` y `chronos-infer==0.8.0`; sin ellos, los artefactos `.v9rk` / `.v9pp` y el empaquetado no son directamente utilizables en otros runtimes como transformers o llama.cpp.
- Licencia restrictiva y no estandar: `MITNC-1.1 + No-Anthropic Addendum` es source-available y no OSI. Excluye explicitamente a Anthropic PBC, Claude, Claude Code, ClaudeBot y a laboratorios de IA con practicas asimetricas de investigacion o VIP gating. Cualquier uso comercial debe verificarse frente a la lista de "Excluded Parties".
- Atribucion upstream no resuelta en la informacion disponible: la model card menciona NOTICE.md y LICENSE-weights.txt con terminos del modelo base, pero no se han detallado en la informacion proporcionada.
- Metadatos incompletos: no se declaran idiomas soportados, contexto, arquitectura ni proceso de entrenamiento.
- Adopcion muy limitada: 57 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados ni validacion externa.
- Riesgo de alucinacion y sesgos: no disponible (no hay evaluaciones).
- Firma de manifold: el autor indica que los puentes estan firmados; la verificacion criptografica de los artefactos no se documenta en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit
- Licencia (`LICENSE`): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit/blob/main/LICENSE
- Atribucion upstream (`NOTICE.md`): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit/blob/main/NOTICE.md
- Terminos de pesos (`LICENSE-weights.txt`): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit/blob/main/LICENSE-weights.txt
