# forkjoin-ai/loyal-6gb-knot

## Resumen

Loyal 6GB (KNOT, ternary TQ1_0) es una conversion de formato del modelo LoyalAI/loyal-6gb, publicado por forkjoin-ai. No es un fine-tune ni un modelo nuevo: se trata de un reempaquetado del GGUF original en el contenedor KNOT, manteniendo los pesos ternarios comprimidos tal como estaban almacenados, sin desplegarlos a Q8_0. El objetivo es habilitar inferencia de texto distribuida en el runtime Aether/Gnosis de Edgework.ai, orientado a despliegue en el borde.

El modelo subyacente tiene 26.900 millones de parametros y una arquitectura qwen35, descrita como un hibrido denso de Gated DeltaNet mas atencion completa, con 64 capas y un contexto declarado de 262.144 tokens. La cuantizacion ternaria TQ1_0 reduce el artefacto a unos 6,20 GB (851 tensores), lo que permite ejecutar un modelo de ese tamano en hardware de consumo o en nodos de borde con memoria limitada.

Su relevancia actual radica en la combinacion de compresion agresiva (ternaria), contexto muy largo y soporte de razonamiento y uso de herramientas, empaquetados en un formato especifico (KNOT) con verificacion criptografica y comprobaciones de admision reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35: hibrido denso Gated DeltaNet + atencion completa |
| Parametros totales | 26,90B |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 262.144 tokens declarados (el limite real de servicio depende de la configuracion) |
| Tipos de cuantizacion | ternaria TQ1_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | KNOT (contenedor propio del runtime Aether/Gnosis; no es GGUF) |
| Capas | 64 |
| Tensores | 851 |
| Tamano del artefacto | ~6,20 GB (6.200.072.585 bytes) |
| Modelo base | LoyalAI/loyal-6gb (relacion: quantized) |
| Libreria | distributed-inference |

## Arquitectura y entrenamiento

La arquitectura es qwen35, un transformer hibrido que combina capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion completa. Esta mezcla busca reducir el coste de atencion en contextos muy largos (262.144 tokens declarados) manteniendo capacidad de recuperacion de informacion precisa en las capas de atencion completa. El modelo tiene 64 capas y 26,90B de parametros en configuracion densa.

Esta publicacion concreta no entrena el modelo: convierte el GGUF de LoyalAI/loyal-6gb al contenedor KNOT mediante gguf-to-knot.py, conservando los pesos ternarios TQ1_0 originales sin desplegarlos a Q8_0. El runtime aplica la transformada `prism.hadamard` (modo `explicit-post`), por lo que el archivo exige un runtime que soporte dicha transformada. La verificacion de conversion reporta 851 de 851 tensores convertidos sin omisiones y tres tensores muestreados con ida y vuelta identica. La comprobacion de admision de dos lados paso con el prompt "The capital of France is": el token `Paris` (id 11751, logit +16,238405) quedo primero y el control negativo `London` (id 6924) fue rechazado; los 8 tokens mas probables coincidieron en orden exacto con la referencia de llama.cpp parcheada de Loyal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con contexto declarado de 262.144 tokens.
- Razonamiento (tag `reasoning`) y modo de pensamiento con interruptor, segun la model card.
- Uso de herramientas (tag `tool-use`).
- Inferencia distribuida con pesos KNOT particionados por capas mediante el runtime Aether.
- Despliegue en el borde (tags `edge-deployment`, `edgework`).
- Ejecucion con kernels CUDA verificados en RTX 5090, con resultados coincidentes con CPU sobre pesos reales.
- No se documentan capacidades de vision, audio ni multilingues; el modelo declara solo ingles.

## Casos de uso

