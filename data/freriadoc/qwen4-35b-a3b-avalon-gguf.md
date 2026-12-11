# freriadoc/Qwen4-35B-A3B-Avalon-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario freriadoc. No se trata de un modelo nuevo, sino de un empaquetado de pesos especificamente disenado para Avalon, un fork de llama.cpp orientado a ejecutar modelos MoE grandes en una unica GPU de 20 GB, manteniendo los expertos en RAM del sistema y una cache de expertos en VRAM. El modelo base es un transformer MoE con 43.815.957.632 parametros totales, 256 expertos enrutados (8 activos) mas un experto compartido por capa, y 40 capas.

La relevancia de esta publicacion reside en dos aspectos. Primero, demuestra que es viable servir un MoE de ~44B con contexto nativo de 1M tokens (medido aqui a 256k) en hardware de consumo, combinando cuantizacion agresiva de expertos (IQ4_K/IQ5_K/IQ6_K) con decodificacion especulativa mediante una cabeza MTP. Segundo, introduce un formato de pesos propietario de Avalon que no carga en llama.cpp ni en ik_llama.cpp estandar, lo que limita su portabilidad.

La ficha cubre las especificaciones del empaquetado, la receta de cuantizacion, los datos de calidad y velocidad publicados por el autor, y las advertencias practicas para su uso en produccion. Se distingue claramente entre las capacidades del modelo base Qwen4-35B-A3B (que no se documentan en la informacion disponible) y las caracteristicas del empaquetado GGUF concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), pesos en formato GGUF para Avalon |
| Parametros totales | 43.815.957.632 (~43,8B) |
| Parametros activos | 8 expertos enrutados de 256 + 1 compartido por capa (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | 1M nativo en el modelo base; medido a 256k en esta publicacion (configuracion `-c 262144`) |
| Tipos de cuantizacion | Expertos enrutados IQ4_K / IQ5_K / IQ6_K (formatos de Avalon); parte densa Q8_0; hyper-connections BF16; norms F32; tabla PLE Q5_1; cabeza MTP Q8_0 |
| Idiomas soportados | No disponibles en la informacion proporcionada; el paquete incluye vocabularios de draft por idioma (en-fr, cjk, latin, cyrillic, arabic) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-parte, 3 ficheros) con layout de expertos empaquetado propio de Avalon |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 40 capas, 256 expertos enrutados por capa (8 activos por token) y un experto compartido adicional por capa. Una caracteristica distintiva es la tabla de embeddings n-gram por capa (PLE, per-layer n-gram embedding) con 20.500 millones de valores, que en este empaquetado se cuantiza a Q5_1 (15,4 GB) y se lee desde RAM fila a fila. El contexto nativo del modelo base es de 1M tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. La innovacion tecnica documentada en esta publicacion es el empaquetado: los expertos enrutados se almacenan contiguos por capa (up | gate | down) para que el llenado de la cache de expertos en GPU sea una copia por experto, y se incorpora una cabeza MTP (multi-token prediction) de ggml-org para decodificacion especulativa con 2 tokens de draft. La cabeza MTP reutiliza los embeddings del modelo principal y construye su LM head a partir de una lista de tokens por idioma (`--spec-draft-vocab`, FR-Spec), lo que reduce su tamano de 2,0 GB a 0,93 GB.

La receta de cuantizacion prioriza calidad: expertos enrutados a 5,09 bits por peso de media (20,5 GB), con IQ4_K en gate/up e IQ5_K en down para las capas 4-33 (4,83 bits), y IQ5_K en gate/up e IQ6_K en down para las capas 0-3 y 34-39 (5,88 bits). La parte densa (atencion, routers, expertos compartidos, embeddings, LM head) va en Q8_0, las hyper-connections en BF16 y las norms en F32 (3,2 GB). La tabla PLE usa la Q5_1 de Unsloth con RMSE relativo de 0,038 frente a BF16.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: el vocabulario de draft `en-fr` incluye codigo, y el paquete esta pensado para ese uso.
- Capacidades multilingues parciales: los vocabularios de draft cubren ingles, frances, chino, japones, coreano, lenguas europeas, cirilico y arabe, aunque no se detalla el soporte real del modelo base por idioma.
- Decodificacion especulativa con cabeza MTP (2 tokens de draft) para acelerar la generacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo thinking.

## Casos de uso

- Servicio de chat conversacional en una unica GPU de consumo: con 20 GB de VRAM (por ejemplo, RX 7900 XT) y 64 GB de RAM, el modelo atiende conversaciones multi-turno a 122 t/s en chat corto, manteniendo los expertos en RAM y una cache en VRAM.
- Procesamiento de documentos largos: el contexto medido de 256k permite analizar contratos, informes o bases de codigo extensas; el prefill sostenido de ~5.200 t/s a 32k y ~4.950 t/s a 250k hace viable el procesamiento por lotes de prompts grandes.
- Asistencia de codigo en local: el vocabulario de draft incluye codigo y el modelo base es un MoE de ~44B, adecuado para autocompletado y generacion en entornos sin acceso a la nube, con la salvedad de que no se documenta tool calling.
- Investigacion sobre cuantizacion de MoE: el paquete sirve como referencia reproducible para estudiar el impacto de IQ4_K/IQ5_K/IQ6_K en calidad (92,37% de acuerdo top-1, KL 0,0627 frente a BF16).
- Despliegue en hardware AMD con ROCm: el autor valida el stack en RDNA3 con ROCm 10.2, un nicho donde las alternativas de servido de MoE grandes son escasas.
- Traduccion y generacion multilingue: los vocabularios de draft por idioma (en-fr, latin, cjk, cyrillic, arabic) permiten ajustar la decodificacion especulativa al idioma de salida.
- Prototipado de agentes de contexto largo: la ventana de 256k medida permite mantener historiales de herramientas y documentos en un solo prompt, aunque la ausencia de datos sobre function calling obliga a validar esa integracion.

