# kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXLR8-K3 es una cuantizacion de 3 bits del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La publica el usuario kethcode mediante el formato EXLR8 (encoding propietario de Kindling) y el runtime Tessera, orientado a ejecutar modelos de gran tamano en hardware de consumo. El resultado es un checkpoint autocontenido de 61,52 GB en disco que incluye pesos densos, torre de vision, tokenizer y cabeza nativa de prediccion multi-token (MTP).

El modelo resuelve un problema concreto: servir un MoE multimodal de 35B en una GPU de 24 GiB como la RTX 3090, algo inviable con el checkpoint BF16 original. Para ello se cuantizan a 3 bits los expertos enrutados de las 40 capas MoE con el esquema `mul1` de EXLR8, mientras los pesos densos y la tabla de embeddings se mantienen en el repositorio y se leen desde memoria host. Es relevante ahora porque demuestra una via practica para desplegar modelos MoE multimodales grandes en estaciones de trabajo con una sola GPU consumer, a costa de requerir un runtime especifico (Tessera) en lugar de los stacks habituales.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE), multimodal image-text-to-text, con cabeza MTP nativa |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 2.048 tokens en la configuracion de servidor documentada (el maximo nativo no se especifica) |
| Tipos de cuantizacion | EXLR8 de 3 bits (`mul1`) en expertos enrutados; KV cache en fp8; head dtype int4_g32; pesos densos y embeddings sin cuantizar en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propietario para Tessera (no safetensors ni GGUF), con manifiesto `k3`, fichero `SHA256SUMS` y metadatos de procedencia JSON |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 35B parametros totales y 3B activos, con 40 capas MoE y una torre de vision para entrada image-text-to-text. Incluye una cabeza nativa de prediccion multi-token (MTP) procedente del checkpoint Qwen original, que permite decodificacion especulativa interna. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion de esta variante es el pipeline de cuantizacion: se parte del checkpoint BF16 de OBLITERATUS en la revision `e933657b`; donde los tensores de expertos enrutados coinciden byte a byte con Qwen se reutiliza la codificacion EXLR8 de Kindling, y se codifican especificamente las 6.144 matrices de down-projection de expertos modificadas en las capas 12 a 35. Los shards de expertos enrutados ocupan 12,08 GB; el fichero mayor es la tabla de embeddings por capa de 40,96 GB bajo `ple/`, que Tessera lee desde memoria host. El repositorio incluye registros de procedencia (`expert-provenance.json`, `dense-provenance.json`) con revisiones de origen y hashes de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal image-text-to-text (torre de vision incluida en el checkpoint).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (sin evaluacion publicada en esta variante).
- Prediccion multi-token (MTP) nativa para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado para esta variante.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado local de asistentes multimodales: permite probar un MoE de 35B con vision en una unica RTX 3090 de 24 GiB, util para validar prompts y flujos antes de escalar a hardware mayor.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 3 bits en expertos enrutados frente al checkpoint BF16, con hashes de procedencia incluidos.
- Procesamiento de imagenes y texto en lote: con contexto de 2.048 tokens y un solo slot, encaja en tareas de descripcion de imagenes o extraccion de informacion de documentos cortos en local.
- Evaluacion de runtimes alternativos: caso de prueba para comparar Tessera frente a vLLM, llama.cpp o TGI en terminos de latencia y fidelidad de salida con pesos cuantizados.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en una estacion de trabajo sin llamadas externas, es adecuado para experimentos con datos que no pueden salir de la maquina.
- Docencia y formacion: permite demostrar el funcionamiento interno de un MoE con expertos cuantizados y lectura de embeddings desde host en un equipo asequible.
- Base para fine-tuning o destilacion experimental sobre pesos de 3 bits, siempre que el runtime lo soporte (no documentado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el entorno de prueba (RTX 3090 de 24 GiB, Tessera v0.6.4, Linux x64, CUDA) sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 61,52 GB en disco; los expertos enrutados suman 12,08 GB y la tabla de embeddings de 40,96 GB se lee desde memoria host, por lo que se necesita RAM del sistema suficiente ademas de VRAM. La cifra exacta de VRAM no se especifica.
- GPU valida documentada: RTX 3090 de 24 GiB con Tessera v0.6.4 en Linux x64.
- GPU recomendadas: no disponibles mas alla de la 3090; A100 y H100 no se mencionan.
- Cabe en GPU consumer: si, al menos en RTX 3090 con el runtime Tessera.
- Despliegue: exclusivamente mediante Tessera (`tesserax serve`), con manifiesto `k3`, `--max-model-len 2048`, `--slots 1`, `--kv-dtype fp8` y `--head-dtype int4_g32`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXLR8-K3 | 35B totales / 3B activos | 2.048 tokens (config. documentada) | 3 bits EXLR8 | Apache 2.0 | Tessera |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | stacks estandar |
| kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K4 | 35B totales / 3B activos | no disponible | 4 bits EXLR8 (+4,03 GB en expertos) | Apache 2.0 | Tessera |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | stacks estandar |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Tessera: los pesos no estan en safetensors ni GGUF, por lo que no se pueden cargar con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Contexto limitado a 2.048 tokens en la configuracion documentada, insuficiente para conversaciones largas o documentos extensos.
- Un solo slot de servidor en el ejemplo, lo que limita la concurrencia a una peticion simultanea.
- Riesgo de degradacion por cuantizacion a 3 bits en expertos enrutados, especialmente en las 6.144 matrices de down-projection recodificadas de las capas 12 a 35; no hay evaluacion publicada del impacto.
- La tabla de embeddings de 40,96 GB se lee desde memoria host, lo que exige RAM abundante y puede penalizar la latencia.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en esta variante.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los pesos depende de las condiciones del modelo base y de la codificacion de Kindling; conviene revisar los ficheros de procedencia antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No se documentan resultados de benchmarks que permitan verificar la fidelidad respecto al checkpoint BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/tree/e933657bd3d583d63f6f45333f68a47b7f87408f
- Codificacion EXLR8 de Kindling: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4/tree/d2044afcbeef86845bff3f71db37b92fb93feeb2
- Checkpoint original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Release K4: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K4
- Runtime Tessera v0.6.4: https://github.com/kindlingai/tessera/releases/tag/v0.6.4
