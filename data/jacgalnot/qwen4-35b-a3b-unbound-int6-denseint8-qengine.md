# jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine es una cuantizacion de 6 bits de los expertos enrutados (MoE) y 8 bits de las capas densas del modelo nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune del Qwen4-35B-A3B original de Alibaba. El checkpoint lo publica el usuario jacgalnot y esta empaquetado especificamente para QEngine, un motor de inferencia C++/CUDA desarrollado por bpx03. El modelo base Unbound aplica tecnicas de AlphaEdit con ajuste en el espacio nulo para eliminar rechazos, sermones y contaminacion de caracteres en chino simplificado o ingles en respuestas en lenguas europeas, preservando supuestamente las capacidades de codigo, JSON y razonamiento.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: un modelo MoE de gran contexto (327.680 tokens), una cuantizacion mixta INT6/INT8 optimizada para un motor no estandar, y un fine-tune orientado a eliminar el sesgo de rechazo. El resultado es un checkpoint multimodal imagen-texto que cabe en 2x24 GB de VRAM y alcanza velocidades de decodificacion de 300-375 tok/s en 2x RTX 3090.

No se dispone de informacion sobre el numero exacto de parametros activos del MoE ni sobre la composicion del dataset de entrenamiento. Los parametros totales reales del safetensors son 25.051.048.339, aunque la nomenclatura del modelo indique "35B-A3B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder |
| Parametros totales | 25.051.048.339 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | INT6 (expertos enrutados, group_size=128), INT8 (capas densas y atencion, group_size=128), BF16 en almacenamiento para capas densas, INT8 para tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (experts-00..39, layer-00..39, base, mtp, ngram_int8) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 shards de expertos enrutados y 40 shards de capas densas y de atencion, mas un fichero base con el encoder de vision. La cuantizacion se aplica de forma diferenciada: los expertos enrutados se almacenan en INT6 con group_size=128, mientras que las capas densas y de atencion se guardan en BF16 y se cuantizan a INT8 en tiempo de carga por QEngine. Incluye una tabla de embeddings por capa y n-gram precomprimida en INT8 de aproximadamente 20,8 GB que se fija en RAM del host.

El fine-tune Unbound se realizo mediante AlphaEdit con ajuste en el espacio nulo, una tecnica de edicion de conocimiento que modifica direcciones especificas del espacio latente sin alterar el resto de capacidades. El objetivo declarado es eliminar rechazos, tono de sermon y filtraciones de caracteres en chino simplificado o ingles en respuestas en lenguas europeas. El checkpoint incorpora decodificacion especulativa mediante un drafter DFlash2 y cabezas MTP actualizadas, ambas incluidas en el repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune Unbound.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 327.680 tokens.
- Razonamiento y codigo: el fine-tune Unbound declara preservar el 100% de las capacidades de codigo, JSON y razonamiento del modelo original.
- Multimodal imagen-texto: incluye encoder de vision completo, activable con el flag `--vision 1` en QEngine.
- Decodificacion especulativa integrada (drafter DFlash2) y cabezas MTP para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 suele incluirlo.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Reduccion de rechazos y sesgo de sermon gracias al tuning AlphaEdit del modelo Unbound.
- Mitigacion de contaminacion linguistica (caracteres chinos o ingleses en respuestas en lenguas europeas) segun el autor del fine-tune.

## Casos de uso

