# nbKPS/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es un repositorio de cuantizaciones GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nbKPS. Contiene tres variantes cuantizadas en formato trellis propietario (FITQ2 y EXL3) con tasas de 3,03, 2,98 y 2,78 bits por peso, que reducen el peso del modelo a entre 9,01 y 11,66 GiB. La cuantizacion se realizo en Rust con la herramienta `kith-incubator` y los pesos se decodifican mediante el motor `Annul`, escrito en C++20.

El modelo base es un transformer de 27,85B parametros orientado a codigo, reparacion de software, uso de herramientas agente y matematicas, con una ventana de contexto nativa de 1.048.576 tokens. Las cuantizaciones omiten el codificador de vision del modelo original (~1,8B) y son exclusivamente de texto. Su relevancia radica en que permite ejecutar un modelo de casi 28B parametros en GPUs de 12 GB y en Apple Silicon o AMD Strix Halo, con perdida de fidelidad medida frente a BF16 (KLD de 0,0393 a 0,1168).

La principal advertencia es de compatibilidad: los tensores trellis personalizados no los leen `llama.cpp` ni ExLlamaV3 estandar, sino unicamente el motor Annul.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de ventana deslizante (SWA-2048) y atencion global NoPE; 52 capas, GQA 32Q:2KV (16:1) |
| Parametros totales | 27,85B (modelo de lenguaje, 627 tensores); 10.147.255.872 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | FITQ2 3,03 bpw; EXL3 2,98 bpw; EXL3 2,78 bpw (tensores trellis propietarios) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trellis, decodificacion solo en Annul) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de 52 capas que combina atencion de ventana deslizante de 2.048 tokens (SWA-2048) con atencion global sin codificacion posicional (NoPE). El mecanismo de atencion usa agrupacion de consultas con 32 cabezas de consulta y 2 de clave/valor (relacion 16:1), lo que reduce el coste de la cache KV. La ventana de 1M tokens se gestiona en Annul con una cache KV cuantizada a 4 bits (TurboQuant, `--kv-quant tq4`) y asignacion elastica bajo demanda (0 MiB en reposo).

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO). Si se indica que las cuantizaciones son "pure stock": no se ha hecho fine-tuning, ablation ni fusion de adaptadores sobre los pesos originales (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). La innovacion tecnica del repositorio es el cuantizador sub-3-bit EXL3/FITQ2, con asignacion de bits y calibracion Hessiana documentadas en el repositorio `kith-incubator`.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiples pasos.
- Programacion y reparacion de software.
- Matematicas y ciencia (evaluado en GPQA Diamond con 89,39%).
- Uso de herramientas agente (tool calling) y flujos multi-paso.
- Ventana de contexto de 1M tokens para flujos locales de contexto largo.
- Decodificacion especulativa mediante el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2).
- Modo de razonamiento con "highest reasoning effort" (etiquetas think) segun la evaluacion interna.
- Sin capacidad de vision: el codificador de percepcion (~1,8B) se omite en estas cuantizaciones.
- Solo texto e ingles; no se declara soporte multilingue.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y reparar codigo en una GPU de 12 GB usando la variante EXL3 2,98 bpw, lo que permite integrarlo en entornos de desarrollo sin conexion.
- Reparacion automatica de software en CI/CD: con tool calling y 1M de contexto puede recibir logs extensos, trazas y varios ficheros de un repositorio y proponer parches en un solo paso.
- Agentes multi-paso con herramientas: la ventana de 1M tokens y la decodificacion especulativa permiten mantener el historial completo de una sesion agente sin truncar.
- Analisis de documentacion tecnica extensa: procesar manuales, RFC o especificaciones de cientos de miles de tokens en una sola pasada para responder preguntas concretas.
- Razonamiento matematico y cientifico en estaciones de trabajo: con 89,39% en GPQA Diamond (FITQ2 3,03 bpw) es adecuado para resolucion de problemas tecnicos en local.
- Despliegue en hardware no NVIDIA: las cuantizaciones se sirven en AMD (Radeon AI PRO R9700), Intel Arc Pro B70 y Apple Silicon mediante Annul, lo que cubre entornos donde CUDA no esta disponible.
- Servicio por lotes en una sola tarjeta: con 32 GB (R9700 o Arc Pro B70) se alcanzan 738,3 tok/s agregados con B=32 y 48 carriles elasticos a 500k de contexto.

## Benchmarks y rendimiento

Fidelidad frente a BF16 stock (16 prompts de tool-use, 5.074 tokens) y suite interna de 904 preguntas:

| Tier | KLD medio vs BF16 | Mismo top-1 | Suite interna 904 preguntas |
|---|---:|---:|---:|
| FITQ2 3,03 bpw | 0,0393 | 91,76% | 901/904 (99,7%) |
| EXL3 2,98 bpw | 0,0773 | 91,15% | 899/904 (99,4%) crudo; 900/904 (99,6%) normalizado |
| EXL3 2,78 bpw | 0,1168 | 89,67% | 895/904 (99,0%) |

