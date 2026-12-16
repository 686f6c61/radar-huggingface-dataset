# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt

## Resumen

`geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt` es un empaquetado cuantizado en MXFP8 de 8 bits del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v1.4), un fine-tune de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario geoffsym y esta pensado exclusivamente para el motor de inferencia Basalt (version 0.7.2 o superior) sobre GPUs NVIDIA Blackwell (`sm_120`). El modelo es un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

El pack aplica una receta de cuantizacion especifica: los expertos enrutados se redondean una sola vez de BF16 a MXFP8 sin calibracion, las proyecciones de atencion, GDN y expertos compartidos usan bloques Q8_0, las hiperconexiones se codifican en int8 con escala fp16 cada 32 valores, la cabeza de salida en int8 y la tabla de n-gramas en Q8_0, mientras que la torre de vision se mantiene en BF16. Incluye ademas un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) y los pesos MTP actualizados de Qwen.

Su relevancia practica radica en que permite ejecutar un modelo MoE de 35B con contexto de hasta 1.048.576 tokens en una unica GPU Blackwell de 16 GB, con streaming de expertos desde RAM del sistema (34 GiB de RAM en las mediciones publicadas) y sin desbordamiento a SSD. El repositorio ocupa 123,7 GB, aunque el pack `.basalt` concreto pesa 57,62 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion GDN, hiperconexiones y capa MTP; torre de vision en BF16 |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la configuracion de ejemplo; 262.144 tokens en el benchmark con KV fp16 |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, tipo 46), Q8_0 (atencion, GDN, expertos compartidos, tabla n-gramas), int8 (hipercodes `hc8`, cabeza de salida `head_i8`), BF16 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (NOTICE upstream retenido) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamano del pack: 61.871.688.936 bytes (57,62 GiB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. El pack de Basalt incorpora proyecciones de atencion GDN (Gated Delta Network), hiperconexiones codificadas en int8 (`hc8`), una tabla de n-gramas (PLE) cuantizada en Q8_0 y una torre de vision en BF16, lo que confirma su naturaleza multimodal image-text-to-text. Incluye tambien pesos MTP (multi-token prediction) actualizados, publicados por Qwen el 2026-12-07 y verificados byte a byte frente a `jesdga/Qwen4-35B-A3B-Basalt`.

El fine-tune `nokeepai/Qwen4-35B-A3B-Unbound` (v1.4) es el punto de partida; no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. La innovacion tecnica destacable del pack es la receta de cuantizacion MXFP8 sin calibracion (redondeo unico desde BF16) combinada con decodificacion especulativa mediante el drafter DFlash 2, que alcanza una tasa de aceptacion de draft del 63-66% en las mediciones publicadas.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto) mediante torre de vision en BF16.
- Contexto extenso de hasta 1.048.576 tokens, adecuado para documentos largos y conversaciones multi-turno.
- Decodificacion especulativa integrada (drafter DFlash 2 + capa MTP) para acelerar la generacion.
- Vision dinamica (`--vision dynamic`) configurable en el servidor Basalt.
- Soporte de KV cache en fp16 o int8.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, modo thinking ni soporte multilingue especifico.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto y KV en int8, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, manteniendo coherencia entre secciones distantes.
- Asistente multimodal en escritorio: la torre de vision en BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en una GPU Blackwell de 16 GB con streaming de expertos desde RAM.
- Generacion de codigo asistida: un MoE de 35B con 3B activos ofrece calidad de modelo grande a coste de inferencia de modelo pequeno (92,7 t/s de decode en el benchmark), adecuado para autocompletado y refactorizacion en local.
- Investigacion sobre cuantizacion MXFP8: el pack sirve como referencia reproducible de la receta de Basalt (expertos MXFP8 sin calibracion, Q8_0 en proyecciones densas, int8 en cabeza) para comparar calidad frente a NVFP4.
- Despliegue en hardware de consumo: en tarjetas de 16 GB con 64 GB de RAM del sistema, el modelo se ejecuta con streaming de expertos y sin spill a SSD, lo que permite prototipado local de un modelo de 35B.
- Evaluacion de decodificacion especulativa: el drafter DFlash 2 integrado permite medir tasas de aceptacion y ganancias de throughput en pipelines de inferencia propios.
- Procesamiento batch de imagenes y texto: el pipeline image-text-to-text y el contexto de 262K-1M tokens facilitan tareas de etiquetado y resumen de conjuntos multimodales.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.175.g000b22f0e`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 730,6 | 88,5 | 65,8% | 13,92 | 33,67 | `--vision dynamic` |
| 1.048.576 | `int8` | 2.048 | 790,0 | 92,7 | 63,3% | 13,92 | 34,13 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 13,92 GiB medidos en una RTX 5060 Ti de 16 GB con `--vram-reserve-mib 1024`, tanto a 262K como a 1M de contexto.
- RAM del sistema: 33,67-34,13 GiB medidos con 64 GB DDR4; los expertos se transmiten desde RAM del sistema sin spill a SSD.
- GPU: exclusivamente NVIDIA Blackwell (`sm_120`) con Basalt 0.7.2 o superior; los modos multi-GPU (peer y layer-split) se rechazan al arranque en los packs MXFP8.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB (por ejemplo RTX 5060 Ti 16 GB) con 64 GB de RAM del sistema.
- Opciones de despliegue: motor Basalt (`basalt-inference serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 730,6-790,0 t/s de prefill y 88,5-92,7 t/s de decode segun contexto y precision de KV, con aceptacion de draft del 63,3-65,8%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt` (este) | 35B totales / 3B activos | Hasta 1.048.576 | 88,5-92,7 t/s decode en RTX 5060 Ti 16 GB | Apache 2.0 | Pack MXFP8 en Basalt, solo Blackwell |
| `nokeepai/Qwen4-35B-A3B-Unbound-Basalt` | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pack oficial NVFP4 en Basalt |
| `jesdga/Qwen4-35B-A3B-Basalt` | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pack MXFP8 de la misma receta sobre el modelo base sin fine-tune |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Modelo base original en Hugging Face |

## Limitaciones y advertencias

- Restriccion de hardware severa: requiere GPU NVIDIA Blackwell (`sm_120`) y Basalt 0.7.2+; no funciona en arquitecturas anteriores ni con motores estandar como vLLM o llama.cpp.
- Solo una GPU: los modos multi-GPU peer y layer-split se rechazan al arranque en packs MXFP8.
- Dependencia de RAM del sistema: con 16 GB de VRAM se necesitan unos 34 GiB de RAM para el streaming de expertos; con menos RAM el rendimiento puede degradarse.
- Cuantizacion agresiva: los expertos MXFP8 se redondean una sola vez desde BF16 sin calibracion, lo que puede introducir perdida de calidad no cuantificada en los benchmarks publicados.
- Sin datos de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingues que permitan estimar el impacto del fine-tune o de la cuantizacion.
- Idiomas no declarados: la model card no especifica idiomas soportados, por lo que no se garantiza cobertura multilingue.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion; como en cualquier LLM, el riesgo persiste en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se retiene el NOTICE upstream y deben respetarse las condiciones de los modelos base (`nokeepai/Qwen4-35B-A3B-Unbound` y `Qwen/Qwen4-35B-A3B`).
- Repositorio de 123,7 GB frente a un pack de 57,62 GiB: el espacio en disco necesario para descargar el repositorio completo es mayor que el del archivo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 oficial del mismo fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack MXFP8 de referencia (modelo base): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
