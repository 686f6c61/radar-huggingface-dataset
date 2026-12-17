# johnlockejrr/Cyber-Frost-35B-MLfix-Basalt

## Resumen

Cyber-Frost-35B-MLfix-Basalt es un paquete de inferencia en un unico archivo (34,4 GB) para el motor local Basalt, orientado a GPU NVIDIA Blackwell (sm_120). Deriva de Blackfrost-AI/Cyber-Frost-35B, un modelo MoE de la familia Qwen4-35B-A3B especializado en ciberseguridad, al que se le ha integrado (mediante fusion en el head de salida) el adaptador Multilingual Fix v3.0 de LPFchan. El resultado es un modelo vision-language con licencia Apache-2.0 que cubre 18 idiomas declarados y un contexto de hasta 1.048.576 tokens.

El paquete no es un checkpoint convencional: combina pesos cuantizados (expertos en NVFP4, proyecciones densas en int8, head en int8, hyper-connections en FP8), tokenizador, torre de vision, protocolo de chat `qwen4` y dos drafters de decodificacion especulativa (el MTP propio del modelo y DFlash 2 de Blackfrost). Su relevancia actual radica en que permite ejecutar un MoE de 35B totales en una sola tarjeta Blackwell de 32 GB, con fallback a RAM del sistema en tarjetas de 16 GB, y servir hasta 64 peticiones concurrentes con API compatible con OpenAI y Anthropic.

La ficha se centra en el paquete Basalt; los detalles de arquitectura del modelo base se infieren de la informacion disponible y se marcan como no disponibles cuando no se especifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B) con torre de vision y drafter MTP; empaquetado para el motor Basalt |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); cache KV opcional en int8 (`--kv int8`) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, head de salida int8, hyper-connections FP8, drafter cuantizado (Q8_0 en fc/attention/MLP y BF16 en convoluciones y selector) |
| Idiomas soportados | 18 declarados: en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico de 34,4 GB / 32,0 GiB), libreria `basalt` |
| Tamano del repo | 34,4 GB |
| Pipeline | image-text-to-text (vision-language) |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B (relacion: quantized) |
| SHA-256 del archivo | `e0f03a35bf9a9b849a07abf3885bae4e8a66749b2a0823f1cff976d874e5c485` |
| Requisito de motor | Basalt 0.7.0 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4-35B-A3B (35B totales, 3B activos) al que Blackfrost AI aplico modificaciones de pesos de dominio y un proceso de "cyber-heal" sin Gemini. Segun la model card, el maestro BF16 deja intactos el head MTP (31 tensores), la tabla n-gram (137 tensores) y la torre de vision (333 tensores) respecto a Qwen. Los pesos editados son los escritores residuales de las capas 8 a 39 y una LoRA de rango 32 sobre las proyecciones de atencion y de experto compartido, fusionada a escala 0,25 con las direcciones de rechazo proyectadas fuera.

Sobre ese modelo se aplica el Multilingual Fix v3.0 de LPFchan, una LoRA de rango 37 (alpha 37, escala 1,0) entrenada sin reentrenamiento sobre `lm_head.weight` / `output.weight`, disenada para amortiguar fugas de caracteres Hanzi simplificados, mezclas de alfabetos y deslices de palabras en ingles no justificados en mas de 60 idiomas. La fusion se hace con `merge_lora_lmhead.py` sobre el shard `model-00032-of-00033.safetensors`; aproximadamente el 0,51% del delta del adaptador se pierde por redondeo BF16 y cambia cerca del 88,5% de los elementos del head. Despues, la conversion a Basalt sigue la receta Qwen4 en cuatro pasos: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con drafter DFlash 2 y `--one-copy`.

La innovacion tecnica mas destacable del paquete es la decodificacion especulativa con dos drafters: DFlash 2 (754 MB en BF16 en origen, con proyecciones fc, atencion y MLP en Q8_0) borra bloques de 8 tokens (7 nuevos por pasada) a partir de las capas objetivo 19, 23, 27, 31 y 35; el MTP propio se usa en modos multi-tarjeta o con `--drafter mtp`. Los tokens borrados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting; `--spec 0` desactiva el borrado. Los parametros de muestreo por defecto del checkpoint son temperatura 1,0, top-p 0,95 y top-k 20, con protocolo de chat `qwen4`.

## Capacidades

