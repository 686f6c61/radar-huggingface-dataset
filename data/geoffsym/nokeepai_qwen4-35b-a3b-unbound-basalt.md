# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt

## Resumen

`geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt` es un empaquetado cuantizado en MXFP8 de 8 bits del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), un fine-tune de `Qwen/Qwen4-35B-A3B`. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, multimodal (image-text-to-text) y con una ventana de contexto que el ejemplo de despliegue del autor configura en hasta 1.048.576 tokens. El pack lo publica el usuario `geoffsym` usando la libreria de inferencia Basalt (motor de `jesdga95/basalt`), con la misma receta de cuantizacion que `jesdga/Qwen4-35B-A3B-Basalt`.

El interes practico de este repositorio no esta en el modelo en si, sino en el formato: reduce el checkpoint a un unico fichero `.basalt` de 57,50 GiB (61.741.666.870 bytes) con expertos enrutados en MXFP8, proyecciones densas en Q8_0, hyper-connections en int8 y cabezal de salida en int8, ademas de incluir un drafter de decodificacion especulativa (MTP + DFlash 2). Segun las mediciones del autor, permite decodificar a ~95-97 tokens/s con 262K-1M de contexto sobre una GPU consumer Blackwell de 16 GB (RTX 5060 Ti), descargando expertos desde RAM del sistema.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de un millon de tokens puede servirse en una sola GPU de 16 GB con cuantizacion agresiva y offload de expertos, algo impensable hace poco en hardware de consumo. La contrapartida es una dependencia fuerte de un motor propietario (Basalt 0.7.2+), de NVIDIA Blackwell (`sm_120`) y de un unico GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal image-text-to-text, con capas GDN, hyper-connections, n-gram table y capa MTP |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo); 262.144 medido en benchmark |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, tipo 46), Q8_0 (proyecciones densas, shared experts, n-gram table), int8 (hyper-connections hc8, output head), BF16 (vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario de Basalt, 57,50 GiB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de tipo MoE con 35B de parametros totales y 3B activos por token, disenado para tareas multimodales de imagen-texto. La model card del pack menciona componentes especificos: capas de atencion, capas GDN (probablemente una variante de atencion lineal o gated delta network), shared experts, hyper-connections, una n-gram table (PLE, probablemente parameter lookup embedding) y una capa MTP (multi-token prediction) que actua como drafter. El tower de vision se mantiene en BF16 en el pack cuantizado.

El fine-tune `nokeepai/Qwen4-35B-A3B-Unbound` es la variante sobre la que se construye este pack (revision v2.0, publicada el 2026-12-21). No hay informacion en la model card sobre el dataset de entrenamiento, numero de tokens, ni si se aplico RLHF o DPO. La innovacion tecnica destacable del pack es la receta de cuantizacion: los expertos enrutados se redondean una sola vez desde BF16 a MXFP8 sin calibracion, las proyecciones densas usan bloques Q8_0, y se incluye un drafter de decodificacion especulativa (MTP + DFlash 2) que eleva la tasa de aceptacion del draft al 56-58% segun los benchmarks del autor.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imagenes mediante tower de vision en BF16.
- Razonamiento multi-paso y soporte de agentes (inferido del pipeline image-text-to-text y del contexto de 1M tokens; no confirmado explicitamente en la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa integrada mediante capa MTP + drafter DFlash 2.
- Contexto largo de hasta 1.048.576 tokens con KV cache en int8.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1M de tokens de contexto, lo que permite ingerir manuales tecnicos, contratos o informes con figuras y tablas en una sola pasada sin chunking, manteniendo coherencia entre secciones.
- Atencion al cliente multimodal: conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos, con la ventana de contexto larga permitiendo mantener el historial completo de la sesion.
- Generacion de codigo asistida por capturas: el pipeline image-text-to-text permite convertir mockups o diagramas de arquitectura en codigo, aprovechando el tower de vision en BF16 para preservar calidad de OCR.
- Agentes de automatizacion con contexto largo: el modelo puede mantener estado de tareas multi-paso en contextos de cientos de miles de tokens, util para pipelines de agentes que acumulan trazas de herramientas.
- Procesamiento de imagenes medicas o tecnicas en local: al caber en una GPU de 16 GB con offload de expertos a RAM, es viable en estaciones de trabajo sin acceso a la nube, relevante para datos sensibles.
- Evaluacion de modelos y experimentacion en investigacion: el pack cuantizado permite reproducir resultados del modelo completo en hardware consumer, util para comparar recetas de cuantizacion o estudiar el impacto de MXFP8 en calidad.
- Servicio de inferencia de bajo coste: con 95-97 tokens/s de decodificacion en una RTX 5060 Ti, es adecuado para prototipos y demos interactivas donde no se justifica una A100/H100.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 661,5 | 95,5 | 58,5% | 13,94 | 33,58 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 717,5 | 97,5 | 56,6% | 13,94 | 35,60 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,94 GiB segun los benchmarks del autor con `--vision dynamic` y `--vram-reserve-mib 1024`.
- RAM del sistema: ~33,58-35,60 GiB en los benchmarks; el autor indica que en tarjetas de 16 GB los expertos se transmiten desde RAM del sistema sin spill a SSD con 64 GB de RAM de host.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) unicamente; el pack requiere Basalt 0.7.2+ y no arranca en GPUs no Blackwell.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB (medido) y presumiblemente en otras Blackwell de 16 GB o mas (RTX 5070 Ti, 5080, 5090).
- Modo multi-GPU: rechazado en el arranque (peer y layer-split no soportados para packs MXFP8 de Basalt).
- Opciones de despliegue: Basalt (`basalt-inference serve`), con flags `--max-context`, `--kv int8`, `--vision dynamic`, `--vram-reserve-mib`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: prefill 661,5-717,5 t/s; decode 95,5-97,5 t/s; aceptacion de draft 56,6-58,5% (RTX 5060 Ti 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt (este) | 35B (3B activos) | hasta 1.048.576 | `.basalt` MXFP8 | Apache 2.0 | NVIDIA Blackwell, 16 GB VRAM + 64 GB RAM |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (3B activos) | no disponible | safetensors (presumible) | Apache 2.0 | GPU de datacenter o consumer de gama alta |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B (3B activos) | no disponible | `.basalt` NVFP4 | Apache 2.0 | NVIDIA Blackwell |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | safetensors | Apache 2.0 | GPU de datacenter |
| jesdga/Qwen4-35B-A3B-Basalt | 35B (3B activos) | no disponible | `.basalt` MXFP8 | Apache 2.0 | NVIDIA Blackwell |

La comparativa de calidad entre variantes no esta disponible; el autor solo publica metricas de rendimiento de inferencia.

## Limitaciones y advertencias

- Dependencia exclusiva de NVIDIA Blackwell (`sm_120`): el pack no arranca en Ampere, Ada ni Hopper.
- Motor propietario Basalt 0.7.2+: no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible, lo que limita la portabilidad.
- Solo un GPU: los modos multi-GPU peer y layer-split se rechazan en el arranque para packs MXFP8 de Basalt.
- Requiere 64 GB de RAM de host para evitar spill a SSD en tarjetas de 16 GB; con menos RAM el rendimiento se degrada drasticamente.
- La cuantizacion MXFP8 sin calibracion puede introducir perdida de calidad frente al modelo en BF16; no hay benchmarks de calidad publicados que lo cuantifiquen.
- Riesgo de alucinacion: no disponible informacion especifica sobre tasas de alucinacion del modelo base.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- El repositorio versiona los pesos en el mismo nombre de fichero; hay que verificar el SHA-256 (`493f5c07944d5d0d2c1c23f85cdf62715862740d05342fcd7e712223ff5bf449`) para identificar la revision v2.0.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los NOTICE retenidos del modelo base y del fine-tune upstream.
- Capacidad de tool calling y de agentes no confirmada explicitamente en la model card; verificar en la documentacion de Qwen4 antes de usarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt
- Modelo base (fine-tune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 del autor original: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack MXFP8 de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Changelog del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
