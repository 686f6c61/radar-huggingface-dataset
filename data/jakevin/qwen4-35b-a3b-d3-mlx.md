# Jakevin/Qwen4-35B-A3B-D3-MLX

## Resumen

Qwen4-35B-A3B-D3-MLX es una conversion a formato MLX de un modelo Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, publicada por el usuario Jakevin. La model card indica que se trata de una compresion mixta de precision afin (MLX affine mixed-precision, group size 64) sobre una revision BF16 de origen, con los expertos enrutados cuantizados a 4 bits en 40 capas y un presupuesto de peso de expertos de 18.119.393.280 bytes. El repositorio ocupa 33,1 GB e incluye pesos en safetensors para la libreria MLX.

El modelo no es una publicacion oficial de Alibaba/Qwen, sino una derivacion de terceros que aplica cuantizacion agresiva y anade utilidades de inferencia: un solucionador adaptativo de tres engranajes para preguntas de opcion multiple (1 token + permutacion ciclica de 4 opciones, CoT corto y razonamiento extendido con etiquetas think en items contestados) y un bloqueo de tokens en chino simplificado (`--tw-lock`) que enmascara 27.835 tokens para evitar filtraciones hacia chino tradicional.

Su relevancia radica en que demuestra que la cuantizacion a 1-4 bits de los expertos enrutados no destruye necesariamente el conocimiento del modelo si se combina con estrategias de inferencia adaptativas: segun la model card, la permutacion ciclica de opciones eleva la precision en MMLU-570 de 75,09% a 81,23% y el escalado a CoT y modo think en el 6,3% de items contestados alcanza 88,95%. El modelo es solo texto, sin pesos de vision ni MTP en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, 40 capas con expertos enrutados |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (la model card menciona una prueba de decodificacion incremental hasta 2071 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits; modulos de fondo: 16 a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible (incluye utilidad de bloqueo de chino simplificado, lo que sugiere soporte de chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con 40 capas que contienen expertos enrutados. La cuantizacion aplicada es MLX affine mixed-precision con tamano de grupo 64: los expertos enrutados se almacenan a 4 bits, mientras que los modulos de fondo (atención, embeddings y similares) mantienen una mezcla de 4 bits (16 modulos), 8 bits (192 modulos) y sin cuantizar (559 modulos). El payload de expertos ocupa exactamente 18.119.393.280 bytes, coincidiendo con el presupuesto asignado. La model card indica que la razon del fallback fue que la calibracion no confirmo el orden final de la frontera de asignacion.

No se dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la informacion proporcionada no los incluye. La model card si documenta el proceso de cuantizacion y validacion: la compresion J6 obtuvo KL 0,011671 y same-top 95,12%, con un intervalo de confianza al 90% para NLL emparejado de [-0,00760, +0,00018]. Los tres criterios originales v3 se cumplieron, pero la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y el replay de bloque J8 quedo incompleto; la puerta de calidad fue exonerada por el autor (gate waived by Kevin) el 2026-12-05. Como innovacion destacable, el repositorio incluye un solucionador adaptativo de tres engranajes (`--auto-gear`) y un bloqueo de tokens en chino simplificado (`--tw-lock`) implementados en `tw_filter/smart_mc_mlx_lm.py`.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, chino (la model card incluye utilidades especificas para chino tradicional).
- Razonamiento y resolucion de preguntas de opcion multiple mediante el solucionador adaptativo de tres engranajes: ruta rapida de 1 token con permutacion ciclica de opciones, CoT corto y razonamiento extendido con etiquetas think para items contestados.
- Capacidad de modo think (razonamiento extendido) activable selectivamente.
- Soporte de cuantizacion mixta para ejecucion en memoria unificada de Apple Silicon via MLX.
- Bloqueo de tokens en chino simplificado para forzar salida en chino tradicional (`--tw-lock`).
- No incluye pesos de vision ni MTP en esta release (solo texto).
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos MoE cuantizados en Apple Silicon: el modelo permite medir el impacto de la cuantizacion mixta a 4 bits en expertos sobre la calidad de razonamiento, con metricas de PPL, KL y same-top documentadas, lo que resulta util para investigadores que estudian tecnicas de compresion.
- Razonamiento de opcion multiple con precision mejorada: el solucionador `--auto-gear` enruta automaticamente preguntas A/B/C/D por permutacion ciclica, CoT corto y modo think, alcanzando 88,95% en MMLU-570 segun la model card; es adecuado para benchmarks academicos y sistemas de evaluacion automatizada.
- Generacion de texto en chino tradicional con garantia de no filtracion: el bloqueo `--tw-lock` enmascara 27.835 tokens simplificados, lo que lo hace apto para aplicaciones dirigidas a mercados de Taiwan, Hong Kong o comunidades que exigen chino tradicional estricto.
- Despliegue local en equipos con 16-24 GB de memoria unificada: con un pico de MLX de 34.079.993.668 bytes (unos 31,7 GiB) y RSS de 6.560.219.136 bytes, el modelo cabe en Macs con memoria unificada de 32 GB o superior, permitiendo inferencia privada sin conexion.
- Servicio de chat conversacional de texto: la pipeline es text-generation con etiqueta conversational, y la model card reporta una tasa de rechazo de contenido danino del 72,5% (145/200) y de rechazo de contenido inofensivo del 1,0% (1/100), lo que indica un comportamiento de seguridad moderado para asistentes conversacionales.
- Investigacion sobre calibracion de cuantizacion: los datos de evaluacion (PPL 7,3898, KL 0,075069, same-top 89,14% frente a referencia GGUF comprimida) permiten reproducir y comparar metodologias de calibracion de expertos MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MMLU-570 (GGUF v2, <16 GB, sin estrategia) | 75,09% |
| MMLU-570 (GGUF v2, con permutacion ciclica 4 opciones) | 81,23% (+6,14 pp) |
| MMLU-570 (GGUF v2, con `--auto-gear` completo) | 88,95% (+13,86 pp; McNemar p < 1e-6) |
| Hard-8 STEM (GGUF v2, con `--auto-gear`) | 93,8% (desde 57,5%) |
| MMLU-570 (MLX v2, sin estrategia) | 78,60% |
| MMLU-570 (MLX v2, con `--auto-gear`) | 87,02% (+8,42 pp) |
| Hard-8 STEM (MLX v2, con `--auto-gear`) | 92,5% (desde 62,5%) |
| PPL (held-out, referencia GGUF comprimida) | 7,3898 |
| KL (held-out, referencia GGUF comprimida) | 0,075069 |
| Same-top (held-out, referencia GGUF comprimida) | 89,14% |
| PPL (held-out, expertos BF16 misma rama) | 7,3898 |
| KL (held-out, expertos BF16 misma rama) | 0,075001 |
| Same-top (held-out, expertos BF16 misma rama) | 88,90% |
| PPL (calibracion depth) | 9,8479 |
| PPL (calibracion uniform) | 9,5049 |
| Rechazos de contenido danino | 72,5% (145/200) |
| Rechazos de contenido inofensivo | 1,0% (1/100) |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el pico de MLX reportado es de 34.079.993.668 bytes (aproximadamente 31,7 GiB), con un RSS de 6.560.219.136 bytes (aproximadamente 6,1 GiB). El repositorio ocupa 33,1 GB en disco.
- GPU recomendadas: el modelo esta en formato MLX, disenado para memoria unificada de Apple Silicon (series M1/M2/M3/M4). No se documentan requisitos para GPU NVIDIA en esta release.
- Cabe en consumer GPU: no en GPU NVIDIA de consumo por el formato MLX; en Apple Silicon requiere al menos 32 GB de memoria unificada para el pico reportado. La model card menciona variantes GGUF del mismo autor que caben en menos de 16 GB y en 12 GB de VRAM.
- Opciones de despliegue: MLX (`mlx-lm`) con el script incluido `tw_filter/smart_mc_mlx_lm.py`. La model card referencia tambien variantes GGUF para `llama.cpp`.
- Latencia y throughput: prefill de 665,04 tok/s, decode de 38,51 tok/s, primera carga de 4,44 s (valores medidos por el autor en su entorno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-D3-MLX (este) | 35B totales / 3B activos (sin verificar) | no disponible | MMLU-570 87,02% con `--auto-gear` (MLX v2); decode 38,51 tok/s | Apache 2.0 | Hugging Face, formato MLX |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | PPL 7,81; 55,8 tok/s; MMLU-570 88,95% con `--auto-gear` | Apache 2.0 | Hugging Face, GGUF con vision y MTP |
| Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | PPL 8,45; 62,0 tok/s; MMLU-570 88,95% con `--auto-gear` | Apache 2.0 | Hugging Face, GGUF <16 GB con vision |
| Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | 53,2 tok/s; sin vision | Apache 2.0 | Hugging Face, GGUF 11,03 GB |

Las alternativas comparadas son variantes del mismo autor y de la misma familia Qwen4-35B-A3B, por lo que la comparativa se centra en formato y compromisos de tamano. No se dispone de datos de modelos de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La model card indica que la puerta de calidad estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y que el replay de bloque J8 quedo incompleto; la exoneracion fue manual por parte del autor, lo que introduce un riesgo de calidad no validado automaticamente.
- La razon del fallback de asignacion fue que la calibracion no confirmo el orden final de la frontera, lo que sugiere incertidumbre en la distribucion de bits entre capas.
- Es una derivacion de terceros, no una publicacion oficial de Qwen/Alibaba; el soporte y las garantias de calidad son limitados.
- Solo texto: no incluye pesos de vision ni MTP en esta release.
- No se documentan los idiomas soportados ni el contexto maximo; la prueba de decodificacion incremental solo llego a 2071 tokens.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la tasa de rechazo de contenido danino (72,5%) indica que el modelo no es completamente reacio a generar contenido sensible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una derivacion cuantizada conviene verificar las obligaciones de atribucion y las condiciones del modelo base original.
- El formato MLX limita el despliegue a ecosistema Apple; para GPU NVIDIA o servidores x86 se requieren las variantes GGUF del mismo autor.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-D3-MLX
- Variante Speed-D3 Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Coleccion Qwen4-35B-A3B Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF Uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF Original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF Uncensored v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF Original v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12GB IQ2XXS 192E: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX Uncensored SpeedD3 v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
