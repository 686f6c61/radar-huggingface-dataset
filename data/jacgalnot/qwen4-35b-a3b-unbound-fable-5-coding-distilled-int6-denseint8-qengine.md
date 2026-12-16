# jacgalnot/Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine es un paquete de inferencia derivado de la arquitectura MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token segun la nomenclatura del modelo base), publicado por el usuario jacgalnot. Combina dos linajes: un backbone "Unbound" sin censura y un LoRA rank-32 en BF16 de destilacion de codigo Fable-5 (procedente de banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF), fusionado en FP32 sobre 250 tensores de atencion, GatedDeltaNet y shared_expert.

El resultado se exporta en el formato nativo QEngine 2.1.0: expertos MoE en INT6, capas densas de atencion y compartidas en DenseINT8, tabla PLE n-gram en INT8 y un drafter especulativo DFlash2 (block=8) incluido en el paquete. El objetivo declarado es ejecutar el modelo en 48 GB de VRAM (por ejemplo, 2x RTX 3090 o 2x RTX 4090) con decodificacion especulativa activa.

Es relevante por su enfoque de cuantizacion mixta por tipo de tensor (6 bits para expertos, 8 bits para capas densas), que preserva precision donde mas impacta y comprime donde el coste computacional es mayor, y por publicar metricas locales de AIME 2025 con throughput en hardware consumer. El repositorio ocupa 55,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas GatedDeltaNet y shared_expert (arquitectura Qwen4) |
| Parametros totales | No disponible de forma verificada; la nomenclatura del modelo base indica 35B |
| Parametros activos | No disponible de forma verificada; la model card indica 3B activos por token |
| Longitud de contexto | 327.680 tokens (valor de `--max-ctx` en el comando de lanzamiento recomendado) |
| Tipos de cuantizacion | INT6 en expertos MoE, DenseINT8 en atencion y capas compartidas, INT8 en tabla PLE n-gram |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquete nativo QEngine 2.1.0, con `ngram_int8.safetensors` y drafter `dflash2`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 256 expertos y 3B de parametros activos por token, complementada con capas GatedDeltaNet (mecanismo de atencion lineal/recurrente hibrida) y tensores shared_expert. Sobre un backbone "Unbound" sin censura en BF16 se fusiono el LoRA rank-32 de Fable-5 Coding Distilled, que aporta trayectorias estructuradas de codigo y depuracion con el patron `read -> reason -> fix -> explain`. La fusion afecto a 250 tensores (atencion, GatedDeltaNet y shared_expert) en FP32.

La innovacion tecnica principal es la cuantizacion heterogenea por tipo de tensor: los 256 expertos MoE se empaquetan en 6 bits, mientras que las capas densas (atencion y compartidas) permanecen en 8 bits, y la tabla PLE n-gram se almacena en INT8. El paquete incluye ademas un drafter especulativo DFlash2 con `block=8` y soporte de `FLASH_ROPE_ACC=1`, `FLASH_HEAD_INT8=1` y `FLASH_NGRAM=int8`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento conciso (la model card reporta una reduccion de ~20% en tokens de salida frente al checkpoint base).
- Generacion y depuracion de codigo estructurada segun el estilo Fable-5 (`read -> reason -> fix -> explain`).
- Razonamiento matematico competitivo: 90,0% en AIME 2025 (27/30) en la evaluacion local publicada.
- Seguimiento de instrucciones sin restricciones ("uncensored"/"unbound"), orientado a casos donde los filtros de seguridad del modelo base son un obstaculo.
- Contexto largo de hasta 327.680 tokens segun el comando de lanzamiento recomendado.
- Decodificacion especulativa integrada mediante el drafter DFlash2 (block=8).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y vision o audio: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede recibir un repositorio o un fragmento de codigo y devolver un diagnostico estructurado (`read -> reason -> fix -> explain`) gracias a la destilacion Fable-5, ejecutandose en 2x RTX 3090 o 2x RTX 4090 con el formato INT6-DenseINT8.
- Razonamiento matematico de competicion offline: con 90,0% en AIME 2025 y un modo de razonamiento mas conciso (6.239 tokens de salida de media frente a 7.841 del base), es adecuado para entornos sin acceso a API donde el coste por token importa.
- Analisis de documentos largos: la ventana de 327.680 tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: el paquete se sirve mediante `server/app.py` de QEngine en el puerto 11434 con nombre servido `qwen4-unbound-fable5`, lo que facilita integrarlo como endpoint compatible con clientes HTTP.
- Investigacion sobre cuantizacion mixta: el paquete sirve como referencia reproducible para estudiar el impacto de INT6 en expertos MoE frente a DenseINT8 en capas densas, con metricas de throughput publicadas (~788 tok/s en batch de 4).
- Evaluacion de decodificacion especulativa: incluye el drafter DFlash2 (block=8) y las variables `FLASH_DFLASH_B`, `FLASH_HEAD_INT8` y `FLASH_NGRAM`, utiles para medir aceleracion frente a decodificacion autoregresiva estandar.
- Escenarios de generacion creativa o divulgativa sin filtros: el caracter "Unbound" del backbone permite respuestas sin rechazos en dominios donde el modelo base aplica politicas de seguridad estrictas.

