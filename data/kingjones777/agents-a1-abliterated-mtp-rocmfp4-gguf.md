# kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

Agents-A1-Abliterated-MTP-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF del modelo Agents-A1 (35B-A3B MoE) de InternScience, en su variante "abliterated" (sin mecanismos de rechazo) y con un bloque Multi-Token-Prediction (MTP) injertado para decodificación especulativa. Lo publica el usuario kingjones777 y está optimizado específicamente para AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, "Strix Halo"), con formatos ROCmFP4/ROCmFPX que funcionan tanto en backend HIP (ROCm) como Vulkan desde un mismo binario.

El modelo base tiene 35.505.251.456 parámetros totales con arquitectura MoE (aproximadamente 3B activos según la nomenclatura 35B-A3B), y el autor reporta métricas concretas en su hardware objetivo: 1703,8 tok/s de prompt processing y 86,7 tok/s de generación con el bloque MTP activo. El repositorio ocupa 122,2 GB e incluye cinco variantes de cuantización (Q4 y Q6) más un proyector de visión BF16.

Su relevancia radica en ser una de las pocas builds públicas que combinan abliteration, MTP funcional y cuantización FP4 nativa para GPUs AMD integradas de gran memoria unificada, un nicho poco cubierto frente al ecosistema dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con bloque MTP |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (nomenclatura 35B-A3B sugiere ~3B) |
| Longitud de contexto | 131.072 tokens (según comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0, 4,39-4,65 BPW), ROCmFPX (Q6_0, 6,61-7,58 BPW), MTP en 4 u 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 102, 106, 114, 116) + mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es Agents-A1 de InternScience, un transformer MoE de 35.505 millones de parámetros totales. La nomenclatura "35B-A3B" indica aproximadamente 3.000 millones de parámetros activos por token. El checkpoint original de InternScience no incluye capa MTP, por lo que el autor de este repositorio injertó un bloque MTP en BF16 antes de cuantizar, extrayéndolo del trabajo de SC117 (Agents-A1-Uncensored-MTP-APEX-GGUF). La abliteration procede de huihui-ai (Huihui-Agents-A1-abliterated-GGUF).

La innovación técnica principal es la decodificación especulativa mediante MTP: el bloque acepta borradores con una tasa de 0,963 (longitud media aceptada de 3,44 de 4 tokens), lo que aporta +19,0 % en Vulkan y +20,0 % en ROCm según las mediciones del autor. Las cuantizaciones ROCmFP4/ROCmFPX son formatos de 4 y 6 bits desarrollados por el equipo ROCmFPX (Carlo Pasquale) para GPUs AMD, y el binario Super Roc permite alternar entre HIP y Vulkan en tiempo de ejecución con un flag `-dev`. No hay datos disponibles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional con ventana de contexto de hasta 131.072 tokens.
- Razonamiento multi-paso y modo "thinking" (aunque desaconsejado, ver limitaciones).
- Generación de código: el autor reporta 123,5 tok/s en prompts de código con el drafter activo.
- Tool calling / function calling: 7/7 llamadas correctas en modo `tool_choice` required y auto.
- Capacidades de agente y razonamiento multi-paso.
- Visión: soportada mediante el proyector `mmproj-Agents-A1-Abliterated-BF16.gguf` (0,84 GiB), heredado sin abliterar ni cuantizar.
- Decodificación especulativa con MTP (bloque en 4 u 8 bits).
- Modelo "abliterated/uncensored": sin mecanismos de rechazo entrenados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el modelo está diseñado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde las cuantizaciones Q4 (17,88-18,93 GiB) dejan amplio margen para contexto largo y el proyector de visión.
- Asistentes de código en local: con 123,5 tok/s en generación de código y tool calling verificado 7/7, es adecuado para autocompletado, refactorización y agentes de código en entornos sin GPU NVIDIA.
- Agentes autónomos con contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos de conversación o repositorios completos en memoria.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, siempre con `enable_thinking: false`.
- Procesamiento de documentos con visión: el proyector BF16 permite entrada de imágenes para extracción de información de capturas, diagramas o documentos escaneados.
- Pipelines de CI/CD con función de agente: el soporte de tool calling y la licencia Apache 2.0 permiten integrarlo en automatizaciones de revisión de código o generación de tests.
- Investigación sobre modelos sin censura: la variante abliterated es útil para estudiar comportamientos de modelos sin rechazo en entornos controlados.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.22.8:

