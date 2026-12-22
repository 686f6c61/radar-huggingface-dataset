# hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF

## Resumen

Qwen4-35B-A3B-miFP4v2-GGUF es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen y publicado en formato FP8. Esta version concreta la produce el usuario hugo74130 y emplea miFP4 v2, un formato de cuantizacion personalizado disenado especificamente para la GPU AMD Instinct MI50, que carece de hardware FP8/FP4 y depende de productos escalares int8 para acelerar la inferencia.

El modelo base declara 56.376.690.561 parametros totales en los metadatos del Hub y una arquitectura MoE con 35B de parametros nominales y 3B activos por token (segun la nomenclatura A3B). El repositorio ocupa 41,2 GB, de los cuales 19,5 GB corresponden a una tabla de n-gramas que permanece en RAM del sistema; los pesos de los expertos enrutados se almacenan en miFP4 v2 (4,25 bits por peso) con correccion de error GPTQ, mientras que atencion, experto compartido, embeddings y capa de salida usan mayoritariamente Q8_0.

Su relevancia practica es acotada pero concreta: ofrece una via para ejecutar un modelo MoE de gran tamano en GPUs MI50 de 32 GB con 54-65 tokens por segundo, algo que el ecosistema llama.cpp estandar no permite porque el formato miFP4 v2 no esta integrado y requiere aplicar tres parches al codigo fuente. No es un modelo nuevo ni un fine-tune, sino una cuantizacion comunitaria no afiliada a Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capa MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.561 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | miFP4 v2 (4,25 bits por peso en expertos enrutados, con imatrix y GPTQ), Q8_0 en atencion, experto compartido, embeddings y salida, F32 en router y normas, FP8 en tabla de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante miFP4 v2 propietaria, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de Qwen con 56.376 millones de parametros totales y 3B activos por token. Esta cuantizacion se genero directamente desde la version oficial FP8 (Qwen/Qwen4-35B-A3B-FP8), sin pasar por un intermedio de 16 bits, y se convirtio a GGUF. El proceso de cuantizacion aplico una matriz de importancia (imatrix) calibrada sobre datos de chat, codigo y llamadas a herramientas, y anadio correccion de error GPTQ sobre los expertos enrutados. No se elimino ningun experto.

El formato miFP4 v2 organiza los pesos en bloques de 32 pesos a 4 bits sobre la rejilla no lineal IQ4_NL, con un byte de escala por bloque (signo y exponente log2 en pasos de 1/4) y ocho bloques empaquetados en un superbloque de 136 bytes para 256 pesos, de modo que las lecturas quedan alineadas. Los pesos se decodifican a int8 mediante tabla de consulta para aprovechar el producto escalar int8 rapido de la MI50. La torre de vision se excluyo: el modelo es solo texto. Se incluye la capa MTP (multi-token prediction) para decodificacion especulativa. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo, inferidos del calibrado de la imatrix sobre chat, codigo y llamadas a herramientas.
- Soporte de llamadas a herramientas (tool calling), indicado por la calibracion sobre tool calls y por el uso de `--jinja` en el servidor de ejemplo.
- Decodificacion especulativa mediante la capa MTP incluida, con hasta 1 token borrador en la configuracion documentada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Vision: no incluida, el modelo es solo texto.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Inferencia local en AMD Instinct MI50: el caso de uso principal del formato. Permite ejecutar un MoE de 56B parametros totales en una MI50 de 32 GB con 54 tokens/s sin decodificacion especulativa y 65 tokens/s con MTP y un token borrador, gracias a que los expertos se decodifican a int8 y aprovechan el producto escalar int8 de la GPU.
- Servidor de chat en produccion con llama-server: el repositorio incluye instrucciones concretas para compilar llama.cpp en el commit 80d05b1e6 con los parches y lanzar `llama-server` con `-ngl 999 -c 8192 -np 1 --jinja`, lo que permite un endpoint compatible con la API de chat y con soporte de plantillas Jinja para tool calling.
- Despliegue hibrido GPU+CPU en GPUs de gama media: con `--n-cpu-moe 99` los expertos se mantienen en RAM y se reduce el numero hasta llenar la VRAM. El autor reporta 59 tokens/s en una RTX 5070 de 12 GB con un EPYC 7302, lo que hace viable el modelo en equipos consumer con CPU potente.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KLD frente a los pesos FP8 (0,0405 de KLD medio y 93,5% de mismo token top), utiles para decidir entre miFP4 v2 con GPTQ, miFP4 v2 sin GPTQ, NVFP4 o Q3 en funcion del presupuesto de VRAM.
- Investigacion sobre formatos de cuantizacion no estandar: los parches `0002-mifp4-type.patch`, `0003-mifp4v2-aligned.patch` y `0009-mifp4v2-cpu-avx2.patch` sirven como referencia reproducible para implementar tipos de bloque personalizados en ggml.
- Prototipado de decodificacion especulativa con MTP: la capa MTP incluida permite medir el impacto de la decodificacion especulativa en un MoE cuantizado a 4 bits, con un incremento reportado de 54 a 65 tokens/s en MI50.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks de tareas. Los unicos datos publicados son de fidelidad de cuantizacion (KLD frente a FP8 sobre 8 fragmentos de 2.048 tokens no usados en calibracion) y de velocidad:

