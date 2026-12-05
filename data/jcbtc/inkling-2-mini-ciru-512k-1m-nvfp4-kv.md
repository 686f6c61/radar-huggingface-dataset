# jcbtc/Inkling-2-Mini-CIRU-512K-1M-NVFP4-KV

## Resumen

Inkling 2 Mini · CIRU Blackwell Edition v3 es una cuantización optimizada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario jcbtc. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de visión y texto, y esta edición lo reempaqueta en pesos NVFP4 (formato de 4 bits de NVIDIA para arquitecturas Blackwell) junto con un stack de inferencia específico para la GPU RTX 5090 (sm_120) mediante vLLM. El resultado son 26.388.647.472 parámetros totales en un repositorio de 37,8 GB, con licencia Apache 2.0.

La propuesta central de esta edición es habilitar contexto largo (512K y hasta 1M de tokens) en una única GPU de consumo con 32 GiB de memoria GDDR7, algo que el modelo original en BF16 no permitiría. Para lograrlo combina cuantización NVFP4 en determinadas capas, INT8 por fila en `lm_head`, FP8 E4M3 por fila en atención, y decodificación especulativa DFlash 2 integrada en el grafo. Según la model card, el stack completo ahorra 3,18 GiB de VRAM respecto a la versión BF16 de referencia.

Es relevante ahora porque demuestra que un MoE multimodal de ~26B puede servirse con contexto de hasta un millón de tokens en hardware de consumo, con métricas de rendimiento medidas sobre la misma máquina y comparadas contra un motor alternativo (Strata CUDA 0.1.71). No obstante, conviene tratar las cifras de rendimiento como datos aportados por el autor, no verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parámetros totales | 26.388.647.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | 512K tokens (modo visión) / 1M tokens (modo texto completo) |
| Tipos de cuantización | NVFP4 (capas L20–23), INT8 W8A16 por fila (`lm_head`), FP8 E4M3 por fila (atención) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pre-cuantizados), overlay vLLM `sm_120`, Dockerfile y scripts de servicio |
| Modelo base | thinkingmachines/Inkling-2-Mini (rev 6e7c8248) |
| Tamaño del repositorio | 37,8 GB (pesos NVFP4: 17,615 GB) |
| Hardware objetivo | NVIDIA RTX 5090 (sm_120, 32 GiB GDDR7) |
| Motor de inferencia | vLLM con overlay específico `sm_120` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad multimodal de entrada imagen-texto. La model card menciona explícitamente "3.072 expertos" residentes en memoria, lo que confirma la naturaleza MoE del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original; esos datos corresponden al modelo base thinkingmachines/Inkling-2-Mini y no se detallan en la información proporcionada.

La innovación técnica de esta edición es la cuantización selectiva: las capas 20 a 23 se cuantizan a NVFP4 (con un ahorro de 1,911 GB), el `lm_head` se trata con INT8 W8A16 por fila, y la atención usa FP8 E4M3 por fila. Además, integra decodificación especulativa DFlash 2 dentro del grafo de ejecución, descrita como "matemáticamente sin pérdida" en términos probabilísticos. La fidelidad se valida con métricas de divergencia KL: las capas aisladas L20–23 NVFP4 alcanzan KL = 0,00219 (98,98 % Top-1), y el stack completo KL = 0,01304 (PPL = 1,8497, +0,18 % frente al Gold 1,8464).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes (pipeline image-text-to-text, visión activa con `image:4`).
- Generación de código: validada con HumanEval+ (164 tareas, 80 tests ocultos) alcanzando 92,68 % pass@1 en configuración de 64 slots.
- Contexto largo extremo: 512K tokens con visión y KV de 532.982 tokens, o 1M tokens de texto con KV de 1.060.917 tokens, ambos residentes al 100 % en GDDR7.
- Decodificación especulativa DFlash 2 integrada en el grafo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la model card menciona etiquetas think para el modelo base, aunque no se detalla su comportamiento en esta edición.

## Casos de uso

- Generación de código en producción: el modelo resuelve HumanEval+ con 92,68 % pass@1 en 17,75 s sobre 164 tareas, lo que lo hace viable para pipelines de evaluación y generación de código en CI/CD con un único RTX 5090.
- Análisis de documentos largos con imágenes: con 512K tokens de contexto y visión activa, puede procesar informes extensos, contratos o documentación técnica que combine texto e imágenes en una sola pasada.
- Servicio de chat concurrente: a 64 streams concurrentes sostiene 5.804,9 tok/s agregados (7.625,7 tok/s sumReq) con 2,82 s de wall clock, adecuado para atender a decenas de usuarios simultáneos en un solo nodo.
- Procesamiento por lotes de prompts largos: 32 ráfagas concurrentes de contexto 4K (164.032 tokens de prompt únicos) se procesan en 12,50 s con 15.899,6 tok/s de prefill, útil para ingesta masiva de documentos.
- Inferencia de baja latencia en local: 406,8 tok/s en single-stream (B=1) con temperatura 0,0 permite asistentes interactivos con respuesta casi instantánea en hardware de consumo.
- Investigación y prototipado de MoE multimodal: al ser una cuantización reproducible (incluye `quantize_coda_nvfp4.py`, `WEIGHTS.sha256` y `MANIFEST.sha256`), sirve para estudiar el impacto de NVFP4/FP8 en la calidad de un MoE de 26B.
- Despliegue edge con requisitos de privacidad: al caber en una RTX 5090, permite ejecutar un modelo multimodal de contexto largo sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos aportados por el autor (RTX 5090, sm_120), comparando CIRU Blackwell v3 contra Strata CUDA 0.1.71:

