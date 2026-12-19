# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid Q4_K/Q3_K Basalt es una cuantizacion hibrida del modelo multimodal `tencent/Hy4-flash` de Tencent, publicada por el usuario `florian862-art` para el motor de inferencia Basalt. Se trata de un empaquetado mixto de precision que combina capas a `Q4_K` (25 capas) y `Q3_K` (16 capas) sobre el checkpoint BF16 original de Tencent (148 shards), con el objetivo de reducir el consumo de RAM y VRAM hasta unos 78,2 GiB residentes frente a los 85,4 GiB del pack NVFP4 oficial, manteniendo compatibilidad directa con GPUs RTX 30, 40 y 50 sin necesidad de hardware Blackwell.

El modelo base es un transformer MoE multimodal con capacidad image-text-to-text, orientado a tareas de generacion de texto, razonamiento y comprension de imagenes en ingles y chino. Esta variante cuantizada esta disenada para estaciones de trabajo con 64-96 GB de RAM, permitiendo su ejecucion en configuraciones consumer de gama alta (por ejemplo, dos RTX 5070 Ti de 16 GB) mediante el modo split de Basalt.

Su relevancia radica en que ofrece una alternativa de despliegue local para un modelo MoE multimodal de gran tamano sin requerir hardware profesional, con metricas de calidad publicadas (KLD medio de 0,23735 y Top-1 del 85,08% frente al BF16 base) y un throughput medido de hasta 123,9 tok/s en generacion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona `pp16384` en benchmarks de prefill) |
| Tipos de cuantizacion | Hibrida: 25 capas `Q4_K` + 16 capas `Q3_K`, con `Q8_0`, `BF16` y `F8_E4M3_RAW` en componentes auxiliares (Engram) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License v1.0 (`tencent-hy-license`, categoria "other") |
| Formato de pesos | Basalt nativo (formatos `Q4_K`, `Q3_K`, `Q8_0`, `BF16`, `F8_E4M3_RAW`) |
| Tamano en disco | 139,7 GiB |
| RAM cargada | 71,0 GiB (+ ~7,2 GiB GPU), total ~78,2 GiB |
| Libreria | Basalt |
| Modelo base | `tencent/Hy4-flash` |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer de tipo Mixture of Experts (MoE) multimodal, segun las etiquetas del repositorio (`moe`, `multimodal`, `image-text-to-text`). Esta variante cuantizada no ha sido reentrenada: se ha generado directamente desde el checkpoint BF16 oficial de Tencent (148 shards) mediante redondeo determinista y sin calibracion, es decir, sin pesos de terceros ni datos de calibracion adicionales. La cuantizacion es hibrida por capas: 25 capas en `Q4_K` y 16 capas en `Q3_K`, lo que reduce el peso en disco a 139,7 GiB frente a los 147,8 GiB del pack NVFP4 oficial.

Un componente destacable es el modulo Engram, almacenado en formato `F8_E4M3_RAW` sin perdida (59,0 GiB) y mapeado en memoria (`mmap`) desde SSD NVMe, por lo que no consume RAM. El pack es compatible de serie con el motor Basalt sin parches, e incluye soporte para decodificacion especulativa (`--spec 8`), KV cache en FP8 (`--kv fp8`) y modo multi-GPU split con balanceo ponderado por routing. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`).
- Arquitectura MoE con routing por expertos, lo que permite escalar parametros totales con un coste de computo activo menor.
- Soporte de decodificacion especulativa en el motor Basalt, con configuracion `--spec 8` validada en los benchmarks publicados.
- Ejecucion multi-GPU con modo split y `--parallel N` (contribuciones del autor al motor Basalt).
- Compatibilidad con KV cache cuantizada en FP8.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Despliegue local de un modelo multimodal en estaciones de trabajo con 64-96 GB de RAM: el pack cabe en 78,2 GiB totales y permite ejecutar el modelo en GPUs consumer RTX 30/40/50, sin requerir hardware Blackwell NVFP4.
- Inferencia multi-GPU en equipos economicos: con dos RTX 5070 Ti de 16 GB y modo `--gpu-mode split`, el modelo alcanza 123,9 tok/s en generacion estructurada y 72,4 tok/s en conversacional, adecuado para prototipos y desarrollo.
- Procesamiento de prompts largos: el benchmark de prefill `pp16384` a 1.842 tok/s lo hace viable para tareas que requieren ingerir documentos extensos o imagenes de alta resolucion antes de generar respuesta.
- Analisis de imagenes con descripcion textual en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar datos a APIs externas, util en sectores con restricciones de confidencialidad.
- Investigacion y evaluacion comparativa de cuantizaciones: el pack publica metricas KLD y Top-1 frente al BF16 base, lo que permite medir la degradacion introducida por la cuantizacion hibrida en pipelines de investigacion.
- Serving en produccion con vLLM u otro motor compatible con Basalt: la licencia Tencent Hy v1.0 debe revisarse antes de uso comercial, pero tecnicamente el modelo es desplegable en infraestructura propia.

## Benchmarks y rendimiento

Metricas de calidad publicadas por el autor (medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8`, 25.500 filas, PPL base 18,4162):

