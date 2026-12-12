# jacgalnot/Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B-Unbound, un fine-tune sin censura (uncensored) del Qwen4-35B-A3B original de Alibaba Qwen Team. Lo publica el usuario jacgalnot sobre el layout de cuantizacion de bpx03 y esta empaquetado especificamente para QEngine, un motor de inferencia en C++/CUDA. Su proposito es permitir ejecutar un MoE multimodal de gran contexto en una unica GPU de 24 GB, algo que el modelo en BF16 no permite.

La arquitectura es un transformer MoE (qwen4_moe) con 24.922.597.779 parametros reales en safetensors, de los cuales solo una fraccion se activa por token (A3B, aproximadamente 3 mil millones de parametros activos). Soporta una ventana de contexto de 327.680 tokens y vision multimodal, con decodificacion especulativa mediante un drafter DFlash2 y cabezas MTP.

La relevancia actual radica en la combinacion de tres factores: cuantizacion mixta (expertos en INT4, capas densas y de atencion en INT8), contexto extremadamente largo y vision, todo con licencia Apache-2.0. El autor reporta unos 335 tok/s de decodificacion y 6.632 tok/s de prefill en una RTX 3090, cifras que lo situan como una opcion practica para despliegues de un solo nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision multimodal |
| Parametros totales | 24.922.597.779 (segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion A3B, no confirmado en la model card) |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | Expertos enrutados INT4 (group_size=128); capas densas y de atencion BF16 en disco, cuantizadas a INT8 (group_size=128) al cargar; tabla n-gram en INT8 |
| Idiomas soportados | No disponible (la model card menciona eliminacion de sangrado de chino simplificado e ingles en lenguas europeas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout QEngine: experts-00..39, layer-00..39, base, ngram_int8, mtp, dflash2) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 shards de expertos enrutados (experts-00..39) y 40 shards de capas densas y de atencion (layer-00..39). La cuantizacion es mixta: los expertos enrutados se almacenan en INT4 con group_size=128, mientras que las capas densas y de atencion se guardan en BF16 y QEngine las cuantiza a INT8 en el momento de la carga. Incorpora una tabla de embeddings por capa y n-gram precomprimida en INT8 de aproximadamente 20,8 GB que se fija en RAM del host, y un modulo de vision completo integrado en base.safetensors.

Sobre el entrenamiento, el fine-tune Unbound de nokeepai se construye sobre Qwen4-35B-A3B mediante AlphaEdit con ajuste en el espacio nulo (null-space tuning), cuyo objetivo declarado es eliminar rechazos, sermonizacion y sangrado de caracteres en chino simplificado o ingles en lenguas europeas, preservando las capacidades de codigo, JSON y razonamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la decodificacion especulativa con el drafter DFlash2 y las cabezas MTP actualizadas, que explican el throughput reportado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 327.680 tokens.
- Razonamiento y capacidades de codigo y JSON preservadas segun el autor del fine-tune.
- Vision multimodal: pipeline image-text-to-text con codificador de imagen integrado (codificacion de imagen en 0,21 s reportada).
- Decodificacion especulativa nativa via DFlash2 y cabezas MTP.
- Comportamiento sin censura (uncensored): menor tendencia a rechazos y sermonizacion.
- Soporte multilingue con correccion del sangrado de caracteres en lenguas europeas.
- Servidor compatible con las APIs de OpenAI y Anthropic segun la model card.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el contexto de 327.680 tokens permite ingerir libros completos, expedientes o bases de codigo en una sola pasada sin troceado, con una unica GPU de 24 GB.
- Procesamiento de documentos escaneados con vision: el codificador de imagen integrado permite extraer y razonar sobre texto en imagenes junto al contexto textual largo, util en digitalizacion de archivos.
- Asistentes conversacionales de larga duracion: la ventana de contexto y el fine-tune sin sermonizacion lo hacen adecuado para dialogos prolongados donde el modelo debe mantener el personaje o el hilo sin rechazos innecesarios.
- Generacion de codigo en pipelines locales: con licencia Apache-2.0 y despliegue en una RTX 3090 o 4090, puede integrarse en entornos de desarrollo con requisitos de privacidad donde no se permite enviar codigo a APIs externas.
- Investigacion sobre alineacion y seguridad: al ser un modelo deliberadamente descensurado, sirve como objeto de estudio para evaluar comportamientos y sesgos en modelos sin filtros.
- Despliegue de un solo nodo con throughput alto: los 335 tok/s de decodificacion en una RTX 3090 permiten servir cargas interactivas moderadas sin infraestructura multi-GPU.
- Razonamiento sobre repositorios completos: la combinacion de contexto largo y capacidades de codigo permite tareas de revision o refactorizacion sobre bases de codigo de gran tamano.

