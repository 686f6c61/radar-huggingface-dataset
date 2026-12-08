# hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw

## Resumen

Qwen4-35B-A3B-MLX-RCO-4.5bpw es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un modelo de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), empaquetado en formato MLX para su ejecución en Apple Silicon. El checkpoint está pensado para cargarse tanto en oMLX 0.8.5+ como modelo de visión-lenguaje (VLM) con decodificación especulativa Lightning MTP, como en mlx-lm (linaje PR #2140) como modelo de texto.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 35B en hardware de consumo de Apple Silicon mediante técnicas combinadas de cuantización mixta (RCO, 4.5 bpw nominal), offload de tablas PLE a SSD y offload de expertos, reduciendo el requisito de memoria desde 48 GB (totalmente residente) hasta 16 GB en el modo más agresivo. El checkpoint ocupa 35,2 GB en disco (12,8 GB de tablas PLE n-gram + 18,6 GB de expertos enrutados + 3,8 GB de atención, embeddings, visión y MTP).

El repositorio incluye código de procesador personalizado (Qwen4VLProcessor) que requiere `trust_remote_code`, y el pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada multimodal de imagen y texto a través de la API compatible con OpenAI de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp VLM (qwen4_moe conditional generation), transformer MoE con cabecera MTP de 1 capa |
| Parametros totales | 57.077.541.523 (pesos en safetensors); 35B nominales según model card |
| Parametros activos | ~3B (256 expertos enrutados, top-8) + cabecera MTP de 1 capa |
| Longitud de contexto | no disponible (las estimaciones de RAM asumen ≤32k tokens de KV cache) |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), 4.5 bpw nominal, 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, layout oMLX runtime) |
| Capas | 40 (+1 capa MTP) |
| Tamano oculto | 2048 |
| Tamano del repo | 114,8 GB |
| Libreria | mlx-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, tamaño oculto de 2048 y 256 expertos enrutados con activación top-8 por token, lo que resulta en aproximadamente 3B parámetros activos sobre 35B totales. Incluye una cabecera de predicción multi-token (MTP) de una capa que actúa como borrador especulativo para decodificación acelerada, y un componente de visión (vision_tower) que habilita la entrada de imágenes. La arquitectura se designa como `qwen4_exp` VLM con clase `Qwen4MoeForConditionalGeneration`.