Benchmark publico (GPQA Diamond, 198 preguntas, sin limite de salida):

| Modelo | Resultado |
|---|---:|
| Muse-Glimmer-1.5-30B-FITQ2-3.03bpw | 177/198 (89,39%), 0 cortes, 0 vacias |

Rendimiento medido en Annul con FITQ2 3,03 bpw, KV TurboQuant 4 bits y DFlash-2:

| Hardware | Decodificacion solo | Prefill | Throughput por lotes | Capacidad KV elastica |
|---|---:|---:|---:|---|
| AMD Radeon AI PRO R9700 (32 GB) | 202,2 tok/s (low), 144,4 tok/s (high) | pp512 2.229 tok/s; pp2048 2.161; pp32k 1.811 | B=32: 738,3 tok/s agregados | 48 carriles a 500k ctx (1,86M tokens KV) |
| NVIDIA RTX 3090 (24 GB) | 160,5 tok/s | no disponible | C=16: 338,9; C=32: 596,2 tok/s agregados | 16-32 carriles a 1M ctx |
| Intel Arc Pro B70 (1x32 GB) | 99,3 tok/s codigo, 63,0 tok/s prosa | pp512 795 tok/s | B=48: 471,0 tok/s agregados | una tarjeta de 32 GB |
| Intel Arc Pro B70 (3x32 GB, 96 GB) | 50,4 tok/s codigo, 35,0 tok/s prosa | no disponible | no disponible | no disponible |

Nota: 33 de las 904 preguntas internas solapaban el texto de calibracion Hessiana.

## Requisitos de hardware

- VRAM estimada: 9,01 GiB (EXL3 2,78 bpw), 9,66 GiB (EXL3 2,98 bpw) y 11,66 GiB (FITQ2 3,03 bpw), mas el margen de la cache KV cuantizada a 4 bits.
- GPU de 12 GB: las variantes EXL3 estan disenadas para una sola tarjeta de 12 GB; la de 2,78 bpw deja 0,65 GiB extra para contexto mas largo.
- GPU de 16-32 GB: FITQ2 3,03 bpw es el tier de maxima calidad para RTX 3090/4090/5090, Radeon AI PRO R9700 y Arc Pro B70.
- Apple Silicon y AMD Strix Halo: soportados por el motor Annul.
- Despliegue: solo con `annul_muse_serve` (motor Annul, C++20); `llama.cpp`, Ollama, vLLM, TGI y ExLlamaV3 no leen los tensores trellis propietarios.
- Latencia y throughput: ver tabla de benchmarks (de 35,0 a 202,2 tok/s por peticion segun hardware y modo; prefill de 795 a 2.229 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (FITQ2 3,03 bpw) | 27,85B | 1.048.576 | Apache 2.0 | GGUF trellis / Annul | GPQA Diamond 89,39% |
| Muse-Glimmer-1.5-30B (BF16 stock) | 27,85B (+ ~1,8B vision) | 1.048.576 | Apache 2.0 | safetensors / no disponible | referencia de fidelidad |
| Muse-Glimmer-1.5-30B-EXL3 2,98 bpw | 27,85B | 1.048.576 | Apache 2.0 | GGUF trellis / Annul | suite interna 99,4% |

No se han proporcionado datos de modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los tensores trellis FITQ2 y EXL3 solo se decodifican en Annul; no funcionan en `llama.cpp`, Ollama, vLLM, TGI ni ExLlamaV3.
- Solo texto e ingles: se omite el codificador de vision y no hay soporte multilingue declarado.
- Riesgo de alucinacion: no se documenta evaluacion de tasas de alucinacion; la cuantizacion introduce divergencia frente a BF16 (KLD de hasta 0,1168 en el tier 2,78 bpw).
- Sesgos conocidos: no disponibles; el repositorio no incluye analisis de sesgos.
- Contexto: la ventana de 1M depende de la cache KV TurboQuant y de la memoria disponible; con 12 GB el contexto util sera menor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el motor Annul tienen sus propias condiciones que deben revisarse.
- Repositorio con 0 descargas y 0 likes; la validacion externa es escasa y los benchmarks proceden del propio autor.
- Parte de la evaluacion interna (33 de 904 preguntas) solapa el texto de calibracion Hessiana, lo que puede inflar ligeramente los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de cuantizacion: https://github.com/Kith-Precision-Services/kith-incubator
- Notas tecnicas del cuantizador sub-3-bit: https://github.com/Kith-Precision-Services/kith-incubator/tree/main/research/muse-glimmer-1.5-under-3-bits
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en los tags: arxiv:2406.11235 y arxiv:2307.13304
