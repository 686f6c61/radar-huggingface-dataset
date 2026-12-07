# Grawnch/Inkling-2-Mini-WV-SM120

## Resumen

Inkling-2-Mini-WV-SM120 es una distribución optimizada del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Grawnch. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado y empaquetado junto con un motor de inferencia propio (`qfn_inkling2_sm120`, versión 1.3.0) específicamente compilado para GPUs NVIDIA Blackwell con arquitecturas `sm_120` y `sm_120a`. El objetivo es permitir la ejecución local de un modelo de mezcla de expertos (MoE) multimodal en GPUs de consumo, incluyendo tarjetas de 16 GB e incluso configuraciones con streaming CPU-GPU de 8 GB.

El paquete resuelve un problema práctico: desplegar un modelo imagen-texto-a-texto con contexto muy largo (hasta 1.048.576 tokens según la configuración) sin necesidad de infraestructura de datacenter. Incorpora decodificación especulativa integrada, un servidor local compatible con las APIs de OpenAI y Anthropic, y un runtime universal (`wv_universal_runtime` 1.5.2) que cubre desde `sm_80` hasta `sm_120a` en Linux y Windows sobre Python 3.13.

La relevancia actual radica en la combinación de tres factores: cuantización agresiva con pérdida de calidad medida y documentada (KLD de 0,0688 frente al profesor de referencia), soporte nativo de visión en BF16 con paridad exacta entre modos de ejecución, y rendimiento medido en hardware Blackwell de consumo (más de 100 tok/s en una RTX 5060 Ti de 16 GB). La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque conviene revisar las condiciones del runtime propietario empaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión + texto), con decodificación especulativa MTP y attention log-scaling |
| Parámetros totales | no disponible (repo de 19,2 GB; pesos del modelo 10,12 GB en el checkpoint cuantizado) |
| Parámetros activos | no disponible (etiquetado como MoE, sin cifra publicada) |
| Longitud de contexto | hasta 1.048.576 tokens (`model_max_length`); modos prácticos de 32K a 128K en 16 GB; 1M verificado en A100 |
| Tipos de cuantización | Pesos cuantizados propietarios (perfil bit-idéntico entre modos); visión en BF16 nativo; KV cache en `bf16` o `q8_global` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards: `embed_head_global`, `layers_00_05` a `layers_18_23`, `mtp_wv63`, `vision_bf16`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal que acepta imágenes y texto como entrada y genera texto. La distribución de Grawnch no reentrena el modelo: aplica cuantización sobre los pesos originales y añade componentes de inferencia. El checkpoint conserva 24 capas organizadas en cuatro shards, una torre de visión en BF16 (`vision_bf16.safetensors`, 636,5 MB) con su proyector, y un módulo de predicción multi-token (`mtp_wv63.safetensors`) que habilita la decodificación especulativa.

La innovación técnica principal está en el runtime: atención con escalado logarítmico (`n_floor=8192`, `alpha=0.1`) que permite extender el contexto hasta 1.048.576 tokens, decodificación especulativa MTP con factor de aceleración medio (`tau`) de 3,8 en contexto de 1M, y un modo de streaming por capas que mantiene el consumo de VRAM por debajo de 6,80 GiB en configuraciones de 8 GB. La cuantización se validó contra el profesor de referencia: perplejidad de 5,398 frente a 5,300 del original sobre 16.376 tokens no vistos, con una concordancia Top-1 del 92,4 %. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida (`chat_template.jinja`).
- Comprensión de imágenes (image-text-to-text) mediante torre de visión BF16 con paridad exacta entre ejecución en GPU y streaming por capas.
- Decodificación especulativa integrada con modos especializados por dominio: código (275 tok/s), matemáticas (340 tok/s), JSON (287 tok/s) y prosa (295 tok/s) en RTX PRO 6000.
- Razonamiento multi-paso y continuación de código larga (hasta 646,9 tok/s en continuación de código de 512 tokens).
- Servidor local compatible con las APIs de OpenAI y Anthropic, incluyendo `image_url`, `image` de Anthropic e `input_image` de Responses.
- Recuperación en contexto extremo: needle-in-a-haystack verificado con 3/3 aciertos en 1M tokens.
- Soporte de batching continuo (hasta B=32 con 1.603,3 tok/s en RTX PRO 6000).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 5060 Ti de 16 GB se obtienen más de 100 tok/s a 128K de contexto, suficiente para procesar documentos extensos con imágenes intercaladas sin salir del equipo local.
- Análisis de documentación técnica con capturas: la torre de visión en BF16 permite interpretar diagramas, tablas e ilustraciones junto al texto, útil para revisar manuales o informes.
- Generación de código en pipelines de CI/CD: el modo especulativo para código (275 tok/s) y la continuación larga permiten autocompletar funciones o tests en herramientas de desarrollo integradas.
- Extracción estructurada de datos: el modo JSON especulativo (287 tok/s) hace viable convertir formularios, facturas escaneadas o capturas en salidas JSON validadas en tiempo real.
- Servidor de inferencia interno: el servidor compatible con OpenAI y Anthropic permite sustituir endpoints en aplicaciones existentes sin cambiar el código cliente, con concurrencia SSE verificada (4 streams en 2,89 s).
- Despliegue en hardware limitado: el modo `8gb_tiered` mantiene 6,55 GiB de pico de VRAM con 123 tok/s especulativos, adecuado para portátiles con GPU de 8 GB.
- Recuperación sobre corpus masivos: la ventana de 1M tokens con recall 3/3 permite consultar repositorios de logs o bases documentales sin fragmentación previa.
- Procesamiento por lotes en servidor: con batching continuo B=32 a 1.603 tok/s, sirve para tareas de clasificación o resumen masivo en un único nodo.

## Benchmarks y rendimiento

