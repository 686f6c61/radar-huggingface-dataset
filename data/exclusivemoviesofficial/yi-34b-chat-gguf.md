# ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF

## Resumen

Yi-34B-Chat-GGUF es una cuantización en formato GGUF (Q4_K_M, 4 bits por peso) del modelo Yi-34B-Chat desarrollado por 01-ai. El repositorio, alojado por ExclusiveMoviesOfficial, no entrena ni modifica el modelo original: reencoda los pesos en un formato más compacto para que puedan ejecutarse en máquinas con menos memoria mediante llama.cpp. El modelo base es un transformer denso de 34.388.917.248 parámetros con 60 bloques, dimensión de embedding de 7168 y 56 cabezas de atención (8 cabezas key/value), con una longitud de contexto configurada de 4096 tokens y un vocabulario de 64000 entradas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 34B en hardware de consumo o en servidores modestos, algo inviable con los pesos en precisión completa (unos 68,8 GB en safetensors). El archivo GGUF resultante ocupa 20.658.711.360 bytes (aproximadamente 20,7 GB), lo que reduce drásticamente los requisitos de memoria. Sin embargo, el propio autor advierte que la cuantización no ha sido ejecutada ni validada en inferencia, por lo que debe verificarse antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer denso, 60 bloques) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (configuración del archivo GGUF) |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (upstream); el repositorio declara además licencia propietaria de EXCLUSIVE MOVIES LTD sobre sus propios artefactos |
| Formato de pesos | GGUF (archivo único `yi-34b-chat-q4_k_m.gguf`) |

Datos geométricos adicionales leídos del archivo f16 intermedio: embedding length 7168, feed-forward length 20480, 56 cabezas de atención de dimensión 128, 8 cabezas key/value, vocabulario 64000, RoPE base 5.000.000.

## Arquitectura y entrenamiento

El modelo base Yi-34B-Chat emplea una arquitectura transformer densa de tipo llama, con 60 bloques, dimensión de embedding de 7168 y feed-forward de 20480. La atención usa 56 cabezas de dimensión 128 con 8 cabezas key/value (GQA), y el vocabulario es de 64000 tokens con RoPE base 5.000.000. El contexto configurado en el archivo GGUF es de 4096 tokens.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. El proceso documentado por el autor consistió en convertir los 15 shards safetensors del repositorio canónico `01-ai/Yi-34B-Chat` (revisión `cf02cb50f2a03dead2fe205766a1c5598a90bf80`, 68.777.898.032 bytes en safetensors) a GGUF f16 mediante `convert_hf_to_gguf.py` de llama.cpp (commit `307ffd87481d64aea413003ac9e798669f06d4ce`) y, posteriormente, cuantizar a Q4_K_M con `llama-quantize`. El autor verificó los 15 shards contra los digests sha256 del repositorio canónico (15 de 15 coinciden en tamaño y hash). No se dispone de información sobre el dataset de entrenamiento, RLHF/DPO ni innovaciones técnicas del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a instrucciones (modelo con sufijo Chat).
- Capacidad multilingüe limitada a inglés y chino según los metadatos.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- No se dispone de información sobre modo thinking, visión, audio u otras capacidades especiales.
- El modelo base Yi-34B-Chat es conocido por su rendimiento en tareas de lenguaje, pero esta ficha no incluye datos verificados de capacidades específicas más allá de la generación conversacional.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo Q4_K_M de 20,7 GB permite ejecutar un modelo de 34B en equipos con 24 GB de VRAM (por ejemplo, RTX 4090) o incluso en configuraciones con offloading parcial a CPU, algo imposible con los pesos f16 de 68 GB.
- Atención al cliente en inglés o chino: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 4096 tokens, adecuada para diálogos de soporte de longitud moderada.
- Generación de texto y resúmenes en entornos con recursos limitados: al reducir el peso a 4 bits, se puede integrar en servidores sin GPU dedicada usando llama.cpp en CPU.
- Prototipado e investigación: permite evaluar el comportamiento de Yi-34B-Chat en máquinas modestas antes de invertir en infraestructura para la versión completa.
- Procesamiento de documentos en chino e inglés: el soporte bilingüe lo hace útil para tareas de traducción o análisis de contenido en ambos idiomas.
- Integración en pipelines con llama.cpp: el formato GGUF es compatible con llama.cpp, Ollama y otros runners, facilitando su incorporación en flujos de trabajo existentes.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de Q4_K_M frente al modelo original en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el archivo cuantizado no ha sido ejecutado en inferencia, por lo que no hay datos de calidad ni de rendimiento observados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GB para el archivo Q4_K_M completo; con overhead de contexto y KV cache, se recomienda al menos 24 GB de VRAM para ejecución íntegra en GPU.
- GPU recomendadas: RTX 4090 (24 GB) para ejecución completa; A100, H100 o GPUs con 40-80 GB para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o GPUs con 24 GB o más; en GPUs de 16 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y otros runners compatibles con GGUF; no se menciona compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible (el autor no ejecutó el modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yi-34B-Chat-GGUF (esta ficha) | 34.388.917.248 | 4096 | GGUF Q4_K_M (20,7 GB) | apache-2.0 (upstream) | Hugging Face, 634 descargas |
| 01-ai/Yi-34B-Chat (original) | 34.388.917.248 | no disponible en la información | safetensors f16 (68,8 GB) | apache-2.0 | Hugging Face (repositorio canónico) |
| Otras cuantizaciones GGUF de Yi-34B-Chat | 34.388.917.248 | 4096 | GGUF (varias) | apache-2.0 | no disponible en la información |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original en f16; no se han medido los efectos sobre la calidad de las respuestas.
- El autor advierte explícitamente que el archivo no ha sido ejecutado ni validado en inferencia; debe probarse antes de usarlo en producción.
- Ventana de contexto de 4096 tokens: limita conversaciones largas y tareas que requieran contexto extenso.
- Soporte de idiomas limitado a inglés y chino según los metadatos.
- Licencia: el repositorio declara apache-2.0 para los pesos upstream, pero también menciona una licencia propietaria de EXCLUSIVE MOVIES LTD sobre sus propios artefactos; esta ambigüedad debe revisarse antes de uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación para esta cuantización.
- Sesgos conocidos: no disponible en la información proporcionada.
- El repositorio tiene 0 likes y 634 descargas, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-34B-Chat
- Licencia upstream: https://huggingface.co/01-ai/Yi-34B-Chat/blob/main/LICENSE
- llama.cpp (conversor y cuantizador): https://github.com/ggerganov/llama.cpp
