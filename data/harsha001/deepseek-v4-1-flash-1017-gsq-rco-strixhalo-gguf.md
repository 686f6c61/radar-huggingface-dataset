# Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de baja precisión del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. El objetivo es ejecutar una versión "uncensored" (sin rechazos) de un modelo MoE de DeepSeek en un único AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, apuntando a una ventana de contexto de 64K. La build recomendada (`IQ1_S_ROCMIQ-E312`) mantiene 312 de los 384 expertos por capa a 1,73 bits y requiere aproximadamente 97,3 GiB en memoria de GPU, mientras que la tabla Engram de 110,6 GB permanece en SSD y se lee bajo demanda mediante mmap.

El repositorio deriva de una cadena de modelos base: los pesos completos sin censura de Infatoshi (con la edición de rechazos de pqhaz en las capas de atención), los expertos GSQ-RCO de ISTA-DASLab, la edición de rechazos de AtomicChat y el drafter DSpark de DeepSeek. Se distribuye en dos builds principales (`IQ1_S_ROCMIQ-E312` e `IQ1_M-E320`) más un drafter opcional (`DStrix`) para decodificación especulativa. Es relevante porque demuestra que es posible ejecutar un modelo MoE de gran tamaño con poda de expertos y cuantización de 1 a 2 bits en hardware de consumo con memoria unificada, a costa de una degradación medible de calidad (KL 0,524 frente al modelo completo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, con capas MTP en el drafter DSpark; detalles de la arquitectura base no disponibles |
| Parámetros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64K (objetivo declarado de la build) |
| Tipos de cuantización | ROCmIQ1_S / ROCmIQ2_XXS (build recomendada, 1,73 bit), GSQ-RCO IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX (drafter), Q8_0 (resto de tensores), Engram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build: 3 de modelo + 1 de tabla Engram) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (DeepSeek-V4.1-Flash-1017) con una tabla de búsqueda Engram de 110,6 GB que se mantiene fuera de la GPU y se accede por mmap. Esta build aplica poda de expertos por capa según la puntuación REAP calculada sobre el modelo completo: se conservan 312 de 384 expertos en `IQ1_S_ROCMIQ-E312` (96,4 % del peso de enrutamiento) y 320 en `IQ1_M-E320`. Los expertos se cuantizan desde los pesos nativos MXFP4 con una matriz de importancia (imatrix) calibrada con texto de agentes y código; el resto de tensores queda en Q8_0 y la tabla Engram en IQ4_NL.

La variante `IQ1_M-E320` parte de los expertos GSQ-RCO de ISTA-DASLab, podados a 320, con la edición de rechazos de AtomicChat aplicada a 82 tensores (salida de atención, down de expertos compartidos y valor de Engram). El drafter `DStrix` es el DSpark de DeepSeek (3 capas MTP) extraído de los pesos de Infatoshi, con escalas de tensor ROCmFPX e imatrix recogida durante decodificación especulativa real. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (modo thinking, con etiquetas think).
- Razonamiento de múltiples pasos y planificación extensa cuando el modo thinking está activado.
- Generación de código y texto de tipo agéntico (la imatrix se calibró con texto de agentes y código).
- Decodificación especulativa mediante el drafter DStrix (3 capas MTP), con una tasa de aceptación de tokens redactados del 55,5 al 56,1 % y unos 2,65 tokens por pasada del modelo principal.
- Comportamiento "uncensored": la edición de rechazos reduce las negativas en JailbreakBench del 98 % al 3 % y en XSTest del 8,4 % al 0 % (según la build `IQ1_M-E320`).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en un solo equipo Strix Halo: ejecutar un MoE grande sin censura con 64K de contexto en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, usando la build `IQ1_S_ROCMIQ-E312` y el drafter `DStrix` para acelerar la generación.
- Asistentes de programación en local: gracias a la imatrix calibrada con código y a la ventana de 64K, el modelo puede mantener contexto de repositorio y generar parches o explicaciones sin salir del equipo.
- Flujos agénticos de múltiples pasos: el modo thinking y la decodificación especulativa permiten cadenas de razonamiento largas con un throughput razonable (unos 2,65 tokens por pasada con drafter).
- Investigación sobre cuantización extrema: el repositorio sirve como referencia reproducible para estudiar el impacto de la poda de expertos (312/384) y de cuantizaciones de 1 a 2 bits sobre la divergencia KL y la perplejidad.
- Evaluación de seguridad y alineación: al ser una variante sin rechazos, es útil para estudiar el comportamiento de modelos abliterados y medir tasas de negativa con JailbreakBench o XSTest.
- Despliegue de servidor compatible con endpoints: el repositorio está marcado como `endpoints_compatible` y se ejecuta con `llama-server` del fork ROCmFPX, lo que permite exponer una API local compatible con clientes OpenAI.
- Prototipado de decodificación especulativa: el drafter `DStrix` permite medir y ajustar la aceptación de tokens especulativos en un modelo MoE real.

