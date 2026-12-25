# Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom

## Resumen

Mellum2.1 12B-A2.5B Thinking es un modelo de lenguaje de arquitectura Mixture of Experts (MoE, 64 expertos, 8 activos) orientado a generacion de codigo y razonamiento, desarrollado por JetBrains. El paquete reseñado, publicado por Kawlyn, no es una version nueva de los pesos, sino un paquete de despliegue para el runtime AMD Loom (`hrx-loom v0.3.0`) que empaqueta el GGUF cuantizado MXFP4 del modelo base `JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF` junto con su configuracion de servidor (`model.json`) para la GPU AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB de VRAM).

El valor anadido del paquete reside en combinar tres optimizaciones: cuantizacion MXFP4 para los expertos MoE, decodificacion especulativa NextN MTP con profundidad `d=3` y una ventana de contexto configurada a 65 536 tokens con atencion por ventana deslizante (SWA) en proporcion 3:1 y escalado global YaRN. La idea es ofrecer una receta lista para ejecutar un modelo MoE de 12B/2.5B en una GPU de gama de consumo de 16 GB.

Los resultados publicados en la model card muestran mejoras medibles frente a `llama.cpp` ROCm sin MTP en la misma GPU, con una carga de modelo un 50 % mas rapida y mejoras de decodificacion de hasta el +48.8 % en escenarios de codigo. El modelo deduce 7.27 GB de pesos GGUF MXFP4 y se sirve mediante `loom-serve` o `lemonade`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 64 expertos con 8 activos; atencion por ventana deslizante 3:1 y escalado global de contexto YaRN |
| Parametros totales | 12B (segun el nombre del modelo; no detallado en la informacion) |
| Parametros activos | 2.5B (segun el nombre del modelo) |
| Longitud de contexto | 65 536 tokens (preset `chat-16gb`, `ctx=65536`) |
| Tipos de cuantizacion | MXFP4 (MoE MXFP4), GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (7.27 GB, archivo `Mellum2.1-12B-A2.5B-Thinking-MTP-MXFP4_MOE.gguf`) |

## Arquitectura y entrenamiento

Mellum2.1 12B-A2.5B Thinking es un modelo MoE de 64 expertos con 8 expertos activos, lo que da 2.5B de parametros activos sobre 12B totales. Emplea atencion por ventana deslizante con ratio 3:1 (tres capas de atencion local por una global) y escalado de contexto global con YaRN, lo que permite alcanzar 65 536 tokens con un coste de atencion reducido. Incluye un modo de razonamiento conmutable (`thinking=toggle`, activado por defecto) y soporte nativo de decodificacion especulativa NextN MTP con profundidad `d=3`.

