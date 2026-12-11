# hermitdave/Qwen4-35B-A3B-RCO-2.5bpw

## Resumen

Qwen4-35B-A3B-RCO-2.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un checkpoint en formato MLX (Apple Silicon) con un ancho de bits medio de 2.52 bpw, obtenido mediante la tecnica RCO (mixed-precision affine quantization con refit LSQ ponderado por imatrix). El modelo base es un transformer MoE de tipo vision-language (`qwen4_exp` / `qwen4_moe`), con 35B parametros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), mas una cabeza MTP (multi-token prediction) de una capa.

El checkpoint esta empaquetado en el layout de runtime de oMLX (0.8.5+) y puede cargarse como modelo vision-language con Lightning MTP; tambien es compatible con mlx-lm (linea del PR #2140) en modo texto. Su interes practico radica en que comprime un modelo de 35B en un repo de 20.9 GB, con opciones de offload de las tablas PLE y de los expertos a SSD que permiten ejecutarlo en equipos Apple Silicon con 16-38 GB de memoria unificada, a costa de latencia en decodificacion.

La relevancia actual es doble: por un lado, demuestra que la cuantizacion agresiva a ~2.5 bpw sobre arquitecturas MoE con tablas n-gram (PLE) es viable con perdida de fidelidad medible pero acotada; por otro, ejemplifica el ecosistema emergente de checkpoints optimizados para hardware de consumo Apple, donde el cuello de botella es la memoria unificada y el ancho de banda de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language (`qwen4_exp` / `qwen4_moe`), 40 capas + 1 capa MTP |
| Parametros totales | 35B (nominal del modelo base); 57.077.541.523 tensores reales en safetensors del checkpoint |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8) |
| Longitud de contexto | No disponible de forma explicita; las estimaciones de RAM asumen hasta 32k tokens de KV cache |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; 2.52 bpw nominal |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX packed affine, layout de runtime oMLX; safetensors; repo de 20.9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, hidden size 2048 y 256 expertos enrutados con activacion top-8, lo que resulta en aproximadamente 3B parametros activos por token sobre un total de 35B. Incluye una cabeza MTP (multi-token prediction) de una capa que actua como borrador especulativo para acelerar la decodificacion. La variante publicada aqui es un VLM (`Qwen4MoeForConditionalGeneration`), con torre de vision y procesador `Qwen4VLProcessor`.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si se documenta es el proceso de cuantizacion: RCO con asignacion mixta de bits (expertos uniformes a 2 bits, modulos no-expertos con sensibilidad incrementada, refit LSQ ponderado por imatrix), escalas y sesgos en BF16 nativo, y reproyecciones de atencion requantizadas a 8-bit/g64 (205 tensores) para corregir el fallback por defecto a 4 bits. Las tablas PLE (n-gram) de 12.8 GB se almacenan en shards con group 32. El checkpoint se convierte del layout texto de mlx-lm al layout de runtime oMLX (renombrados, hiper-conexiones partidas, procesador y configs anadidos). La cabeza MTP se actualizo a la revision upstream "Update MTP weights" y se recuantizo in situ.

## Capacidades