- Inferencia en el borde con memoria limitada: el artefacto de 6,20 GB en cuantizacion ternaria permite servir un modelo de 26,90B en equipos con 8-12 GB de VRAM o en nodos de borde, algo inviable con pesos en FP16.
- Procesamiento de documentos largos: el contexto declarado de 262.144 tokens permite resumir o consultar contratos, informes o expedientes completos en una sola pasada, aunque el prefill es lento (ver limitaciones).
- Inferencia distribuida por capas: con Aether, los pesos KNOT se pueden repartir entre varias maquinas, lo que permite escalar horizontalmente cuando un solo nodo no alcanza.
- Asistentes con uso de herramientas: el tag `tool-use` y el modo de razonamiento lo hacen adecuado para agentes que encadenan llamadas a funciones en flujos de varios pasos.
- Integracion en pipelines de desarrollo con verificacion reproducible: el qspec y el recibo de conversion permiten auditar el artefacto (digests sha256, prueba de admision) antes de desplegarlo en produccion.
- Prototipado de modelos grandes en estaciones de trabajo: con una RTX 5090 se midieron 23,37-25,19 tokens/s en decodificacion de 32 tokens, suficiente para pruebas interactivas y evaluacion de calidad.
- Chat local con tokenizer del GGUF original: el servicio `fat-station` toma el tokenizer del GGUF de LoyalAI/loyal-6gb via `TOKENIZER_GGUF_PATH`, lo que permite montar un chat local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de inferencia: en una RTX 5090, con el estado por token en GPU, `fat-station` decodifico ejecuciones de 32 tokens a 23,37-25,19 tokens/s. La comprobacion de admision reporta logit +16,238405 para `Paris` (id 11751) como primer token tras el prompt "The capital of France is".

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 6,20 GB en disco; en GPU se necesita aproximadamente esa cifra mas el estado de KV cache y buffers del runtime. Con contexto de 262.144 tokens, la cache de atencion completa puede dominar el consumo, por lo que el contexto efectivo dependera de la VRAM disponible.
- GPU recomendadas: RTX 5090 verificada en la model card (23,37-25,19 tokens/s en decodificacion). No hay datos publicados para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, gracias a la cuantizacion ternaria TQ1_0 (6,20 GB). No se especifican modelos concretos aparte de la RTX 5090.
- Opciones de despliegue: runtime Aether/Gnosis (`open-source/gnosis/distributed-inference`, pipeline `Qwen35MoePipeline` y `src/tq_dequant.rs`), servicio `fat-station`, y verificacion con `monster-guard qspec verify`. No es compatible con llama.cpp, vLLM, Ollama ni TGI en este formato: el archivo `.knot` no es un GGUF y requiere soporte de la transformada `prism.hadamard` (`explicit-post`).
- Latencia y throughput: decodificacion de 23,37-25,19 tokens/s en RTX 5090 para ejecuciones de 32 tokens. El prefill es lento: usa lotes pequenos y parte del trabajo en CPU, por lo que los prompts largos tardan en leerse.
- Tokenizer: no incluido; debe apuntarse `TOKENIZER_GGUF_PATH` al GGUF de LoyalAI/loyal-6gb.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| forkjoin-ai/loyal-6gb-knot | 26,90B | 262.144 declarados | Ternaria TQ1_0 / KNOT | Apache 2.0 | Conversion de formato; runtime Aether/Gnosis; solo ingles |
| LoyalAI/loyal-6gb | 26,90B | 262.144 declarados | GGUF (original) | Apache 2.0 | Modelo base upstream; mismo modelo sin reempaquetar |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo en el que se basa Loyal, segun la model card |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion factual: en una comparacion de resumen, Loyal invirtio un cambio reportado en el trafico, por lo que conviene verificar resumenes factuales.
- El prefill es lento con prompts largos: usa lotes pequenos y parte del calculo en CPU.
- El contexto de 262.144 tokens es declarado; el limite real de servicio depende de la configuracion y de la memoria disponible.
- Formato no estandar: el archivo `.knot` no es un GGUF y solo lo consume el runtime Aether/Gnosis con soporte de `prism.hadamard` (`explicit-post`). No funciona en llama.cpp, vLLM, Ollama ni TGI.
- El tokenizer no esta incluido; hay que descargar el GGUF de LoyalAI/loyal-6gb y configurar `TOKENIZER_GGUF_PATH`.
- La ruta esperada por el qspec es `~/.edgework/models/loyal-6gb-native.knot`; si se guarda en otro sitio hay que editar el campo `knot` del qspec.
- La verificacion de admision cubre un prompt y un control negativo; la model card indica que el servicio de chat y el interruptor de pensamiento se verificaron despues y que el `evidence_boundary` del qspec registra el alcance original.
- La inferencia distribuida por capas solo se verifico en una unica maquina local; no hay evidencia publicada de despliegue multi-nodo.
- Licencia Apache 2.0 heredada del modelo base; la conversion KNOT no anade terminos. Se debe mantener la atribucion a LoyalAI y a Qwen (Alibaba Cloud) segun ATTRIBUTION.md.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin adopcion verificada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/loyal-6gb-knot
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- GGUF de origen: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/loyal-6gb.gguf
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Aether: https://github.com/forkjoin-ai/aether
- Repositorio de forkjoin-ai: https://github.com/forkjoin-ai
- Plataforma Edgework.ai: https://edgework.ai
- Perfil del autor: https://huggingface.co/forkjoin-ai
- Perfil del responsable: https://huggingface.co/buley
- Artefacto: https://huggingface.co/forkjoin-ai/loyal-6gb-knot/blob/main/loyal-6gb-native.knot
- Recibo de conversion: https://huggingface.co/forkjoin-ai/loyal-6gb-knot/blob/main/loyal-6gb-native.knot.receipt.json
- Especificacion de admision: https://huggingface.co/forkjoin-ai/loyal-6gb-knot/blob/main/loyal-6gb-native.qspec.json
- Licencia: https://huggingface.co/forkjoin-ai/loyal-6gb-knot/blob/main/LICENSE
- Atribucion: https://huggingface.co/forkjoin-ai/loyal-6gb-knot/blob/main/ATTRIBUTION.md