La cuantización RCO (mixed-precision affine) se produjo originalmente en layout de texto de mlx-lm y este repositorio la convierte al layout de runtime de oMLX mediante renombrado de módulos y correcciones de configuración, sin alterar los pesos del backbone. Las proyecciones de atención se recuantizaron a 8-bit/g64 (205 tensores, ponderados por imatrix) para corregir el fallback por defecto a 4-bit. Las escalas y biases se almacenan en BF16 nativo para habilitar la elegibilidad de hc_fused. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, con resultados medidos en benchmarks zero-shot (ARC, HellaSwag, Winogrande, MMLU).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante Qwen4VLProcessor, con soporte de peticiones de imagen a través de `/v1/chat/completions` usando partes `image_url` de OpenAI.
- Decodificación especulativa mediante cabecera MTP (Lightning MTP, profundidad fija 1) en oMLX 0.8.5+.
- Carga como modelo de texto en mlx-lm con soporte Qwen4 MoE (linaje PR #2140) y carga de shards basada en índice.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: offload de tablas PLE a SSD y offload de expertos MoE configurables para reducir el uso de RAM.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con el modo de offload PLE a SSD el modelo requiere 32 GB de RAM y mantiene los pesos de expertos residentes, lo que permite ejecutar un MoE de 35B en equipos Apple Silicon de gama alta sin GPU dedicada.
- Prototipado de asistentes multimodales en local: el soporte de peticiones con `image_url` a través de la API compatible con OpenAI de oMLX permite construir demos de descripción de imágenes y respuesta a preguntas visuales sin salir del equipo.
- Evaluación de cuantizaciones para investigación: los datos de fidelidad medidos (PPL 7,3922 en WikiText-2, KL 0,0992 frente al profesor BF16, top-1 87,21%) permiten comparar esta cuantización RCO con alternativas como oQ4e-mtp en condiciones controladas.
- Despliegue de bajo consumo en hardware con restricción de VRAM: el modo de offload de expertos (25% residentes, 16 GB de RAM) hace viable la ejecución en equipos con memoria ajustada, a costa de un throughput ligado al almacenamiento (single-digit a low-teens tok/s estimados en NVMe interno).
- Experimentación con decodificación especulativa: la cabecera MTP de profundidad 1 permite medir el impacto del borrador especulativo en latencia y throughput sobre Apple Silicon.
- Generación de texto con contexto medio (hasta 32k tokens): las estimaciones de RAM incluyen 6 GB de headroom para KV cache en ese rango, adecuado para tareas de resumen y análisis de documentos de longitud moderada.

## Benchmarks y rendimiento

Datos de fidelidad medidos por el autor (WikiText-2 PPL a contexto 2048; KL frente al profesor BF16 en 8 filas de 510 tokens; zero-shot con límite 400):

| Métrica | Este quant (RCO 4.5bpw) | oQ4e-mtp |
|---|---|---|
| PPL (WikiText-2 completo) | 7,3922 | 7,3605 |
| KL vs BF16 | 0,0992 | 0,0827 |
| Top-1 agreement | 87,21% | 88,53% |
| ARC-Challenge | 0,5600 | 0,5800 |
| ARC-Easy | 0,8325 | 0,8275 |
| HellaSwag | 0,5075 | 0,5150 |
| WinoGrande | 0,5675 | no disponible |
| MMLU | 0,5800 | no disponible |

PPL del profesor BF16: 9,3727 frente a 9,5560 del quant. Validación de visión: sondas de color rojo/azul sólido de 224×224 respondidas correctamente tanto en proceso vía mlx-vlm como a través de `/v1/chat/completions` de oMLX.

## Requisitos de hardware

- VRAM/RAM estimada (memoria unificada Apple Silicon, incluye ~6 GB de headroom para KV cache ≤32k y workspace):
  - Totalmente residente: 35,2 GB de pesos, mínimo estimado 48 GB de RAM.
  - Offload PLE a SSD: 22,4 GB residentes, mínimo estimado 32 GB de RAM.
  - Offload PLE + expertos (25% residentes): 8,5 GB residentes, mínimo estimado 16 GB de RAM.
- GPU recomendadas: Apple Silicon con memoria unificada según el modo (48, 32 o 16 GB). No se especifican GPU NVIDIA en la información disponible.
- Cabe en consumer GPU: no disponible para NVIDIA; en Apple Silicon, sí en configuraciones de 32 GB o 48 GB según el modo de offload.
- Opciones de despliegue: oMLX 0.8.5+ (VLM con MTP) y mlx-lm (linaje PR #2140). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos de forma definitiva. El autor estima una penalización de decodificación del <10-20% con offload PLE y caché de página caliente, y single-digit a low-teens tok/s con offload de expertos sobre NVMe interno (estimaciones no medidas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este quant (RCO 4.5bpw) | 35B totales / ~3B activos | no disponible | 7,3922 | 0,0992 | apache-2.0 | Hugging Face (844 descargas) |
| mlx-community oQ4e-mtp | 35B totales / ~3B activos | no disponible | 7,3605 | 0,0827 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | 9,3727 (profesor) | referencia | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` tanto para el modelo como para el tokenizador, lo que implica ejecutar código personalizado del repositorio (processing_qwen4.py, qwen4_detector.py).
- El soporte en mlx-lm depende de un build con Qwen4 MoE (linaje PR #2140) y carga de shards basada en índice; no funciona en versiones estándar sin ese soporte.
- El offload de expertos convierte la decodificación en un proceso ligado al almacenamiento, con throughput potencialmente muy bajo en discos externos o caché fría.
- Las cifras de rendimiento con offload son estimaciones del autor, no medidas; el throughput publicado es anterior a la actualización de pesos MTP del 2026-12-07.
- El modelo base puede presentar sesgos y alucinaciones; no se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y el cumplimiento de las condiciones de Qwen.
- El repositorio ocupa 114,8 GB, lo que exige espacio en disco considerable incluso si los pesos residentes son menores.
- El contexto máximo no está documentado; las estimaciones de memoria asumen ≤32k tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-lm (PR #2140): https://github.com/ml-explore/mlx-lm
- oMLX: no disponible
- Paper: no disponible
- Blog o demo: no disponible
