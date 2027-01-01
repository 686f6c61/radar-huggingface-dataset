# Harsha001/Clover-35B-A3B-Preview-ROCmFPX

## Resumen

Clover-35B-A3B-Preview-ROCmFPX es una cuantizacion no oficial, publicada por el usuario Harsha001, del modelo Clover-35B-A3B-Preview de DiffuSpace. Se trata de un modelo de lenguaje de difusion por bloques (block diffusion) con arquitectura de mezcla de expertos (MoE): 35 000 millones de parametros totales, aproximadamente 3 000 millones activos por token, 256 expertos con 8 activos por token y un experto compartido. Parte de Qwen3.6-35B-A3B, es solo texto y declara una longitud de contexto de 128 000 tokens.

El repositorio distribuye pesos en formato GGUF con tipos de cuantizacion especificos de ROCmFPX, un fork de llama.cpp orientado a GPUs AMD mediante Vulkan y HIP/ROCm, con enfasis en equipos Strix Halo. Es relevante como ejemplo de cuantizacion de bajo numero de bits para hardware AMD, pero debe tratarse con cautela: el autor indica que los archivos no se han probado en hardware AMD, requieren una version concreta del fork (built posterior al 29 de octubre de 2026, commit 642acd395) y las herramientas estandar (llama.cpp de serie, LM Studio, Ollama) pueden no cargarlos.

