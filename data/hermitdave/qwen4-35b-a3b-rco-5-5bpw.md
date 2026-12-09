# hermitdave/Qwen4-35B-A3B-RCO-5.5bpw

## Resumen

Qwen4-35B-A3B-RCO-5.5bpw es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un checkpoint en formato MLX (packed affine) pensado para ejecutarse en Apple Silicon mediante el runtime oMLX 0.8.5 o superior, con soporte tanto de texto como de vision (pipeline image-text-to-text). El modelo base es un transformer MoE de tipo `qwen4_exp` con 35B parametros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), 40 capas y un tamano oculto de 2048.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un modelo MoE multimodal de 35B en memoria unificada de Apple Silicon, combinando tecnicas de cuantizacion RCO (precision mixta con reajuste LSQ ponderado por imatrix), offload de tablas PLE a SSD y offload selectivo de expertos. El checkpoint ocupa 52,3 GB en el repositorio y pesa 39,1 GB en pesos efectivos, con una tasa media de 5,5 bits por peso.

La licencia es Apache 2.0, lo que permite uso comercial, y el modelo incorpora una cabeza MTP (multi-token prediction) de una capa para decodificacion especulativa, ademas de un tower de vision. Esta pensado para desarrolladores que trabajan en entornos macOS con chips M-series y necesitan inferencia local de un modelo grande sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4_exp` (VLM, `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 57.077.541.523 (safetensors); 35B nominales segun model card |
| Parametros activos | ~3B (256 expertos enrutados, top-8) + cabeza MTP de 1 capa |
| Longitud de contexto | No disponible (las estimaciones de RAM asumen hasta 32k tokens) |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; 5,5 bpw nominal (5,5062 bpw real) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX packed affine, safetensors, layout runtime oMLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y un tamano oculto de 2048. Cada token activa 8 de los 256 expertos enrutados, lo que resulta en aproximadamente 3B parametros activos sobre 35B totales. Incorpora ademas una cabeza MTP (multi-token prediction) de una capa que actua como borrador de tokens para decodificacion especulativa, con profundidad fija de 1 segun las mediciones del autor. El checkpoint incluye un tower de vision, lo que lo convierte en un modelo vision-lenguaje (VLM).

