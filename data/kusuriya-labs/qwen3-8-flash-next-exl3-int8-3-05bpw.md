# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw es una cuantizacion del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario kusuriya-labs sobre el modelo base de Qwen. No se trata de un modelo nuevo ni de un ajuste fino, sino de una conversion de pesos orientada a inferencia de bajo coste en GPUs AMD: emplea el formato EXL3 de ExLlamaV3 con un codebook modificado que fuerza cada peso decodificado a una rejilla INT8 fija, lo que permite alimentar directamente instrucciones `iu8` de dot-product y WMMA.

El checkpoint ocupa unos 80 GB en total (92,5 GB de repositorio), de los cuales 32,6 GB corresponden a la tabla de embeddings n-gram (PLE) que se distribuye en formato EXL3 estandar, no INT8. El modelo base tiene 26.187.931.136 parametros (unos 26,2 mil millones) y pipeline `image-text-to-text`, por lo que conserva vision y generacion de texto. La cuantizacion a 3,05 bits por peso (bpw) en las lineales del modelo de lenguaje, incluidos los expertos enrutados, reduce drasticamente los requisitos de memoria frente a BF16.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantizacion no estandar que **no es cargable por ExLlamaV3 upstream ni por vLLM/Transformers**; por otro, exige un runtime especifico (shelf) y una tabla PLE companion para funcionar. Es, por tanto, un artefacto para entornos ROCm/RDNA4 muy concretos, no un checkpoint de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (expertos enrutados) y MTP; detalles completos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 26.187.931.136 (26,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark usa entradas de hasta 8.192 tokens, pero no se declara el maximo) |
| Tipos de cuantizacion | EXL3-INT8 3,05 bpw en lineales del LM (incluidos expertos enrutados); LM head a 5 bits; vision 5 bits; MTP 3 bits; embeddings `Int8W32` (grupo 32, escalas FP16); tabla n-gram PLE en EXL3 estandar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (EXL3-INT8, no compatible con Transformers, vLLM ni ExLlamaV3 upstream) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer multimodal con mezcla de expertos (MoE) y modulo MTP (multi-token prediction), segun se deduce de la model card de la cuantizacion (menciona "routed experts", "Vision / MTP" y "hyper-connection and recurrent controls"). No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimension oculta, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. Esa informacion corresponderia a la model card original del modelo base, que aqui solo se conserva como referencia en `SOURCE_MODEL_CARD.md` y no se ha facilitado.