## Benchmarks y rendimiento

Calidad frente al modelo completo (wikitext-2, 32 fragmentos de 2048 tokens, CPU; menor KL es mejor):

| Build | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| `IQ1_S_ROCMIQ-E312` | 0,524 ± 0,006 | 78,4 % | 3,43 |
| `IQ1_M-E320` | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Otras métricas declaradas por el autor:

| Métrica | Valor |
|---|---|
| Aceptación de tokens del drafter (6 prompts fijos, greedy, CPU) | 55,5 a 56,1 % (referencia del drafter original: 56,0 %) |
| Tokens por pasada del modelo principal con drafter | ~2,65 |
| GSM8K (`IQ1_M-E320`) | 196 / 200 |
| Rechazos en JailbreakBench (`IQ1_M-E320`) | 98 % → 3 % |
| Rechazos en XSTest (`IQ1_M-E320`) | 8,4 % → 0 % |
| Divergencia KL de `IQ1_M-E320` frente a la build regular | 0,012 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 97,3 GiB en GPU para el modelo; unos 102 GiB si se añade el drafter `IQ2_XXS_ROCMIQ` (+4,4 GiB). La tabla Engram de 110,6 GB permanece en SSD y se lee por mmap.
- GPU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. No hay datos de ejecución en GPUs discretas (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU de consumo? Sí, en el sentido de memoria unificada de Strix Halo; no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo con memoria dedicada convencional.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (el llama.cpp upstream no soporta DeepSeek-V4.1), con `llama-server`, `llama-cli` y `llama-bench`. Compilación con `-DGGML_VULKAN=ON`. Los tipos ROCmIQ están pensados para Vulkan en GPU y también corren en CPU, aunque lentamente.
- Latencia y throughput: no se han publicado mediciones en Strix Halo; el autor pide a la comunidad resultados de `llama-bench` pp512 / tg128 con y sin drafter. Como referencia indirecta, el drafter acepta ~2,65 tokens por pasada del modelo principal en CPU.
- Requisitos adicionales: disco NVMe rápido (descarga de ~215 GB por build, ~110,6 GB de tabla Engram), `-lm mmap` obligatorio y límite de memoria gráfica configurado a ~100-102 GiB en BIOS/AMD Software o GTT en Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (perplejidad wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF (`IQ1_S_ROCMIQ-E312`) | no disponible (312/384 expertos por capa) | 64K | 3,43 (KL 0,524) | MIT | GGUF, Hugging Face |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF (`IQ1_M-E320`) | no disponible (320/384 expertos por capa) | 64K | 3,54 (KL 0,550) | MIT | GGUF, Hugging Face |
| DeepSeek-V4.1-Flash-1017 completo (Infatoshi, MXFP4 nativo) | no disponible | no disponible | 2,28 | no disponible | pesos completos, Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF, Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF, Hugging Face |

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad sube de 2,28 (modelo completo) a 3,43 en la build recomendada, con una divergencia KL de 0,524 y solo un 78,4 % de coincidencia en el token top.
- Modelo "uncensored": las ediciones de rechazos pueden aumentar la probabilidad de contenido sensible o inapropiado; el autor no ha medido las tasas de negativa de la build `IQ1_S_ROCMIQ-E312` por su cuenta.
- Con el modo thinking activado, el modelo puede planificar largamente antes de responder a peticiones que el original rechazaría; se recomienda ampliar el presupuesto de tokens o reducir el esfuerzo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; la cuantización de 1 a 2 bits y la poda de expertos pueden incrementarlo.
- Restricciones de licencia: MIT, pero los modelos base de la cadena (Infatoshi, pqhaz, AtomicChat, ISTA-DASLab) tienen licencias propias que deben revisarse antes de uso comercial.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingüe.
- Requisitos de despliegue muy específicos: solo funciona con el fork ROCmFPX de llama.cpp, exige `-lm mmap`, disco NVMe rápido y ~100 GiB de memoria gráfica; sin estas condiciones no arranca en Strix Halo.
- Las builds `IQ1_S_ROCMIQ-E312` y `DStrix` no se han ejecutado todavía en un Strix Halo según el autor; el rendimiento real no está verificado.
- El repositorio ocupa 875 GB en total porque incluye todas las builds; solo se descarga una (~215 GB), pero hay que seleccionar la carpeta correcta.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Nuevo checkpoint anunciado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Base sin censura (Infatoshi): https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored
- Base con edición de rechazos (pqhaz): https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Base GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Base sin censura (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Tab de discusión comunitaria: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions
- Artículos referenciados en tags: arXiv:2604.18556 y arXiv:2605.00649
