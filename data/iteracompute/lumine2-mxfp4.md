# IteraCompute/Lumine2-MXFP4

## Resumen

Lumine2-MXFP4 es una cuantización en precisión mixta MXFP4 del modelo multimodal LumineResearch/Lumine2, desarrollada por IteraCompute. Se trata de un modelo image-text-to-text orientado a agentes que operan en tiempo real sobre entornos gráficos, con control de teclado y ratón mediante un vocabulario de 85 tokens de control. La cuantización reduce el peso de los safetensors de 17,98 GiB (BF16) a 8,53 GiB, un 52,6 % menos, manteniendo intacto en BF16 el codificador visual, las puertas de estado recurrente, el cabezal de acciones y el cabezal de decodificación especulativa MTP.

El modelo base emplea una arquitectura híbrida que combina atención transformer con capas Gated DeltaNet (state-space recurrente con compuertas de decaimiento), e incorpora un codificador visual de 27 bloques con merger. La cuantización se ha realizado con el esquema `mxfp4-pack-quantized` de `compressed-tensors` (group_size=32, escalas E8M0 en uint8), lo que permite ejecutar el mismo checkpoint con kernels nativos W4A4 en Blackwell y con kernels Marlin W4A16 en Ampere, Ada y Hopper, además de ROCm.

Su relevancia actual radica en que permite desplegar un agente multimodal de tiempo real en GPUs de consumo de 12-16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080) o co-ejecutarlo junto a juegos AAA en GPUs de 24-32 GB, algo inviable con el checkpoint BF16. La licencia Apache 2.0 y la publicación de scripts de cuantización y sumas SHA256 facilitan su verificación y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer con capas Gated DeltaNet (state-space recurrente) + codificador visual de 27 bloques con merger; cabezal MTP de decodificación especulativa |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), group_size=32, escalas E8M0 uint8; núcleo protegido en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `mxfp4-pack-quantized`), 2 shards, 8,53 GiB |

## Arquitectura y entrenamiento

El modelo base Lumine2 combina bloques transformer con 24 capas Gated DeltaNet, un mecanismo recurrente con compuertas de decaimiento de estado (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) que se preservan íntegramente en BF16 en esta cuantización. Incluye además un codificador visual de 27 bloques con merger, también en BF16, y un cabezal de decodificación especulativa MTP (`mtp.*`) que permanece sin cuantizar para no degradar la generación especulativa. El vocabulario de salida contiene 85 tokens de control de teclado y ratón, junto con tokens de modo `<|thought_start|>` y `<|action_start|>`.

La cuantización afecta únicamente a las 200 matrices del backbone lingüístico. Para cada bloque de 32 elementos se realiza una búsqueda MSE de tres candidatos de exponente E8M0 (`floor(log2(amax/6)) + {-1, 0, +1}`), seleccionando el que minimiza el error cuadrático de reconstrucción, con un SQNR medio resultante de 18,936 dB. El checkpoint se construyó desde el commit fijado `64536d015fde3c5b519b05b314ada4c64beb646f` del modelo base, con scripts de cuantización publicados en el repositorio de GitHub de IteraCompute. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Control de agente sobre entornos gráficos: emisión de eventos de teclado y ratón mediante un vocabulario dedicado de 85 tokens de control.
- Operación en tiempo real como agente de juego y agente generalista.
- Modo de razonamiento explícito mediante etiquetas think y tokens de acción (`<|action_start|>`).
- Decodificación especulativa con cabezal MTP preservado en BF16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Comprensión de imágenes a través del codificador visual de 27 bloques con merger.

## Casos de uso