## Benchmarks y rendimiento

La model card solo publica metricas de inferencia, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | 1x RTX 3090 (24 GB) | 2x RTX 3090 (48 GB, TP2) |
|---|---|---|
| Decodificacion | ~335 tok/s | ~380 tok/s |
| Prefill | ~6.632 tok/s | ~3.684 tok/s |
| Contexto | 327.680 tokens + vision | 327.680 tokens + vision |
| VRAM usada | 23,8 GB | no disponible |
| Codificacion de imagen | 0,21 s | no disponible |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GB para una GPU (probado con 23,8 GB en RTX 3090); configuracion alternativa de 2x 24 GB.
- RAM del sistema: 64 GB o mas recomendados, con unos 20,8 GB fijados para ngram_int8.safetensors mas el archivo KV del host.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB); configuraciones multi-GPU mediante tensor parallelism (TP2).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con 24 GB.
- Despliegue: exclusivamente mediante QEngine 1.7.4 o superior (servidor compatible con OpenAI y Anthropic); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno requeridas: FLASH_ROPE_ACC=0 y FLASH_NGRAM=int8.
- Throughput y latencia: ver tabla de benchmarks; 335 tok/s de decodificacion y 6.632 tok/s de prefill en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Este modelo (INT4 DenseINT8) | 24,9B totales, ~3B activos | 327.680 | INT4 expertos + INT8 densas | Apache-2.0 | QEngine |
| jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine | no disponible | no disponible | INT6 expertos + INT8 densas | Apache-2.0 | QEngine |
| bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine | no disponible | no disponible | INT4 expertos + INT8 densas | Apache-2.0 | QEngine |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | BF16 (presumiblemente) | Apache-2.0 | no disponible |

Los tres primeros son variantes del mismo linaje con distinto nivel de precision o distinto fine-tune; el modelo original Qwen4-35B-A3B de Alibaba no aparece con especificaciones en la informacion proporcionada. No hay datos de benchmarks de calidad para establecer comparaciones de rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune Unbound elimina deliberadamente rechazos y sermonizacion, por lo que puede generar contenido inapropiado o danino sin filtros; requiere moderacion externa en despliegues publicos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar datos, especialmente en contextos muy largos.
- Dependencia de un motor propietario de facto: solo funciona con QEngine, lo que limita la portabilidad y la eleccion de herramientas de despliegue.
- Requisito de RAM elevado: los 20,8 GB fijados para la tabla n-gram hacen inviable el despliegue en maquinas con menos de 64 GB de RAM.
- Idiomas: la model card no declara la lista de idiomas soportados; el ajuste se centra en lenguas europeas y no hay garantias sobre otras.
- Datos de entrenamiento no publicados: se desconoce el volumen de tokens, la composicion del dataset y si hubo RLHF o DPO.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares que permitan validar las afirmaciones del autor sobre preservacion de capacidades.
- Trazabilidad: el repositorio tiene 56 descargas y 0 likes, y la model card contiene texto residual en polaco ("Używaj kodu z rozwagą"), lo que sugiere un proceso de publicacion poco cuidado.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda seguir las guias de seguridad de los modelos upstream al desplegar endpoints de cara al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT4-DenseINT8-QEngine
- Modelo base fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Layout de cuantizacion original: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Variante de 6 bits: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine
- QEngine (repositorio del motor): https://github.com (enlace generico en la model card, sin URL concreta)
