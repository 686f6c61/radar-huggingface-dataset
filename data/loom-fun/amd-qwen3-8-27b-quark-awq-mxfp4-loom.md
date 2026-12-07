# loom-fun/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom

## Resumen

El modelo `loom-fun/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint sin modificar `amd/Qwen3.8-27B-Quark-AWQ-MXFP4`. Lo publica el usuario `loom-fun` dentro del ecosistema Loom, un runtime de inferencia orientado a GPUs AMD (ROCm) que busca exprimir el hardware Radeon mediante planificación propia, decodificación especulativa con MTP (multi-token prediction) y un pool de memoria fijo. El objetivo no es tanto ofrecer un modelo nuevo como demostrar que un checkpoint Qwen de 27B cuantizado en MXFP4 y AWQ puede servirse en una GPU de consumo profesional AMD con un rendimiento notablemente superior al de vLLM ROCm.

El modelo base es un Qwen de 27B con capacidades multimodales (pipeline `image-text-to-text`), cuantizado en MXFP4 y AWQ por AMD, con una ventana de contexto nativa de 262.144 tokens. El paquete Loom reduce la capacidad de contexto efectiva a 110.592 tokens en la Radeon AI PRO R9700 (32 GB) por limitaciones del pool de memoria, aunque mantiene intactos pesos, tokenizador y programas. La licencia es MIT, lo que facilita su uso comercial siempre que se respeten las condiciones del modelo base.

Su relevancia actual radica en que ofrece una alternativa práctica a vLLM en hardware AMD: según la model card, Loom alcanza 75,6 tok/s en decodificación de prompt corto (frente a un margen del +594 % sobre vLLM) y 2.397,8 tok/s en prefill de 1k, con una aceptación de tokens especulativos del 69 %. Estos datos, medidos en runners AMD DevLab Dispatch, convierten al paquete en una opción interesante para quienes despliegan modelos Qwen multimodales en Radeon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.8-27B; empaquetado como runtime Loom con decodificación especulativa MTP |
| Parámetros totales | 27B (según el identificador del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; 110.592 tokens efectivos en Radeon AI PRO R9700 (preset `chat-r9700`) |
| Tipos de cuantización | MXFP4 y AWQ (checkpoint base); el paquete Loom sirve los safetensors tal cual |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint `model.safetensors`), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: reutiliza el checkpoint `amd/Qwen3.8-27B-Quark-AWQ-MXFP4`, un Qwen de 27B cuantizado por AMD con Quark en MXFP4 y AWQ. La arquitectura subyacente es un transformer multimodal (entrada de imagen y texto, salida de texto) con una ventana de contexto nativa de 262.144 tokens. El paquete Loom añade una capa de ejecución: programas `.loom` compilados para gfx12 (RDNA 4 / Radeon AI PRO R9700) y una tarjeta `model.json` con presets de memoria y contexto.

La innovación técnica está en el runtime, no en los pesos. Loom emplea decodificación especulativa con MTP (profundidad de borrador 3, igual que vLLM en la comparativa), un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado y una espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 110.592 tokens efectivos en R9700).
- Procesamiento de imagen y texto (`image-text-to-text`): el pipeline declarado admite entradas multimodales.
- Modo thinking opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en la API compatible con OpenAI.
- Decodificación especulativa con MTP para acelerar la generación (aceptación medida del 69 % de tokens borrador).
- Servicio HTTP compatible con el endpoint `/v1/chat/completions`, lo que facilita la integración con clientes OpenAI.
- Soporte de múltiples streams concurrentes (medido con 4 streams, 132,4 tok/s agregados).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional multimodal de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos o imágenes adjuntas gracias a su ventana efectiva de 110.592 tokens en R9700, adecuado para atención al cliente con historial extenso.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos que combinan texto e ilustraciones se pueden procesar en una sola pasada, aprovechando el prefill de 2.835,9 tok/s a 32k.
- Generación de código asistida en local: el modelo base Qwen es competente en código; el paquete Loom permite servirlo en una estación de trabajo con GPU AMD sin depender de la nube.
- Despliegue en hardware AMD de consumo profesional: la Radeon AI PRO R9700 (32 GB) es el objetivo del preset `chat-r9700`, lo que permite montar un servidor de inferencia privado con licencia MIT.
- Prototipado de agentes con múltiples peticiones concurrentes: los 4 streams agregados a 132,4 tok/s permiten atender varias sesiones simultáneas en un solo dispositivo.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a vLLM ROCm con el mismo checkpoint, útil para equipos que deciden su stack de inferencia en AMD.
- Investigación en decodificación especulativa: la aceptación del 69 % con profundidad 3 y MTP ofrece un caso práctico para estudiar el equilibrio entre velocidad y calidad.

## Benchmarks y rendimiento

| Métrica | Loom | % de roofline | Margen vs vLLM |
|---|---|---|---|
| Decode tok/s, prompt corto | 75,6 | 80 % | +594 % |
| Decode tok/s, contexto 2k | 74,0 | 77 % | +592 % |
| Decode tok/s, contexto 32k | 56,0 | 68 % | no disponible |
| Prefill tok/s, documento 1k | 2.397,8 | 55 % | +129 % |
| Prefill tok/s, documento 2k | 3.069,8 | 70 % | +171 % |
| Prefill tok/s, documento 8k | 3.282,9 | 77 % | no disponible |
| Prefill tok/s, documento 16k | 3.123,5 | 76 % | no disponible |
| Prefill tok/s, documento 32k | 2.835,9 | 73 % | no disponible |
| 4 streams, decode agregado | 132,4 | 84 % | +597 % |
| Tokens borrador aceptados (speculative decoding) | 69 % | n/a | n/a |

Metodología: comparación de Loom (hrx-loom 0.3.0, medición del 2026-12-01, run 46755156937) frente a vLLM ROCm 0.18.0 (medición del 2026-11-16, run 43920731237) sobre runners AMD DevLab Dispatch R9700, mismo checkpoint y mismos prompts. vLLM no pudo medir las filas de 8k, 16k y 32k porque su caché KV solo retenía 5.600 tokens. Los valores son la mediana de 3 sesiones (2 en el caso de 4 streams). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el preset `chat-r9700` está dimensionado para 32 GB; el pool de memoria se reserva por adelantado con `--pool_backing=fixed`.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s). La ruta rápida es FP8 WMMA (gfx12).
- GPU no soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) no es objetivo del paquete; gfx11 carece de la ruta rápida FP8 WMMA y se recomienda la tarjeta GGUF Q4_K_M en su lugar.
- Cabe en GPU de consumo: sí, en una Radeon AI PRO R9700 de 32 GB; no se indica compatibilidad con GPUs NVIDIA ni con Radeon de gama menor.
- Opciones de despliegue: `loom-serve` (pipx install `hrx-loom[hf]==0.3.0`) y Lemonade (`lemonade pull loom-fun/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom`).
- Latencia y throughput: 75,6 tok/s de decode en prompt corto, 56,0 tok/s a 32k de contexto, 2.397,8 tok/s de prefill a 1k y 132,4 tok/s agregados con 4 streams.
- Nota: `completion_spin_ns=4294967295` activa la espera activa y consume CPU mientras la GPU trabaja; es la configuración usada en las mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom | 27B | 262.144 nativos / 110.592 efectivos en R9700 | 75,6 tok/s decode, 2.397,8 tok/s prefill 1k (R9700) | MIT | Hugging Face, 67 descargas |
| amd/Qwen3.8-27B-Quark-AWQ-MXFP4 (modelo base) | 27B | 262.144 | no disponible | no disponible en la información | Hugging Face (AMD) |
| vLLM ROCm 0.18.0 sirviendo el mismo checkpoint | 27B | limitado a 5.600 tokens de caché KV en la medición | ~10,9 tok/s decode (derivado del margen +594 %) | n/a (runtime) | open source |
| Versión GGUF Q4_K_M del mismo modelo | 27B | no disponible | no disponible | no disponible | mencionada en la model card para Strix Halo |

La comparativa se limita a variantes del mismo checkpoint y al runtime alternativo; no se dispone de datos de otros modelos Qwen de 27B ni de alternativas multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado a hardware AMD gfx12; en Strix Halo (gfx1151) no funciona la ruta rápida y no se ha medido.
- La ventana de contexto efectiva en R9700 se reduce a 110.592 tokens frente a los 262.144 nativos, por el dimensionado del pool de memoria.
- vLLM no pudo medir contextos de 8k, 16k y 32k por una caché KV de solo 5.600 tokens; los márgenes frente a vLLM en esas filas no están disponibles.
- Las mediciones se hicieron en runners DevLab Dispatch que difieren entre sesiones y sin registrar el dispositivo exacto; la reproducibilidad puede variar.
- La espera activa (`completion_spin_ns`) consume CPU de forma continua durante la inferencia, lo que puede afectar a despliegues con CPU limitada.
- No se han publicado datos de sesgos, alucinación ni calidad multilingüe; el modelo base Qwen puede presentar los sesgos habituales de los LLM entrenados con datos web.
- La licencia MIT del paquete no exime de verificar las condiciones del checkpoint base de AMD y de Qwen.
- El paquete tiene 0 likes y 67 descargas, lo que indica una validación comunitaria muy limitada.
- No se dispone de información sobre tool calling, capacidades de agente ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom
- Modelo base: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Medición vLLM (run 43920731237): https://github.com/loom-fun/loom-skills/actions/runs/43920731237/job/133487104076
- Medición Loom (run 46755156937): https://github.com/loom-fun/loom-skills/actions/runs/46755156937
