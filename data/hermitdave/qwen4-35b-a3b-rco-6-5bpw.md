# hermitdave/Qwen4-35B-A3B-RCO-6.5bpw

## Resumen

Qwen4-35B-A3B-RCO-6.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un checkpoint en formato MLX (runtime oMLX) que empaqueta los pesos del modelo base en un promedio de 6,5 bits por parametro mediante la tecnica RCO (mixed-precision affine con group_size 64 y refit LSQ ponderado por imatrix). El objetivo es permitir la ejecucion del modelo en Apple Silicon con un consumo de memoria muy inferior al del checkpoint original en BF16, manteniendo una fidelidad medida frente al profesor BF16.

El modelo base es un transformer MoE de tipo `qwen4_exp` (generacion condicional `qwen4_moe`) con 35B parametros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), 40 capas mas una capa MTP (multi-token prediction) y tamano oculto de 2048. Es un modelo vision-lenguaje (pipeline image-text-to-text) con soporte de decodificacion especulativa mediante la cabeza MTP. La cuantizacion conserva todas las proyecciones de atencion en 8 bits y los expertos, MTP y PLE en 6 bits, con normas en BF16.

La relevancia de esta ficha radica en que demuestra una via practica para desplegar un MoE de 35B con vision en equipos de memoria unificada de 24-64 GB, incluyendo tecnicas de offload de tablas PLE y de expertos a SSD. No obstante, es un checkpoint de terceros, no oficial, con validacion limitada y sin datos publicados de benchmarks estandar mas alla de los zero-shot reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4_exp` VLM (`qwen4_moe` conditional generation), 40 capas + 1 capa MTP |
| Parametros totales | 57.331.821.203 (segun safetensors); el autor declara 35B totales |
| Parametros activos | ~3B (256 expertos enrutados, top-8) + cabeza MTP de 1 capa |
| Longitud de contexto | No disponible de forma explicita; las estimaciones de RAM asumen hasta 32k tokens |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), minimo 6 bits; lm_head y atencion 8 bits; expertos, MTP y PLE 6 bits; normas BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX packed affine (safetensors), layout runtime oMLX; tambien cargable en mlx-lm (ruta texto) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 40 capas, hidden size 2048 y 256 expertos enrutados con activacion top-8, lo que resulta en unos 3B parametros activos por token sobre un total declarado de 35B. Incluye una capa adicional de multi-token prediction (MTP) que actua como cabeza de borrador para decodificacion especulativa, y un torre de vision que lo convierte en un modelo image-text-to-text. El checkpoint cuantizado anade hyper-connections (modulos `hc_norm` y `block_inject_weight`) y tablas de embedding n-gram PLE de 17,9 GB.

El proceso de cuantizacion RCO parte del checkpoint en layout texto de mlx-lm y lo convierte al layout runtime de oMLX (renombrado de `model.layers.*` a `language_model.model.layers.*`, `model.visual.*` a `vision_tower.*`, y reempaquetado de los 384 tensores de shards PLE). Las proyecciones de atencion se recuantizan a 8 bits/g64 con ponderacion imatrix (205 tensores), y las escalas se almacenan en BF16 nativo para habilitar la elegibilidad `hc_fused`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen4-35B-A3B y no se detallan en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con ~3B parametros activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el procesador `Qwen4VLProcessor` incluido (`processing_qwen4.py`).
- Decodificacion especulativa con cabeza MTP (profundidad fija 1 medida por el autor) para acelerar la generacion.
- Carga como modelo de texto en mlx-lm (requiere build con soporte Qwen4 MoE, PR #2140) y como VLM en oMLX 0.8.5 o superior.
- Soporte de peticiones de imagen via `/v1/chat/completions` con partes `image_url` de OpenAI en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint permite ejecutar un MoE de 35B con vision en Macs de 24-64 GB de memoria unificada, usando offload de PLE y expertos a SSD cuando la RAM es limitada.
- Prototipado de asistentes multimodales: mediante oMLX 0.8.5+ y el procesador Qwen4VL, se pueden enviar imagenes y texto en peticiones compatibles con la API de OpenAI para construir demos de VQA o descripcion de imagenes.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio de cuantizacion mixta RCO con fidelidad medida (PPL WikiText-2 7,3416, KL 0,0435 frente al profesor BF16), util para investigadores que comparan metodos de compresion.
- Generacion de texto acelerada por MTP: la cabeza de multi-token prediction permite decodificacion especulativa en mlx-lm/oMLX, adecuada para tareas de generacion larga donde el throughput importa.
- Despliegue con restricciones de memoria: con `moe_expert_offload_enabled` y `moe_expert_offload_resident_fraction: 0.25`, el modelo cabe en 24 GB estimados, util para equipos con RAM justa que aceptan latencia ligada al almacenamiento.
- Investigacion en eficiencia de MoE: las tablas PLE con offload por mmap (~50 KB por token) y los expertos enrutados top-8 de 256 permiten estudiar el equilibrio entre memoria residente y velocidad de decodificacion.

## Benchmarks y rendimiento

Datos medidos por el autor de la cuantizacion (no del modelo base):

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 7,3416 |
| KL frente al profesor BF16 | 0,0435 |
| Top-1 frente al profesor BF16 | 91,37% (8 filas de 510 tokens) |
| PPL profesor BF16 | 9,3727 |
| PPL cuantizado | 9,4493 |
| ARC-Challenge (zero-shot, limite 400) | 0,5825 |
| ARC-Easy (zero-shot, limite 400) | 0,8300 |
| HellaSwag (zero-shot, limite 400) | 0,5200 |
| WinoGrande (zero-shot, limite 400) | 0,5400 |
| MMLU (zero-shot, limite 400) | 0,5800 |

Validacion de vision: sondas de color rojo/azul solido de 224x224 respondidas correctamente tanto en proceso con mlx-vlm como a traves de oMLX `/v1/chat/completions`. No se han publicado resultados de benchmarks estandar del modelo base en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para Apple Silicon (memoria unificada), segun el autor:
  - Totalmente residente: 48,7 GB de pesos, 64 GB de RAM minimos estimados.
  - Offload de PLE a SSD: 30,8 GB residentes, 48 GB de RAM estimados.
  - Offload de PLE y expertos (25% de expertos residentes): 10,7 GB residentes, 24 GB de RAM estimados.
- Composicion del checkpoint: 48,7 GB totales = 17,9 GB de tablas PLE n-gram + 26,8 GB de expertos enrutados + 4,0 GB de atencion, embeddings, hyper-connectors, vision y MTP.
- GPU: el checkpoint esta disenado para Apple Silicon (MLX); no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: oMLX 0.8.5+ (ruta VLM con MTP) y mlx-lm con soporte Qwen4 MoE (PR #2140). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con offload de expertos, el autor estima decodificacion ligada al almacenamiento, del orden de un digito a decenas bajas de tok/s en NVMe interno (estimacion no medida); con offload de PLE, penalizacion estimada inferior al 10-20% con cache de paginas caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RCO 6.5bpw) | 35B totales, ~3B activos | No disponible (estimado hasta 32k) | MLX oMLX | Apache 2.0 | PPL WikiText-2 7,3416; incluye vision y MTP |
| mlx-community oQ4e-mtp | No disponible | No disponible | MLX | No disponible | Comparado por el autor con los mismos protocolos; la model card cita la comparacion pero el contenido esta truncado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; profesor de referencia |

No se dispone de datos completos de la comparacion frente a oQ4e-mtp en la informacion proporcionada (la tabla de la model card aparece truncada). No se identifican otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de terceros (hermitdave), no oficial de Qwen; la fidelidad y el mantenimiento dependen del autor.
- La model card indica 35B parametros totales, pero los safetensors reportan 57.331.821.203 parametros; existe una discrepancia entre ambas cifras que conviene verificar.
- La comparacion frente a oQ4e-mtp esta truncada en la informacion disponible; no se pueden extraer conclusiones completas.
- Las cifras de RAM son estimaciones del autor, no minimos medidos; contextos superiores a 32k requieren mas memoria.
- El offload de expertos degrada la decodificacion a un regimen ligado al almacenamiento, con throughput estimado no medido.
- Riesgo de alucinacion inherente al modelo base; no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere confiar en codigo remoto (`trust_remote_code=True`) para modelo y tokenizador, lo que implica riesgo de ejecucion de codigo del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base deben verificarse en su propia model card.
- La actualizacion de pesos MTP del 2026-12-07 no afecta a las cifras de PPL/zero-shot, pero las cifras de throughput son anteriores a esa actualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-6.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm (PR #2140, soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
