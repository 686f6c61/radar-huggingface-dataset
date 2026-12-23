# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantización mixta de precisión del checkpoint DeepSeek-V4.1-Flash-1214 (diciembre de 2026), publicada por el usuario IndrasMirror. El modelo base es un transformer de arquitectura MoE (mixture of experts) desarrollado por DeepSeek, y esta versión redistribuye los expertos enrutados en tres formatos distintos —EXL3 trellis, XQ ternario/2-bit/3-bit y MXFP4 nativo— para comprimir el modelo hasta 126 GiB y hacerlo ejecutable en una máquina de consumo con una RTX 4090 y una RTX 3060.

La propuesta es relevante porque demuestra una técnica de cuantización guiada por sensibilidad medida (gradiente sobre el modelo padre) que asigna más bits a los expertos y capas más sensibles. El resultado declarado es un 23 % menos de error modelado frente a un mapa solo-EXL3 a 125 GiB, y una tasa de acuerdo top-1 con la API del modelo padre del 80,99 % en el conjunto de evaluación api1214 (238 casos). Además, incluye un adaptador de "uncensoring" en tiempo de ejecución que se puede activar o desactivar sin recuantizar, y soporte de visión y de un drafter DSpark para decodificación especulativa.

El punto crítico es que **no es un GGUF estándar de llama.cpp/Ollama/LM Studio**: la mayoría de los expertos son tensores EXL3 trellis (tipo 254) en un sidecar, y requiere el motor propietario Xolotl (Xolotl-Ada para RTX 40, o la ruta GGUF para otras tarjetas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados; incluye módulo de visión, drafter DSpark y tablas Engram |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K, configurado con `--max-context 524288`) |
| Tipos de cuantizacion | Mixta: EXL3 trellis (12.861 expertos), XQ ternario/2-bit/3-bit (1.512 expertos), MXFP4 nativo (resto); denso en Q8_0 recuantizado a q6_K en carga; Engram en IQ4NL; KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xolotl` (motor Xolotl-Ada, 155 GB, un solo archivo) y GGUF en subdirectorio `DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF/`; sidecar EXL3 `V41-XQ-EXL3-1214.exl3/`; tablas Engram `V41-1214-Engram-IQ4NL/`; LoRA de uncensoring en `uncensor/` |
| Tamano del repo | 564,6 GB |
| Tamano del modelo desplegado | ~126 GiB de pesos; ~266 GB de disco (NVMe) en Xolotl-Ada, ~264 GB en GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con expertos enrutados por router. Esta versión cuantizada no reentrena el modelo: redistribuye la precisión de cada experto según la "sensibilidad de gradiente" medida sobre el checkpoint padre 1214. Los 12.861 expertos más sensibles se codifican en EXL3 (formato trellis de exllamav3, con profundidad de codebook mixta por experto y un codebook `mul1`); 1.512 expertos se ajustan en XQ (ternario, 2-bit o 3-bit) mediante un procedimiento tipo GPTQ sobre la calibración 1214, no round-to-nearest; el resto permanece en MXFP4 nativo. Las proyecciones densas se sirven en Q8_0 y se recuantizan a q6_K en carga (`STRATA_DENSE_REQUANT=q6_K`).

El proceso de calibración se rehízo por completo respecto al checkpoint anterior (1017), porque todos los expertos comparados cambiaron. El 20 de diciembre de 2026 se aplicó una actualización "Kintsugi heal": se midió la pérdida de cuantización por bandas de 5 capas, se reasignó el presupuesto de bits (las capas 5-14 resultaron las más sensibles) y se recodificaron 5.087 expertos (4.370 nuevos encodes EXL3). El efecto declarado en api1214 fue NLL 0,7227 → 0,7145 y top-1 0,8100 → 0,8118. El modelo base 1214 introduce además un cambio de numérica en atención (la salida `wo_a` redondeada a FP8), activado por el GGUF.

Incluye un adaptador de uncensoring en tiempo de ejecución (`uncensor/ds41-1214.abl2` con `--ablate`, o LoRA con `--lora` en la ruta GGUF) que no modifica los pesos del padre, por lo que se puede desactivar o mejorar sin recuantizar. También incorpora decodificación especulativa mediante un drafter DSpark incluido en el mismo archivo `.xolotl`.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 512K tokens configurados).
- Capacidad de visión (módulo de visión incluido; se activa con `--vision dynamic`).
- Decodificación especulativa con drafter DSpark para acelerar la generación.
- Modo de razonamiento con etiquetas think (mencionado en la model card al evaluar refusals chat/think).
- Adaptador de uncensoring conmutable en tiempo de ejecución (ablación o LoRA).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local de contexto largo en hardware de consumo**: con 512K tokens de contexto y ~126 GiB de pesos, permite procesar documentos extensos (informes, bases de código, transcripciones) en una máquina con RTX 4090 + RTX 3060 y 110 GB de RAM. Adecuado cuando la privacidad impide usar API en la nube y el presupuesto no alcanza para GPUs de datacenter.
- **Asistencia de código y análisis de repositorios**: el contexto de 512K permite cargar varios archivos o un repositorio mediano en una sola ventana; la decodificación especulativa con DSpark reduce la latencia percibida en tareas de autocompletado y explicación.
- **Evaluación comparativa de técnicas de cuantización**: el repo publica métricas de NLL, top-1 y KL frente a la API del padre, lo que lo convierte en un caso de estudio reproducible para investigadores que estudian asignación de bits guiada por sensibilidad en MoE.
- **Investigación sobre alineación y refusal**: el adaptador de uncensoring conmutable (0/100 refusals con LoRA frente a 99/100 en el base, en chat) permite estudiar el efecto de la ablación sobre el comportamiento de rechazo sin recuantizar el modelo.
- **Prototipado de aplicaciones con visión**: el módulo de visión integrado (`--vision dynamic`) habilita tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados, combinadas con el razonamiento de texto en el mismo modelo.
- **Despliegue de servidor local con API compatible**: el comando `xolotl-ada serve --port 8150` expone el modelo como servicio HTTP, utilizable como backend de herramientas internas (chat, resumen, generación de borradores) sin depender de proveedores externos.

## Benchmarks y rendimiento

| Metrica (api1214, 238 casos / 20.372 posiciones, una tarjeta) | XQ-EXL3 1214 |
|---|---:|
| NLL | 0,7217 |
| Acuerdo top-1 con el token de la API | 80,99 % |
| Solapamiento con el top-20 de la API | 0,8042 |
| KL (API top-20 ‖ modelo) | 0,42805 |
| `--ppl` p9k, filas 8000:9000: NLL / top-1 | 2,4171 / 51,70 % |
| Denso EXL3 K5 vs q6_K plano: api NLL / KL(api) / KL(ppl) | 0,7188 / 0,00685 / 0,099666 |
| Denso EXL3 K6 vs q6_K plano: api NLL / KL(api) / KL(ppl) | 0,7227 / 0,00595 / 0,102513 |
| Gauntlet v3-small | 4,50 (4/6/6; API 1214: 4,50) |
| Refusals con LoRA, chat / think (/100) | 0/100 / 0/100 (base: 99/100 / 3/100) |
| Gauntlet v3-small con LoRA | 4,50 |

Rendimiento medido en RTX 4090 + RTX 3060, 110 GB de RAM usable, NVMe PCIe 4.0, contexto 512K, media de dos ejecuciones, 300 tokens generados:

| Prompt | Prompt / decode | Siguiente turno (~150-220 tokens nuevos) | Motor anterior |
|---:|---:|---:|---:|
| 7,3K, primera petición | 806 / 29,9 tok/s | 2,6 s | 248 / 15,2 tok/s, 4,5 s |
| 19,7K | 1.226 / 37,4 tok/s | 2,4 s | 728 / 27,2 tok/s, 4,4 s |

Velocidad declarada a prompt de 20K: 37,4 tok/s en Xolotl-Ada (RTX 40) y 27,2 tok/s en la ruta GGUF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: ~126 GiB de pesos; el autor indica 110 GB de RAM usable en el sistema de referencia (RTX 4090 + RTX 3060). No se especifica el reparto exacto de VRAM por tarjeta.
- **GPU recomendadas**: RTX 4090 como tarjeta principal para la ruta Xolotl-Ada (Ada); RTX 30 (Ampere) puede actuar como segunda tarjeta o como principal en la ruta GGUF. RTX 50 no probada por el autor.
- **Cabe en GPU de consumo**: sí, en configuración multi-GPU (RTX 4090 + RTX 3060), no en una sola tarjeta de consumo.
- **Opciones de despliegue**: exclusivamente motor Xolotl (`xolotl-ada serve`). **No es compatible con llama.cpp, Ollama, LM Studio ni TGI**, porque la mayoría de expertos son tensores EXL3 trellis (tipo 254) en un sidecar.
- **Disco**: ~266 GB en NVMe para Xolotl-Ada, ~264 GB para GGUF.
- **Latencia y throughput**: 37,4 tok/s de decode a 20K de prompt en Xolotl-Ada; 27,2 tok/s en GGUF; 29,9 tok/s a 7,3K en Xolotl-Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored | no disponible (MoE, ~126 GiB cuantizado) | 512K | top-1 80,99 % vs API del padre; Gauntlet 4,50 | MIT | Hugging Face, motor Xolotl |
| DeepSeek-V4.1-Flash-1214 (padre, sin cuantizar) | no disponible | no disponible | referencia de la API (Gauntlet 4,50) | no disponible en la información | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1017 (checkpoint anterior) | no disponible | no disponible | no disponible | no disponible | mencionado como base anterior |
| Mapa solo-EXL3 a 125 GiB (comparación interna del autor) | no disponible | no disponible | ~23 % más de error modelado que el mapa mixto XQ-EXL3 | no disponible | no disponible como release |

No se dispone de datos de otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- **Incompatibilidad de motor**: no funciona con llama.cpp, Ollama, LM Studio ni TGI. Requiere Xolotl (Xolotl-Ada para RTX 40 o ruta GGUF para otras tarjetas). Esto limita seriamente la portabilidad.
- **Requisitos de hardware elevados**: ~126 GiB de pesos y ~266 GB de disco; no cabe en una GPU de consumo individual.
- **Recuento de parámetros no verificado**: el autor advierte explícitamente que el número de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- **`--route-prior` altera la salida**: el ajuste que prioriza expertos ya residentes en una tarjeta acelera la inferencia pero aleja la salida del modelo original.
- **Actualizaciones in-place**: el 20 de diciembre de 2026 se actualizaron el GGUF y el sidecar EXL3 con los mismos nombres; quien descargara antes debe volver a descargar y reejecutar `reassemble.sh` (hashes en `SHA256SUMS`).
- **Uncensoring**: el adaptador elimina los rechazos (0/100 en chat y think con LoRA), lo que puede producir contenido inapropiado o no alineado; debe activarse solo con criterio y en contextos controlados.
- **Idiomas no especificados**: no se documenta la cobertura lingüística; no se puede asumir buen rendimiento en castellano.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad; como cualquier modelo cuantizado, la pérdida de precisión puede incrementar errores.
- **Licencia MIT**: permite uso comercial, pero el modelo base y los componentes derivados pueden tener condiciones adicionales no detalladas en la información disponible.
- **Ruta GGUF más lenta**: 27,2 tok/s frente a 37,4 tok/s en Xolotl-Ada a 20K de prompt.
- **RTX 50 no probada**: no hay garantía de funcionamiento en Blackwell.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Build de Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/tree/main/src/ada