La cuantizacion RCO aplicada por hermitdave usa un patron de asignacion diferencial: los expertos reciben un ancho uniforme de 5 bits, mientras que los modulos no-expertos reciben un refuerzo de sensibilidad con mayor precision. Las proyecciones de atencion se recuantizaron a 8 bits con group_size 64 (205 tensores, ponderados por imatrix), y las escalas y sesgos se almacenan en BF16 nativo para habilitar la elegibilidad de `hc_fused`. Las tablas PLE (n-gram embeddings) se almacenan en shards con group_size 32 y se dividen en 384 tensores. El checkpoint se produce en layout de texto mlx-lm y luego se convierte a layout runtime oMLX (renombrado de modulos, correccion de configuracion y anadido de ficheros de procesador de vision). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con resultados zero-shot medidos en Arc Challenge, Arc Easy, Hellaswag, Winogrande y MMLU.
- Procesamiento de imagenes: el checkpoint incluye tower de vision y procesador `Qwen4VLProcessor`, con soporte de peticiones de imagen via `/v1/chat/completions` (partes `image_url` de OpenAI) en oMLX.
- Decodificacion especulativa mediante cabeza MTP de 1 capa (profundidad fija 1 medida).
- Carga como modelo de texto en mlx-lm (linea del PR #2140 de ml-explore/mlx-lm) y como modelo vision-lenguaje en oMLX 0.8.5+.
- Soporte de `trust_remote_code` para modelo y tokenizador.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en Mac con 48 GB de memoria unificada: el checkpoint completamente residente ocupa 39,1 GB y cabe en un Mac Studio o MacBook Pro de gama alta, permitiendo generar texto sin GPU dedicada.
- Procesamiento de imagenes en local: con el tower de vision y el procesador incluido, se pueden enviar imagenes a traves de la API compatible con OpenAI de oMLX para tareas de descripcion o respuesta visual, como demuestran las pruebas con sondas de color solido.
- Despliegue en equipos con 16 GB de RAM mediante offload: activando `moe_expert_offload_enabled` con fraccion residente de 0,25 y offload de PLE a SSD, el modelo baja a 9,4 GB de pesos residentes, adecuado para portatiles Apple Silicon con memoria limitada.
- Evaluacion de cuantizaciones y estudios de fidelidad: el repositorio incluye datos de validacion (`validation/`) con PPL de WikiText-2, KL frente al profesor BF16 y resultados zero-shot, utiles para investigadores que comparan tecnicas de cuantizacion.
- Servicio de chat multimodal en local: oMLX expone `/v1/chat/completions` con soporte de imagenes, lo que permite montar un endpoint compatible con OpenAI para prototipos de asistentes que combinan texto e imagen.
- Base para ajuste fino o experimentacion con decodificacion especulativa: la cabeza MTP y el layout oMLX permiten probar tecnicas de aceleracion de decodificacion en Apple Silicon.
- Investigacion sobre offload de expertos: la configuracion de fraccion residente y paginacion desde SSD sirve como banco de pruebas para estudiar el compromiso entre RAM y latencia en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 7,3971 |
| KL vs profesor BF16 | 0,0743 |
| Top-1 vs profesor BF16 | 88,24% (8 filas de 510 tokens) |
| PPL profesor BF16 | 9,3727 |
| PPL cuantizado | 9,4723 |
| Arc Challenge (zero-shot, limite 400) | 0,5675 |
| Arc Easy (zero-shot, limite 400) | 0,8350 |
| Hellaswag (zero-shot, limite 400) | 0,5075 |
| Winogrande (zero-shot, limite 400) | 0,5425 |
| MMLU (zero-shot, limite 400) | 0,5700 |

Validacion de vision: las sondas de 224x224 de color rojo y azul solidos se respondieron correctamente tanto en proceso via mlx-vlm como a traves de oMLX `/v1/chat/completions`. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (memoria unificada Apple Silicon, incluye ~6 GB de margen para KV cache hasta 32k y workspace):
  - Completamente residente: 39,1 GB de pesos, 48 GB de RAM estimados.
  - Offload de PLE a SSD: 26,3 GB residentes, 48 GB de RAM estimados.
  - Offload de PLE + expertos (25% residentes): 9,4 GB residentes, 16 GB de RAM estimados.
- GPU recomendadas: exclusivamente Apple Silicon (mlx-lm y oMLX). No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no aplica; esta disenado para memoria unificada de Mac. Cabe en Mac con 16 GB usando offload agresivo y en Mac con 48 GB de forma completa.
- Opciones de despliegue: oMLX 0.8.5+ (con `model_type_override: vlm`, `trust_remote_code: true`, `mtp_enabled: true`) y mlx-lm con soporte de Qwen4 MoE (PR #2140) y carga por shards indexada.
- Latencia y throughput: con offload de expertos el decode pasa a estar limitado por almacenamiento, con estimacion de un solo digito a decenas bajas de tok/s en NVMe interno (no medido); en modo completamente residente no se proporcionan cifras de throughput. El offload de PLE a SSD con cache caliente tiene una penalizacion estimada de menos del 10-20% en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-5.5bpw | 35B totales, ~3B activos | No disponible (estimado hasta 32k) | Apache 2.0 | MLX packed affine, oMLX | 5,5 bpw, VLM, MTP, offload PLE/expertos |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B totales, ~3B activos | No disponible | Apache 2.0 | MLX packed affine | Variante por defecto de 4,5 bpw, mismo patron RCO |
| mlx-community oQ4e-mtp (Qwen4-35B-A3B) | 35B totales, ~3B activos | No disponible | No disponible | MLX | Referencia de comparacion citada por el autor con los mismos protocolos de PPL y KL |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para completar una comparativa cuantitativa.

## Limitaciones y advertencias

- El checkpoint esta en layout runtime oMLX y requiere oMLX 0.8.5+ o una build de mlx-lm con soporte de Qwen4 MoE (PR #2140); no es directamente cargable en otros runtimes como vLLM, llama.cpp o TGI.
- El uso de vision requiere `trust_remote_code: true` para modelo y tokenizador, lo que implica ejecutar codigo del repositorio.
- Las estimaciones de RAM son calculadas a partir de los bytes de los tensores, no medidas; contextos superiores a 32k necesitan mas memoria.
- El offload de expertos degrada el throughput de forma significativa (decode limitado por almacenamiento) y solo debe usarse cuando la RAM sea la restriccion principal.
- La cabeza MTP se actualizo el 2026-12-07 a la revision upstream; las cifras de throughput son anteriores a esa actualizacion.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados pueden estar sujetos a las condiciones del modelo original Qwen4.
- El modelo tiene 0 likes y 171 descargas, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-5.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4,5 bpw: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- PR de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