## Benchmarks y rendimiento

Calidad frente a BF16 (tabla PLE a Q8_0) en el conjunto `quant_quality` de Strata (5 x 1.000 tokens):

| Cuantizacion | Ficheros (pesos + PLE) | Acuerdo top-1 | Divergencia KL media |
|---|---|---|---|
| Este modelo | 23,7 + 15,4 GB | 92,37% | 0,0627 |
| Strata Balanced | 22,6 + 21,8 GB | 91,71 / 91,87% | 0,0676 / 0,0678 |
| Strata Compact | 11,5 + 21,8 GB | 79,42% | 0,342 |

Velocidad en RX 7900 XT 20 GB (RDNA3, PCIe 3.0 x16), Ryzen 7 3800XT, 64 GB DDR4-3200, ROCm 10.2, contexto 256k, draft MTP de 2 tokens, KV q8_0/q4_0, `-ub 32768`:

| Caso | Avalon generacion | Avalon prefill | Strata Compact generacion | Strata Compact prefill |
|---|---|---|---|---|
| Chat corto | 122,2 t/s | no disponible | 87,8 t/s | no disponible |
| Prompt 19k | 133,6 t/s | 5.245 t/s | 83,9 t/s | 1.100 t/s |
| Contexto 32k | 146,5 t/s | 5.232 t/s | 85,2 t/s | 1.041 t/s |
| Contexto 131k | 136,5 t/s | 5.149 t/s | 65,3 t/s | 566 t/s |
| Contexto 250k | 123,0 t/s | 4.952 t/s | 47,3 t/s | 304 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 20 GB es el minimo practico documentado (RX 7900 XT); la parte densa va en GPU y los expertos en RAM, con una cache de expertos que ocupa el resto de la VRAM.
- RAM del sistema: 64 GB DDR4-3200 en la configuracion de referencia; el paquete completo ocupa 41,0 GB en disco y la tabla PLE (15,4 GB) se lee desde RAM.
- GPU recomendadas: RX 7900 XT (validada); no se documentan pruebas en A100, H100 ni RTX 4090. El soporte esta orientado a ROCm (RDNA3, ROCm 10.2).
- Cabe en GPU de consumo de 20 GB con el esquema de Avalon; no cabe integramente en VRAM.
- Despliegue: exclusivamente Avalon (fork de llama.cpp), desde el commit `32e1250dd` (5 de diciembre de 2026). llama.cpp estandar e ik_llama.cpp rechazan estos ficheros por los tipos de cuantizacion y el layout de expertos.
- Throughput: 122-146 t/s de generacion y ~5.000 t/s de prefill en la maquina de referencia, con la cabeza MTP activada.
- La aceleracion con MTP depende de la previsibilidad del texto: 3% mas rapido en ingles y 7% en frances con los pesos del 7 de diciembre frente a los del 4 de diciembre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Avalon-GGUF (este) | ~43,8B totales, 8 activos | 256k medido (1M nativo) | 92,37% | Apache 2.0 | Solo Avalon |
| Strata Balanced (Qwen4-35B-A3B) | ~43,8B totales, 8 activos | no disponible | 91,71-91,87% | no disponible | Strata |
| Strata Compact (Qwen4-35B-A3B) | ~43,8B totales, 8 activos | no disponible | 79,42% | no disponible | Strata |
| ggml-org/Qwen4-35B-A3B-GGUF | ~43,8B totales, 8 activos | no disponible | no disponible | no disponible | llama.cpp estandar |

No se dispone de datos para comparar con otros modelos de la misma categoria distintos de los empaquetados de Qwen4-35B-A3B.

## Limitaciones y advertencias

- Los ficheros solo cargan en Avalon; llama.cpp estandar e ik_llama.cpp los rechazan. Esto ata el despliegue a un fork concreto y a un commit minimo.
- El formato de cuantizacion de expertos (IQ4_K, IQ5_K, IQ6_K con ids propios de Avalon) no es portable a otras herramientas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- El contexto medido es de 256k, aunque el modelo base declare 1M nativo; no se documenta el rendimiento a 1M.
- No se detalla el soporte real por idioma del modelo base, solo los vocabularios de draft.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos de terceros reutilizados (cabeza MTP de ggml-org, tabla PLE de Unsloth, vocabularios de Strata y drluoto).
- El rendimiento con MTP depende del texto; en dominios muy impredecibles la aceleracion puede reducirse.
- Los datos de velocidad provienen de una unica maquina (RX 7900 XT, Ryzen 7 3800XT, ROCm 10.2) y no se han replicado en otras configuraciones.
- El repositorio tiene solo 4 likes y 7.399 descargas en el momento de la consulta; es un empaquetado de nicho con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Avalon: https://github.com/freriadoc/Avalon
- Pesos GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imagen del proyecto: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/resolve/main/avalon-qwen4.jpg
- Poster de generacion: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/resolve/main/poster-1of2.jpg
- Poster de prefill y calidad: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/resolve/main/poster-2of2.jpg