- Agentes de juego en tiempo real: el modelo puede emitir eventos de teclado y ratón directamente gracias a su vocabulario de control de 85 tokens, lo que permite integrarlo como controlador de un agente que juega en un entorno gráfico sin capas intermedias de traducción de acciones.
- Co-ejecución con juegos AAA en GPU de consumo: con 8,53 GiB de pesos, deja aproximadamente 9,5 GiB de VRAM libre en GPUs de 24-32 GB, suficiente para ejecutar el juego y el agente simultáneamente en la misma máquina.
- Automatización de escritorio y RPA visual: el modelo puede interpretar capturas de pantalla y generar secuencias de teclado y ratón para completar flujos de trabajo en aplicaciones de escritorio, sustituyendo scripts frágiles basados en coordenadas fijas.
- Asistentes de accesibilidad: control por lenguaje natural de aplicaciones de escritorio mediante la traducción de instrucciones del usuario a eventos de entrada concretos, útil para personas con movilidad reducida.
- Evaluación de agentes generalistas: al ser un checkpoint cuantizado con núcleo visual y de estado intacto en BF16, sirve para medir el impacto de la cuantización MXFP4 frente a BF16 en tareas de agente sin alterar el codificador ni las compuertas recurrentes.
- Despliegue en estaciones de trabajo con GPU de consumo: con soporte Marlin W4A16 en RTX 3090, 4090, 5070 Ti y 5080, permite servir el agente en hardware asequible con vLLM sin necesidad de GPUs de datacenter.
- Prototipado de agentes multimodales en ROCm: la compatibilidad con AMD Instinct permite validar pipelines de agente en infraestructura AMD con el mismo checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SQNR medio de matrices lineales (MXFP4) | 18,936 dB |
| SQNR medio de matrices lineales (NVFP4, referencia) | 20,469 dB |
| Reduccion de VRAM frente a BF16 | 52,6 % |
| Tamano de safetensors BF16 (base) | 17,98 GiB |
| Tamano de safetensors MXFP4 | 8,53 GiB |
| Desglose: tensores MXFP4 + escalas E8M0 | 3,42 GiB |
| Desglose: tensores BF16 protegidos | 5,11 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,53 GiB solo para pesos; el total depende de la ventana de contexto y del estado recurrente, no disponible.
- GPUs Blackwell (SM100+): ejecución con kernels nativos W4A4 FP4 Tensor Core (FlashInfer), incluyendo RTX 5090.
- GPUs Ampere, Ada y Hopper (SM80+): ejecución con kernels Marlin W4A16, incluyendo RTX 3090, RTX 4090, A100, L40S y H100.
- AMD Instinct con ROCm: soportado según la model card.
- Cabe en GPUs de consumo de 12-16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080) para servicio dedicado del agente.
- Despliegue: vLLM es la librería indicada; el formato `compressed-tensors` es específico de vLLM y no se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | VRAM vs BF16 | SQNR medio | Ecosistemas GPU | Licencia |
|---|---|---:|---:|---|---|
| LumineResearch/Lumine2 (BF16) | 17,98 GiB | Baseline | Referencia | 24-32 GB | Apache 2.0 |
| IteraCompute/Lumine2-NVFP4 | 8,73 GiB | -51,5 % | 20,469 dB | Solo Blackwell (group_size=16) | Apache 2.0 |
| IteraCompute/Lumine2-MXFP4 | 8,53 GiB | -52,6 % | 18,936 dB | Blackwell W4A4, Ampere/Ada/Hopper Marlin W4A16, ROCm | Apache 2.0 |

No se dispone de información sobre otros modelos de agente multimodal comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce una pérdida de fidelidad medible: el SQNR medio de 18,936 dB es 1,533 dB inferior al de la variante NVFP4, lo que puede traducirse en degradación en tareas sensibles a la precisión numérica.
- El soporte de kernels nativos W4A4 requiere GPUs Blackwell; en Ampere, Ada y Hopper se ejecuta con Marlin W4A16, con posibles diferencias de rendimiento.
- El formato `compressed-tensors` está ligado a vLLM; no se documenta compatibilidad con otros motores de inferencia.
- Idiomas soportados únicamente inglés y chino; no hay soporte declarado de castellano.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base ni de esta cuantización.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un despliegue comercial.
- El uso como agente de control de teclado y ratón en entornos reales conlleva riesgos de acciones no deseadas; se recomienda sandboxing y supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante NVFP4: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
