# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el usuario hletrd y orientada especificamente a las NPU Tensix de Tenstorrent. El trabajo aplica block floating point (BFP) en dos variantes: bfloat4_b para las capas MLP y bfloat8_b para las capas de atencion, manteniendo el resto de tensores en bf16. El resultado es un checkpoint de aproximadamente 6,26 GB empaquetado que reduce de forma agresiva el peso en memoria respecto al modelo original en bf16.

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only de 7.615.616.512 parametros (segun los safetensors del repo), con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN, entrenado por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta version cuantizada hereda las capacidades del original (generacion de texto, razonamiento, codigo, matematicas y soporte multilingue) pero su proposito principal no es el despliegue generalista, sino servir como pesos listos para cargar en hardware Tenstorrent mediante tt-metal, ttnn y tt-forge.

La relevancia de esta ficha radica en que documenta un caso poco comun de cuantizacion hardware-specific: el autor reporta una divergencia media de KL frente a bf16 de 0,0470 para la variante BFP4 y de 0,00158 para BFP8, calculada sobre 16.104 posiciones de texto en ingles y coreano. Esos numeros permiten evaluar el coste de calidad de la cuantizacion de forma objetiva, algo que no suele acompanar a la mayoria de checkpoints cuantizados publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; ampliable a 131.072 con YaRN (segun Qwen2.5) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles declarado en la model card; el modelo base Qwen2.5 soporta multiples idiomas (chino, espanol, frances, aleman, arabe, coreano, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, index.json), carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas, RoPE y normalizacion RMSNorm, preentrenado por el equipo Qwen sobre un corpus multilingue de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimizacion de preferencias). No se dispone en la informacion proporcionada del desglose exacto del dataset ni del numero de tokens de entrenamiento del modelo base.

La innovacion de esta publicacion no esta en el entrenamiento, sino en la cuantizacion. El autor aplica block floating point, un esquema en el que bloques de valores comparten un exponente comun y cada elemento se almacena con una mantisa reducida (4 u 8 bits). En la variante BFP4, las matrices de las capas MLP se guardan en bfloat4_b y las de atencion en bfloat8_b, dejando el resto en bf16; en BFP8, atencion y MLP van en bfloat8_b. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el formato de tile de Tensix y verificar la ida y vuelta de valores contra torch, ademas de ficheros `quant4.json` que describen el formato por capa. La ejecucion en hardware Tensix requiere tt-metal v0.81.1, el plugin pjrt-plugin-tt 1.4.0 y el flag `--use_hf_rope` en tt-transformers.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y resolucion de problemas de nivel medio, heredado del ajuste de instrucciones de Qwen2.5.
- Generacion de codigo en multiples lenguajes y comprension de repositorios, segun las capacidades del modelo base.
- Matematicas y calculo paso a paso, incluyendo problemas tipo GSM8K en el modelo original.
- Soporte de tool calling y function calling estructurado (capacidad del Qwen2.5-7B-Instruct original).
- Capacidades multilingues amplias en el modelo base (mas de 29 idiomas), aunque la model card solo declara ingles para esta version.
- Generacion con plantilla de chat y tokens especiales de Qwen, preservados en la tokenizacion.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue en NPU Tenstorrent: el caso de uso principal. Cargar la carpeta bfp4/ o bfp8/ en una tarjeta Tensix mediante tt-metal y tt-forge permite ejecutar inferencia de un modelo de 7B con un peso empaquetado de 6,26 GB (BFP4) o 9,11 GB (BFP8), liberando VRAM y aprovechando la memoria DRAM del acelerador.
- Servicio de chat con contexto largo: con 32.768 tokens nativos, el modelo puede gestionar conversaciones multi-turno extensas, resumen de documentos largos o analisis de contratos sin truncar el historial.
- Generacion de codigo asistida: integrable en pipelines de CI/CD o en asistentes de IDE que necesiten un modelo local de 7B con soporte de tool calling para consultar APIs o ejecutar comandos.
- Prototipado de cuantizacion en hardware emergente: util para investigadores que quieran medir el impacto de BFP4 frente a BFP8 en tareas downstream, ya que el autor publica la divergencia KL de referencia y scripts de verificacion.
- Educacion e investigacion: al ser Apache 2.0, se puede usar en laboratorios academicos para experimentos de eficiencia energetica en NPU sin coste de licencia.
- Atencion al cliente automatizada en ingles: el modelo base maneja conversaciones multi-turno y el checkpoint conserva la plantilla de chat, aunque la calidad en otros idiomas no esta garantizada por la model card.
- Evaluacion comparativa de formatos: usar las dos carpetas del repo para contrastar la perdida de calidad (KL 0,0470 vs 0,00158) en un mismo conjunto de prompts y decidir el compromiso tamano/calidad adecuado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada. El unico dato de calidad reportado es la divergencia KL media frente a bf16:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 6,262 | 0,0470 |
| BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 9,114 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM estimada: el peso empaquetado es de 6,26 GB en BFP4 y 9,11 GB en BFP8; a ello hay que sumar activaciones y cache KV, por lo que en GPU convencional se recomienda al menos 12-16 GB para BFP4 y 16-24 GB para BFP8.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 para inferencia en GPU; en el caso de Tensix, las tarjetas Wormhole o Grayskull de Tenstorrent con tt-metal v0.81.1.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) para BFP4 con margen ajustado, y en RTX 4070 Ti Super o superiores para BFP8.
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype="bfloat16"` (segun la model card), tt-forge con `torch.compile(backend="tt")` sobre Tensix, y scripts propios `pack_tensix.py` y `verify_grid.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-BFP4-MLP (este) | 7,6 B | 32.768 (131.072 con YaRN) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 190 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 (131.072 con YaRN) | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,6 B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, ecosistema llama.cpp |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 Community License | Hugging Face, muy extendido |

La comparativa con Llama-3.1-8B-Instruct es relevante por tamano y contexto, pero la licencia de Llama no es Apache 2.0. Frente a las cuantizaciones GGUF de Qwen2.5-7B-Instruct, este checkpoint se diferencia en que el formato BFP esta disenado para Tensix y no para llama.cpp, por lo que no es intercambiable con el ecosistema GGUF.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0470 frente a bf16, ordenes de magnitud superior a la de BFP8 (0,00158); puede degradar tareas de razonamiento fino o generacion de codigo largo.
- La model card solo declara ingles como idioma; aunque el modelo base es multilingue, no hay garantia de calidad en espanol u otros idiomas para esta version cuantizada.
- El checkpoint esta pensado para hardware Tensix; en GPU funciona via transformers pero sin las optimizaciones de tt-metal, por lo que el rendimiento puede no ser representativo.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un fichero NOTICE con los cambios; conviene revisarlo antes de redistribuir.
- Solo 190 descargas y 0 likes en el momento de la ficha: ecosistema pequeno, poca validacion comunitaria independiente.
- No se documentan resultados de benchmarks estandar, por lo que la evaluacion de calidad depende del dato de KL del autor.
- El repo pesa 28,3 GB porque incluye ambas carpetas y posibles artefactos; descargar solo la variante necesaria con `--include "bfp4/*"` o `--include "bfp8/*"`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
- Fichero de benchmarks del autor: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP/blob/main/BENCHMARKS.md