Estado actual: la model card marca el repositorio como ARCHIVED. Los archivos se eliminaron el 31 de diciembre de 2026 y ya no se pueden descargar; la pagina permanece como documentacion. El recuento de descargas del repo es de 6114 y la model card cita 7786 descargas historicas en el momento de la retirada. El tamano del repo figura como 101,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusion por bloques (block diffusion); 256 expertos, 8 activos por token, 1 experto compartido |
| Parametros totales | 35B (segun la model card; no verificado en este repo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128K tokens (segun la model card) |
| Tipos de cuantizacion | ROCmFPX Q8_0; ROCmFP4 Q4_0 con receta Strix Halo (embeddings a 8 bits); Q6_K_ROCmFPX (eliminado). Tabla de referencia con Q8_0, Q6_K y Q4_K_M estandar de llama.cpp |
| Idiomas soportados | No disponible (las etiquetas de idioma no estan publicadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |
| Modelo base | Diffuspace/Clover-35B-A3B-Preview (relacion: quantized) |
| Backend requerido | Fork HV3002/ROCmFPX de llama.cpp (build >= 29-10-2026) |
| Tamano de archivos | Q8_0_ROCMFPX: 35,8 GB; Q4_0_ROCMFP4_STRIX_O8: 18,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Clover-35B-A3B-Preview es un modelo de difusion por bloques con mezcla de expertos: 35B parametros totales, unos 3B activos por token, 256 expertos con 8 seleccionados por token mas un experto compartido. Segun la model card del cuantizador, se inicia a partir de Qwen3.6-35B-A3B, es solo texto y soporta 128K de contexto. En las pruebas realizadas el modelo se ejecuto como un modelo autorregresivo convencional en `llama-server` (un token cada vez, sin difusion por bloques), lo que sugiere que el formato GGUF no explota el mecanismo de difusion nativo.

El repositorio no publica detalles sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal. La unica innovacion tecnica descrita es la propia cuantizacion ROCmFPX/ROCmFP4, orientada a reducir el peso de los archivos para GPUs AMD con Vulkan y HIP/ROCm. El autor senala que todos los archivos cuantizados de este modelo se alejan mas del BF16 que el mismo tipo de cuantizacion aplicado a otros modelos basados en Qwen3.6 (por ejemplo, KL 0,054 para un Q8_0 frente a 0,008 en Groot-19B-A3B), y que la prueba de control BF16 contra si mismo da KL 0,000000 y el mismo token de mayor probabilidad el 99,99% de las veces.

## Capacidades

- Generacion de texto autoregresiva; el pipeline declarado es text-generation.
- Razonamiento y matematicas basicas: la model card reporta resultados de GSM8K (97/100 con BF16 y con la mayoria de cuantizaciones).
- Modo de pensamiento ("thinking"): las pruebas se hicieron con `enable_thinking: false`; la model card implica que el modelo base tiene etiquetas think.
- Capacidad nativa de difusion por bloques (block diffusion) en el modelo original; no confirmada en la inferencia GGUF documentada.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no, el modelo es solo texto.
- Agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Evaluacion de cuantizaciones de bajo numero de bits en AMD: el repositorio sirve como referencia para medir KL, perplexity y fidelidad de top-token de los tipos ROCmFPX frente a Q8_0/Q4_K_M estandar de llama.cpp en un modelo MoE de 35B.
- Experimentos con el fork ROCmFPX en Strix Halo: los archivos Q4_0_ROCMFP4_STRIX_O8 estan pensados para ejecucion en equipos Strix Halo con memoria unificada, aprovechando el backend HIP/ROCm del fork.
- Razonamiento matematico en local: el modelo obtiene 192/200 en GSM8K en BF16 y mantiene el rendimiento en cuantizaciones de 4 y 8 bits, lo que permite usarlo como resolutor de problemas aritmeticos en entornos sin GPU de datacenter.
- Prototipado de generacion de texto de 35B en un solo equipo AMD: el Q8_0_ROCMFPX de 35,8 GB es el archivo mas cercano al modelo completo y cabe en sistemas con 64 GB de VRAM o memoria unificada.
- Investigacion sobre modelos de difusion para lenguaje: el modelo base es un block diffusion LM, util para estudiar la conversion de modelos de difusion a pesos GGUF y su comportamiento como modelos autoregresivos.
- Benchmarking comparativo de herramientas de cuantizacion: las tablas de KL, porcentaje de mismo top token y perplexity permiten comparar ROCmFPX frente a stock llama.cpp (Q8_0: KL 0,0539; Q4_K_M: KL 0,1191).
- Experimentos de replicabilidad en CPU: el autor midio perplexity con `llama-perplexity --kl-divergence` sobre 40 bloques de 512 tokens de wikitext-2, reproducible en equipos sin GPU.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 (llama.cpp `llama-perplexity --kl-divergence`, 40 bloques de 512 tokens de wikitext-2 en ingles, ejecutado en CPU). La referencia BF16 obtiene PPL 9,45 en el mismo texto.

| Archivo | Tamano | KL a BF16 | Mismo top token | PPL |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 35,8 GB | 0,0622 | 89,3% | 9,49 |
| Q6_K_ROCMFPX (eliminado) | 28,7 GB | 0,0652 | 88,9% | 9,36 |
| Q4_0_ROCMFP4_STRIX_O8 | 18,8 GB | 0,1848 | 80,9% | 9,92 |
| Q4_0_ROCMFP4_FAST (eliminado) | 18,5 GB | 0,1865 | 80,4% | 9,69 |
| Q8_0 estandar | 36,9 GB | 0,0539 | 89,7% | 9,42 |
| Q6_K estandar | 28,5 GB | 0,0727 | 88,0% | 9,67 |
| Q4_K_M estandar | 21,2 GB | 0,1191 | 84,3% | 9,54 |

GSM8K (primeras 100 preguntas, sin modo thinking, decodificacion greedy, maximo 1024 tokens, respuesta leida de la ultima linea "Final answer: <numero>"), ejecutado en CPU con `llama-server` en modo autorregresivo:

| Archivo | Aciertos (de 100) |
|---|---:|
| BF16 | 97 |
| Q4_K_M estandar | 97 |
| Q8_0_ROCMFPX | 99 |
| Q4_0_ROCMFP4_STRIX_O8 | 97 |
| Q4_0_ROCMFP4_FAST (eliminado) | 98 |

En 200 preguntas: BF16 192, Q4_K_M estandar 190, Q8_0_ROCMFPX 195. El archivo Q6_K_ROCMFPX acerto 38 de sus primeras 39 preguntas antes de detenerse por lentitud en la CPU de pruebas.

Velocidad medida en CPU (ARM, DGX Spark, 20 nucleos; no en GPU AMD):

| Archivo | Prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Q4_K_M estandar | 99,8 | 22,8 |
| Q8_0_ROCMFPX | 90,3 | 17,3 |
| Q6_K_ROCMFPX | 2,8 | 0,8 |
| Q4_0_ROCMFP4_STRIX_O8 | no disponible | no disponible |

No hay datos de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 36 GB para Q8_0_ROCMFPX y unos 19 GB para Q4_0_ROCMFP4_STRIX_O8 (tamanos de archivo publicados), mas overhead de contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no hay recomendaciones formales; el autor apunta a GPUs AMD con Vulkan o HIP/ROCm y, de forma especifica, a Strix Halo (memoria unificada) para el archivo ROCmFP4 de 4 bits.
- Cabe en GPU de consumo: el Q4_0_ROCMFP4_STRIX_O8 (18,8 GB) cabe por tamano en GPUs de 24 GB como la RTX 4090, pero no hay validacion de ejecucion en esos equipos y los archivos estan dirigidos a ROCm.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (build del 29 de octubre de 2026 o posterior). El proyecto original DiffuSpace/Clover-35B-A3B-Preview ofrece backends SGLang y llama.cpp propios. Stock llama.cpp, Ollama, LM Studio y TGI no estan garantizados.
- Latencia y throughput: no hay datos en GPU AMD. En CPU ARM: 90,3 tok/s de prompt y 17,3 tok/s de generacion para Q8_0_ROCMFPX; el codigo del fork para los tipos de 6 y 4 bits es lento en CPU (0,8 tok/s generacion en Q6_K_ROCMFPX), aunque el autor advierte que esto no predice el rendimiento en GPUs AMD.
- Advertencia: los archivos no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-ROCmFPX (este repo) | 35B (MoE) | ~3B | 128K | GSM8K 99/100 (Q8_0_ROCMFPX), PPL 9,49 | Apache 2.0 | Archivado, archivos retirados |
| Clover-35B-A3B-Preview (DiffuSpace, BF16 original) | 35B (MoE) | ~3B | 128K | GSM8K 97/100 (100 preguntas), 192/200 | Apache 2.0 segun el repo de cuantizacion | Disponible en Hugging Face y GitHub |
| Clover-35B-A3B-Preview en stock llama.cpp (Q8_0 / Q4_K_M) | 35B (MoE) | ~3B | 128K | KS 0,0539 / 0,1191; GSM8K 97/100 | Apache 2.0 | Disponible via conversion estandar |
| Groot-19B-A3B | no disponible | no disponible | no disponible | KL 0,008 para Q8_0, citado como referencia por el autor | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio archivado: los archivos se retiraron el 31 de diciembre de 2026 y no se pueden descargar. La ficha sirve como documentacion.
- Cuantizacion no oficial: no es un lanzamiento de DiffuSpace; el credito del modelo corresponde a DiffuSpace.
- Sin probar en AMD: el autor declara explicitamente que los archivos no se han validado en hardware AMD, pese a estar disenados para ROCm.
- Compatibilidad restringida: requiere el fork HV3002/ROCmFPX y un build concreto; herramientas estandar de llama.cpp, Ollama o LM Studio pueden fallar al cargar.
- Deriva de cuantizacion elevada: el modelo se aleja mas del BF16 de lo normal para modelos basados en Qwen3.6; en 4 bits el Q4_K_M estandar es preferible si la calidad pesa mas que la velocidad.
- El modo de difusion por bloques no se explota en la inferencia GGUF documentada, que opera como modelo autoregresivo.
- Alucinacion y sesgos: no se publica informacion sobre sesgos ni evaluaciones de seguridad. Se recomienda prudencia en produccion.
- Idiomas: no se declaran idiomas soportados; las metricas se obtuvieron con wikitext-2 en ingles y GSM8K en ingles.
- Datos de entrenamiento desconocidos: no se publican corpus, numero de tokens ni etapas de alineacion (RLHF/DPO).
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene verificar las condiciones del modelo base original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Clover-35B-A3B-Preview-ROCmFPX
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Repositorio GitHub del modelo base: https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- Fork ROCmFPX (referencia en la model card): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado citado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
