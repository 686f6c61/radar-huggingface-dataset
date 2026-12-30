# Jun0815/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning es un checkpoint cuantizado en 2 bits (esquema propietario FITQ 2.0) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario Jun0815. El modelo original tiene ~30 000 millones de parametros en BF16 (~60 GB) y el cuantizado ocupa 11,3 GB en disco, con un peso activo en GPU de 5,79 GiB, disenado especificamente para caber en GPUs de 8 GB de VRAM con concurrencia C=1..2.

El release anade decodificacion especulativa mediante borradores DFlash-2 (variantes de 3 y 5 capas), un sidecar de vision `vision_fq4` en modo streaming que no consume VRAM permanente (971 MB en disco, 926 MiB en RAM), y una capa de "behavior healing" sin coste adicional en parametros orientada a suprimir alucinaciones en coreano y en uso de herramientas. Requiere el runtime HDLab Lightning v0.92.1 o superior, que se incluye empaquetado en el repositorio.

Su relevancia radica en que permite ejecutar un modelo de 30B multimodal con capacidades de tool calling y vision en hardware de consumo de 8 GB, algo que en BF16 o en cuantizaciones de 3-4 bits no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas de decodificador; el modelo base no detalla componentes adicionales |
| Parametros totales | ~30B en el modelo base; 1,92B corresponden al codificador de vision (303 capas lineales) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card menciona pruebas con `cached_tokens = 0` y una referencia a KL en contexto largo de 16K |
| Tipos de cuantizacion | FITQ 2.0 no uniforme: tronco a 2,026 bpw, `lm_head` en fq3 (3 bits), borradores DFlash-2 en fq2 + fc=fq3 + Plain8, vision en fq4; `embed_tokens` y layer norms exactos en BF16 |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,3 GB); runtime HDLab Lightning con carpeta `engine/` empaquetada de 3,17 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de ~30B parametros en BF16 (~60 GB) con capacidad image-text-to-text, incluyendo un modulo de vision de 1,92B parametros (3,84 GB en BF16) y 52 capas de decodificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO al modelo original.

La innovacion principal reside en la cuantizacion FITQ 2.0: un presupuesto no uniforme de bits (2,026 bpw en el tronco, 3 bits en el `lm_head`) combinado con asignacion de precision por capa y un proceso de `fitq heal` que ajusta el comportamiento sin anadir parametros. Los borradores de decodificacion especulativa DFlash-2 emplean LDLQ sensible a la matriz Hessiana, protegen proyecciones cuello de botella (`+27 MiB` respecto a la version anterior) y colocan los codebooks de 8 bits (100,2 MiB) en RAM del host, reteniendo el 94,1% (3l) y el 96,2% (5l) de la longitud de aceptacion BF16. El sidecar de vision comprime las 303 capas lineales a fq4 (971 MB en disco / 926 MiB en RAM, con 506 normas y embeddings exactos en BF16) y en modo streaming presta 89,5 MiB de la cola de KV solo durante la codificacion de imagen.

## Capacidades

- Generacion de texto y conversacion multilingue con foco en ingles y coreano.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el sidecar de vision `vision_fq4`.
- Uso de herramientas y function calling fundamentado, con rechazo explicito de busquedas vacias o fallidas (10/10 en la evaluacion del autor).
- Abtencion ante entidades inexistentes (25/25, 100%) y retencion de conocimiento general (25/25, 100%) segun las metricas del autor.
- Modo de razonamiento en multiples pasos y soporte de agentes, implicito en las capacidades de tool use citadas.
- Decodificacion especulativa integrada via DFlash-2 (borradores 3l y 5l) para acelerar la generacion.
- Defensa anti-alucinacion calibrada, con 56/56 (100%) en pruebas "blind safety" segun la model card.

## Casos de uso

- Asistente en coreano sobre GPUs de 8 GB: el checkpoint reduce la tasa de flips de alta confianza en coreano al 0,38% (inferior al 3-bit t3) y ofrece 93,5% de retencion de perplejidad BF16, lo que lo hace adecuado para chat en produccion en hardware modesto.
- Atencion al cliente multimodal: combinacion de imagen y texto (pipeline image-text-to-text) con tool calling fundamentado, permitiendo al modelo rechazar busquedas vacias y no inventar respuestas ante consultas sin datos.
- Agentes con acceso a herramientas en entornos con limites de memoria: la ventana de KV de 89,5K (Win11 Clean) o 126,7K (Linux) con C=2 y el rechazo 100% de busquedas vacias facilitan flujos multi-paso sin alucinar resultados de herramientas.
- Clasificacion y extraccion de informacion de imagenes en servidores de bajo perfil: el modo streaming de `vision_fq4` mantiene 0 MiB de VRAM permanente y solo presta 89,5 MiB durante la codificacion, permitiendo OCR o captioning en GPUs compartidas.
- Aceleracion de inferencia en produccion mediante decodificacion especulativa: los borradores 5l generan cadenas esperadas un 37,9% mas largas que los 3l, reduciendo la latencia en entornos con presupuesto de 8 GB.
- Investigacion en cuantizacion extrema: el release documenta tecnicas de presupuesto no uniforme de bits, LDLQ Hessiano y healing sin parametros, util como referencia reproducible para experimentos de compresion de modelos de 30B.