- Generacion de texto y razonamiento en modo de esfuerzo alto (`reasoning_effort: xhigh` recomendado por la release de Cyber-Frost).
- Procesamiento de imagen y video: imagenes de hasta 16.384 tokens fusionados; video con 12.288 tokens por defecto y `--video-max-tokens` configurable hasta 262.144.
- Capacidades multilingues en 18 idiomas declarados, con correccion especifica de fugas de Hanzi y mezcla de alfabetos mediante el Multilingual Fix v3.0.
- Especializacion en ciberseguridad por la modificacion de dominio de Blackfrost AI (etiqueta `cybersecurity`).
- Decodificacion especulativa integrada (DFlash 2 y MTP) con verificacion de tokens.
- Servicio concurrente de hasta 64 peticiones simultaneas con API compatible con OpenAI y Anthropic (caracteristica del motor Basalt).
- Soporte de tool calling / function calling y comportamiento de agente: no disponible de forma explicita en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad asistido: el modelo hereda la modificacion de dominio `cybersecurity` de Cyber-Frost y puede usarse para triaje de alertas, explicacion de hallazgos y redaccion de informes tecnicos en contexto largo (hasta 1M de tokens), lo que permite cargar logs extensos o documentacion completa de un incidente.
- Atencion al cliente multilingue: con 18 idiomas y el Multilingual Fix v3.0, es adecuado para conversaciones multi-turno en espanol, aleman, frances, coreano, japones, arabe, etc., reduciendo fugas de caracteres y mezclas de idioma que degradan la experiencia.
- Revision de capturas y documentos visuales: la torre de vision permite extraer texto y describir imagenes de hasta 16.384 tokens fusionados, util para soporte tecnico que recibe capturas de pantalla o diagramas.
- Analisis de video en pipelines de monitorizacion: con `--video-max-tokens` hasta 262.144, puede procesar clips largos para resumenes o deteccion de eventos, siempre que el despliegue disponga de VRAM suficiente.
- Despliegue local en estaciones de trabajo con GPU Blackwell: un unico archivo de 34,4 GB se ejecuta en una tarjeta de 32 GB (todos los expertos en VRAM) o en una de 16 GB (expertos excedentes en RAM del sistema), lo que facilita entornos con requisitos de privacidad.
- Generacion de codigo y documentacion tecnica multilingue: el modelo conserva el rendimiento de Qwen4-35B-A3B en codigo e ingles (PPL +0,56% segun el autor del adaptador) mientras corrige deslices de idioma en prompts europeos y asiaticos.
- Servicio de inferencia con API compatible: Basalt expone API compatible con OpenAI y Anthropic y admite hasta 64 peticiones concurrentes, lo que permite sustituir endpoints en herramientas existentes sin reescribir clientes.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles provienen del autor del adaptador Multilingual Fix v3.0, medidos en `Qwen4-35B-A3B-UD-IQ3_S` con llama.cpp (no en Cyber-Frost ni en este paquete Basalt). Se presentan como referencia comparativa del efecto del adaptador:

| Medida | Stock UD-IQ3_S | + Multilingual Fix v3.0 |
|---|---:|---:|
| Deslices EN en aleman / 1.000 palabras | 1,79 | 0,64 |
| Deslices EN en otras lenguas latinas UE (FR, ES, PT, IT, NL, PL, CS, TR) | 5/13 | 0/14 |
| Terminos en ingles justificados en prompts duros DE/FR | no disponible | 38/38 |
| Fugas Hanzi en tailandes, chino tradicional, coreano, japones y griego | altas | 0 en esos conjuntos de retencion |
| Todos los 24 grupos asiaticos · Hanzi | 48/271 | 0/269 |
| MMLU (300) | 79,0% | 78,7% |
| GSM8K (150) | 98,0% | 97,3% |
| MMLU-Pro (250) | 82,4% | 84,8% |
| Cambio de PPL en ingles/codigo | no disponible | +0,56% |

No se han publicado resultados de benchmarks del paquete Basalt ni de Cyber-Frost-35B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 32,0 GiB en disco; en una GPU Blackwell de 32 GB caben todos los expertos en VRAM. En tarjetas de 16 GB, los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120); el motor Basalt esta disenado especificamente para esa arquitectura. No se indica compatibilidad con Ampere, Ada u Hopper.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB o 32 GB; no se especifican modelos concretos (por ejemplo, RTX 50xx) en la informacion disponible.
- Opciones de despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en el paquete.
- Latencia y throughput: no disponibles. Se indica que el drafter DFlash 2 borra bloques de 8 tokens (7 nuevos por pasada) y que se admiten hasta 64 peticiones concurrentes, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-Basalt | 35B totales / 3B activos (MoE) | Hasta 1.048.576 tokens | Apache-2.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos (MoE) | No disponible en la informacion | No disponible en la informacion | Hugging Face (maestro BF16) |

La comparativa se limita a los tres modelos referenciados en la model card. No hay datos de benchmarks comparativos entre ellos en la informacion disponible, salvo las metricas del adaptador Multilingual Fix v3.0 sobre Qwen4-35B-A3B-UD-IQ3_S ya recogidas.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo de 35B, mantiene el riesgo habitual, especialmente en dominios de ciberseguridad donde puede inventar CVE, comandos o referencias.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Limitaciones de contexto e idioma: aunque el contexto maximo es de 1.048.576 tokens, el valor por defecto es 8.192; ampliarlo incrementa el consumo de cache KV (mitigable con `--kv int8`). Los 18 idiomas declarados no cubren todos los casos del Multilingual Fix, que se evaluo sobre 60+ lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar que el modelo base Blackfrost-AI/Cyber-Frost-35B y Qwen4-35B-A3B comparten esa licencia; la model card no lo detalla para el base.
- Dependencia de hardware: el paquete `.basalt` solo es cargable por el motor Basalt en GPU NVIDIA Blackwell (sm_120) con version 0.7.0 o superior; no hay ruta de despliegue alternativa documentada.
- Fusion del adaptador: la integracion del Multilingual Fix pierde aproximadamente el 0,51% del delta por redondeo BF16 y modifica cerca del 88,5% de los elementos del head; los benchmarks del adaptador se midieron en un cuantizado distinto (UD-IQ3_S en llama.cpp), no en este paquete.
- Modificacion de dominio: los pesos de Cyber-Frost incluyen proyeccion de direcciones de rechazo fuera de las LoRA de atencion y experto compartido, lo que puede alterar el comportamiento de seguridad respecto al Qwen4 original.
- Rendimiento no verificado: no hay cifras de latencia, throughput ni benchmarks del paquete Basalt en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Articulo del adaptador: https://lost.plus/qwen4-lora?lang=en
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