- Atencion al cliente automatizada en produccion: el contexto de 327.680 tokens permite mantener historiales de conversacion muy largos y documentacion de producto en la misma ventana, reduciendo la necesidad de resumir o truncar.
- Generacion de codigo en pipelines de CI/CD: al preservar las capacidades de codigo y JSON del modelo original, puede integrarse en herramientas de revision automatica, generacion de tests o transformacion de codigo estructurado.
- Procesamiento de documentos extensos con vision: la combinacion de encoder de vision y contexto largo permite extraer informacion de PDFs escaneados, capturas o diagramas junto con su texto asociado.
- Asistentes de investigacion multilingue en lenguas europeas: el fine-tune Unbound esta disenado especificamente para evitar filtraciones de caracteres chinos o ingleses, lo que lo hace adecuado para respuestas en castellano, frances, aleman o italiano.
- Despliegue en hardware de consumo: con 2x RTX 3090 o 2x RTX 4090 y 64 GB de RAM se puede servir un modelo MoE de gran contexto a velocidades de 300-375 tok/s, viable para prototipos y entornos de desarrollo.
- Generacion de contenido sin rechazos en dominios creativos o editoriales: el tuning AlphaEdit reduce las negativas del modelo, util para guiones, ficcion o contenidos donde los rechazos por defecto resultan problematicos.
- Servidor compatible OpenAI/Anthropic: QEngine expone una API compatible con ambos formatos, lo que facilita sustituir backends en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son de inferencia en 2x RTX 3090 con TP2 sin P2P: aproximadamente 300-375 tok/s en decodificacion y mas de 2.200 tok/s en prefill, con un consumo de unos 22,7 GB de VRAM por tarjeta usando la ventana completa de 327.680 tokens.

## Requisitos de hardware

- VRAM: 2x24 GB (unos 22,7 GB por tarjeta) para la ventana de contexto completa de 327.680 tokens. Funciona tambien en una sola RTX 3090 segun el autor, presumiblemente con contexto reducido.
- RAM del sistema: 64 GB o mas recomendados, con unos 20,8 GB fijados para la tabla ngram_int8 y el archivo KV.
- GPU recomendadas: 2x RTX 3090 o 2x RTX 4090 (probado); no se documenta compatibilidad con A100 o H100.
- Cabe en GPU de consumo: si, en 2x RTX 3090 o 2x RTX 4090.
- Opciones de despliegue: exclusivamente QEngine 1.7.4 o superior (servidor Python con backend C++/CUDA, API compatible OpenAI/Anthropic). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno requeridas: `FLASH_ROPE_ACC=0`, `FLASH_NGRAM=int8`.
- Latencia y throughput: aproximadamente 300-375 tok/s de decodificacion y mas de 2.200 tok/s de prefill en 2x RTX 3090 con TP2 sin P2P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine | 25,05B totales, activos no disponible | 327.680 | INT6 expertos + INT8 densas | Apache-2.0 | QEngine |
| bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine | mismo layout base | no disponible | INT6 + INT8 | Apache-2.0 | QEngine |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B (nominal) | no disponible | BF16 original | Apache-2.0 | generico |
| Qwen4-35B-A3B (Alibaba) | 35B-A3B (nominal) | no disponible | BF16 original | Apache-2.0 | generico |

La comparativa se limita a la familia Qwen4 porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de QEngine: el checkpoint no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad y el ecosistema de herramientas disponibles.
- El fine-tune Unbound elimina deliberadamente los rechazos del modelo, lo que puede producir contenido inapropiado o inseguro en endpoints publicos. El autor recomienda seguir las guias de seguridad de los modelos upstream.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion para este checkpoint.
- Idiomas soportados no documentados: aunque el fine-tune menciona lenguas europeas, no se especifica la lista concreta ni la calidad por idioma.
- Parametros activos del MoE no confirmados: la nomenclatura A3B sugiere unos 3B activos, pero no se verifica en la informacion disponible.
- El repositorio ocupa 55 GB y requiere descarga completa mas 20,8 GB de RAM fijada, lo que exige infraestructura considerable.
- Solo 60 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin reportes independientes de calidad.
- Compatibilidad con GPU profesionales (A100, H100) no documentada; el autor solo prueba en RTX 3090 y menciona RTX 4090.
- La licencia Apache-2.0 permite uso comercial, pero el fine-tune Unbound y el formato QEngine son contribuciones de terceros que conviene verificar con los autores originales.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Checkpoint QEngine original: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Repositorio QEngine: https://github.com/bpx03/QEngine
- Modelo original Qwen4-35B-A3B: no disponible (referenciado como Alibaba Qwen Team)