| Cuantizacion | Tamano | KLD medio | KLD 99% | Mismo token top |
|---|---:|---:|---:|---:|
| miFP4 v2 + GPTQ (este repo) | 41,2 GB | 0,0405 | 0,503 | 93,5% |
| miFP4 v2 sin GPTQ | 41,2 GB | 0,0454 | 0,604 | 92,7% |
| NVFP4 (build del autor) | 42,2 GB | 0,0775 | 1,003 | 90,1% |
| Q3 (build del autor) | 37,2 GB | 0,1077 | 1,251 | 88,7% |

| Hardware | Configuracion | Velocidad |
|---|---|---:|
| 1x MI50 32 GB | sin decodificacion especulativa | 54 t/s |
| 1x MI50 32 GB | MTP, 1 token borrador | 65 t/s |
| RTX 5070 12 GB + EPYC 7302 | algunos expertos en CPU | 59 t/s |

El autor advierte que el conjunto de prueba es pequeno y que las cifras de MI50 provienen de ejecuciones unicas.

## Requisitos de hardware

- VRAM estimada: en una GPU de 32 GB cabe todo excepto la tabla de n-gramas (19,5 GB que residen en RAM del sistema); el resto de pesos ocupa aproximadamente 21,7 GB. En GPUs menores, los expertos pueden residir en RAM con `--n-cpu-moe`.
- GPU recomendadas: AMD Instinct MI50 de 32 GB (objetivo del formato, backend HIP con `-DGPU_TARGETS=gfx906`), NVIDIA con backend CUDA (el autor reporta RTX 5070 de 12 GB combinada con CPU).
- Cabe en GPU consumer: si, en configuracion hibrida GPU+CPU; en una RTX 5070 de 12 GB con EPYC 7302 se obtienen 59 tokens/s dejando parte de los expertos en RAM.
- Opciones de despliegue: exclusivamente llama.cpp compilado en el commit 80d05b1e6 con los parches del repositorio y `llama-server`. Solo estan parcheados los backends CUDA, HIP y CPU; Vulkan, Metal y SYCL no estan soportados. vLLM, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: 54 tokens/s sin especulacion y 65 tokens/s con MTP (1 token borrador) en MI50; 59 tokens/s en RTX 5070 con expertos parciales en CPU. No se reportan metricas de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-miFP4v2-GGUF | 56,4B totales, 3B activos | no disponible | KLD 0,0405 frente a FP8; 54-65 t/s en MI50 | Apache 2.0 | GGUF miFP4 v2, requiere parches; 39 descargas |
| Qwen4-35B-A3B-FP8 (base) | 56,4B totales, 3B activos | no disponible | Referencia de calidad | Apache 2.0 | FP8 oficial, no ejecutable en MI50 sin hardware FP8 |
| miFP4 v2 sin GPTQ (mismo autor) | 56,4B totales, 3B activos | no disponible | KLD 0,0454; 92,7% mismo token top | Apache 2.0 | GGUF miFP4 v2, 41,2 GB |
| NVFP4 (build del autor) | 56,4B totales, 3B activos | no disponible | KLD 0,0775; 90,1% mismo token top | Apache 2.0 | 42,2 GB, orientado a hardware NVIDIA FP4 |
| Q3 (build del autor) | 56,4B totales, 3B activos | no disponible | KLD 0,1077; 88,7% mismo token top | Apache 2.0 | 37,2 GB, menor huella de VRAM |

## Limitaciones y advertencias

- No carga en llama.cpp estandar ni en aplicaciones construidas sobre el: requiere compilar el commit 80d05b1e6 con los parches `0002-mifp4-type.patch` y `0003-mifp4v2-aligned.patch` (el tercero, `0009-mifp4v2-cpu-avx2.patch`, es opcional para acelerar expertos en CPU AVX2).
- Solo estan soportados los backends CUDA, HIP y CPU; Vulkan, Metal y SYCL no funcionan.
- La tabla de n-gramas de 19,5 GB permanece en RAM del sistema, por lo que se necesita memoria del host ademas de la VRAM.
- Sin torre de vision: no procesa imagenes.
- Sin datos de benchmarks de tareas: la calidad solo esta medida con KLD sobre 8 fragmentos de 2.048 tokens, un conjunto pequeno y sin evaluacion de tareas downstream.
- Las cifras de velocidad en MI50 provienen de ejecuciones unicas, no de medias repetidas.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, la misma que el modelo original, con fichero LICENSE y sumas de comprobacion en `Custom-MIFP4V2-GPTQ/SHA256SUMS`.
- Es una cuantizacion comunitaria no afiliada ni respaldada por Qwen; el modelo tiene 39 descargas y 0 likes, por lo que la validacion de la comunidad es practicamente nula.
- El calibrado de la imatrix se hizo sobre chat, codigo y llamadas a herramientas, de modo que el comportamiento en otros dominios puede degradarse mas que en esos tres.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- llama.cpp (commit 80d05b1e6): https://github.com/ggml-org/llama.cpp