| Medición | MTPq8 con drafter | Archivo anterior sin drafter |
|---|---:|---:|
| Prompt processing, 1566 tokens | 1703,8 tok/s | 1808,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 86,7 tok/s | 75,9 tok/s |
| Generación de código (6 prompts, media) | 123,5 tok/s | 75,6 tok/s |
| Tokens borrador aceptados | 954/1141 | sin drafter |
| Tool calls correctas (required / auto) | 7/7 / 7/7 | 7/7 / 7/7 |

Comparativa Super Roc vs llama.cpp (archivo STRIX_LEAN, sin drafter):

| Medición | llama.cpp (ROCmFPX) | Super Roc 0.22.8 | Diferencia |
|---|---:|---:|---:|
| Prompt processing, 2048 tokens | 1319,63 tok/s | 1971,22 tok/s | +49 % |
| Prompt processing, 8192 tokens | 1180,51 tok/s | 2032,97 tok/s | +72 % |
| Generación, 256 tokens | 63,25 tok/s | 75,84 tok/s | +20 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,88-18,93 GiB para Q4 ROCmFP4; 26,94-30,89 GiB para Q6 ROCmFPX; más 0,84 GiB del proyector de visión y el espacio de caché KV para contexto largo.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria unificada.
- No cabe en GPUs consumer de 8-16 GB en las variantes Q4 más grandes; las Q4 LEAN (17,88 GiB) podrían caber en GPUs de 24 GB (RTX 3090/4090) si el backend lo soporta, aunque no está verificado en la información disponible.
- Backends: Super Roc (motor propio del autor, HIP y Vulkan), llama.cpp con build ROCmFPX, Lemonade como frontend.
- Throughput medido: 1703,8 tok/s de prompt processing y 86,7 tok/s de generación (Q4 con drafter MTP en Strix Halo); 123,5 tok/s en generación de código.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agents-A1-Abliterated-MTP-ROCmFP4 (este) | 35,5B totales, MoE | 131.072 | Apache 2.0 | GGUF, ROCm/Vulkan |
| InternScience/Agents-A1 (base) | 35,5B totales, MoE | no disponible | no disponible | Hugging Face |
| Huihui-Agents-A1-abliterated-GGUF | 35,5B totales, MoE | no disponible | no disponible | GGUF |
| SC117/Agents-A1-Uncensored-MTP-APEX-GGUF | 35,5B totales, MoE | no disponible | no disponible | GGUF con MTP |

La diferencia clave frente a las alternativas es la combinación de MTP funcional con cuantización ROCmFP4/ROCmFPX optimizada para gfx1151 y el soporte dual HIP/Vulkan en un mismo binario. No hay datos de rendimiento comparativo con modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Con `enable_thinking` activado, el modelo devuelve un campo `content` vacío en la mayoría de prompts no relacionados con código, porque no termina de razonar dentro de un presupuesto de tokens razonable. El autor confirma que el checkpoint original sin abliterar hace lo mismo. Es obligatorio usar `enable_thinking: false`.
- La abliteration elimina los mecanismos de rechazo del modelo; esto implica riesgos de generar contenido inapropiado y responsabilidad del operador en producción.
- El bloque MTP y las cuantizaciones ROCmFP4/ROCmFPX son trabajo de terceros (huihui-ai, SC117, ROCmFPX) y este repositorio solo añade el injerto MTP, la escalera de cuantización y las mediciones.
- Las cuantizaciones FP4 pueden degradar la calidad frente a BF16; no se han publicado evaluaciones de calidad (perplejidad, benchmarks) en la información disponible.
- El proyector de visión no fue abliterado ni cuantizado, por lo que puede conservar comportamientos de rechazo en la rama multimodal.
- El modelo está optimizado para un hardware muy concreto (Strix Halo); el rendimiento en otras GPUs AMD o NVIDIA no está documentado.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero las responsabilidades derivadas de la abliteration recaen en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agents-A1-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Abliteration upstream: https://huggingface.co/huihui-ai/Huihui-Agents-A1-abliterated-GGUF
- MTP upstream: https://huggingface.co/SC117/Agents-A1-Uncensored-MTP-APEX-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
