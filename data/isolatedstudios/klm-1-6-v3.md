# isolatedstudios/KLM-1.6-V3

## Resumen

KLM-1.6-V3 es un modelo de lenguaje de 99 millones de parametros desarrollado por isolatedstudios (MinimaLabs), disenado especificamente para inferencia en el borde (edge AI). Se trata de una version cuantizada en GGUF del modelo base KLM-1.6-Chat, orientada a ejecucion en CPU o GPU de gama baja con un consumo de memoria extremadamente reducido: 75 MB de RAM en CPU y 86,9 MB de VRAM en GPU con la cuantizacion Q4.

El modelo destaca por incorporar un sandbox de JavaScript (QuickJS) integrado en su motor de inferencia, con herramientas como `big_calculator`, `run_javascript`, `run_command`, `read_file` y `http_get`. Esto le permite ejecutar calculos exactos con BigInt y operaciones matematicas que un modelo de 99M de parametros no puede resolver de forma fiable por si solo. Ademas, el motor inyecta automaticamente la fecha y hora local en el prompt de chat.

Su relevancia actual radica en demostrar que un modelo por debajo de 100M de parametros puede alcanzar un 52,7% en IFEval estricto (55,3% laxo) y un 17% en GSM8K con herramientas, ejecutandose a 121 tokens por segundo en una CPU de 6 nucleos sin necesidad de Python ni CUDA Toolkit. La arquitectura concreta (tipo transformer, atencion, etc.) no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: MinimaLabs/KLM-1.6-Chat) |
| Parametros totales | 98.975.308 (~99M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card; configuracion de ejemplo con `--ctx 4096`) |
| Tipos de cuantizacion | Q4 (72,4 MB), Q8_0 (110,8 MB), BF16 (198,8 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de atencion, numero de capas, dimensiones, etc.). Se sabe que deriva del modelo base MinimaLabs/KLM-1.6-Chat, cuantizado a GGUF, y que se ejecuta mediante un motor propio escrito en C11 puro con soporte CUDA opcional, disponible en el repositorio de GitHub `xisolatedev/KLM-1.6` (rama V3). El soporte en `llama.cpp` esta pendiente segun la model card.