Calidad frente al profesor de referencia (validación ciega sobre 16.376 tokens no vistos):

| Métrica | Profesor (FP) | Cuantizado |
|---|---|---|
| KLD | — | 0,068819 |
| Concordancia Top-1 | — | 92,422 % |
| Perplejidad global | 5,30031 | 5,39794 |
| Perplejidad C4 | 10,98 | 11,52 |
| Perplejidad Math | 4,69 | 4,89 |
| Perplejidad Code | 2,116 | 2,123 |
| Perplejidad Chat | 7,24 | 7,10 |

Rendimiento medido en RTX PRO 6000 Blackwell (`sm_120a`, runtime 1.5.1):

| Métrica | Contexto / lote | Valor |
|---|---|---|
| Decodificación simple M=1 | B=1 | 205,17 tok/s |
| Decodificación especulativa (código) | B=1 | 275,18 tok/s |
| Decodificación especulativa (matemáticas) | B=1 | 340,03 tok/s |
| Decodificación especulativa (JSON) | B=1 | 287,52 tok/s |
| Decodificación especulativa (prosa) | B=1 | 294,81 tok/s |
| Continuación de código 512 | B=1 | 646,90 tok/s |
| Continuación de código 2048 | B=1 | 550,11 tok/s |
| Batching continuo | B=4 / B=8 / B=16 | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill S=512 | 512 tokens | 8268,2 tok/s (61,92 ms) |
| Prefill S=2048 | 2.048 tokens | 11868,3 tok/s (172,56 ms) |
| Prefill S=8192 | 8.192 tokens | 12411,1 tok/s (660,06 ms) |
| Prefill S=32768 | 32.768 tokens | 11304,3 tok/s (2898,73 ms) |

Rendimiento en hardware de consumo y contexto extremo:

| Escenario | Hardware | Valor |
|---|---|---|
| `all_vram`, 128K, temp 1.0 | RTX 5060 Ti 16 GB | 101,85 tok/s (13,65 GiB pico) |
| `all_vram`, 128K, temp 0.6 | RTX 5060 Ti 16 GB | ~115–130 tok/s |
| `8gb_tiered` especulativo | GPU 8 GB | 123,05 tok/s (6,55 GiB pico) |
| Servidor HTTP, Chat JSON especulativo | RTX PRO 6000 | 273,8+ tok/s |
| Prefill 1M, KV `bf16` | A100-SXM4-80GB | 994,20 s (1054,7 tok/s), 48,41 GiB |
| Prefill 1M, KV `q8_global` | A100-SXM4-80GB | 1008,15 s (1040,1 tok/s), 30,97 GiB |
| Decodificación 1M, MTP-8 | A100-SXM4-80GB | 14,89 tok/s (`bf16`) / 13,20 tok/s (`q8_global`) |

## Requisitos de hardware

- VRAM para inferencia: 13,65 GiB de pico en modo `all_vram` con 128K de contexto en 16 GB; 6,55 GiB en modo `8gb_tiered`; 30,97 GiB con KV `q8_global` a 1M de contexto; 48,41 GiB con KV `bf16` a 1M.
- GPUs recomendadas: RTX PRO 6000 Blackwell (máximo rendimiento verificado), A100-SXM4-80GB para contexto de 1M, RTX 5060 Ti 16 GB para uso de consumo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (RTX 5060 Ti, RTX 4080/4090 con margen) y en tarjetas de 8 GB mediante streaming por capas.
- Opciones de despliegue: runtime propio `wv_universal_runtime` 1.5.2 con CLI (`python -m wv_runtime.serve`) y servidor `qfn-inkling2-serve` v1.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.13 (`cp313`), CUDA 13.0, PyTorch, wheels SASS precompiladas para `win_amd64` y `linux_x86_64`; kernels específicos para `sm_120`/`sm_120a`.
- Latencia y throughput: prefill de 61,92 ms para 512 tokens y 2.898,73 ms para 32.768 tokens; decodificación de 101,85 a 205,17 tok/s en M=1 según GPU; 1.603,3 tok/s con B=32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120 | MoE, total no disponible | hasta 1.048.576 | Apache-2.0 | Hugging Face, runtime propio |
| thinkingmachines/Inkling-2-Mini (original) | MoE, total no disponible | según modelo base | Apache-2.0 | Hugging Face |
| Alternativas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada; la única comparación documentada es contra el profesor FP del propio modelo base.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: perplejidad un 1,8 % superior en global y un 4,9 % en C4, con concordancia Top-1 del 92,4 % frente al profesor.
- El runtime está compilado exclusivamente para Blackwell (`sm_120`/`sm_120a`); en GPUs anteriores solo funciona mediante el runtime universal `sm_80`–`sm_120a`, con rendimiento no documentado.
- Requiere Python 3.13 y CUDA 13.0, lo que puede entrar en conflicto con entornos de producción existentes.
- El contexto de 1M es funcional pero lento: más de 16 minutos de prefill y menos de 15 tok/s de decodificación en A100.
- No se documentan los idiomas soportados ni evaluaciones de sesgo; se desconoce el comportamiento en castellano.
- Riesgo de alucinación inherente al modelo base; no hay evaluación específica publicada en esta distribución.
- El repositorio incluye wheels SASS precompiladas y código de runtime de terceros; conviene auditar la cadena de suministro antes de desplegar en producción.
- El modelo tiene 235 descargas y 0 likes, con fecha de creación en noviembre de 2026; la madurez y el soporte de la comunidad son limitados.
- La licencia Apache-2.0 cubre los pesos, pero las condiciones del runtime empaquetado no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime universal (wheels): https://huggingface.co/Grawnch/wv-runtime-binaries
- Wheel del instalador: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/wheels/wv_runtime_installer-1.5.2-py3-none-any.whl