| Pack | Tamano disco | RAM cargada | KLD medio ↓ | p99 KLD ↓ | Top-1 ↑ |
|---|---|---|---|---|---|
| `25L-Q6_K / 16L-NVFP4` | 169,6 GiB | 100,0 GiB | 0,13973 | 2,4752 | 89,29% |
| `25L-Q5_K / 16L-Q4_K-Q5_K` | 159,7 GiB | 91,0 GiB | 0,14435 | 2,4083 | 88,86% |
| `Hy4-flash-NVFP4` oficial | 147,8 GiB | 77,8 GiB | 0,209 | ~3,21 | 86,14% |
| `25L-Q4_K / 16L-Q3_K` (este) | 139,7 GiB | 71,0 GiB | 0,23735 | 3,7949 | 85,08% |

Rendimiento medido en 2x RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5 (`--gpu 1,0 --gpu-mode split --kv fp8 --spec 8`):

- Tiempo de carga: 19,5 s (78,2 GiB residentes, 0,0% lecturas de fichero).
- Slots de expertos en VRAM: 305 (185 + resto no disponible en el fragmento), con tasa de acierto de cache del 80,5-85,3% en 2x 16 GB.
- Generacion estructurada: 123,9 tok/s.
- Generacion conversacional: 72,4 tok/s.
- Prefill de 16.384 tokens: 1.842 tok/s.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~7,2 GiB adicionales sobre la RAM residente; el pack completo ocupa 78,2 GiB entre RAM y VRAM.
- RAM recomendada: 96 GB (0% de spill a SSD) o 64 GB con pequeno spill NVMe en una GPU, o residencia casi completa en dos GPUs con `--peer-exclusive`.
- GPU recomendadas: RTX 30, 40 y 50 series; configuracion validada con 2x RTX 5070 Ti 16 GB. No requiere hardware Blackwell NVFP4.
- Cabe en GPU consumer: si, en configuracion multi-GPU consumer (dos GPUs de 16 GB con modo split).
- Opciones de despliegue: motor Basalt (libreria nativa del pack); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Almacenamiento: SSD NVMe recomendado, ya que el modulo Engram (59,0 GiB) se mapea desde disco.
- Latencia y throughput: ver seccion de benchmarks (123,9 tok/s estructurado, 72,4 tok/s conversacional, 1.842 tok/s prefill 16k, carga en 19,5 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash Hybrid Q4_K/Q3_K (este) | no disponible (MoE) | no disponible | 0,23735 / 85,08% | Tencent Hy v1.0 | Hugging Face, Basalt |
| Hy4-flash Hybrid Q5_K/Q4_K | no disponible (MoE) | no disponible | 0,14435 / 88,86% | Tencent Hy v1.0 | Hugging Face, Basalt |
| Hy4-flash Hybrid Q6_K/NVFP4 | no disponible (MoE) | no disponible | 0,13973 / 89,29% | Tencent Hy v1.0 | Hugging Face, Basalt |
| Hy4-flash-NVFP4 oficial | no disponible (MoE) | no disponible | 0,209 / 86,14% | Tencent Hy v1.0 | Hugging Face, Basalt (Blackwell) |

Las alternativas comparables son las otras variantes del mismo modelo base con distinto nivel de cuantizacion. Este pack sacrifica calidad (+0,028 KLD medio frente al NVFP4 oficial) a cambio de 7,2 GiB menos de RAM, compatibilidad con RTX 30/40/50 y mayor velocidad de decodificacion.

## Limitaciones y advertencias

- La cuantizacion hibrida Q4_K/Q3_K introduce degradacion medible: KLD medio de 0,23735 frente a 0,13973 del pack Q6_K/NVFP4, y Top-1 del 85,08% frente al 89,29%.
- El p99 KLD de 3,7949 es el mas alto de la linea, lo que indica mayor riesgo de errores en casos extremos o tokens poco frecuentes.
- Solo se soportan ingles y chino; no hay soporte documentado de otros idiomas.
- La licencia Tencent Hy v1.0 es de tipo "other" y debe revisarse antes de cualquier uso comercial; las condiciones concretas no se detallan en la informacion disponible.
- Requiere el motor Basalt; no hay conversion documentada a GGUF ni soporte en llama.cpp, Ollama o vLLM.
- El modulo Engram (59,0 GiB) se mapea desde SSD NVMe, por lo que el rendimiento depende de la velocidad del almacenamiento.
- En configuracion de 64 GB de RAM puede producirse spill a SSD, con impacto en latencia.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El autor del pack es un contribuidor de la comunidad, no Tencent; la reproducibilidad depende de las herramientas de cuantizacion de Basalt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Informe de precision de Hy4-flash: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md
- Perfil del autor: https://huggingface.co/florian862-art
- Contribuciones del autor a Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Q5_K/Q4_K-Q5_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack NVFP4 oficial: https://huggingface.co/jesdga/Hy4-flash-Basalt
