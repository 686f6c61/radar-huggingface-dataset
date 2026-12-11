# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es un empaquetado cuantizado de tipo comunitario del modelo Qwen4-35B-A3B, publicado por el usuario florian862-art en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros totales con unos 3 mil millones activos, 40 capas, 256 expertos con top-8 y una ventana de contexto nativa de 1 millon de tokens. Sobre esa base, el autor aplica una cuantizacion mixta por experto denominada STQ-Trellis PAIR1 (v8) y la injerta en el tronco Basalt, preservando componentes como dense_i8, head_i8, hc_fp8, la tabla PLE en IQ4_NL, el drafter DFlash 2, MTP, Vision y el tokenizador nativo qwen4.

El objetivo declarado es llevar un modelo de 35B con vision y contexto de 1M a GPUs de consumo con 16, 12 y 8 GB de VRAM y 32 GB de RAM de sistema, mediante tres packs con medias de 3.000, 2.750 y 2.500 bits por peso (bpw). El autor reporta que en una RTX 5070 Ti de 16 GB los packs mantienen entre el 97,8% y el 100% de los expertos en VRAM y superan en velocidad de decodificacion al empaquetado oficial NVFP4, a costa de una perdida de calidad medida en KLD y Top-1 frente a BF16.

La relevancia actual reside en la combinacion de tres factores: el contexto de 1M tokens, la modalidad image-text-to-text y un formato de despliegue (Basalt) pensado para hardware asequible. El soporte del formato STQ-Trellis PAIR1 se ha fusionado en la rama main del motor Basalt (PR #1887), aunque no existe todavia binario oficial de release, por lo que es necesario compilar desde el codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas, 256 expertos, top-8 |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | STQ-Trellis PAIR1 (v8), cuantizacion mixta por experto a 3.000 / 2.750 / 2.500 bpw; componentes auxiliares en dense_i8, head_i8, hc_fp8, IQ4_NL (PLE), Q8_0 (host embedding) |
| Idiomas soportados | Ingles, aleman, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (packs propietarios del motor Basalt); pesos base en BF16 en el modelo original |
| Tamano del repo | 132,0 GB |
| Modalidad | Image-text-to-text (vision integrada) |
| Motor de inferencia | Basalt (libreria basalt), requiere compilacion desde main |
| Descargas / likes | 6.535 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos y enrutamiento top-8, lo que da 35B parametros totales pero solo unos 3B activos por token. Incorpora atencion con contexto nativo de 1M tokens, un modulo de vision para entrada image-text-to-text y un tokenizador nativo qwen4. Sobre esta arquitectura, el tronco Basalt anade componentes especializados: capas densas en int8 (dense_i8), cabeza de salida en int8 (head_i8), hc_fp8, una tabla PLE (probablemente positional/lookup embedding) en IQ4_NL de 10,73 GiB, un drafter de decodificacion especulativa DFlash 2 y MTP (multi-token prediction).

La cuantizacion STQ-Trellis PAIR1 (v8) se aplica directamente desde los pesos BF16 puros del modelo original, sin pasar por un checkpoint intermedio. El autor describe el proceso con Full-LDLQ, compensacion secuencial SwiGLU centrada en Ridge sobre W (cw) y shrinkage bayesiano de expertos frios dependiente de la dimension. Los tres packs asignan a cada experto una de tres clases de tasa de bits (por ejemplo, n46/48, n54/56 y n64/64 para el pack de 16 GB), de ahi la media de bpw. Los componentes no expertos del tronco Basalt se preservan bit a bit. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles, aleman y chino, con soporte declarado multilingue.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con modulo de vision integrado en el tronco Basalt.
- Contexto largo de hasta 1M tokens nativos, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante el drafter DFlash 2, que acelera la generacion token a token.
- Prediccion multi-token (MTP) como alternativa de drafter para reducir el overhead de VRAM.
- Capacidad de mezcla de expertos con 256 expertos y top-8, que permite activar solo ~3B parametros por token.
- Despliegue en GPUs de consumo de 16, 12 y 8 GB de VRAM con 32 GB de RAM de sistema.
- No se dispone de informacion sobre soporte explicito de tool calling, function calling o razonamiento agente multi-paso en la model card proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, algo inviable en modelos de contexto corto.
- Asistencia multimodal en local: al ser image-text-to-text, permite describir capturas, extraer datos de formularios escaneados o responder sobre graficos en un equipo de sobremesa con GPU de 16 GB, sin depender de APIs externas.
- Prototipado de investigación en hardware de consumo: los tres packs permiten a investigadores sin acceso a A100/H100 experimentar con un MoE de 35B y vision, comparando la perdida de calidad entre 2.500 y 3.000 bpw.
- Atencion al cliente multilingue: el soporte de ingles, aleman y chino encaja en escenarios de soporte con usuarios de esos idiomas, y el contexto largo permite mantener historiales de conversacion completos.
- Generacion y resumen de contenido en produccion editorial: el modelo puede redactar y resumir textos largos en varios idiomas, con la ventaja de ejecutarse en infraestructura propia y licencia Apache-2.0.
- Despliegue en estaciones de trabajo con VRAM limitada: el pack de 2.500 bpw cabe en 8 GB de VRAM con 32 GB de RAM, lo que habilita inferencia local en portatiles con GPU de gama media o en servidores pequenos.
- Evaluacion comparativa de tecnicas de cuantizacion: los packs incluyen metricas de KLD, Top-1 y PPL frente a BF16, utiles como referencia para quien investigue cuantizacion mixta por experto.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan los tres packs STQ con el empaquetado oficial NVFP4 sobre el mismo modelo base. Las metricas de calidad se miden frente a BF16 (KLD, Top-1, ratio de PPL) y las de velocidad en una unica RTX 5070 Ti de 16 GB con Basalt v0.7.2.

| Pack | bpw medio | KLD BF16 (mediana) | Top-1 BF16 | Ratio PPL BF16 | Prefill pp16384 | Decode conv / struct / prose |
|---|---:|---:|---:|---:|---:|---:|
| STQ 3.000bpw 16GB | 2,9990 | 0,1330 ± 0,0065 (0,0009) | 91,22 ± 0,33% | 1,1190 ± 0,0064 | 10.656 tok/s | 333,8 / 740,6 / 262,8 tok/s |
| STQ 2.750bpw 12GB | 2,7500 | 0,1707 ± 0,0084 (0,0014) | 90,00 ± 0,38% | 1,1656 ± 0,0088 | 9.786 tok/s | 327,5 / 772,9 / 267,6 tok/s |
| STQ 2.500bpw 8GB | 2,5000 | 0,2118 ± 0,0103 (0,0018) | 88,78 ± 0,42% | 1,2210 ± 0,0119 | 9.746 tok/s | 388,5 / 789,2 / 271,9 tok/s |
| NVFP4 oficial (referencia) | ~4,5 | 0,0721 ± 0,0037 | 93,71 ± 0,25% | 1,0473 | 15.702 tok/s | 335,4 / 725,6 / 262,5 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden fidelidad respecto a BF16 y velocidad, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada: el pack de 16 GB ocupa el 97,8% de 10.240 MiB medidos; el de 12 GB y el de 8 GB ocupan el 100% de esa misma GPU de 16 GB con 1.494 y 2.464 MiB libres respectivamente. El overhead fijo no experto es de ~4,5 GiB con DFlash 2 o ~4,0 GiB con drafter MTP, antes de la cache KV.
- RAM de sistema: 32 GB recomendados. El arena de expertos en RAM del host ocupa 11,9 / 10,8 / 9,8 GiB segun el pack, con `--ple-io direct` (tabla PLE de 10,73 GiB en NVMe, 0 GiB de VRAM y 0 GiB de RAM) o con `--ple-io ram`.
- GPU recomendadas: RTX 5070 Ti de 16 GB validada por el autor para los tres packs. Cualquier GPU de 16, 12 u 8 GB de VRAM con 32 GB de RAM de sistema es objetivo declarado; no se especifican modelos concretos de 12 y 8 GB.
- Cabe en GPU de consumo: si, en las tres configuraciones (16, 12 y 8 GB), siempre con 32 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente el motor Basalt, compilado desde la rama main (PR #1887) hasta que se publique un binario oficial. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 9.746 a 10.656 tok/s en pp16384 y decodificacion de 327,5 a 388,5 tok/s en modo conversacional, 725,6 a 789,2 tok/s en estructurado y 262,8 a 271,9 tok/s en prosa, medidos en una RTX 5070 Ti de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa a BF16 (Top-1) | VRAM objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ 3.000bpw | 35B totales / ~3B activos | 1M | 91,22% | 16 GB | Apache-2.0 | Hugging Face (comunidad) |
| Qwen4-35B-A3B-STQ 2.500bpw | 35B totales / ~3B activos | 1M | 88,78% | 8 GB | Apache-2.0 | Hugging Face (comunidad) |
| Qwen4-35B-A3B NVFP4 oficial | 35B totales / ~3B activos | 1M | 93,71% | 24-32 GB | Apache-2.0 | Hugging Face (oficial) |
| Qwen4-35B-A3B BF16 (base) | 35B totales / ~3B activos | 1M | 100% (referencia) | no disponible | Apache-2.0 | Hugging Face (oficial) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes. Frente a NVFP4, los packs STQ sacrifican entre 2,49 y 4,93 puntos porcentuales de Top-1 a cambio de reducir el tamano de expertos un 32,5% y eliminar el spill a RAM del host en GPUs de 16 GB.

## Limitaciones y advertencias

- Cuantizacion agresiva: a 2.500 bpw el Top-1 cae al 88,78% y el ratio de PPL sube a 1,2210, lo que implica degradacion medible en tareas sensibles a la precision.
- Empaquetado no oficial: el autor declara explicitamente que no esta afiliado ni respaldado por Alibaba Cloud / Qwen, RadixArk, Basalt ni beamivalice / Sushi.
- Dependencia de un motor no publicado: el soporte STQ-Trellis PAIR1 solo existe en la rama main de Basalt (PR #1887); sin binario oficial, el usuario debe compilar desde fuente.
- Dependencia de almacenamiento NVMe: con `--ple-io direct`, la tabla PLE de 10,73 GiB se transmite desde disco, lo que puede afectar la latencia si el almacenamiento es lento.
- Idiomas limitados: solo ingles, aleman y chino declarados; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval, GSM8G ni similares, por lo que la capacidad absoluta del modelo no puede contrastarse con alternativas.
- Metrica de calidad relativa: KLD y Top-1 se miden contra BF16 del mismo modelo, no contra verdad de referencia, de modo que no capturan errores propios del modelo base.
- Soporte de tool calling y agentes no confirmado en la model card; conviene validarlo antes de usarlo en pipelines automatizados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre los packs cuantizados ni sobre el motor Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tronco Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte STQ-Trellis PAIR1: https://github.com/jesdga95/basalt/pull/1887
- Licencia Apache-2.0 del pack: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
