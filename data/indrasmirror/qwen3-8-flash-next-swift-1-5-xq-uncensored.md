# IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored

## Resumen

Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored es una cuantización mixta de precisión del fine-tune Swift 1.5 de UkisAI sobre Qwen3.8-Flash-Next, publicada por IndrasMirror. Se trata de un modelo de mezcla de expertos (MoE) de 125 000 millones de parámetros totales con 6000 millones activos por token, según declara la model card, empaquetado en un único archivo GGUF de 73,7 GB (44,9 GB sin la tabla PLE). El objetivo declarado es ejecutar un MoE de gran tamaño en una estación de trabajo de consumo: RTX 4090 de 24 GB, 90 GB de RAM DDR4 y almacenamiento NVMe.

La propuesta diferencial no es solo la cuantización, sino el motor: el autor distribuye Xolotl, un runtime propio construido sobre Strata, y advierte que otros motores no se han probado con este archivo. El modelo incorpora una edición de la dirección de rechazo (abliteration) aplicada sobre los pesos en precisión completa antes de cuantizar, con el resultado declarado de 0 rechazos en 100 prompts dañinos del conjunto JBB y 0 rechazos en 30 controles seguros.

Es relevante ahora porque demuestra un patrón de despliegue poco habitual: expertos en 2,61 bits por peso de media leídos desde disco, backbone denso en Q8_0 bit a bit idéntico al padre, y decodificación especulativa con un drafter MTP. El resultado declarado es de 199 tok/s de decodificación y 3204 tok/s de prefill con un prompt de 16 000 tokens a 256K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4exp`), 1224 tensores |
| Parametros totales | 125B (dato de la model card); 17,920 en safetensors del repo |
| Parametros activos | 6B por token |
| Longitud de contexto | 256K (config servida) |
| Tipos de cuantizacion | Mixta: Q2_0, IQ4_XS, IQ1_M, IQ4_NL, Q8_0; media de 2,61 bits por peso en expertos enrutados |
| Idiomas soportados | Ingles, chino, codigo |
| Licencia | indras-mirror-xq-license-1.2 (licencia propia, marcada como "other") |
| Formato de pesos | GGUF dividido en dos shards (limite de 50 GB del Hub) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con backbone denso y expertos enrutados. La cuantizacion separa tres componentes: los expertos enrutados ocupan 39,4 GB a 2,61 bits por peso de media (Q2_0 12,7 GB, IQ4_XS 10,7 GB, IQ1_M 9,9 GB, IQ4_NL 5,2 GB, Q8_0 0,9 GB); el backbone denso ocupa 5,5 GB en Q8_0 y es bit a bit idéntico al padre; y una tabla PLE de n-gramas de 28,8 GB que se lee desde disco con `O_DIRECT`. El pipeline de cuantizacion XQ es privado y no se documenta.

El modelo base es Swift 1.5, un fine-tune de razonamiento eficiente de Qwen3.8-Flash-Next desarrollado por UkisAI. Sobre esos pesos en precisión completa se aplicó una edición de la dirección de rechazo antes de cuantizar, de modo que la abliteration persiste tras la compresión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original. La innovación técnica destacable es el motor Xolotl sobre Strata, con decodificación especulativa (`--spec 4` con drafter MTP) y KV cache en int8.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think).
- Generación de código, incluida resolución de tareas de coding agéntico con herramientas en sandbox.
- Razonamiento multi-paso y uso de herramientas (tool calling) en entornos de agente.
- Capacidades multilingües limitadas a inglés, chino y código.
- Comportamiento sin rechazos (abliterated) ante prompts dañinos, según la medición del autor.
- Decodificación especulativa integrada en el runtime para acelerar la generación.
- Contexto largo de hasta 256K tokens en la configuración servida.

## Casos de uso

- Coding agéntico local: el modelo resuelve tareas de varios turnos con herramientas en sandbox; en la Gauntlet v2 resolvió 5 de 7 tareas con un turno medio de resolución de 4,6 y 449 s de tiempo total, lo que lo hace apto para pipelines de agentes que iteran sobre tests ocultos.
- Asistencia de programación en estación de trabajo: con 199 tok/s de decodificación a 16K de prompt, la latencia percibida es compatible con autocompletado y refactorización interactiva sin depender de API externa.
- Procesamiento de repositorios completos: la ventana de 256K permite cargar árboles de código y documentación extensos en una sola pasada, útil para auditoría y generación de parches.
- Investigación sobre alineación y abliteration: el modelo sirve como sujeto de estudio para medir cómo sobrevive la edición de la dirección de rechazo a una cuantización agresiva (0/100 en JBB declarado).
- Generación de documentación técnica y transcripts de agente: los segmentos de código y transcript de agente muestran perplejidades de 2,044 y 4,457 respectivamente, los mejores de la comparativa interna del autor.
- Despliegue en hardware de consumo: al caber en 24 GB de VRAM más RAM del sistema, permite prototipar aplicaciones de texto y código sin clúster de GPU.
- Evaluación comparativa de cuantizaciones: el archivo incluye GATES.md con métricas de acuerdo top-1 y KL frente al padre Q8_0, lo que facilita estudios reproducibles de compresión.

## Benchmarks y rendimiento

Gauntlet v2 (coding agéntico, 7 tareas, 10 turnos, thinking activado):

| Modelo | Resueltas | SCORE | Turno medio | Tiempo total | Decodificación |
|---|---|---|---|---|---|
| Este (45 GB) | 5/7 | 6,68 | 4,6 | 449 s | 164 tok/s |
| V1 xol-qfn (55,8 GB) | 6/7 | 6,50 | 5,8 | 856 s | 131 tok/s |
| Qwen API `qwen/qwen3.8-flash` | 5/7 | 5,50 | 6,6 | 2021 s | n/a |

Perplejidad y acierto de siguiente token (5 segmentos × 999 posiciones, teacher-forced):

| Segmento | Perplejidad V1 | Perplejidad 45 | Acierto V1 | Acierto 45 |
|---|---|---|---|---|
| Código | 2,072 | 2,044 | 83,4% | 84,4% |
| Transcript de agente | 4,630 | 4,457 | 72,5% | 74,1% |
| Multilingüe | 2,746 | 2,767 | 76,3% | 76,4% |
| Documentación | 10,585 | 11,026 | 48,5% | 47,9% |
| Prosa en inglés | 4,437 | 5,070 | 58,9% | 56,7% |
| Global | 4,154 | 4,264 | 67,9% | 67,9% |

Frente al padre en precisión completa (Q8_0, perplejidad 4,080):

| Archivo | Tamano sin PLE | Acuerdo top-1 | KL | Perplejidad |
|---|---|---|---|---|
| Este (XQ 45 GB) | 44,9 GB | 83,5% | 0,243 | 4,264 (+4,5%) |
| SC117 GSQ-RCO IQ3_XXS abliterated | 47,0 GB | 81,8% | 0,287 | 4,208 (+3,1%) |
| V1 xol-qfn (base Qwen3.8, RTN) | 55,8 GB | 86,3% | 0,163 | 4,154 (+1,8%) |

Velocidad (RTX 4090, Ryzen 7 5700X, 90 GB DDR4-3200, NVMe, 256K contexto, KV int8, `--spec 4`, 1024 tokens generados):

| Prompt | Prefill (este) | Decode (este) | Prefill (V1) | Decode (V1) |
|---|---|---|---|---|
| 16 000 | 3204 tok/s | 199 tok/s | 3231 tok/s | 124 tok/s |
| 8000 | 2819 tok/s | 160 tok/s | 2740 tok/s | 128 tok/s |

## Requisitos de hardware

- VRAM: 24 GB de GPU más 90 GB de RAM del sistema y almacenamiento NVMe para la tabla PLE de 28,8 GB leída con `O_DIRECT`.
- GPU recomendadas: RTX 4090 de 24 GB es la configuración medida por el autor; no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con el esquema híbrido GPU + RAM + NVMe descrito; no cabe íntegramente en VRAM de consumo.
- Despliegue: exclusivamente Xolotl (construido sobre Strata), con el pack `pack-qfn45/` y la configuración `xolotl-qfn45.json` en el puerto 8099. El autor advierte que otros runtimes no se han probado; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 199 tok/s de decodificación y 3204 tok/s de prefill a 16K de prompt; 160 tok/s y 2819 tok/s a 8K. La decodificación está limitada por el ancho de banda de RAM una vez caliente la arena de expertos, por lo que escala más con la velocidad de memoria que con la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (XQ 45 GB) | 125B MoE, 6B activos | 256K | Gauntlet 6,68; perplejidad 4,264 | indras-mirror-xq-license-1.2 | GGUF en HF, runtime Xolotl |
| SC117 Swift-1.5 GSQ-RCO abliterated | 125B MoE, 6B activos | no disponible | Acuerdo top-1 81,8%; KL 0,287; perplejidad 4,208 | no disponible | GGUF en HF |
| V1 xol-qfn (base Qwen3.8-Flash-Next) | 125B MoE, 6B activos | no disponible | Gauntlet 6,50; acuerdo top-1 86,3%; perplejidad 4,154 | no disponible | build previo del mismo autor |
| Qwen API `qwen/qwen3.8-flash` | no disponible | no disponible | Gauntlet 5,50 | propietaria (API) | servicio gestionado |

## Limitaciones y advertencias

- La cuantización degrada la prosa en inglés: la perplejidad sube de 4,437 a 5,070 (+14%) frente a V1, y el acuerdo top-1 en ese segmento es el más bajo (76,0%).
- La documentación también empeora: perplejidad de 11,026 frente a 10,585 en V1, con acierto del 47,9%.
- Solo se soportan inglés, chino y código; no hay cobertura declarada de castellano ni de otras lenguas.
- El modelo está abliterated: no rechaza prompts dañinos (0/100 en JBB), lo que lo hace inadecuado para despliegues orientados al público sin filtros externos.
- La licencia `indras-mirror-xq-license-1.2` es propia y marcada como "other"; no se detallan en la información disponible las condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de producción.
- El pipeline de cuantización XQ es privado, lo que impide reproducir la build.
- El runtime Xolotl es la única opción probada; no hay validación en vLLM, llama.cpp ni otros motores, lo que limita la portabilidad.
- La evaluación Gauntlet se ejecutó una sola vez por modelo; el propio autor señala que 5/7 frente a 6/7 está dentro de la varianza entre ejecuciones.
- Existe una discrepancia entre los 125B declarados en la model card y los 17,920 registrados en safetensors del repo; conviene verificar el conteo real de parámetros antes de planificar hardware.
- Riesgo de alucinación no cuantificado en la información disponible; los segmentos de documentación y prosa muestran la mayor degradación, lo que sugiere cautela en tareas de recuperación factual extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored
- Modelo base (Swift 1.5 de UkisAI): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base referenciado en la model card: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Repositorio del motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Repositorio de Strata: https://github.com/Niko1221/Strata
- Build comparable de SC117: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Licencia: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored/blob/main/LICENSE
- Mediciones completas: GATES.md en el repositorio del modelo