El paquete de Kawlyn no modifica el entrenamiento, solo aporta los pesos GGUF MXFP4 ya publicados por JetBrains (revision `42f68c5f53975b7b88bd6dca61161ae88dc3c149`, SHA-256 `70aedec8cd44828d5cbe8ec69c1c748db9f41412d01cb6b2a19e7d4067f42d57`) y la configuracion de ejecucion. Segun la model card, el runtime Loom implementa kernels nativos `mxfp4/mxfp4` para los expertos MoE, junto con SWA y MTP; se reportan 90/90 tests de kernels GPU superados (57/59 kernels lanzados cubiertos). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en general y razonamiento de multiples pasos.
- Generacion de codigo (el paquete se etiqueta explicitamente como `coding` y `reasoning`).
- Modo de razonamiento conmutable: `thinking` activado por defecto; se desactiva pasando `"chat_template_kwargs": {"enable_thinking": false}` para respuestas inmediatas.
- Soporte de tool calling / function calling mediante plantilla Hermes (verificado extremo a extremo en Lemonade Server).
- Decodificacion especulativa NextN MTP (`d=3`) integrada en el runtime para acelerar la generacion.
- Ventana de contexto larga (65 536 tokens) con YaRN y atencion por ventana deslizante 3:1.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente de programacion local en estacion de trabajo**: el modelo se sirve con `loom-serve` o Lemonade en una RX 9070 XT de 16 GB, con 65 536 tokens de contexto para autocompletar y revisar archivos o modulos completos sin salir de la maquina.
- **Generacion de codigo en pipelines de integracion**: el soporte de tool calling Hermes y el modo thinking conmutable permiten invocar el modelo desde CI/CD con respuestas rapidas (thinking desactivado) o razonamiento extendido (thinking activado) segun la tarea.
- **Agentes de codigo multi-paso**: la combinacion de tool calling, reasoning y contexto de 65 536 tokens facilita bucles de agente que editan varios ficheros, ejecutan pruebas y consultan herramientas.
- **Razonamiento asistido en documentaciones tecnicas**: la tasa de decodificacion de 185 tok/s medida en el caso `essay` hace viable resumir y explicar documentos largos en la propia GPU.
- **Chat de soporte tecnico sobre base de codigo**: el modo thinking desactivado permite respuestas instantaneas en escenarios conversacionales donde importa la latencia y no se requiere razonamiento profundo.
- **Evaluacion y prototipado de modelos MoE en RDNA4**: el paquete incluye scripts y reportes en `github.com/kawlyn/rx9070xt-loom-models`, util para investigadores que quieran medir MTP, MXFP4 y SWA sobre GPU AMD.
- **Servidor HTTP local con API**: `loom-serve` expone el modelo en `127.0.0.1:8080` con 8 workers, integrable como backend de herramientas locales o entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card para la RX 9070 XT con el preset `chat-16gb` (`ctx=65536, rows=4, prefill=1024, depth=3`), comparando Loom con MTP `d=3` frente a `llama.cpp` ROCm `b12973` sin MTP, con thinking desactivado. Tiempo de carga: 2.47 s frente a 3.70 s (1.50x mas rapido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom decodificacion (tok/s) | llama.cpp decodificacion (tok/s) | Loom prefill (tok/s) | llama.cpp prefill (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 49.0 | 47.6 | 92.5 | 82.3 | 530.7 | 546.4 |
| `essay` | 25.3 | 49.9 | 185.3 | 125.8 | 1343.7 | 681.7 |
| `code` | 24.1 | 45.6 | 207.1 | 139.2 | 1661.5 | 877.1 |
| `1k_pp` | 114.4 | 182.1 | 165.7 | 134.1 | 8975.8 | 5638.8 |
| `2k_dec` | 203.7 | 365.1 | 154.1 | 134.6 | 10019.5 | 5589.6 |
| `8k_pp` | 787.5 | 1104.9 | 191.8 | 127.7 | 10193.5 | 7265.0 |
| `8k_dec` | 694.8 | 1118.5 | 174.8 | 129.5 | 11571.3 | 7187.9 |

Destacan 207.1 tok/s en decodificacion de codigo (+48.8 %), 185.3 tok/s en `essay` (+47.3 %) y 9.0K-11.6K tok/s en prefill (1.40x-1.79x). Se informa de 90/90 tests de kernels GPU superados. La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- **GPU objetivo**: AMD Radeon RX 9070 XT (gfx1201, RDNA4) con 16 GB de VRAM. Es el unico entorno validado en la documentacion disponible.
- **VRAM estimada**: los pesos GGUF MXFP4 ocupan 7.27 GB; el preset de ejecucion usa `--memory_bytes=15000000000` (15 GB) con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`, coherente con una GPU de 16 GB para `ctx=65536`.
- **Ajuste en GPU de consumo**: si, en RX 9070 XT segun la configuracion validada; no se documenta soporte para GPUs NVIDIA u otras gamas.
- **Opciones de despliegue**: `loom-serve` (runtime `hrx-loom v0.3.0`, con preset `chat-16gb`) y Lemonade Server (`lemonade pull Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom`). No se menciona soporte para vLLM, llama.cpp o TGI en este paquete.
- **Latencia y throughput medidos en RX 9070 XT**: TTFT entre 24.1 ms (`code`) y 787.5 ms (`8k_pp`); decodificacion entre 92.5 tok/s (`short`) y 207.1 tok/s (`code`); prefill hasta 11 571.3 tok/s (`8k_dec`).
- **Ajustes recomendados**: `--preset=chat-16gb`, `--device='amdgpu://?completion_spin_ns=4294967295'`, `--workers=8`.

## Comparativa con modelos similares

La informacion disponible solo permite una comparacion directa con un runtime alternativo sobre el mismo modelo y GPU. No se aportan datos de otros modelos de la misma categoria (MoE de ~12B activos 2.5B).

| Alternativa en el mismo modelo/hardware | Metodo | Carga | Decodificacion (`code`) | Prefill (`8k_dec`) | Licencia | Notas |
|---|---|---:|---:|---:|---|---|
| Paquete Loom (este repositorio) | MXFP4 + MTP `d=3` + SWA | 2.47 s | 207.1 tok/s | 11 571.3 tok/s | No aplica (empaquetado Apache 2.0) | Runtime `hrx-loom v0.3.0`, kernels nativos mxfp4 |
| `llama.cpp` ROCm `b12973` | GGUF sin MTP | 3.70 s | 139.2 tok/s | 7187.9 tok/s | No aplica | No usa MTP; thinking desactivado |

Comparacion con modelos alternativos de la misma categoria: no disponible.

## Limitaciones y advertencias

- **Hardware restringido**: la configuracion del paquete esta afinada para RDNA4/gfx1201 (RX 9070 XT, 16 GB). No hay evidencia de funcionamiento validado en NVIDIA ni en otras generaciones de AMD.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la ficha; creado y actualizado el 25 de diciembre de 2026. La produccion debe considerarlo un artefacto muy reciente y poco auditado por la comunidad.
- **Dependencias del runtime**: requiere `hrx-loom v0.3.0` o Lemonade y, por tanto, adopta el soporte y estabilidad de ese runtime.
- **Descarga manual de pesos**: el GGUF no esta en este repositorio; hay que descargarlo de `JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF` fijando la revision `42f68c5f53975b7b88bd6dca61161ae88dc3c149` y validar el SHA-256 indicado.
- **Idiomas no declarados**: la model card no especifica los idiomas soportados; no se debe asumir cobertura multilingue.
- **Sesgos y alucinaciones**: no hay documentacion de evaluaciones de sesgo, seguridad o tasas de alucinacion en la informacion disponible; aplican los riesgos habituales de un modelo de generacion de texto en produccion.
- **Licencia**: el modelo base y la metadata del repositorio declaran Apache 2.0, sin restricciones adicionales documentadas para uso comercial. La licencia de los scripts del repositorio externo no esta especificada.
- **Naturaleza del paquete**: es un paquete de despliegue, no un modelo reentrenado; conviene remitirse a la model card de JetBrains para las limitaciones del modelo base.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom
- Modelo base (JetBrains): https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Repositorio de scripts y reportes: https://github.com/kawlyn/rx9070xt-loom-models