- Generacion de texto y razonamiento en modo texto (via mlx-lm con soporte Qwen4 MoE).
- Procesamiento de imagen y texto (pipeline image-text-to-text) a traves de oMLX 0.8.5+ y el procesador `Qwen4VLProcessor`; validado con sondas de color solido 224x224.
- Decodificacion especulativa mediante cabeza MTP (profundidad fija 1 segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: el checkpoint permite cargar un MoE de 35B en equipos de 16-28 GB de memoria unificada mediante offload de tablas PLE y expertos a SSD, adecuado para prototipado y experimentacion en portatiles y Mac Studio.
- Analisis de imagenes en local: con oMLX 0.8.5+ y `model_type_override: vlm`, se pueden enviar peticiones con partes `image_url` a `/v1/chat/completions` para describir o clasificar imagenes sin salir del equipo.
- Investigacion sobre cuantizacion: el repo incluye numeros de fidelidad medidos (PPL WikiText-2, KL contra teacher BF16, zero-shot) y artefactos en `validation/`, utiles para estudiar el impacto de RCO a 2.5 bpw en arquitecturas MoE.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput en MLX frente a decodificacion autoregresiva estandar.
- Servicio de chat multimodal ligero: desplegable via oMLX con API compatible OpenAI, valido para entornos de desarrollo y demos internas donde no se requiere maxima calidad.
- Benchmarking de offload: la configuracion de fraccion residente de expertos (0.25) y el offload PLE permiten experimentar con el compromiso entre RAM, latencia y throughput en distintos tipos de almacenamiento.

## Benchmarks y rendimiento

Resultados de fidelidad medidos por el autor (cuantizado frente a teacher BF16):

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 10.1061 (teacher BF16: 9.3727) |
| KL vs teacher BF16 (8x510 tokens) | 0.7836 |
| Top-1 agreement vs teacher | 65.22% |
| Arc Challenge (limit 400) | 0.48 |
| Arc Easy (limit 400) | 0.7925 |
| Hellaswag (limit 400) | 0.495 |
| Winogrande (limit 400) | 0.5375 |
| MMLU (limit 400) | 0.48 |

No se han publicado resultados de benchmarks del modelo base sin cuantizar en la informacion disponible, ni comparaciones numericas completas frente a mlx-community oQ4e-mtp (la model card menciona una comparativa con los mismos protocolos, pero el contenido esta truncado).

## Requisitos de hardware

- VRAM/RAM estimada (memoria unificada Apple Silicon, incluye ~6 GB de margen para KV cache hasta 32k):
  - Totalmente residente: 20.85 GB de pesos, minimo estimado 38 GB.
  - Offload PLE a SSD: 8.0 GB residentes, minimo estimado 28 GB.
  - Offload PLE + expertos (25% residentes): 5.0 GB residentes, minimo estimado 16 GB.
- Composicion del checkpoint: 12.8 GB tablas PLE n-gram + 7.0 GB expertos enrutados + 1.0 GB resto (atencion, embeddings, hiper-conectores, vision, MTP).
- GPU: disenado para Apple Silicon (memoria unificada); no hay soporte documentado para CUDA (A100, H100, RTX 4090) en esta informacion.
- Cabe en GPU de consumo Apple: si, en equipos con 16 GB o mas usando offload; 38 GB para carga completa.
- Despliegue: oMLX 0.8.5+ (VLM con MTP) y mlx-lm con soporte Qwen4 MoE (PR #2140) en modo texto; requiere `trust_remote_code=True`.
- Latencia y throughput: no medidos de forma oficial. El autor estima penalizacion de decodificacion <10-20% con offload PLE y cache de paginas caliente; con offload de expertos, decodificacion limitada por almacenamiento (single-digit a low-teens tok/s en NVMe interno, estimacion sin medir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Notas |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-2.5bpw | 35B (3B activos) | no disponible (asume 32k) | MLX, 2.52 bpw | Apache 2.0 | Este checkpoint; offload PLE/expertos |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B (3B activos) | no disponible | MLX, 4.5 bpw | Apache 2.0 | Variante por defecto del mismo autor, mayor fidelidad, mayor huella |
| mlx-community oQ4e-mtp (Qwen4-35B-A3B) | 35B (3B activos) | no disponible | MLX, ~4 bits | Apache 2.0 | Referencia de la comparativa del autor; datos numericos no disponibles |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 safetensors | Apache 2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Perdida de fidelidad medible: PPL WikiText-2 sube de 9.3727 (BF16) a 10.1061, con KL 0.7836 y solo 65.22% de acuerdo top-1 con el teacher; el rendimiento zero-shot cae en varias tareas (MMLU 0.48, Hellaswag 0.495).
- Riesgo de alucinacion incrementado por la cuantizacion agresiva a 2.5 bpw; no recomendado para tareas de alta precision sin validacion.
- Las estimaciones de RAM y throughput son calculos del autor, no mediciones; el rendimiento con offload depende fuertemente del almacenamiento y de la cache de paginas.
- Requiere software especifico: oMLX 0.8.5+ o una build de mlx-lm con soporte Qwen4 MoE (PR #2140); no funciona con llama.cpp, vLLM, TGI ni Ollama segun la informacion disponible.
- Requiere `trust_remote_code=True` para modelo y tokenizer, lo que implica ejecutar codigo del repositorio.
- Solo Apple Silicon: no hay soporte documentado para CUDA ni otras plataformas.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero la cuantizacion puede degradar la calidad por debajo de umbrales aceptables en produccion.
- La model card indica que la comparativa frente a mlx-community oQ4e-mtp esta truncada; no se pueden verificar afirmaciones de superioridad.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-2.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.5 bpw: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- PR de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