| Prueba | CIRU v3 | Strata 0.1.71 | Aceleración |
|---|---|---|---|
| HumanEval+ 164 tareas, effort `low`, 64 slots | 17,75 s, 152/164 (92,68 %) | 88,22 s, 152/164 (92,68 %) | 4,97× |
| HumanEval+ 164 tareas, effort `minimal`, 64 slots | 15,28 s, 148/164 (90,24 %) | no disponible | 5,77× |
| Decode concurrente C64 (T=0,0) | 5.804,9 tok/s agg / 7.625,7 sumReq (2,82 s) | 419,0 / 538,2 tok/s (39,10 s) | 13,85× |
| Decode concurrente C64 (T=0,6) | 4.117,2 / 7.049,3 tok/s (3,98 s) | 406,9 / 516,4 tok/s (40,26 s) | 10,12× |
| Single-stream B=1 (T=0,0) | 406,8 tok/s (pico 527,0) | no disponible | — |
| Single-stream B=1 (T=0,6) | 400,0 tok/s | 202,7 tok/s | 1,97× |
| 32 ráfagas 4K concurrentes | 12,50 s (15.899,6 tok/s PP) | 92,12 s (2.044 tok/s PP) | 7,37× |

Calidad de cuantización: KL = 0,01304 (PPL = 1,8497, +0,18 % frente al Gold BF16 de 1,8464); capas L20–23 aisladas KL = 0,00219 (98,98 % Top-1). El autor indica 21,78 dB de SNR en los pesos NVFP4.

## Requisitos de hardware

- VRAM: el stack completo ocupa 32 GiB GDDR7 en una RTX 5090; los pesos NVFP4 son 17,615 GB y el resto corresponde a KV cache, expertos y overhead del motor.
- GPU recomendada: NVIDIA RTX 5090 (sm_120). El overlay vLLM está compilado específicamente para sm_120, por lo que no es portable a otras arquitecturas sin recompilar.
- GPU de consumo: sí, en RTX 5090. No cabe en GPUs con menos de 32 GiB para contexto completo; contextos reducidos podrían caber en 24 GiB, pero no está documentado.
- Despliegue: vLLM con overlay `sm_120` (20 ficheros), Dockerfile y `serve.sh` con presets incluidos en el repositorio. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 406,8 tok/s single-stream (T=0,0), 5.804,9 tok/s agregados a C64, 15.899,6 tok/s de prefill en ráfagas 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| jcbtc/Inkling-2-Mini-CIRU-512K-1M-NVFP4-KV | 26,39B | 512K/1M | Apache 2.0 | RTX 5090 (32 GiB) | Cuantización NVFP4/INT8/FP8, DFlash 2 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original en BF16 |
| jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120 | no disponible | no disponible | Apache 2.0 | RTX 5090 | Variante "uncensored" del mismo autor |
| Strata CUDA 0.1.71 (motor, no modelo) | — | — | — | RTX 5090 | Motor de referencia comparado en benchmarks |

No se dispone de datos de benchmarks del modelo base ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento y calidad proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.
- La cuantización NVFP4/INT8/FP8 introduce una degradación medible: PPL +0,18 % y KL = 0,01304 frente al Gold BF16. Aunque pequeña, puede afectar a tareas sensibles a la precisión numérica.
- El overlay vLLM está compilado para sm_120 (RTX 5090); no es portable a otras GPUs sin recompilación y no se documenta compatibilidad con otros motores.
- Idiomas soportados: no disponible. No se puede garantizar calidad multilingüe.
- Soporte de tool calling, agentes y modo thinking: no documentado en esta edición.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- El contexto de 1M tokens requiere que todo el KV cache quede residente en 32 GiB; cargas mayores o mayor concurrencia pueden provocar spill a host y degradar el rendimiento drásticamente (como se observa en el motor de referencia a C64).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Inkling-2-Mini-CIRU-512K-1M-NVFP4-KV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound v3: https://huggingface.co/jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120
- Informe de benchmarks interactivo: https://llm.ciru.ai/research/inkling-2-mini-blackwell/