## Benchmarks y rendimiento

Evaluacion local con `evalscope` en 2x RTX 3090 con QEngine 2.1.0 (`temperature=0.6`, `top_p=0.95`, `max_tokens=32768`, `batch_size=4`, `TOPK=8`, `FLASH_DFLASH_B=8`, `FLASH_HEAD_INT8=1`):

| Modelo | AIME 2025 | Throughput medio (c=4) | Throughput total batch | Tokens de salida medios | Tiempo total de evaluacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fable5 (INT6) | 90,0% (27/30) | 212,87 tok/s | ~788 tok/s | 6.239 | 4 min 10 s |
| Qwen4-35B-A3B-Unbound (INT6, base) | 93,3% (28/30) | 212,43 tok/s | ~797 tok/s | 7.841 | 5 min 24 s |
| Qwen3.8 (Dense) | 93,3% (28/30) | 95,19 tok/s | ~380 tok/s | 13.700 | 19 min 51 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: la model card indica que el paquete cabe "comodamente" en 48 GB de VRAM con el formato INT6-DenseINT8 y el drafter DFlash2 incluido. No se detalla el desglose por componente.
- GPU recomendadas: 2x RTX 3090, 2x RTX 4090 o A6000, segun la model card.
- GPU consumer: si, en configuraciones de dos tarjetas de 24 GB (RTX 3090 o RTX 4090). No se indica si cabe en una sola GPU consumer.
- Despliegue: el paquete es nativo de QEngine 2.1.0 y se lanza con `python server/app.py --devices 0,1 --max-ctx 327680`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno recomendadas: `FLASH_NGRAM=int8`, `FLASH_HEAD_INT8=1`, `FLASH_DFLASH_B=8`, `FLASH_ROPE_ACC=1`.
- Parametros de muestreo recomendados: `temperature=0.65`, `top_p=0.85`, `top_k=15`, `presence_penalty=0.3`.
- Throughput: 212,87 tok/s medios por peticion con concurrencia 4 y ~788 tok/s totales de batch en 2x RTX 3090.
- Latencia: no disponible de forma desglosada (solo tiempo total de evaluacion de 4 min 10 s para 30 problemas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2025 | Throughput (c=4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fable5 INT6 (este) | 35B MoE / 3B activos (segun nomenclatura) | 327.680 | 90,0% | 212,87 tok/s | Apache 2.0 | Hugging Face, formato QEngine |
| Qwen4-35B-A3B-Unbound INT6 (base) | 35B MoE / 3B activos | No disponible | 93,3% | 212,43 tok/s | No disponible | Hugging Face |
| Qwen3.8 (Dense) | Dense, tamano no disponible | No disponible | 93,3% | 95,19 tok/s | No disponible | No disponible |

La comparativa procede integramente de la tabla publicada por el autor. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base es "Unbound"/"uncensored": no aplica filtros de seguridad del modelo original y puede generar contenido sensible sin restricciones. Requiere politicas de moderacion propias en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad, MMLU ni evaluaciones de calibracion en la informacion disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar.
- La puntuacion en AIME 2025 es inferior a la del checkpoint base (90,0% frente a 93,3%), aunque con menos tokens de razonamiento; la destilacion de codigo puede haber degradado ligeramente el razonamiento matematico.
- El paquete depende de QEngine 2.1.0 como runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Licencia Apache 2.0 en el repositorio, pero los modelos base y el LoRA tienen sus propias condiciones; conviene revisar la licencia del backbone Unbound antes de uso comercial.
- El recuento de parametros no esta verificado y el repositorio ocupa 55,0 GB, por lo que el despliegue exige al menos 48 GB de VRAM segun el autor.
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa de la comunidad.
- El aviso de la model card sobre el contenido citado no constituye una garantia de calidad ni de seguridad del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de destilacion Fable-5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- QEngine (runtime citado en la model card): https://huggingface.co
