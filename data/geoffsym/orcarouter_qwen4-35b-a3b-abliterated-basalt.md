# geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt

## Resumen

OrcaRouter Qwen4 35B A3B para Basalt es un paquete de pesos cuantizados (packs `NVFP4` y `MXFP8`) del modelo `orcarouter/Qwen4-35B-A3B-abliterated`, un fine-tune "abliterated" de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `geoffsym` en Hugging Face y su proposito no es entrenar un modelo nuevo, sino ofrecer conversiones optimizadas para el motor de inferencia Basalt (proyecto de `jesdga95`) sobre GPUs NVIDIA Blackwell (`sm_120`).

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token (denotado A3B), con capacidad multimodal image-text-to-text y una ventana de contexto que el paquete anuncia hasta 1.048.576 tokens (1M). La variante "abliterated" elimina las direcciones de rechazo del fine-tune original, algo relevante para quien necesite un modelo sin filtros de seguridad en investigacion.

Su relevancia practica radica en el empaquetado: los packs Basalt incluyen un drafter DFlash 2 y la capa MTP del checkpoint para decodificacion especulativa, y permiten servir el modelo en una unica GPU Blackwell de 16 GB con streaming de expertos desde RAM del sistema. El repositorio ocupa 158,1 GB y acumula 4.603 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo con `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 (32,02 GiB) y MXFP8 (57,62 GiB); KV cache en fp16 o int8; proyecciones densas Q8_0; hyper-connections `hc8`; output head int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (packs propietarios del motor Basalt) |
| Tamano del repo | 158,1 GB |
| Libreria | basalt (requiere Basalt 0.7.0+; MXFP8 requiere 0.7.2+) |
| Hardware objetivo | NVIDIA Blackwell (`sm_120`) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 35B parametros totales y 3B activos, disenado para inferencia eficiente: solo se computan los expertos enrutados por token, lo que reduce el coste frente a un modelo denso del mismo tamano. La model card cita proyecciones de atencion, GDN (gated delta network, un mecanismo de atencion lineal) y shared-expert, lo que indica una arquitectura hibrida que combina atencion clasica con capas recurrentes lineales. Tambien menciona "hyper-connections" (`hc8`), un mecanismo de conexiones residuales extendidas, y una "n-gram table" (`--ple-q`), probablemente una tabla de prediccion por n-gramas para el drafter.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; la model card no los incluye. El fine-tune "abliterated" proviene de `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`; la tecnica de "abliteration" elimina direcciones de rechazo en el espacio de activaciones, algo que conviene tener en cuenta por implicaciones de seguridad.

La innovacion destacable de este paquete es el empaquetado para Basalt: incluye la capa MTP (multi-token prediction) actualizada de Qwen (publicada el 2026-12-07) y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`, habilitando decodificacion especulativa con tasas de aceptacion del 55-69% segun los benchmarks del autor. El pack NVFP4 usa escalas por minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), lo que anade ~0,007 KLD (0,4% top-1) respecto al pack calibrado.

## Capacidades

- Generacion de texto y razonamiento multietapa, con soporte de modo "thinking" mediante etiquetas think (heredado de la familia Qwen4).
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto (pipeline `image-text-to-text`, flag `--vision dynamic`).
- Generacion de codigo y matematicas (capacidades estandar de la familia Qwen4).
- Soporte de tool calling / function calling, previsible por su origen Qwen4, aunque no se detalla en la model card.
- Capacidades de agente y razonamiento multi-paso gracias a la ventana de contexto de hasta 1M tokens.
- Decodificacion especulativa integrada mediante drafter DFlash 2 y capa MTP, con aceptacion del 55-69%.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- La variante "abliterated" reduce los rechazos del modelo, lo que amplia el rango de respuestas generadas.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1M tokens de contexto con entrada multimodal, adecuado para revision de contratos, informes tecnicos o expedientes con figuras y tablas, donde un modelo de contexto corto requeriria troceado.
- Asistente de codigo en produccion: con tool calling y 3B parametros activos, puede integrarse en pipelines de CI/CD o IDE para autocompletado, revision de PRs y generacion de tests con coste de inferencia bajo.
- Agentes autonomos multi-paso: la combinacion de contexto de 1M tokens, razonamiento y tool calling permite mantener trazas largas de herramientas y observaciones sin perder el hilo.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y posible adjunto de capturas o documentos, servido en una unica GPU Blackwell de 16 GB con streaming de expertos.
- Investigacion en seguridad y alineacion: la variante abliterated es util para estudiar comportamiento sin filtros de rechazo, comparar respuestas frente al modelo original y analizar sesgos.
- Prototipado en hardware consumer: con el pack NVFP4 (32 GiB) y streaming desde 64 GB de RAM, es viable experimentar con un MoE de 35B en una RTX 5060 Ti de 16 GB, algo impracticable con pesos BF16.
- Generacion de codigo asistida por vision: a partir de capturas de pantalla, diagramas o errores en imagen, el modelo puede generar el codigo o la correccion correspondiente.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47 y 0.7.3.573:

