# bulletshimeji/Hy4.1-flash-oQ3.5e-mtp

## Resumen

Hy4.1-flash-oQ3.5e-mtp es una cuantizacion mixta de precision en formato MLX del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario bulletshimeji. Su proposito es hacer viable la inferencia de un modelo MoE multimodal de gran tamano en un Apple Silicon Mac de 96 GB de memoria unificada, combinando cuantizacion agresiva de los expertos enrutados con tecnicas de offloading a SSD y decodificacion especulativa.

El modelo base emplea una arquitectura MoE con atencion hibrida (MLA con atencion dispersa 1:3 y ventana deslizante de 512 tokens), un modulo denominado Engram con cuatro tablas de n-gramas y un drafter especulativo DFly2.1. La cuantizacion oQ3.5e reduce los expertos enrutados a precision de 3 y 4 bits, mientras que las tablas Engram, los pesos de vision y el drafter se mantienen en BF16 para evitar perdida de calidad en las busquedas y en el borrador especulativo.

Es relevante porque demuestra un patron de despliegue poco habitual: separar los pesos residentes en memoria unificada (unos 75 GiB) de las tablas Engram (118 GiB) que se leen de forma dispersa desde SSD, permitiendo ejecutar un modelo de este calibre en hardware de consumo profesional de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (MLA + atencion dispersa 1:3 + ventana deslizante de 512 tokens), modulo Engram y drafter especulativo DFly2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de 512 tokens en parte de las capas; contexto maximo no especificado) |
| Tipos de cuantizacion | oQ3.5e mixta: expertos enrutados en 3-bit (gate/up) y 4-bit (down); atencion y MLP en Q8/Q6/Q5; embeddings y LM head en Q8/Q6; Engram, vision y DFly2.1 en BF16; group size 64 con escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), con 4 shards independientes para las tablas Engram |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent con atencion hibrida que combina Multi-head Latent Attention (MLA) con atencion dispersa 1:3 y ventana deslizante de 512 tokens, lo que da una tasa de cache KV de aproximadamente 50,25 KB por token. Incluye un componente Engram consistente en cuatro tablas de n-gramas en BF16 (capas 1, 11, 21 y 31) de 29,5 GiB cada una, pensadas para consulta dispersa por token, y un drafter especulativo DFly2.1 de 1,59 GiB con 96 tensores saneados, incluidos fuse012, logit_correction y confidence_head.

La cuantizacion se realizo con la herramienta oMLX en modo oQ3.5e, con calibracion imatrix oqe_code_multilingual sobre 128 muestras de 512 tokens (616 entradas capturadas, 0 expertos con conteo cero) y refinamiento Hessian oQe en las 42 capas (573 tensores refinados, reduccion del error Hessian del 10,0%). Los pesos de vision (0,87 GiB), las tablas Engram y el drafter se restauraron a BF16 original. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multirreno con pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados (multimodal entrada imagen-texto).
- Razonamiento y generacion de codigo, segun la calibracion imatrix orientada a codigo multilingue.
- Decodificacion especulativa mediante el drafter DFly2.1 con aceptacion de hasta 3,12 tokens por ciclo.
- Memoria extendida mediante tablas Engram de n-gramas con offloading a SSD.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac de 96 GB: el modelo permite ejecutar un MoE multimodal de gran tamano en Apple Silicon gracias al offloading de las tablas Engram a SSD y a los 75 GiB de pesos residentes, con un rendimiento medido de 89,6 tok/s en generacion.
- Asistentes conversacionales con imagenes: al ser un pipeline image-text-to-text, puede gestionar dialogos en los que el usuario adjunta imagenes junto con texto, manteniendo la cache KV a ~50,25 KB/token.
- Generacion de codigo asistida en local: la calibracion imatrix oqe_code_multilingual sugiere uso en tareas de codigo; el modelo puede integrarse en editores o pipelines locales sin depender de la nube.
- Decodificacion especulativa de alto rendimiento: con DFly2.1 activado se alcanzan 3,12 tokens por ciclo (83,1% de aceptacion) en prompt de 1024 tokens, adecuado para aplicaciones interactivas con baja latencia percibida.
- Procesamiento por lotes en local: el benchmark muestra modo batch 2 y batch 4 con 2,37-3,24 tokens por ciclo, util para servir varias peticiones concurrentes en un unico Mac.
- Investigacion y evaluacion de tecnicas de cuantizacion: el repositorio documenta de forma detallada la mezcla de precisiones, el refinamiento Hessian y el offloading, lo que lo convierte en referencia para estudiar cuantizacion MLX de modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Ultra (96 GB de memoria unificada) con oMLX 0.8.9 + PR #7000, Engram SSD Offload y Lightning MTP (DFly2.1) activados, 128 tokens generados, cache fria:

