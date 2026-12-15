# geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt

## Resumen

`geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt` es un empaquetado cuantizado en formato Basalt (`NVFP4` y `MXFP8`) del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, un fine-tune sin censura de `Qwen/Qwen4-35B-A3B`. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, y la variante "Uncensored Heretic" elimina las capas de rechazo del modelo original. El repositorio lo publica el usuario `geoffsym` el 15 de diciembre de 2026.

La aportacion principal de este repositorio no es el modelo en si, sino el empaquetado para el motor Basalt (>= 0.7.0 para NVFP4, >= 0.7.2 para MXFP8), que permite ejecutar el modelo en GPUs NVIDIA Blackwell (`sm_120`) con decodificacion especulativa mediante los drafters MTP y DFlash 2. Los packs ocupan 32,02 GiB (NVFP4) y 57,62 GiB (MXFP8), y el pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de imagen y texto.

Es relevante ahora porque demuestra que un MoE de 35B con ventana de contexto de hasta 1.048.576 tokens puede servirse en una unica GPU de 16 GB (RTX 5060 Ti) con streaming de expertos desde RAM del sistema, a 164-174 t/s en decodificacion con NVFP4, lo que baja drasticamente la barrera de hardware para modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN (gated delta network), hyper-connections y capa MTP; pipeline multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B), segun la nomenclatura del modelo base |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun la configuracion de ejemplo; se han medido 262.144 y 1.048.576 |
| Tipos de cuantizacion | NVFP4 (expertos en FP4, resto en int8/Q8_0) y MXFP8 (expertos en MXFP8 tipo 46, proyecciones densas en Q8_0, hyper-connections hc8, cabeza de salida int8, tabla n-gram Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de tipo MoE con 35B parametros totales y 3B activos por token. La model card menciona explicitamente proyecciones de atencion, GDN (gated delta network), expertos compartidos y hyper-connections, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal para manejar contextos muy largos. El checkpoint incluye una capa MTP (multi-token prediction) de Qwen, actualizada el 7 de diciembre de 2026, que se usa como drafter junto con `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa.

El fine-tune `Uncensored-Heretic-v3` de OS-Software elimina las capas de rechazo del modelo original, pero no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO. El empaquetado en Basalt no reentrena pesos: convierte el checkpoint BF16 a NVFP4 o MXFP8. En el caso NVFP4, la calibracion de expertos (`--expert-stats`) no pudo ejecutarse por falta de hardware Blackwell en BF16 con vLLM, por lo que los expertos enrutados se redondearon con escalas de minimos cuadrados, lo que anade aproximadamente 0,007 KLD (0,4% top-1) frente al pack calibrado. Aun asi, segun la model card, supera la regla NVFP4 por defecto de NVIDIA Model Optimizer.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M de tokens.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con modo `--vision dynamic` en el servidor Basalt.
- Decodificacion especulativa mediante MTP y DFlash 2, con tasas de aceptacion del draft del 51,2% al 59,0% segun configuracion.
- Generacion de codigo y matematicas (capacidad esperable del modelo Qwen4 base, aunque no se aportan benchmarks especificos en la informacion disponible).
- Modo "uncensored": el fine-tune elimina las capas de rechazo, lo que permite respuestas sin filtros de seguridad del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto y KV cache en int8, el modelo puede ingerir libros completos, expedientes o bases de codigo enteras en una sola pasada, algo inviable en modelos de contexto corto.
- Asistente multimodal en local: el pipeline `image-text-to-text` con `--vision dynamic` permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin depender de APIs externas.
- Generacion de codigo sin restricciones: el fine-tune uncensored evita rechazos en tareas de seguridad ofensiva, pentesting o analisis de malware, escenarios donde los modelos alineados suelen negarse.
- Despliegue en estacion de trabajo con GPU consumer: el pack NVFP4 cabe en una RTX 5060 Ti de 16 GB con streaming de expertos desde 64 GB de RAM, a 164-174 t/s de decodificacion, lo que permite uso interactivo en local.
- Servicio de inferencia de alta concurrencia: el prefill de 2.094-2.180 t/s con NVFP4 y contexto de 262K-1M lo hace adecuado para backends con muchas peticiones cortas y prompts largos.
- Investigacion sobre cuantizacion: los dos packs (NVFP4 y MXFP8) con sus scripts de build documentados sirven como referencia reproducible para estudiar el impacto de FP4 frente a FP8 en MoE.
- Evaluacion de decodificacion especulativa: la combinacion MTP + DFlash 2 con tasas de aceptacion medidas permite estudiar el rendimiento de drafters en modelos MoE grandes.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 262.144 | fp16 | 2.048 | 2094,9 | 163,9 | 51,2% | 13,99 | 22,32 |
| NVFP4 | 1.048.576 | int8 | 2.048 | 2180,6 | 174,0 | 55,7% | 13,99 | 22,30 |
| MXFP8 | 262.144 | fp16 | 2.048 | 750,0 | 88,6 | 59,0% | 13,94 | 33,52 |
| MXFP8 | 1.048.576 | int8 | 2.048 | 792,9 | 88,1 | 54,2% | 13,95 | 33,68 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta el dato de degradacion del pack NVFP4 sin calibrar: aproximadamente 0,007 KLD (0,4% top-1) frente al pack calibrado.

## Requisitos de hardware

- VRAM para inferencia: 13,94-13,99 GiB medidos en ambos packs con `--vision dynamic` y `--vram-reserve-mib 1024`, gracias al streaming de expertos desde RAM del sistema.
- RAM del sistema: 22,30-22,32 GiB con NVFP4 y 33,52-33,68 GiB con MXFP8; la model card indica que con 64 GB de host RAM no hay spill a SSD en tarjetas de 16 GB.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) obligatoria. El pack MXFP8 solo funciona en una unica GPU Blackwell (los modos multi-GPU peer y layer-split se rechazan al arrancar). No se mencionan A100, H100 ni RTX 4090 como compatibles.
- GPU consumer: si, cabe en una RTX 5060 Ti de 16 GB, que es precisamente el hardware de las mediciones.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), version 0.7.0+ para NVFP4 y 0.7.2+ para MXFP8. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.094-2.180 t/s y decodificacion de 164-174 t/s con NVFP4; prefill de 750-793 t/s y decodificacion de 88-89 t/s con MXFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| `geoffsym/...-basalt` (este) | 35B | 3B | 1M | Basalt NVFP4/MXFP8 | Apache 2.0 | Solo Blackwell, motor Basalt |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` | 35B | 3B | No disponible | BF16 (presumible) | Apache 2.0 | Modelo base del que deriva este pack |
| `jesdga/Qwen4-35B-A3B-Basalt` | 35B | 3B | 1M | Basalt | Apache 2.0 | Version no uncensored con el mismo layout de secciones |
| `Qwen/Qwen4-35B-A3B` | 35B | 3B | No disponible | No disponible | Apache 2.0 | Modelo original de Qwen, con capas de rechazo |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros fabricantes con arquitectura MoE similar en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune "Uncensored Heretic" elimina deliberadamente las capas de rechazo: puede generar contenido danino, ilegal o inseguro sin filtros, lo que exige controles propios en produccion.
- Riesgo de alucinacion: no se aportan benchmarks de fidelidad; en contextos de 1M tokens el riesgo de perder informacion intermedia es alto.
- La cuantizacion NVFP4 de este pack no esta calibrada con `--expert-stats` (requiere BF16 en vLLM sobre Blackwell, no disponible en el hardware del autor), lo que anade ~0,4% de degradacion top-1 frente al pack calibrado.
- Dependencia dura de NVIDIA Blackwell (`sm_120`) y del motor Basalt 0.7.0+/0.7.2+: no funciona en Ampere, Hopper ni en GPUs de otros fabricantes.
- El pack MXFP8 no admite multi-GPU (peer ni layer-split) y requiere 33,5 GiB de RAM del sistema para evitar spill a SSD.
- El modelo base es un fine-tune de terceros; no se documentan los datos de entrenamiento ni los sesgos introducidos.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir normativas sectoriales o de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt
- Modelo base (fine-tune): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con el mismo layout: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