| Pack | Contexto | KV | Profundidad prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 262.144 | fp16 | 2.048 | 1.786,8 | 167,9 | 63,9% | 13,99 | 22,12 |
| NVFP4 | 1.048.576 | int8 | 2.048 | 1.858,9 | 184,2 | 68,6% | 13,99 | 22,30 |
| MXFP8 | 262.144 | fp16 | 2.048 | 750,8 | 94,4 | 59,1% | 13,94 | 31,68 |
| MXFP8 | 1.048.576 | int8 | 2.048 | 789,5 | 94,7 | 55,8% | 13,95 | 33,66 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo cita comparativas de precision del pack NVFP4 frente a la regla por defecto de NVIDIA Model Optimizer, sin cifras concretas.

## Requisitos de hardware

- VRAM minima: ~14 GiB en Blackwell con streaming de expertos desde RAM (medido en RTX 5060 Ti 16 GB).
- RAM del sistema: ~22 GiB para NVFP4 y ~32-34 GiB para MXFP8; el autor indica que con 64 GB de RAM no hay spill a SSD.
- GPU recomendadas: cualquier NVIDIA Blackwell (`sm_120`), como RTX 5060 Ti, RTX 5070/5080/5090 o B200. No funciona en arquitecturas anteriores (Ampere, Ada) por el uso de instrucciones NVFP4/MXFP8.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB como la RTX 5060 Ti, con streaming de expertos.
- Despliegue: exclusivamente mediante `basalt-inference serve` (Basalt 0.7.0+ para NVFP4, 0.7.2+ para MXFP8). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Single-GPU: los packs MXFP8 solo corren en una GPU Blackwell; los modos multi-GPU peer y layer-split se rechazan al arrancar.
- Throughput medido: 168-184 t/s de decode en NVFP4 y 94 t/s en MXFP8 con prompt de 2.048 tokens; prefill de 750-1.859 t/s.
- Latencia: no disponible de forma explicita; puede estimarse a partir del throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrcaRouter Qwen4 35B A3B (Basalt, este) | 35B / 3B activos | 1M tokens | Apache 2.0 | Packs `.basalt` para Blackwell |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | 1M tokens (segun familia Qwen4) | Apache 2.0 | Safetensors en HF, ecosistema amplio |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B / 3B activos | No disponible | Apache 2.0 | Safetensors en HF |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B activos | 1M tokens | Apache 2.0 | Packs `.basalt` para Blackwell |

La diferencia clave frente al modelo base y al fine-tune sin empaquetar es el formato: los `.basalt` solo se sirven con el motor Basalt en Blackwell, mientras que los safetensors son compatibles con vLLM, TGI y otras herramientas. Frente a `jesdga/Qwen4-35B-A3B-Basalt`, este paquete aplica el fine-tune abliterated y usa escalas por minimos cuadrados en NVFP4 en lugar de calibracion oficial.

## Limitaciones y advertencias

- La variante "abliterated" elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas daninas o inapropiadas; no es recomendable en produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion estandar en modelos de 35B/3B activos; no hay evaluaciones de fiabilidad publicadas.
- El pack NVFP4 no usa la calibracion oficial de expertos (requiere BF16 en vLLM, no posible en el hardware del autor), lo que anade ~0,007 KLD y 0,4% de caida en top-1 frente al pack calibrado.
- Dependencia total del motor Basalt y de GPUs NVIDIA Blackwell (`sm_120`); no hay portabilidad a otros backends ni a hardware anterior.
- Los packs MXFP8 no admiten multi-GPU (peer ni layer-split), limitando el escalado.
- Idiomas soportados no documentados en la model card; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- El rendimiento en contexto de 1M tokens no se ha medido en calidad, solo en throughput; la degradacion por longitud no esta cuantificada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt
- Modelo base (fine-tune abliterated): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
