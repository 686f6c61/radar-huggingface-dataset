# Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF es una cuantización de muy bajo bit (1,73-1,75 bits por peso) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. El objetivo es ejecutar un modelo de arquitectura MoE de gran tamaño en una única APU AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, manteniendo unos 97,3 GiB en memoria de GPU y dejando la tabla Engram de 110 GB en SSD con lectura bajo demanda. La versión 1017 corresponde al 17 de octubre y está marcada por el propio autor como obsoleta frente a la versión 1214 (14 de diciembre), que añade entrada de imagen (visión) y un drafter MTP actualizado.

La ficha técnica del modelo base (parámetros totales, longitud de contexto nativa, idiomas, licencia original) no está disponible en la información proporcionada; el repositorio solo documenta el proceso de cuantización, poda de expertos y despliegue. La licencia declarada del repositorio es MIT y el pipeline es text-generation con pesos en formato GGUF. El modelo ha recibido 51.560 descargas y 10 likes, con un tamaño de repositorio de 875 GB que agrega todas las variantes publicadas (cada build individual ronda los 215 GB).

Es relevante ahora porque demuestra una vía práctica de inferencia local de un MoE grande en hardware de consumo de gama alta con memoria unificada, combinando poda selectiva de expertos, cuantización ROCmIQ (diseñada para Vulkan/GPU AMD) y decodificación especulativa mediante un drafter MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tabla Engram; modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se debe inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens objetivo (64K), configurada con `-c 65536` |
| Tipos de cuantizacion | ROCmIQ1_S (gate/up) + ROCmIQ2_XXS (down), 1,73 bit; GSQ-RCO IQ1_M, 1,75 bit; drafter en IQ2_XXS_ROCMIQ, Q4_0_STRIX y Q8_0_ROCMFPX |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 del modelo + 1 de la tabla Engram) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE y una tabla Engram de búsqueda (110,6 GB en el shard 4) que el autor mantiene en SSD y consulta bajo demanda mediante `-lzm on`. La cuantización reduce el modelo a 1,73-1,75 bits por peso y aplica poda de expertos: se conservan los 312 expertos de 384 (build IQ1_S_ROCMIQ-E312) o 320 de 384 (build IQ1_M-E320), manteniendo los "expertos más útiles" de cada capa a 1-2 bits. El resultado ocupa unos 97,3 GiB en memoria de GPU.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). En el proceso de cuantización se aplica "abliteration" para eliminar los rechazos del modelo original, por lo que se trata de una variante uncensored. La calidad se evalúa frente al modelo completo con divergencia KL sobre wikitext-2 (32 chunks de 2048 tokens, CPU): el build E312 obtiene KL 0,524 ± 0,006, 78,4% de coincidencia en el token top y perplejidad 3,43, frente a 2,28 del modelo completo nativo MXFP4. Se incluye además un drafter MTP opcional (DStrix) para decodificación especulativa, con aceptación de tokens borrador del 55,5-56,1% (unos 2,65 tokens por pasada del modelo principal).

## Capacidades

- Generación de texto en el modelo base; esta variante 1017 no incluye entrada de imagen (la visión llega en la versión 1214).
- Razonamiento con modo thinking: el autor advierte que, con thinking activado, el modelo puede planificar extensamente antes de responder a peticiones que el original rechazaría.
- Decodificación especulativa mediante drafter MTP (tipo `draft-dspark`) para acelerar la generación.
- Comportamiento "uncensored" por abliteración, con rechazos eliminados respecto al modelo original.
- Soporte de plantillas Jinja (`--jinja`) y compatibilidad con endpoints, según los tags del repositorio.
- Capacidades multilingües: no disponible.
- Tool calling / function calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en un único equipo Strix Halo: el modelo permite ejecutar un DeepSeek-V4.1-Flash cuantizado a ~97 GiB de VRAM con contexto de 64K, adecuado para desarrolladores que quieren un modelo de gran capacidad sin servidores multi-GPU.
- Asistentes de programación en local: con contexto de 64K y plantilla Jinja, se puede usar como backend de `llama-server` para autocompletado y refactorización de código en un flujo de trabajo de escritorio.
- Investigación sobre cuantización extrema: los builds E312 y E320 sirven para estudiar el compromiso entre poda de expertos, bits por peso y calidad (KL, perplejidad), con métricas publicadas frente al modelo completo.
- Evaluación de decodificación especulativa: el drafter DStrix permite medir ganancias de throughput en hardware AMD con ROCmFPX, comparando aceptación de tokens borrador entre cuantizaciones IQ2_XXS, Q4_0 y Q8_0.
- Procesamiento de documentos largos offline: la ventana de 64K y la tabla Engram en SSD permiten analizar textos extensos sin enviar datos a la nube, en entornos con requisitos de privacidad.
- Experimentación con modelos sin filtros de rechazo: para casos de investigación en seguridad o análisis de sesgos, la variante abliterada permite estudiar respuestas que el modelo original declina.
- Benchmarking de hardware Strix Halo: el repositorio documenta el uso con Vulkan/ROCmFPX y sirve como referencia para medir rendimiento en Ryzen AI Max+ 395 con 128 GB de memoria unificada.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación de la cuantización frente al modelo completo, wikitext-2, 32 chunks de 2048 tokens, CPU):

