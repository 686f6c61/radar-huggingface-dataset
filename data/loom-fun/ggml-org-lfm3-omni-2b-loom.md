# loom-fun/ggml-org-LFM3-Omni-2B-loom

## Resumen

LFM3-Omni-2B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `LFM3-Omni-2B-Q4_K_M.gguf` del repositorio `ggml-org/LFM3-Omni-2B-GGUF`. Lo publica el usuario `loom-fun` como parte del ecosistema Loom, una pila de inferencia para GPUs AMD que compite con llama.cpp en el mismo hardware. No es un modelo nuevo: es una envoltura de inferencia optimizada para dos aceleradores concretos, la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es LFM3-Omni-2B, un modelo de 2 mil millones de parametros con capacidad omni (texto y, por el nombre, otras modalidades) desarrollado por Liquid AI, aqui cuantizado a Q4_K_M. El paquete Loom anade presets de ejecucion, comandos de servicio (`loom-serve`) y mediciones de rendimiento frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF.

Su relevancia es practica: demuestra que una pila alternativa puede superar a llama.cpp en decodificacion y prefill sobre hardware AMD consumer y profesional, con incrementos medidos de entre el 7 % y el 49 % segun la metrica. La licencia del paquete es MIT, aunque la del modelo base debe verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de Liquid AI; detalles no incluidos en la informacion) |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32k medido en las pruebas; limite maximo no disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no disponible en la informacion |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM3-Omni-2B (transformer, MoE, hibrido u otra). Solo se sabe que es un modelo de 2B parametros publicado por Liquid AI bajo el identificador `LiquidAI/LFM3-Omni-2B` y que el checkpoint usado aqui es la cuantizacion Q4_K_M generada por `ggml-org`. El sufijo "Omni" sugiere capacidades multimodales, pero no se detalla que modalidades cubre.

Respecto al entrenamiento, no hay datos en la informacion proporcionada sobre numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el GGUF no incluye cabeza MTP (multi-token prediction) y que no existe un drafter publicado para este modelo exacto, lo que descarta la decodificacion especulativa en las pruebas realizadas. El paquete Loom en si no modifica los pesos: solo aporta presets de ejecucion, gestion de memoria (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking` (desactivado por defecto en el ejemplo de la model card).
- Procesamiento de prompts largos: se han medido prefills de hasta 32k tokens.
- Servicio concurrente: soporta al menos 4 peticiones en paralelo con decodificacion agregada.
- Capacidades omni del modelo base: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"` y se sirve con `loom-serve`, ofreciendo una API compatible con OpenAI en `127.0.0.1:8080` sin dependencias de la nube.
- Prototipado rapido en Strix Halo: con 168,8 tok/s de decodificacion en contexto corto, es adecuado para iterar sobre prompts y plantillas de chat en una APU sin GPU dedicada.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido de 5.855 tok/s a 32k permite indexar o resumir documentos largos en una sola pasada.
- Servicio multiusuario ligero: con 609,6 tok/s agregados en 4 streams, puede atender a un equipo pequeno en una unica Radeon AI PRO R9700 de 32 GB.
- Evaluacion comparativa de pilas de inferencia: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Despliegue en entornos con requisito de licencia permisiva: el paquete es MIT, lo que facilita su integracion en herramientas internas, siempre que se verifique la licencia del modelo base.
- Chat con razonamiento conmutable: activando o desactivando `enable_thinking` se puede alternar entre respuestas rapidas y respuestas con cadena de razonamiento segun la tarea.

## Benchmarks y rendimiento

Rendimiento de Loom frente a la mejor configuracion de llama.cpp (ROCm b1374 o Vulkan b12211) sobre el mismo GGUF, en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, 216 GB/s, 59 TFLOP/s):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 168,8 | +7 % | 85 % |
| Decode, contexto 2k | 161,4 | +8 % | 84 % |
| Decode, contexto 32k | 124,1 | +7 % | 85 % |
| Prefill, documento 1k | 7759,0 | +49 % | 39 % |
| Prefill, documento 2k | 7512,6 | +38 % | 38 % |
| Prefill, documento 8k | 7647,2 | +37 % | 41 % |
| Prefill, documento 16k | 6788,8 | +33 % | 38 % |
| Prefill, documento 32k | 5855,0 | +35 % | 37 % |
| 4 streams, decode agregado | 609,6 | +36 % | 80 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Los resultados de la Radeon AI PRO R9700 (gfx1201, 32 GB) aparecen truncados en la informacion disponible; solo consta el inicio de la tabla ("decode to...") sin cifras. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La metodologia indica medianas de 6 sesiones (4 para los 4 streams), mediciones del 13 de noviembre de 2026 para llama.cpp y del 30 de noviembre de 2026 para Loom, sin barrido de ajustes en ninguno de los dos motores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de 2B parametros ocupa aproximadamente 1,5-2 GB de pesos, pero la informacion no confirma la cifra ni el consumo del pool de memoria.
- GPU soportadas oficialmente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA; el paquete esta orientado a AMD via ROCm.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun/ggml-org-LFM3-Omni-2B-loom`). No se menciona compatibilidad con vLLM, Ollama o TGI.
- Ajustes de servicio: `--pool_backing=fixed` reserva el pool de memoria por adelantado y `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo, 168,8 tok/s de decodificacion en contexto corto y 7.759 tok/s de prefill en documentos de 1k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-loom (este paquete) | 2B | hasta 32k medido | GGUF Q4_K_M + Loom | MIT (paquete) | Optimizado para Strix Halo y R9700 |
| ggml-org/LFM3-Omni-2B-GGUF | 2B | no disponible | GGUF | no disponible | Mismo checkpoint sin envoltura Loom; ejecutable con llama.cpp |
| llama.cpp ROCm b1374 / Vulkan b12211 | n/a | 64k / 36k configurados | n/a | MIT | Motor de referencia; Loom lo supera entre un 7 % y un 49 % en las metricas medidas |

No se dispone de datos sobre otros modelos de 2B comparables (Qwen, Gemma, Llama) en la informacion proporcionada, por lo que la comparativa se limita al mismo checkpoint y al motor de referencia.

## Limitaciones y advertencias

- El paquete esta especializado en dos GPUs AMD concretas; no hay garantia de funcionamiento en otro hardware, y no se documenta soporte para NVIDIA.
- Solo se ofrece la cuantizacion Q4_K_M; no hay variantes Q8, F16 ni otras en la informacion disponible.
- La decodificacion especulativa no esta disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Los resultados de la Radeon AI PRO R9700 estan incompletos en la model card, por lo que no se puede verificar su rendimiento.
- Las mediciones se hicieron en runners de AMD DevLab con sesiones distintas para Loom y llama.cpp, y los propios autores senalan que los runners difieren entre sesiones; los margenes dentro de +-3 % se consideran empate.
- No hay datos sobre sesgos, tasa de alucinacion ni calidad multilingue del modelo base.
- La licencia MIT cubre el paquete Loom, pero la licencia del modelo base LFM3-Omni-2B no se especifica en la informacion; conviene verificarla antes de un uso comercial.
- El modo de razonamiento esta desactivado por defecto en el ejemplo de la model card; hay que activarlo explicitamente con `enable_thinking`.
- No se han publicado resultados de benchmarks academicos, por lo que no se puede evaluar la calidad del modelo frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/ggml-org-LFM3-Omni-2B-loom
- Modelo base en GGUF: https://huggingface.co/ggml-org/LFM3-Omni-2B-GGUF
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (llama.cpp, run 43390795404): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975639
- Ejecucion de Loom (run 46492816740): https://github.com/loom-fun/loom-skills/actions/runs/46492816740