Los datasets listados en la model card incluyen CodeIO-PyEdu-Reasoning, GSM8K, smoltalk2, nl2bash-custom, ultrachat_200k, smoltalk, ifeval-like-data, MetaMathQA, hermes_reasoning_tool_use y hermes-function-calling-v1. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el motor integra un sandbox QuickJS con limite de 4 MB de RAM y 500 ms de ejecucion sin acceso al sistema operativo, y la inyeccion automatica de fecha y hora local en el prompt (configurable con `--fixed-time` y `--no-time`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con soporte de etiquetas think (modo de razonamiento, segun los tags `reasoning`).
- Tool calling / function calling, con herramientas integradas: `big_calculator` (BigInt exacto, factoriales, modpow), `run_javascript` (ES2023 en sandbox QuickJS), `run_command`, `read_file` y `http_get`.
- Ejecucion de codigo JavaScript aislada con limites de memoria (4 MB) y tiempo (500 ms).
- Conciencia de fecha y hora en tiempo real mediante inyeccion automatica en el prompt.
- Seguimiento de instrucciones en modo greedy (IFEval 52,7% estricto).
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistentes en dispositivos de borde (edge): el modelo cabe en 75 MB de RAM en CPU, lo que permite ejecutar un chatbot local en Raspberry Pi, portatiles antiguos o sistemas embebidos sin conexion a la nube, con 121 tokens/s en un i7-8850H.
- Automatizacion de calculos exactos: gracias a `big_calculator` con BigInt, factoriales y modpow, es adecuado para tareas contables, criptografia basica o calculos financieros donde la aritmetica de un modelo de 99M fallaria.
- Ejecucion controlada de JavaScript: el sandbox QuickJS con 4 MB de RAM y 500 ms de limite permite validar fragmentos de codigo o prototipar logica en entornos donde no se puede confiar en ejecucion directa.
- Seguimiento de instrucciones en pipelines ligeros: con un 52,7% en IFEval estricto, puede usarse para formateo de salidas, extraccion estructurada o transformaciones de texto en flujos automatizados de bajo coste.
- Agentes locales con acceso a ficheros y red: las herramientas `read_file` y `http_get` permiten construir agentes minimos que consulten archivos locales o APIs HTTP en entornos de escritorio.
- Prototipado y educacion: al requerir solo 100 MB de RAM y compilarse en C11 sin Python ni CUDA Toolkit, es util para ensenar inferencia de LLM desde cero y para pruebas rapidas de tecnicas de tool use en hardware modesto.
- Chat con contexto temporal: la inyeccion automatica de fecha y hora hace que sea adecuado para asistentes que responden preguntas dependientes del momento actual (recordatorios, "que dia es hoy", calculos de fechas).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| CodeIO-PyEdu-Reasoning (held-out, N=50) | Accuracy (greedy) | 10,0% |
| GSM8K (N=200) | Accuracy con herramientas QuickJS (greedy) | 17,0% |
| GSM8K (N=200) | Accuracy sin herramientas (greedy) | 14,0% |
| IFEval (N=150) | Prompt strict (greedy) | 52,7% |
| IFEval (N=150) | Prompt loose (greedy) | 55,3% |
| MMLU (0-shot, N=200) | Accuracy | 25,0% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia (Q4): 75,0 MB de RAM en CPU con contexto de 4096; 86,9 MB de VRAM en GPU con `-cuda`.
- VRAM/RAM para Q8_0: 111,4 MB en CPU; 123,5 MB en GPU.
- VRAM/RAM para BF16: 191,2 MB en CPU; 207,4 MB en GPU.
- CPU: cualquier x86 de 64 bits o ARM, minimo 100 MB de RAM y 75 MB de disco; recomendado 4-6 o mas nucleos con AVX2 o NEON. Referencia medida: Intel i7-8850H (6 hilos), 121 tokens/s.
- GPU: cualquier NVIDIA GTX 10-series o Quadro P-series (sm_61+), minimo 256 MB de VRAM; no requiere CUDA Toolkit instalado. Referencia medida: Quadro P3200 (6 GB), 86,9 MB de VRAM y paridad Top-1 del 100% (coseno 1,000000).
- Entrenamiento: una sola GPU de 6 GB (BF16 con gradientes).
- Opciones de despliegue: motor propio `klm_v3` en C11 con soporte CUDA opcional (rama V3 de `xisolatedev/KLM-1.6`). Soporte en llama.cpp pendiente (discusion #33524). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput medidos: 121 tokens/s en Q4 (CPU 6 nucleos), 103 tokens/s en Q8_0, 74 tokens/s en BF16.

## Comparativa con modelos similares

No se proporcionan comparativas directas con otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la familia KLM-1.6, que incluye tambien KLM-1.6-V4 y el modelo base KLM-1.6-Chat, pero no se detallan sus especificaciones ni sus resultados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| KLM-1.6-V3 | ~99M | 32K | Apache-2.0 | GGUF |
| KLM-1.6-V4 | No disponible | No disponible | No disponible | No disponible |
| KLM-1.6-Chat (base) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El rendimiento en conocimiento general es bajo: 25% en MMLU y 10% en CodeIO-PyEdu-Reasoning, lo que limita su uso en tareas que requieran conocimiento factual amplio.
- El rendimiento en matematicas sin herramientas es del 14% en GSM8K; depende criticamente de las herramientas QuickJS para alcanzar el 17%.
- Riesgo elevado de alucinacion en un modelo de 99M de parametros, especialmente en dominios fuera de su entrenamiento.
- El motor de inferencia es propio (C11 + CUDA opcional) y no es compatible todavia con llama.cpp ni con ecosistemas estandar como vLLM, Ollama o TGI, lo que anade friccion de despliegue.
- El sandbox QuickJS tiene limites estrictos (4 MB de RAM, 500 ms) que pueden interrumpir tareas de calculo intensivo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base MinimaLabs/KLM-1.6-Chat debe revisarse por si impone condiciones adicionales no detalladas aqui.
- No se documentan medidas de seguridad, filtros de contenido ni evaluaciones de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V3
- Modelo relacionado KLM-1.6-V4: https://huggingface.co/isolatedstudios/KLM-1.6-V4
- Motor de inferencia (GitHub, rama V3): https://github.com/xisolatedev/KLM-1.6/tree/V3
- Documentacion de herramientas del motor: https://github.com/xisolatedev/KLM-1.6/blob/V3/tests/README.md
- Discusion sobre soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/33524
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
