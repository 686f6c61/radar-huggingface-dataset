# avgrocketman/Nanbeige4.3-3B-GGUF-temp

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Nanbeige, disenado para generacion de texto, razonamiento y uso como agente. Esta ficha cubre la version GGUF publicada por el usuario avgrocketman, una conversion cuantizada del modelo base Nanbeige/Nanbeige4.3-3B orientada a despliegue local con llama.cpp, Ollama y LM Studio. El modelo base declara 3B parametros no de embedding y hasta 512K tokens de contexto, lo que lo situa en la categoria de modelos pequenos con ventana de contexto muy amplia.

La relevancia de esta publicacion radica en su estrategia de cuantizacion: los checkpoints Q6_K y Q4_K_M se han generado con precision mixta sensible a la sensibilidad y con QAD (quantization-aware distillation) mas RL-QAT en linea sobre cache KV cuantizada, lo que busca preservar la calidad del modelo original en tamanos de 2,6 a 3,5 GiB. Esto permite ejecutar un modelo de contexto largo en equipos de 8-16 GB de RAM o VRAM, un escenario habitual en estaciones de trabajo de desarrolladores.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 10 de diciembre de 2026. La licencia es Apache 2.0 tanto en el modelo base como en esta conversion. El modelo soporta modo thinking, tool calling con formato XML o JSON y modo no-thinking para respuestas rapidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura `nanbeige` en llama.cpp) |
| Parametros totales | 4.169.800.704 (segun safetensors del modelo base); 3B no de embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (en este repo); el modelo base ofrece tambien FP8, INT8, INT4 y DFlash2 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 3B parametros no de embedding con soporte de contexto de hasta 512K tokens. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en los datos proporcionados. La arquitectura concreta se registra en llama.cpp bajo el identificador `nanbeige`, y requiere llama.cpp >= v0.4.0 con soporte para dicha arquitectura.

La innovacion tecnica destacable de esta publicacion GGUF es el proceso de cuantizacion: Q6_K y Q4_K_M emplean precision mixta sensible a la sensibilidad combinada con QAD y RL-QAT en linea bajo cache KV cuantizada (q8_0/q5_1 para Q6_K y q5_1/q5_1 para Q4_K_M). Q8_0 se verifica con cache KV q8_0/q8_0. Por defecto se usa cache KV en FP16, y la cuantizacion de KV se activa para contextos largos o entornos con memoria limitada. El modelo base tambien dispone de una variante DFlash2, lo que sugiere soporte de decodificacion especulativa, aunque los detalles no se especifican en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking activable mediante `enable_thinking` (True por defecto) y modo no-thinking para respuestas rapidas.
- Tool calling / function calling mediante el parametro `tools`, con formato XML (recomendado) o JSON (`tool_call_format`).
- Uso como agente multi-turno: `preserve_thinking` permite conservar trazas de razonamiento de turnos anteriores, recomendado para tareas de herramientas, ofimatica y agentes de codigo.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues limitadas a ingles y chino.
- No se declaran capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: con `preserve_thinking=True` y tool calling en XML, el modelo puede encadenar pasos de razonamiento y llamadas a herramientas en pipelines de desarrollo, ejecutandose en un portatil con 8-16 GB de RAM gracias a la cuantizacion Q6_K.
- Atencion al cliente automatizada: la ventana de 512K tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar el contexto.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o manuales que superan los 100K tokens, usando Q4_K_M para contextos muy largos en equipos con 8 GB.
- Asistentes de ofimatica: tareas de redaccion, clasificacion y transformacion de texto en ingles y chino integradas en suites ofimaticas, con modo no-thinking para baja latencia.
- Despliegue en edge y entornos sin GPU: los GGUF de 2,6-3,5 GiB caben en CPU con llama.cpp u Ollama, util para prototipos y demos offline.
- Investigacion sobre cuantizacion: el repo sirve como referencia para estudiar el efecto de QAD y RL-QAT en la calidad de modelos pequenos con contexto largo, comparando Q8_0, Q6_K y Q4_K_M.
- Automatizacion de flujos con herramientas: integracion en asistentes que consultan APIs externas mediante function calling en formato JSON o XML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: BF16 7,77 GiB; Q8_0 4,13 GiB; Q6_K 3,47 GiB; Q4_K_M 2,60 GiB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060 en adelante) puede alojar Q4_K_M o Q6_K con cache KV en FP16.
- Cabe en GPU consumer: si, con Q4_K_M en GPUs de 8 GB y Q6_K en GPUs de 8-16 GB; Q8_0 y BF16 requieren 16 GB o mas.
- Despliegue: Ollama (`nanbeige/Nanbeige4.3-3B:q6_k`, entre otras etiquetas), llama.cpp >= v0.4.0 (`llama-cli` con `--jinja`, `-ngl 99`, `-fa on`), LM Studio.
- Cache KV: FP16 por defecto; para contexto largo o memoria limitada se puede activar cuantizacion KV (q8_0/q5_1 en Q6_K, q5_1/q5_1 en Q4_K_M) con `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0` en Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (esta ficha) | 4,17B totales (3B no embedding) | 512K | Apache 2.0 | GGUF, BF16, FP8, INT8, INT4, DFlash2 | Modo thinking, tool calling XML/JSON |
| Qwen2.5-3B | no disponible en esta busqueda | no disponible | no disponible | no disponible | Alternativa de tamano similar; datos no verificados en la informacion disponible |
| Llama 3.2 3B | no disponible en esta busqueda | no disponible | no disponible | no disponible | Alternativa de tamano similar; datos no verificados en la informacion disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y tamano.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Sesgos no documentados en la model card; no se han publicado evaluaciones de sesgo o seguridad.
- El repositorio tiene 0 descargas y 0 likes y fue creado recientemente; no hay validacion comunitaria de la calidad de la conversion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas aqui.
- El contexto de 512K puede degradar la calidad efectiva y disparar el consumo de memoria si no se activa la cuantizacion de cache KV.
- Requiere llama.cpp >= v0.4.0 con soporte de arquitectura `nanbeige`; versiones anteriores no cargaran los pesos.
- No se declaran capacidades de vision ni audio; no debe asumirse multimodalidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/avgrocketman/Nanbeige4.3-3B-GGUF-temp
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- Ollama: https://ollama.com/nanbeige/Nanbeige4.3-3B
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
