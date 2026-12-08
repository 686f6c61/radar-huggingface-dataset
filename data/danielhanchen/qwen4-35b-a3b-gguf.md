# danielhanchen/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de la familia Qwen4 publicada por Alibaba (serie Qwen), con arquitectura Mixture-of-Experts (MoE) dispersa y capacidades multimodales (image-text-to-text). Este repositorio concreto, `danielhanchen/Qwen4-35B-A3B-GGUF`, es un espejo parcial de prueba de la conversión oficial de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), no una publicacion oficial. Incluye unicamente tres cuantizaciones dinamicas (UD-Q2_K_XL, UD-Q4_K_XL y UD-Q6_K_XL), los ficheros mmproj para vision, la imatrix, el directorio MTP y conversiones GGUF del modelo drafter DFlash2 de RadixArk para decodificacion especulativa.

El modelo base destaca por una arquitectura hibrida de atencion lineal y atencion dispersa, con una ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram (Engram) que mejoran la calidad sin incrementar el coste computacional. Esta pensado para cargas de trabajo agénticas de largo horizonte, generacion de codigo y despliegue local autoalojado. La licencia es Apache-2.0, lo que facilita su uso comercial.

La relevancia de este repositorio reside en que combina cuantizaciones de alta calidad (Dynamic v3.1 de Unsloth) con herramientas de aceleracion (MTP y drafter DFlash2) y con la posibilidad de descargar el Engram a SSD para reducir el consumo de RAM/VRAM, lo que permite ejecutar variantes de 3 bits en equipos con 18 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con embeddings n-gram (Engram) y cabecera MTP |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 35B (denominacion A3B del modelo base; dato no verificado en la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun la model card) |
| Tipos de cuantizacion | UD-Q2_K_XL, UD-Q4_K_XL, UD-Q6_K_XL (Dynamic v3.1); drafter DFlash2 en Q8_0, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision, imatrix y directorio MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina atencion lineal con atencion dispersa, disenada para secuencias largas: reduce la huella de cache KV y acelera la inferencia en contextos extensos, lo que permite una ventana nativa de 1.000.000 de tokens. Ademas incorpora embeddings n-gram (Engram) que mejoran la calidad del modelo sin coste adicional de computo ni de memoria de acelerador, y una cabecera MTP (multi-token prediction) opcional integrada en cada cuantizacion para decodificacion especulativa.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas. La model card menciona que la serie Qwen4 se construye sobre la misma arquitectura y tecnicas de entrenamiento que Qwen4-Max, el modelo insignia de la familia orientado a aplicaciones agénticas de largo horizonte, y que se ha profundizado en flujos de trabajo de conocimiento y codigo. Este repositorio anade, sobre la conversion de Unsloth, conversiones GGUF del drafter DFlash2 (Apache-2.0, autoria de RadixArk) que no tiene embeddings ni cabecera de salida propios y los toma prestados del modelo objetivo; requiere una build de llama.cpp con el fix del tap DFlash de Qwen4 (unslothai/llama.cpp#544).

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con ficheros mmproj incluidos para vision.
- Generacion de codigo, incluido codigo visual segun la model card.
- Capacidades agénticas de largo horizonte: entrega sostenida de tareas y flujos multi-paso.
- Decodificacion especulativa mediante MTP integrado y drafter DFlash2 opcional.
- Descarga del Engram a SSD para reducir consumo de RAM/VRAM, con posibilidad de intercambiar n-gram.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas sostenidas durante muchas iteraciones gracias a su contexto nativo de 1.000.000 de tokens y a su entrenamiento orientado a flujos de trabajo profesionales.
- Analisis de repositorios completos: con un millon de tokens de contexto puede ingerir bases de codigo extensas y responder preguntas sobre ellas sin trocear el contenido.
- Document intelligence multimodal: al aceptar imagen y texto, sirve para extraer y razonar sobre diagramas, capturas de pantalla o documentos escaneados junto a instrucciones textuales.
- Despliegue local en estaciones de trabajo: las cuantizaciones UD-Q2_K_XL y UD-Q4_K_XL, junto con la descarga del Engram a SSD, permiten ejecutar el modelo en equipos con RAM limitada (la model card cita 3 bits en 18 GB de RAM).
- Inferencia de baja latencia con decodificacion especulativa: combinando MTP y el drafter DFlash2 en llama-server se acelera la generacion en produccion.
- Generacion de codigo asistida en IDE: el modelo base esta orientado a codigo y puede integrarse en asistentes de programacion; el soporte concreto de tool calling no esta confirmado en la informacion disponible.
- Prototipado e investigacion de arquitecturas MoE hibridas: util para estudiar el comportamiento de atencion lineal mas dispersa y de los embeddings n-gram en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: depende de la cuantizacion. El repositorio completo ocupa 208,2 GB; UD-Q6_K_XL es la variante mas exigente de las incluidas, UD-Q4_K_XL la intermedia y UD-Q2_K_XL la mas ligera. La model card indica que con la descarga del Engram a SSD una variante de 3 bits puede ejecutarse con 18 GB de RAM.
- GPU recomendadas: no disponible de forma explicita; por el tamano del modelo base (56.376 millones de parametros totales) se requiere hardware de gama alta o uso intensivo de offload.
- GPU de consumo: la model card sugiere que las variantes bajas (3 bits con Engram en SSD) caben en equipos con 18 GB de RAM, lo que abre la puerta a GPU de consumo con suficiente memoria o a configuraciones con offload; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server) y Unsloth Desktop / Unsloth Studio; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; se documenta que MTP y el drafter DFlash2 aceleran la inferencia, y que builds antiguas de llama.cpp aceptan muchos menos drafts.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 56.376.690.560 | 1.000.000 | Apache-2.0 | GGUF | Espejo parcial de prueba con MTP, Engram y drafter DFlash2 |
| unsloth/Qwen4-35B-A3B-GGUF | mismo modelo base | 1.000.000 | Apache-2.0 | GGUF | Conversion oficial de Unsloth con el conjunto completo de cuantizaciones |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la familia, ultra-disperso, orientado a agentes de largo horizonte |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo parcial de prueba, no una publicacion oficial; solo contiene tres cuantizaciones y artefactos auxiliares.
- El drafter DFlash2 depende del modelo objetivo (no tiene embeddings ni cabecera propios) y requiere una build de llama.cpp con el fix de unslothai/llama.cpp#544; builds antiguas aceptan muchos menos drafts.
- No hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- El soporte de tool calling y function calling no esta confirmado en la informacion disponible.
- Ejecutar el modelo completo requiere recursos considerables (208,2 GB de repositorio); las variantes bajas dependen de tecnicas de offload del Engram a SSD.
- La licencia Apache-2.0 permite uso comercial, pero el credito del drafter corresponde a RadixArk y su licencia se incluye como DFLASH_LICENSE.
- El modelo base aparece con fecha de creacion de diciembre de 2026 en el repositorio; conviene verificar la revision y los artefactos antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion oficial de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Guia para ejecutar Qwen4-35B-A3B: https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Pull request de llama.cpp con el fix DFlash: https://github.com/unslothai/llama.cpp/pull/544
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord de Unsloth: https://discord.gg/unsloth
