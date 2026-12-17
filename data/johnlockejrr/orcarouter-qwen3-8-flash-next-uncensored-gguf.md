# johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF

## Resumen

orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF es una cuantización GGUF en formato UD-Q4_K_XL del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante "abliterated" (sin rechazos, con los mecanismos de negativa debilitados) de la familia Qwen3.8 Flash-Next, de arquitectura MoE y con capacidad de vision-lenguaje (pipeline image-text-to-text). Lo publica johnlockejrr, autor de packs de cuantización para AMD Loom, Unsloth y llama.cpp.

El pack está diseñado específicamente para ejecutarse en hardware AMD Strix Halo mediante el runtime Loom, y también para llama.cpp con decodificación especulativa MTP (multi-token prediction). El checkpoint de texto se distribuye en cinco ficheros GGUF divididos (unos 104 GB en total) y se acompaña de un proyector de visión en F16 (unos 0,9 GB). Los pesos completos declarados en el Hub son 176.943.899.520 parámetros, lo que lo sitúa en la categoría de modelos MoE de gran escala.

Su relevancia actual radica en que ofrece una ruta práctica para ejecutar localmente un modelo MoE multimodal de casi 177.000 millones de parámetros en un equipo de escritorio con memoria unificada (Strix Halo), con un layout de cuantización alineado con el catálogo de Loom, y con el añadido de ser una variante sin censura orientada a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención dispersa e indexador; vision-lenguaje (image-text-to-text) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información del pack (el ejemplo de llama-server usa `-c 32768`) |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla Q4_K/Q5_1 en expertos MoE; Q8_0/F32/BF16 en atención, HC, expertos compartidos y embeddings; `indexer.{k,q}_proj` en BF16; `per_layer_token_embd` en IQ4_NL); proyector de visión en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en 5 shards (~104 GB) + `mmproj` F16 (~0,9 GB); repo total 112,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con atención dispersa (sparse attention) y un módulo indexador (`indexer.{k,q}_proj`) que selecciona tokens relevantes; el pack sube esos proyectores a BF16 para respetar los tamaños de byte del catálogo Loom. Incluye un proyector de visión separado (`mmproj`), lo que confirma su naturaleza multimodal image-text-to-text. La cuantización se generó a partir de un checkpoint Q8_0 de la variante Uncensored, aplicando `llama-quantize` con una imatrix de Unsloth y el mapa de tipos UD-Q4_K_XL, y después elevando los proyectores del indexador a BF16. No es un Q4_K_M estándar, sino un retarget específico para el catálogo de Loom.

El modelo base es una versión "abliterated" de Qwen3.8 Flash-Next, es decir, con las direcciones de rechazo suprimidas en el ajuste. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del pack es el soporte de decodificación especulativa mediante MTP: se usa una cabeza borrador `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` de Unsloth con `--spec-type draft-mtp` y `--spec-draft-n-max 2` en llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante el proyector `mmproj` F16.
- Razonamiento de múltiples pasos y conversaciones multi-turno (soporte de plantilla Jinja con `--jinja`).
- Decodificación especulativa con cabeza MTP para acelerar la generación.
- Ejecución local en memoria unificada de Strix Halo mediante Loom, y en GPU/CPU mediante llama.cpp.
- Variante sin censura: los mecanismos de negativa están debilitados, lo que permite respuestas a peticiones que el modelo base rechazaría.
- No se documentan en la información disponible capacidades de tool calling, function calling ni modo "thinking" explícito (etiquetas think).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal con los rechazos suprimidos, comparando respuestas frente a la versión alineada del mismo modelo base.
- Ejecución local de un MoE multimodal de gran escala en Strix Halo: con ~104 GB de checkpoint y memoria unificada, se puede servir el modelo con Loom a ~40 tok/s en un solo stream, sin depender de la nube.
- Servicio de chat multiusuario en local: el ejemplo de llama.cpp usa `-np 4` con `--kv-unified` y `-c 32768`, permitiendo atender cuatro slots concurrentes con contexto compartido en un equipo de escritorio.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en inglés o chino.
- Generación de código y asistencia técnica en entornos aislados: útil cuando se requiere un modelo local sin restricciones de red y con licencia Apache-2.0 para integración en herramientas internas.
- Evaluación de cuantizaciones: el pack sirve como referencia para comparar el rendimiento de UD-Q4_K_XL en Loom frente a llama.cpp (decode ~40 vs ~29 tok/s, prefill ~1450 vs ~530 tok/s en Strix Halo).
- Prototipado de pipelines multimodales con decodificación especulativa MTP: permite medir el impacto de la cabeza borrador en latencia y throughput antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de inferencia en AMD Strix Halo (omp):

