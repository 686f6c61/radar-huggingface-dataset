# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Mixed-2.35bpw

## Resumen

`XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Mixed-2.35bpw` es un checkpoint GGUF v3 cuantizado del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante sin censura de la familia Qwen4 con arquitectura MoE (Qwen4-35B-A3B). Lo publica el usuario `karwin7664` y se ha generado con la herramienta XQ v4.0 (`ATXQ v2` Auto-Mixed) para el runtime CUDAXceed y sus forks por arquitectura de GPU.

La cuantización emplea un esquema mixto: 2,35 bpw para las capas MoE y `Q8_0` para cabeza y embeddings, con un sidecar `IQ4_NL` de tipo PLE de aproximadamente 10,74 GiB alojado en RAM del host. El peso completo declarado en los metadatos del Hub asciende a 55.518.065.792 parámetros (unos 23 GB en el repo), lo que confirma que el modelo base es un MoE de gran tamaño con tres mil millones de parámetros activos por token.

Su relevancia es acotada pero específica: permite ejecutar un MoE de 35B activos/3B en GPUs consumer de 12 GB o más mediante un runtime especializado, manteniendo el licenciamiento Apache-2.0 del modelo base. No obstante, el modelo apenas tiene tracción (0 descargas y 0 likes en el momento del registro) y su ecosistema depende por completo de CUDAXceed y XQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B), cuantizada en formato GGUF v3 con codec XQ v4.0 ATXQ v2 Auto-Mixed |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,35 bpw en capas MoE, `Q8_0` en cabeza y embeddings, `IQ4_NL` en el sidecar PLE |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (shards múltiples, ~21,432 GiB en total) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura MoE de la familia Qwen4 con 35B parámetros (3B activos por token), según indica el nombre del checkpoint. La cuantización no modifica la topología: aplica un esquema mixto ATXQ v2 con un "track" unificado `AdaPair-S8` de 1,00x INT8 IMMA de tasa completa, orientado a GPUs Turing, Ampere, Ada, Hopper y Blackwell (`sm_75` a `sm_120a`). Las capas MoE se comprimen a 2,35 bpw, mientras que la cabeza de salida y los embeddings se mantienen en `Q8_0`. Un shard sidecar en `IQ4_NL` (PLE, aproximadamente 10,74 GiB) se aloja en la RAM del host y se descubre automáticamente en tiempo de ejecución.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones técnicas más allá de las derivadas del proceso de cuantización. Tampoco se detalla si el modelo base incorpora decodificación especulativa, atención lineal u otras optimizaciones. El calificativo "Uncensored" sugiere un ajuste fino para eliminar rechazos de contenido, pero no se documenta el procedimiento.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Razonamiento y generación de código: el modelo base Qwen4-35B-A3B está orientado a tareas de lenguaje y programación, aunque la cuantización agresiva (2,35 bpw) puede degradar el rendimiento en tareas sensibles a precisión.
- Comportamiento "uncensored": responde a peticiones que el modelo base original rechazaría, según la nomenclatura del autor.
- Compatibilidad con `endpoints_compatible` y pipeline `text-generation`.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido (thinking).
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Despliegue local en GPUs consumer de 12 GB o más: el esquema de cuantización mixto (2,35 bpw MoE + sidecar en RAM) permite cargar el modelo en tarjetas como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090, ejecutándolo con CUDAXceed.
- Servidor de inferencia conversacional con requisitos de privacidad: al ser un GGUF local, el modelo procesa datos sin salida a servicios externos, adecuado para entornos con restricciones de confidencialidad.
- Personajes y asistentes con menor tasa de rechazo: la variante "Uncensored" encaja en aplicaciones de roleplay o generación creativa donde los filtros del modelo base resultan limitantes.
- Generación de texto multilingüe en inglés, coreano, chino y japonés: útil para aplicaciones que manejan estos cuatro idiomas dentro de un mismo despliegue.
- Evaluación y benchmarking de cuantizaciones: el checkpoint sirve para medir la pérdida de calidad de ATXQ v2 frente a otros esquemas (GGUF estándar, AWQ, GPTQ) en un MoE de gran tamaño.
- Integración en pipelines de desarrollo con CUDAXceed: los shards se descubren automáticamente y el modelo se puede servir en entornos compatibles con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB o más para la carga completa en VRAM según el propio autor (target `Full-VRAM`); el núcleo ocupa aproximadamente 10,70 GiB y el sidecar `IQ4_NL` PLE otros 10,74 GiB en RAM del host.
- GPU soportadas: Turing (`sm_75`, p. ej. Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (`sm_80/86`, A100, RTX 30), Ada (`sm_89`, RTX 40, L40S), Hopper (`sm_90a`, H100, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`, B200, RTX 50, RTX PRO 6000).
- Compatibilidad consumer: sí cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 (24 GB) y tarjetas RTX 50 equivalentes, siempre que se use CUDAXceed o un fork compatible.
- Opciones de despliegue: CUDAXceed y sus forks (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed). No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Mixed-2.35bpw | 55,5B (3B activos, MoE) | no disponible | Apache-2.0 | CUDAXceed | Cuantización mixta ATXQ v2, escaso uso (0 descargas) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (3B activos) | no disponible | Apache-2.0 | no disponible | Modelo base sin cuantizar del que deriva este checkpoint |
| Futuro modelo GGUF de Qwen4 (variante no oficial) | no disponible | no disponible | no disponible | llama.cpp / Ollama | No había información contrastada en la búsqueda |

No se han encontrado comparativas cuantitativas publicadas entre este checkpoint y alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,35 bpw degrada notablemente la calidad respecto al modelo base; conviene validar tareas concretas antes de usarlo en producción.
- El modelo base es "Uncensored": puede generar contenido inapropiado y no dispone de filtros de seguridad documentados.
- Riesgo de alucinación propio de los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas limitados a en, ko, zh y ja; el soporte de castellano no está documentado y no se garantiza.
- Dependencia de un runtime propietario/alternativo (CUDAXceed y XQ); si estos proyectos dejan de mantenerse, el checkpoint queda huérfano. No es utilizable en llama.cpp, Ollama, vLLM ni TGI.
- El repositorio se publicó el 2027-01-01 y tenía 0 descargas y 0 likes al registrarse: no hay evidencia de comunidad ni de mantenimiento.
- La licencia Apache-2.0 se hereda del modelo base; el uso comercial es en principio permitido, pero debe revisarse el aviso de licencia del repositorio y las obligaciones de atribución.
- El shard `IQ4_NL` PLE ocupa aproximadamente 10,74 GiB en RAM del host; en máquinas con menos de 16 GB de RAM la carga puede fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-Mixed-2.35bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta XQ (cuantizador): https://github.com/wjsghk7664/XQ
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