| Test | Prompt tokens | Prefill (tok/s) | Generacion (tok/s) | TTFT (ms) | Latencia E2E (ms) | Eficiencia DFly2.1 |
|---|---:|---:|---:|---:|---:|---|
| Single-stream pp1024 | 1.024 | 1.212,2 | 89,6 | 844,7 | 2.290 | 3,12 tok/ciclo (83,1% acept.) |
| Single-stream pp4096 | 4.096 | 1.306,6 | 73,4 | 3.134,9 | 4.880 | 2,72 tok/ciclo (75,5% acept.) |

Resultados de Lightning MTP en modo batch: batch 2 con 3,05 y 2,37 tok/ciclo (82,9% y 68,8% de aceptacion); batch 4 con 2,38-3,24 tok/ciclo en 4 streams concurrentes (65,0%-90,6% de aceptacion).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~75,11 GB residentes medidos al cargar en oMLX (estimacion de oMLX: ~78,78 GB); ~75,06 GB liberados al descargar.
- Almacenamiento: 193,05 GiB (207,3 GB) en disco, de los cuales 118,02 GiB corresponden a las cuatro tablas Engram en BF16 que se leen desde SSD.
- GPU recomendada: Apple M5 Ultra con 96 GB de memoria unificada (unico hardware validado por el autor).
- Ajuste en consumer GPU: no cabe en GPUs de consumo convencionales por el tamano total; el diseno esta pensado para Mac de 96 GB con offloading a SSD.
- Ajuste en macOS: es necesario elevar el limite de memoria cableada a ~84 GiB con `sudo sysctl iogpu.wired_limit_mb=86016`, ya que el valor por defecto (~75% de la RAM, ~72 GiB) queda por debajo del footprint residente.
- Opciones de despliegue: oMLX (0.8.9 en rama main; decodificacion especulativa con PR #7000), libreria MLX.
- Latencia y throughput: 89,6 tok/s y TTFT de 844,7 ms con prompt de 1024 tokens; 73,4 tok/s y TTFT de 3.134,9 ms con prompt de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-oQ3.5e-mtp (este) | no disponible (repo 207,3 GB) | no disponible | 89,6 tok/s en M5 Ultra 96 GB | no disponible | Hugging Face, MLX |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Hygaard/Hy4.1-flash-Q8-MLX | no disponible | no disponible | no disponible | no disponible | Hugging Face, MLX |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base tencent/Hy4.1-flash.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Requiere hardware muy especifico: Apple Silicon con 96 GB de memoria unificada; no es desplegable en GPUs NVIDIA ni en Mac de menor capacidad sin re-cuantizacion adicional.
- Dependencia de oMLX y de un PR no fusionado (PR #7000) para la decodificacion especulativa; la rama main de oMLX 0.8.9 no incluye Lightning MTP.
- El offloading a SSD introduce dependencia del rendimiento del almacenamiento y de la latencia de lectura dispersa de las tablas Engram.
- La cuantizacion de 3-4 bits en los expertos enrutados implica perdida de precision frente al modelo base; el autor solo reporta la reduccion del error Hessian (-10,0%), no evaluaciones de calidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Longitud de contexto maxima no especificada; la ventana deslizante de 512 tokens en parte de las capas puede limitar el razonamiento sobre contextos muy largos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bulletshimeji/Hy4.1-flash-oQ3.5e-mtp
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Revision DFly2.1 lista para usar: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX/tree/dfly2.1
- oMLX: https://github.com/jundot/omlx
- oMLX PR #7000: https://github.com/jundot/omlx/pull/7000