| Metrica | Loom | llama.cpp (Unsloth) |
|---|---:|---:|
| Decode (1 stream) | ~40 tok/s | ~29 tok/s |
| Agregado 4 streams | ~76 tok/s | ~40 tok/s |
| Prefill (~6,2k tokens) | ~1450 tok/s | ~530 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: ~104 GB para el checkpoint de texto UD-Q4_K_XL más ~0,9 GB del proyector de visión; el repo completo ocupa 112,2 GB. No cabe en GPU consumer de VRAM discreta (24 GB o menos).
- GPU recomendadas: AMD Strix Halo (memoria unificada, objetivo principal del pack con Loom); en el ecosistema NVIDIA, se requeriría un sistema con al menos 128 GB de memoria (varias A100/H100 o memoria unificada tipo Grace Hopper). No se especifican GPUs concretas en la información disponible.
- GPU consumer: no cabe en RTX 4090, RTX 3090 ni similares por tamaño del checkpoint.
- Opciones de despliegue: AMD Loom (con el paquete compañero `orcarouter-Qwen3.8-Flash-Next-Uncensored-loom`), llama.cpp build de Unsloth con MTP (`llama-server`), y presumiblemente cualquier runtime GGUF compatible con MoE y shards; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: en Strix Halo, ~40 tok/s decode en un stream y ~76 tok/s agregados con 4 streams en Loom; ~29 y ~40 tok/s respectivamente en llama.cpp; prefill de ~6,2k tokens a ~1450 tok/s (Loom) y ~530 tok/s (llama.cpp).
- Nota de configuración: usar `--kv-unified` junto con `-np 4`; de lo contrario cada slot recibe `ctx/np` y los prompts largos fallan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF (este) | 176.943.899.520 | no disponible | Si (image-text-to-text) | Apache-2.0 | GGUF UD-Q4_K_XL, 5 shards + mmproj |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | Si | Apache-2.0 | Modelo base sin cuantizar |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF UD-Q4_K_XL y cabeza MTP Q8_0 |

La diferencia principal frente al GGUF de Unsloth es el origen: este pack parte del checkpoint Uncensored (abliterated) y no del modelo alineado, además de elevar los proyectores del indexador a BF16 para el catálogo de Loom. Frente al modelo base, el pack reduce el tamaño a ~104 GB y añade el proyector de visión. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): los mecanismos de negativa están debilitados; puede producir contenido que el modelo base rechazaría. El autor lo restringe a investigación y uso local, y recomienda añadir salvaguardas propias en cualquier despliegue.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; al ser una variante abliterated, la alineación puede verse degradada.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está documentado.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial es permisivo, pero la ausencia de salvaguardas traslada la responsabilidad legal y ética al desplegador.
- Requisitos de memoria muy altos (~104 GB): no es viable en GPU consumer ni en equipos con menos de ~128 GB de memoria unificada.
- Contexto: no se documenta la longitud máxima; el ejemplo usa 32768 tokens, pero no se confirma como límite del modelo.
- Configuración delicada en llama.cpp: sin `--kv-unified` con `-np 4`, los prompts largos fallan.
- La cabeza MTP no forma parte de este repo: hay que descargarla de Unsloth para usar decodificación especulativa.
- El pack está optimizado para el catálogo de Loom; usar un Q4_K_M estándar provocaría discrepancias con ese catálogo.

## Enlaces

- Hugging Face del pack: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Paquete compañero Loom: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Cabeza MTP (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF (fichero `mtp-Qwen3.8-Flash-Next-Q8_0.gguf`)
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
