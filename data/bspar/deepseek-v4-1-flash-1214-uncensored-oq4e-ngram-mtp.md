# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp es una cuantizacion en formato oQ4e (oMLX) para Apple Silicon de una version "abliterated" (sin mecanismos de rechazo) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek. El modelo original es un transformer MoE de gran escala que incorpora tablas Engram (n-gram) de 196.614 millones de parametros logicos y una cabeza MTP (multi-token prediction) opcional de 14.225 millones, ademas de una torre de vision de 0.485 millones. El checkpoint completo suma 763.205 millones de parametros logicos almacenados en 476,751 GiB (511,9 GB) en disco.

La relevancia de esta publicacion radica en que demuestra la viabilidad de ejecutar un modelo de este tamano en hardware de consumo profesional (un Mac Studio de 512 GB), gracias a la cuantizacion mixta MXFP4/MXFP8 y al offload de las tablas Engram a SSD. El autor (bspar) no modifica el comportamiento del modelo base: solo convierte la release de OpenUncensored al formato de oMLX con los mismos ajustes de cuantizacion que la version oficial de mlx-community. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram (n-gram) y cabeza MTP; incluye torre de vision |
| Parametros totales | 763.205B logicos (288.809.299.154 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV cache de 249 MB a 133.185 tokens) |
| Tipos de cuantizacion | oQ4e (oMLX): MXFP4 grupo 32, MXFP8 grupo 32, BF16, FP32; media efectiva de 5,366 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano en disco | 476,751 GiB (511,908 GB) |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
| Descargas / likes | 564 / 2 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa, segun la tabla de cuantizacion de la model card. Ademas de los expertos, incorpora dos componentes distintivos: tablas Engram (n-gram) de 196.614B parametros logicos almacenadas en MXFP8 (188,833 GiB) que se leen bajo demanda desde SSD cuando se activa `deepseek_v41_engram_ssd_offload`, y una cabeza MTP de 3 bloques (14.225B) que permite decodificacion multi-token especulativa cuando `mtp_enabled` esta activo. Tambien incluye una torre de vision y un aligner en BF16 (0,9 GiB).

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2) en modo mixto: los expertos enrutados se mantienen en MXFP4 grupo 32 (268,9 GiB, sin cambios respecto al upstream), las lineales de atencion y expertos compartidos pasan de FP8 a MXFP8 grupo 32 (5,3 GiB) con `wo_a` expandido a BF16 (2,5 GiB), y embeddings, cabeza de salida, normas y gates del router permanecen en BF16/F32 (2,8 GiB). La edicion de "uncensoring" (abliteration) es la de OpenUncensored y se hereda sin cambios; los tensores laterales `basis.*` y `strength.*` del upstream no se incluyen. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y modo "thinking" controlable mediante `chat_template_kwargs.enable_thinking`.
- Capacidades de vision a traves de la torre de vision y aligner incluidos (BF16, 0,9 GiB).
- Decodificacion multi-token predictiva (MTP) opcional para acelerar la generacion.
- Tablas Engram (n-gram) para memoria de contexto extendida con offload a SSD.
- Comportamiento sin filtros de rechazo (abliterated): el modelo no aplica mecanismos de negativa, lo que permite respuestas directas en dominios restringidos por otros modelos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo en condiciones controladas, comparando sus respuestas con la version original de DeepSeek para medir el efecto de la abliteration.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion, guiones o contenido que otros modelos rechazan por politicas de contenido, con la responsabilidad legal y etica en el usuario.
- Evaluacion de cuantizacion oQ4e en Apple Silicon: el repo sirve como referencia para medir el impacto de MXFP4/MXFP8 y del offload de Engram en la calidad de salida frente al checkpoint FP8 original.
- Procesamiento de documentos con vision: la torre de vision permite extraer y razonar sobre contenido de imagenes y PDFs escaneados en pipelines locales sin enviar datos a la nube.
- Desarrollo de asistentes tecnicos en local: con 133.185 tokens de contexto medidos en KV cache y ~48,5 tokens/s de decodificacion en un Mac Studio de 512 GB, es adecuado para analisis de codebases extensos o documentacion larga en entornos aislados.
- Experimentacion con decodificacion especulativa: la cabeza MTP de 3 bloques permite investigar tecnicas de aceleracion de inferencia multi-token en modelos MoE de gran escala.
- Generacion de datos sinteticos para fine-tuning: al no filtrar respuestas, puede producir datasets diversos para entrenar modelos mas pequenos en dominios que requieren cobertura amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de inferencia: carga en 37 s, ~290 GB de memoria wired con offload de Engram a SSD, y 48,5 tokens/s de decodificacion en una respuesta de 795 tokens con thinking desactivado, medidos en un Mac Studio de 512 GB con oMLX 0.8.6rc2.

## Requisitos de hardware

- VRAM/RAM estimada: ~289 GB en proceso (306 GB pico) con las tablas Engram en SSD; sin offload, ~189 GiB adicionales en RAM (total ~478 GiB).
- Hardware recomendado: Mac Studio de 512 GB (unico configuracion medida por el autor). No cabe en GPU consumer (RTX 4090 con 24 GB) ni en A100/H100 de 80 GB sin offload masivo o sharding.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta release.
- KV cache: ~1,9 kB por token en oMLX sin cuantizacion (61 MB a 32.768 tokens, 249 MB a 133.185 tokens).
- Latencia y throughput: 48,5 tokens/s de decodificacion y 37 s de carga en Mac Studio de 512 GB con offload de Engram.
- Requisito critico: activar `deepseek_v41_engram_ssd_offload` a true antes de la primera carga para evitar agotar la memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | 763.205B logicos (288,8B en metadatos) | no disponible | MIT | Hugging Face, 564 descargas | Cuantizacion oQ4e para oMLX, abliterated |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | no disponible | no disponible | no disponible | Hugging Face | Mismos ajustes oQ, sin abliteration |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Base de este repo, abliterated, sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face | Modelo original de DeepSeek |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: elimina comportamientos de rechazo y no filtra salidas. El usuario asume toda la responsabilidad legal y etica sobre su uso.
- Riesgo elevado de generar contenido danino, ilegal o sesgado sin advertencias, al no existir mecanismos de negativa.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero heredados del modelo base y del proceso de abliteration.
- Riesgo de alucinacion: no cuantificado; como todo LLM de gran escala, puede generar afirmaciones falsas con alta confianza.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada oficialmente (solo se menciona KV cache a 133.185 tokens) y los idiomas soportados no se detallan.
- Restricciones de hardware severas: requiere ~290 GB de memoria wired en Apple Silicon con oMLX; no es desplegable en GPUs convencionales ni en servidores x86 sin adaptacion.
- Dependencia de oMLX 0.8.6rc2 o superior y de la configuracion `deepseek_v41_engram_ssd_offload` antes de la primera carga; omitirla provoca fallo por falta de memoria.
- Los tensores laterales de abliteration (`basis.*`, `strength.*`) no se incluyen, lo que puede dificultar reproducir o revertir la edicion.
- Licencia MIT: permite uso comercial, pero el contenido generado por un modelo sin filtros puede incumplir normativas sectoriales o regionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version oficial mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- Repositorio oMLX / oQ: https://github.com/jundot/omlx
