# ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF

## Resumen

Yi-34B-Chat-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo Yi-34B-Chat desarrollado originalmente por 01-ai. El repositorio, publicado por ExclusiveMoviesOfficial, no entrena ni modifica el modelo: re-codifica los pesos a 4 bits por peso para reducir el tamaño de 68,8 GB (en safetensors f16) a 20,7 GB, permitiendo su ejecución en máquinas con menos memoria mediante llama.cpp.

El modelo base es un transformer de arquitectura Llama con 34.388.917.248 parámetros, 60 bloques, dimensión de embedding 7168, 56 cabezas de atención (8 cabezas key/value), vocabulario de 64000 tokens y una longitud de contexto declarada de 4096 tokens (RoPE base 5.000.000). Está orientado a generación de texto conversacional y soporta inglés y chino.

Su relevancia práctica radica en que permite ejecutar un modelo de 34B en hardware de consumo o servidores modestos sin necesidad de GPUs de gran VRAM, manteniendo la fidelidad de los pesos verificados contra el repositorio canónico. La licencia declarada es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (60 bloques, embedding 7168, FFN 20480, 56 cabezas de atención, 8 cabezas KV, RoPE base 5.000.000) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso); el repositorio incluye el fichero `yi-34b-chat-q4_k_m.gguf` |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (upstream; ver advertencias sobre la licencia propia declarada por el autor del repositorio) |
| Formato de pesos | GGUF (20.658.711.360 bytes); fuente en safetensors f16 (15 shards, 68.777.898.032 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo Llama, con 60 bloques, dimensión de embedding de 7168, feed-forward de 20480, 56 cabezas de atención de dimensión 128 y 8 cabezas key/value (GQA). El vocabulario es de 64000 tokens y la ventana de contexto es de 4096 tokens con RoPE base 5.000.000. Los datos geométricos se leyeron directamente del fichero f16 generado, no copiados de la configuración original.

Esta ficha corresponde a una cuantización, no a un entrenamiento. El proceso documentado consistió en una conversión con `convert_hf_to_gguf.py` (commit `307ffd87481d64aea413003ac9e798669f06d4ce` de llama.cpp) desde la revisión `cf02cb50f2a03dead2fe205766a1c5598a90bf80` de `01-ai/Yi-34B-Chat`, seguida de una cuantización con `llama-quantize` a Q4_K_M usando `--max-buffer-size 256`. Los 15 shards de origen fueron verificados con sha256 y tamaño contra los digests del repositorio canónico, con 15 de 15 coincidencias. No se describe en la información disponible ningún detalle sobre el dataset de entrenamiento original, RLHF/DPO ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a instrucciones propias de un modelo chat.
- Generación de código (capacidad heredada del modelo base, no verificada en esta cuantización).
- Soporte de `endpoints_compatible` según las etiquetas del repositorio, lo que permite servirlo a través de APIs compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- No se han observado salidas de esta cuantización: el autor indica que el fichero no se ejecutó en la máquina de conversión.

## Casos de uso

- Asistente conversacional en local: desplegable con llama.cpp en una máquina con 24 GB de RAM o una GPU de 24 GB de VRAM, gestionando diálogos multi-turno dentro de la ventana de 4096 tokens.
- Servicio de chat en inglés y chino: útil para aplicaciones bilingües de atención al cliente o soporte interno donde se requiera un modelo de 34B sin depender de APIs externas.
- Generación de código asistida en entornos sin conexión: al ejecutarse localmente, permite autocompletado y explicación de código sin enviar datos a terceros.
- Prototipado de pipelines de generación de texto con APIs compatibles: la etiqueta `endpoints_compatible` facilita integrarlo en servidores tipo OpenAI-compatible.
- Investigación sobre cuantizaciones: el repositorio documenta el proceso de verificación de integridad y medición de memoria, útil como referencia reproducible para convertir modelos grandes en máquinas limitadas.
- Evaluación comparativa de modelos de 34B en hardware modesto: permite medir calidad y latencia de un modelo grande cuantizado a 4 bits frente a alternativas más pequeñas.
- Resumen y reescritura de documentos en inglés y chino dentro del límite de 4096 tokens por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa 20,66 GB, por lo que se necesita aproximadamente 22-24 GB de memoria total (VRAM o RAM) para cargarlo con margen para el contexto.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para carga completa en VRAM; A6000 (48 GB), A100 (40/80 GB) o H100 (80 GB) para mayor holgura y contexto.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 3090, RTX 4090) en solitario; en GPUs de 12-16 GB solo con descarga parcial a RAM o cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints GGUF; vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput: no disponibles; el autor indica que la cuantización no llegó a ejecutarse.
- Para reproducir la conversión: el autor documenta un entorno de 1 vCPU, 1993 MB de RAM y sin swap, con picos de memoria anónima de 852 MB en la conversión y 202 MB en la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat-GGUF (este repo) | 34,4B | 4096 | GGUF Q4_K_M | apache-2.0 (upstream) | Cuantización no ejecutada por el autor |
| 01-ai/Yi-34B-Chat (upstream) | 34,4B | 4096 | safetensors f16 | apache-2.0 | Modelo original, 68,8 GB |
| Alternativas de 30-34B cuantizadas (p. ej. Qwen 32B, DeepSeek-R1-Distill-Qwen-32B en GGUF) | ~32B | variable | GGUF | variable | No se dispone de datos comparativos en la información proporcionada |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización no ha sido ejecutada por el autor: no hay evidencia empírica de que las salidas sean correctas; se recomienda validar antes de usar en producción.
- Longitud de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones extensas sin técnicas de resumen o recuperación.
- Solo soporta inglés y chino; no hay evidencia de buen rendimiento en castellano.
- Licencia contradictoria en la model card: se declara apache-2.0 en los metadatos y en la sección de licencia, pero otra sección afirma que los pesos son "proprietary to EXCLUSIVE MOVIES LTD". Antes de uso comercial debe aclararse la situación legal; los pesos upstream son Apache-2.0.
- Al ser una cuantización a 4 bits, es esperable cierta degradación de calidad frente al modelo f16 original, aunque no se han medido sus efectos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad ni mitigaciones.
- El repositorio tiene 0 likes y 1063 descargas, con autoría de un tercero no oficial; conviene verificar la integridad del fichero GGUF con el sha256 publicado (`2670f74928f66882b0c9e2eb7d9cbd246073546d3cbd9fff339c155dd0f1942c`).
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-34B-Chat
- Licencia upstream: https://huggingface.co/01-ai/Yi-34B-Chat/blob/main/LICENSE
