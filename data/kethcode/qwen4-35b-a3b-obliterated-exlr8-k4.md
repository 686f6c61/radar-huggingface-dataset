# kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K4

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXLR8-K4 es una distribucion cuantizada del checkpoint Qwen4-35B-A3B-OBLITERATED, un modelo de mezcla de expertos (MoE) de la familia Qwen4 que ha sido modificado por el usuario OBLITERATUS y posteriormente cuantizado por kethcode para el motor de inferencia Tessera. El modelo conserva la torre de vision y el cabezal nativo de prediccion multi-token (MTP), lo que lo situa en la categoria image-text-to-text con capacidad de procesar entradas multimodales.

La particularidad de esta build es el uso del esquema de cuantizacion EXLR8 en modo `mul1` de 4 bits sobre las matrices de bajada (down-projection) de los expertos enrutados de las 40 capas MoE. La build K4 prioriza la fidelidad de los pesos frente a la K3 del mismo autor, a costa de 4,03 GB adicionales en disco, alcanzando 65,55 GB totales. El repositorio incluye pesos densos, tabla de embeddings por capa, tokenizer y cabezal MTP.

El modelo esta pensado para ejecutarse con Tessera v0.6.4, un runtime propietario de kindlingai que carga la tabla de embeddings de 40,96 GB desde memoria host. La licencia es Apache 2.0, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabezal MTP |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 2.048 tokens en la configuracion de ejemplo del autor (el maximo nativo no se especifica) |
| Tipos de cuantizacion | EXLR8 `mul1` de 4 bits en expertos enrutados; KV cache fp8; head dtype int4_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Tessera (no safetensors ni GGUF); incluye SHA256SUMS |
| Tamano en disco | 65,55 GB (shards de expertos enrutados: 16,11 GB; tabla de embeddings: 40,96 GB) |
| Capas MoE | 40 |
| Matrices recodificadas | 6.144 matrices down-projection en capas 12-35 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B. Incorpora una torre de vision para entradas image-text-to-text y un cabezal nativo de prediccion multi-token (MTP) procedente del checkpoint Qwen original en la revision `849378c8`, que puede habilitar decodificacion especulativa o generacion acelerada. La build K4 no reentrena ni ajusta el modelo: es una conversion de pesos.

El proceso de cuantizacion reutiliza la codificacion EXLR8 de Kindling alli donde los tensores de expertos del checkpoint OBLITERATUS coinciden byte a byte con los de Qwen. Las 6.144 matrices de down-projection que difieren (capas 12 a 35) se recodificaron explicitamente. El repositorio incluye ficheros de procedencia (`expert-provenance.json` y `dense-provenance.json`) con revisiones de origen y hashes de pesos, lo que permite auditar la trazabilidad de la conversion. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4 (sin datos especificos de benchmarks en la informacion disponible).
- Prediccion multi-token nativa mediante el cabezal MTP, que puede acelerar la decodificacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado en el repositorio).

## Casos de uso

- Procesamiento de documentos con imagen y texto: el modelo puede recibir capturas, formularios escaneados o diagramas junto a instrucciones textuales y devolver descripciones o extracciones estructuradas, aprovechando la torre de vision incluida en el checkpoint.
- Asistencia conversacional local con contexto moderado: con la configuracion de 2.048 tokens del ejemplo del autor, es adecuado para chatbots de soporte con turnos cortos desplegados en una unica GPU de 24 GiB.
- Prototipado de pipelines multimodales en investigación: al ser una build cuantizada ejecutable en una RTX 3090, permite experimentar con un MoE de 35B sin acceso a clusters multi-GPU.
- Evaluacion de tecnicas de cuantizacion: los ficheros de procedencia y los hashes permiten comparar la K4 con la K3 del mismo autor y medir el impacto de 4,03 GB adicionales de pesos en la calidad de salida.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo base Qwen4 tiene capacidades de codigo, y esta build las hace ejecutables en hardware consumer, aunque con contexto reducido.
- Servicio de inferencia single-slot para demos y pruebas internas: el comando `tesserax serve` del autor levanta un servidor local con un slot, adecuado para validacion funcional antes de escalar a una build de mayor contexto.
- Investigacion sobre decodificacion especulativa: el cabezal MTP nativo permite estudiar tecnicas de prediccion multi-token en un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el checkpoint BF16 original.

## Requisitos de hardware

- VRAM estimada: el autor valida la ejecucion en una RTX 3090 de 24 GiB, aunque la tabla de embeddings de 40,96 GB se carga desde memoria host, por lo que se requiere RAM del sistema suficiente (no especificada) ademas de la VRAM.
- GPU recomendadas: RTX 3090 (validada por el autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, al menos en RTX 3090 con 24 GiB, con la configuracion de contexto 2.048 y un slot.
- Opciones de despliegue: exclusivamente Tessera v0.6.4 (build Linux x64 con CUDA toolkit en el library path). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni tiempos de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXLR8-K4 | 35B | 3B | 2.048 (ejemplo) | Tessera | Apache 2.0 | Tessera |
| Qwen4-35B-A3B-OBLITERATED-EXLR8-K3 | 35B | 3B | no disponible | Tessera | Apache 2.0 | Tessera |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) | 35B | 3B | no disponible | safetensors (presumible) | Apache 2.0 | generico |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | safetensors (presumible) | Apache 2.0 | generico |

La K4 se diferencia de la K3 en que preserva mas fidelidad de pesos (4,03 GB adicionales) a cambio de mayor ocupacion en disco. Frente al checkpoint BF16, la K4 reduce el tamano de los expertos enrutados a 16,11 GB, pero mantiene la tabla de embeddings sin cuantizar en 40,96 GB.

## Limitaciones y advertencias

- El contexto de ejemplo es de solo 2.048 tokens; el maximo nativo del modelo base no se documenta, y usarlo mas alla de lo validado puede degradar la calidad o fallar.
- El formato de pesos es propietario de Tessera: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en infraestructura existente.
- Requiere el runtime Tessera v0.6.4 y la build Linux x64; no se documenta soporte para Windows, macOS ni ARM.
- La tabla de embeddings de 40,96 GB se carga desde memoria host, por lo que el requisito real de RAM del sistema puede ser elevado y no esta cuantificado.
- El modelo base ha sido modificado por OBLITERATUS (nombre que sugiere ablacion o alteracion de pesos); no se documenta que cambios concretos introduce ni como afectan a la calidad o la seguridad.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser una build cuantizada de un checkpoint modificado, no hay garantias de comportamiento alineado.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Tessera puede imponer condiciones adicionales no cubiertas por la licencia de los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K4
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/tree/e933657bd3d583d63f6f45333f68a47b7f87408f
- Build K3 del mismo autor: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3
- Codificacion EXLR8 de Kindling: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4/tree/d2044afcbeef86845bff3f71db37b92fb93feeb2
- Checkpoint Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime Tessera v0.6.4: https://github.com/kindlingai/tessera/releases/tag/v0.6.4