| Build | KL divergence | Same top token | Perplexity |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4% | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7% | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Aceptación del drafter DStrix con IQ1_S_ROCMIQ-E312 como modelo principal (6 prompts fijos, greedy, CPU): 55,5-56,1% frente al 56,0% del drafter original, unos 2,65 tokens por pasada del modelo principal.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 97,3 GiB para el modelo; unos 102 GiB si se añade el drafter IQ2_XXS (4,4 GiB adicionales).
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada; es necesario configurar en BIOS o en AMD Software la memoria gráfica máxima (~100 GiB) o elevar el límite GTT en Linux.
- Almacenamiento: SSD NVMe rápido, ya que la tabla Engram de 110,6 GB permanece en disco y se lee bajo demanda; cada build individual ocupa unos 215 GB.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.); el requisito de ~97 GiB de memoria de GPU lo limita a APUs con memoria unificada grande o GPUs de centro de datos con suficiente VRAM.
- Despliegue: fork ROCmFPX de llama.cpp (el llama.cpp upstream no soporta DeepSeek-V4.1), con compilación Vulkan (`-DGGML_VULKAN=ON`), `llama-server` con `-ngl 99 -lm dio -lzm on -c 65536 --jinja` y, opcionalmente, `-md ... -ngld 99 --spec-type draft-dspark` para el drafter. Los tipos ROCmIQ están diseñados para GPU (Vulkan) y también funcionan en CPU, pero lentamente.
- Latencia y throughput: no disponibles; el autor indica que los builds E312 aún no se han confirmado en una GPU Strix Halo.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre modelos comparables en la información proporcionada. La única comparación publicada es interna: la versión 1214 del mismo autor (visión incluida, drafter de 4,0 GB, KL 0,478 frente a 0,524 de la 1017, mismo requisito de 97,3 GiB de memoria de GPU).

| Modelo | Visión | Drafter | KL divergence | Memoria GPU | Licencia |
|---|---|---|---|---|---|
| 1017 (esta ficha) | No | Sí, 4,8 GB | 0,524 | 97,3 GiB | MIT |
| 1214 (nueva versión) | Sí | Sí, 4,0 GB | 0,478 | 97,3 GiB | MIT |

## Limitaciones y advertencias

- El autor marca explícitamente esta versión (1017) como obsoleta y recomienda la 1214; los archivos antiguos se mantienen solo para usuarios existentes.
- Los builds E312 no se han confirmado en una GPU Strix Halo; el rendimiento real en ese hardware está pendiente de validación por la comunidad.
- La cuantización a 1,73-1,75 bits degrada la calidad: KL 0,524 y perplejidad 3,43 frente a 2,28 del modelo completo, con solo un 78,4% de coincidencia en el token top.
- La poda de expertos descarta 64-72 de los 384 expertos por capa, lo que puede afectar a dominios especializados.
- La abliteración elimina los rechazos del modelo original; esto supone un riesgo para uso en producción sin filtros adicionales y plantea implicaciones de seguridad y cumplimiento.
- El modo thinking puede consumir presupuestos de tokens muy altos en peticiones que el modelo original rechazaría; el autor recomienda ampliar el presupuesto o reducir el esfuerzo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas en la información disponible.
- Idiomas soportados: no disponible.
- Uso de `-lm mmap` desaconsejado en GPUs integradas (puede volcar toda la tabla Engram en RAM y provocar fallos del driver); usar `-lm dio -lzm on`.
- Requiere un fork específico de llama.cpp (ROCmFPX) y versiones concretas (commit `bb36a5fdb` o posterior para ROCmIQ; `5442b0714` o posterior para el drafter).
- La licencia MIT se declara para el repositorio de cuantización; no se especifican restricciones adicionales del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF
- Nueva versión recomendada: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referenciado en la model card)
- Papers citados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no verificados en la información proporcionada)