## Benchmarks y rendimiento

La model card incluye metricas propias (no son benchmarks estandar publicos sino evaluaciones del autor). Se resumen a continuacion:

| Metrica | FITQ 1.0 t2 | FITQ 1.0 t3 | FITQ 2.0 t2 |
|---|---:|---:|---:|
| Peso activo en GPU (8 GB fit) | 5,60 GiB | 9,30 GiB | 5,79 GiB |
| Retencion de perplejidad BF16 (STD24 / KO16) | 89,9% / 86,0% | 97,3% / 97,5% | 95,0% / 93,5% |
| Flips coreanos de alta confianza (KO16) | 0,50% | 0,43% | 0,38% |
| Prueba de alucinacion y tool gate (100 items) | 83/100 | — | 96/100 (baseline BF16: 92) |
| Abtencion ante entidades inexistentes | 60% (15/25) | — | 100% (25/25) |
| Rechazo de busqueda vacia o fallida | 0% (0/10) | — | 100% (10/10) |
| Retencion de conocimiento general | 88% (22/25) | — | 100% (25/25) |
| Peso GPU del borrador (3l / 5l) | 310 / 718 MiB | 310 / 718 MiB | 337 / 745 MiB |
| Sidecar de vision (disco / GPU perm.) | vision_t4 (967 MB / 0 MiB) | vision_t4 (967 MB / 0 MiB) | vision_fq4 (971 MB / 0 MiB) |

Nota: la model card menciona "RTX 3060 · 8 GB VRAM-Cap Simulation" y una reduccion del 35% en el KL de contexto largo de 16K frente al primer pase sin healing. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: peso activo en GPU de 5,79 GiB en configuracion C=2, mas 337 MiB (borrador 3l) o 745 MiB (borrador 5l) para decodificacion especulativa; el sidecar de vision en modo streaming ocupa 0 MiB permanentes y presta 89,5 MiB de la cola de KV durante la codificacion de imagen.
- GPU recomendadas: el repo cita explicitamente RTX 3060 (8 GB) para las pruebas de referencia; para variantes 3-bit o 4-bit el autor remite a la suite FITQ 1.0 en GPUs de 12-24 GB o superiores.
- Cabe en GPUs de consumo: si, en tarjetas de 8 GB (por ejemplo RTX 3060, RTX 4060, RTX 3070) con el runtime HDLab Lightning.
- Opciones de despliegue: runtime HDLab Lightning v0.92.1+ (v0.93.0 recomendado), incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta tamanos de ventana de KV de 89,5K (Win11 Clean) y 126,7K (Linux) con el borrador 3l en C=2; no se ofrecen cifras de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Tamano | Peso activo GPU | Contexto | Licencia | Encaje en 8 GB |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B oficial (BF16) | ~30B, ~60 GB | ~60 GB | no disponible | Apache 2.0 (base) | no |
| FITQ 1.0 t2 (legacy) | ~30B cuantizado | 5,60 GiB | no disponible | Apache 2.0 | si |
| FITQ 1.0 t3 (3-bit) | ~30B cuantizado | 9,30 GiB | no disponible | Apache 2.0 | no |
| FITQ 2.0 t2 (este release) | ~30B cuantizado | 5,79 GiB | no disponible | Apache 2.0 | si |

No se han proporcionado comparativas con modelos de terceros de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo requiere obligatoriamente el runtime propietario HDLab Lightning v0.92.1 o superior; no es compatible con vLLM, llama.cpp u otros motores estandar, lo que limita las opciones de despliegue en producción.
- La cuantizacion en 2 bits introduce perdida de perplejidad frente a BF16 (retencion del 95,0% en STD24 y 93,5% en KO16), que puede degradar tareas de codigo, matematicas o distribuciones de datos poco representadas en el heal.
- Aunque el modelo declara mitigacion de alucinaciones (96/100 en la prueba del autor), sigue siendo un modelo generativo y puede producir respuestas incorrectas en dominios no cubiertos.
- Los idiomas soportados son ingles, coreano y multilingue; no se detalla el nivel de calidad en espanol ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero las licencias del modelo base, del runtime y del sidecar de vision deben verificarse por separado.
- La longitud de contexto efectiva no se especifica de forma explicita; los 16K citados corresponden a una metrica de KL, no a una ventana maxima garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jun0815/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite FITQ 1.0 (modelos 3-bit y 4-bit): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Guia AGENTS.md: https://github.com/pora1245/hdlab-Lightning/blob/main/AGENTS.md
- README en coreano: README_KO.md (referenciado en el repositorio)