La innovacion tecnica de esta publicacion es el propio esquema de cuantizacion: EXL3-INT8 parte del formato trellis EXL3 de ExLlamaV3, pero cambia el codebook para que cada peso decodificado caiga en una rejilla INT8 fija. El estado del trellis se multiplica por la constante de 24 bits `0xDCD12D` (una instruccion `v_mul_u32_u24`), se suman los cuatro bytes del producto y se aplica `q = (B - 509) >> 2`; el valor real es `q * 4 * 887 * 2^-17`. El multiplicador se guarda en el tensor `.mul1` de cada lineal con valor `0x00DCD12D` (frente al `0x83DCD12D` estandar) y `quantization_config.json` declara `"codebook": "exl3-int8"`. La calibracion uso 250 secuencias de 2.048 tokens. Al ser el codebook parte de la cuantizacion, **no es convertible desde un checkpoint EXL3 estandar**: hay que recuantizar con este esquema.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`): el modelo base es multimodal y la cuantizacion conserva vision a 5 bits.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next; no se detallan en la informacion proporcionada.
- Prediccion multi-token (MTP) integrada, cuantizada a 3 bits, que puede usarse para decodificacion especulativa.
- Decodificacion especulativa con drafter separado: la model card reporta el uso de un drafter DFlash2 EXL3-INT8 4 bpw con siete drafts, elevando el decode de 36,64 a 87,56 tok/s.
- Embeddings n-gram (PLE) para lookup de secuencias frecuentes, con tabla companion Ngram4.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Despliegue de inferencia multimodal en GPUs AMD RDNA4: el checkpoint esta pensado para el runtime shelf con soporte de expertos MoE EXL3-INT8 agrupados; encaja en estaciones con dos R9700 y permite servir texto e imagen sin convertir a BF16.
- Servicio de chat con contexto medio en hardware de gama profesional: con prefill medido de 1.516 tok/s y decode de 36,64 tok/s en 2x R9700, es viable para asistentes conversacionales con entradas de hasta 2.048 tokens.
- Generacion acelerada con decodificacion especulativa: usando el drafter DFlash2 y siete drafts se alcanzan 87,56 tok/s de decode, adecuado para aplicaciones interactivas donde la latencia por token es critica.
- Investigacion en tecnicas de cuantizacion: el formato EXL3-INT8 y sus metricas de divergencia KL (0,1530 macro KLD, 86,88% de acuerdo top-1) sirven como caso de estudio para comparar codebooks INT8 frente a trellis estandar.
- Evaluacion de calidad post-cuantizacion en dominios concretos: la model card identifica un outlier claro (`wiki2_r7`, KLD 0,601 frente a 0,158) que puede usarse para estudiar el impacto del grid INT8 en textos especificos antes de produccion.
- Prototipado de pipelines image-text-to-text en ROCm: al conservar vision a 5 bits y el modulo MTP, permite probar flujos de captioning o VQA en entornos AMD sin acceso a GPUs NVIDIA.
- Benchmarking de runtimes alternativos: util para validar shelf frente a ExLlamaV3 parcheado, ya que el formato no funciona en el upstream y obliga a comparar implementaciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Macro KLD vs BF16 | 0,1530 | 21 casos, 32.359 posiciones, chunk 256, teacher forced |
| Acuerdo top-1 | 86,88% | Mismo harness |
| KLD EXL3 estandar 3,05 bpw (referencia) | 0,1314 / 89,99% | Cuantizacion separada, mismo harness |
| Outlier `wiki2_r7` | KLD 0,601 (frente a 0,158) | Causa no analizada |
| Prefill (2x V620, FP16 path) | 258 / 412 / 389 tok/s | 512 / 2.048 / 8.192 tokens |
| Decode (2x V620, FP16 path) | 25 tok/s | Identico al formato estandar |
| Prefill (2x R9700, EP=2, TP=1) | 1.516 tok/s (mediana) | Revision `882b2078`, KV `octave:c5v5`, entrada 2.048 tokens |
| Decode greedy (2x R9700) | 36,64 tok/s | 128 tokens nuevos, mediana de tres ejecuciones |
| Decode con drafter DFlash2 (7 drafts) | 87,56 tok/s (rango 84,21-90,05) | Drafter EXL3-INT8 4 bpw separado |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ronda los 80 GB, de los cuales 32,6 GB son la tabla n-gram PLE; esta tabla puede residir en RAM de host (asi se hizo en las pruebas con V620), lo que reduce la VRAM necesaria a aproximadamente 47-50 GB para los pesos del modelo.
- GPUs probadas: 2x AMD V620 (gfx1030) con split por capas y tabla n-gram en RAM de host; 2x AMD R9700 con EP=2, TP=1 y sin offload de expertos a host.
- Compatibilidad consumer: no cabe en GPUs de consumo convencionales; requiere GPUs profesionales AMD con soporte ROCm. No se documenta soporte en NVIDIA.
- Runtime: exclusivamente shelf (repositorio kusuriya-labs/shelf, commit `1fb31fd9` o posterior), con soporte de expertos MoE EXL3-INT8 en RDNA4 (PR #14). No es cargable por ExLlamaV3 upstream, vLLM, TGI ni llama.cpp.
- Dependencia obligatoria: tabla PLE companion `Qwen3.8-Flash-Next-PLE-Ngram4` (`ngram_manifest.json` + `table_*.safetensors`) en el directorio del modelo; el manifest tiene prioridad sobre la tabla EXL3 incluida.
- Latencia y throughput: ver tabla de benchmarks (prefill 1.516 tok/s, decode 36,64 tok/s en 2x R9700; 25 tok/s en 2x V620).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw (este) | 26,2 B | no disponible | EXL3-INT8 3,05 bpw | Qwen Community 1.0 | Hugging Face, runtime shelf |
| Qwen3.8-Flash-Next (base) | 26,2 B | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |
| EXL3 estandar 3,05 bpw del mismo modelo | 26,2 B | no disponible | EXL3 trellis 3,05 bpw | Qwen Community 1.0 | Referenciado en la model card, sin enlace directo |
| Drafter DFlash2 EXL3-INT8 4 bpw | no disponible | no disponible | EXL3-INT8 4 bpw | Qwen Community 1.0 | Hugging Face (kusuriya-labs) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Los unicos puntos de referencia son el modelo base y la cuantizacion EXL3 estandar del mismo modelo, que obtiene mejor KLD (0,1314 frente a 0,1530) pero no aprovecha las instrucciones INT8.

## Limitaciones y advertencias

- **Incompatibilidad de runtime**: el modelo no funciona en ExLlamaV3 upstream ni en vLLM/Transformers; cargarlo con el multiplicador estandar produce salida basura. Solo shelf (o un ExLlamaV3 parcheado con `0xDCD12D`) lo ejecuta correctamente.
- **Dependencia de tabla PLE externa**: sin la tabla Ngram4 companion, shelf no puede leer la tabla n-gram incluida; el modelo queda inoperativo en ese runtime.
- **Perdida de calidad medible**: macro KLD de 0,1530 y acuerdo top-1 del 86,88%, peor que la cuantizacion EXL3 estandar (0,1314 / 89,99%). La diferencia mezcla efecto del codebook y ruido de cuantizacion entre ejecuciones.
- **Outlier documentado**: el texto `wiki2_r7` presenta KLD 0,601 frente a 0,158, con causa no analizada; riesgo de degradacion en dominios concretos.
- **Licencia**: Qwen Community License 1.0, con posibles restricciones para uso comercial; revisar `LICENSE` antes de desplegar en produccion.
- **Idiomas no declarados**: no se especifica cobertura multilingue; asumir comportamiento del modelo base sin garantias.
- **Contexto maximo no declarado**: los benchmarks llegan a 8.192 tokens, pero no se confirma la ventana real del modelo.
- **Alucinacion y sesgos**: no hay evaluacion especifica en la informacion proporcionada; aplican los riesgos del modelo base.
- **Benchmark historico**: la medicion en 2x R9700 precede a las correcciones de carga PLE y orden de filas, y no identifica la tabla PLE usada; los IDs generados podian variar entre ejecuciones.
- **Hardware restringido**: sin soporte documentado en NVIDIA ni en GPUs de consumo; el ecosistema es AMD ROCm/RDNA4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla PLE companion Ngram4: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Commit principal de shelf: https://github.com/kusuriya-labs/shelf/commit/1fb31fd963cc4c71210aa0c9c461679af150be71
- PR de soporte MoE EXL3-INT8 en RDNA4: https://github.com/kusuriya-labs/shelf/pull/14
- Guia multi-GPU de shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/user/multi-gpu.md
- Benchmark de shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/current.md
- ExLlamaV3 (formato EXL3 original): https://github.com/turboderp-org/exllamav3
