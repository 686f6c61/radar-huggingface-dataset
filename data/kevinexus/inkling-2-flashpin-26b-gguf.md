# kevinexus/Inkling-2-FlashPin-26B-GGUF

## Resumen

Inkling-2-FlashPin es una familia de cuantizaciones y ajustes posteriores del modelo base Inkling-2-Mini (26B de parámetros, arquitectura MoE con bucles), desarrollada por el usuario kevinexus y publicada en Hugging Face bajo licencia Apache 2.0. Su objetivo es hacer viable la inferencia de un modelo de 26B en dispositivos con memoria muy limitada, principalmente iPhone y Apple Silicon, reduciendo el peso en disco desde los 52 GB en BF16 hasta 7,91 GB y el pico de RAM residente hasta 2,47 GiB, con una pérdida de calidad controlada.

La propuesta técnica combina cuatro técnicas: fijación de los 40 expertos más activos por capa (hot-40) en índices contiguos para que permanezcan en caché MMID de llama.cpp, entrenamiento con RL multi-entorno (GRPO/TSRL) y alineación de voz natural, cuantización GPTQ-Q2_0 de 2,25 bpw con descomposición de Cholesky sobre las 6.144 matrices de expertos, y un "escudo" selectivo Q4_0 sobre determinadas capas para recuperar la capacidad de tool calling que se degrada a 2 bits.

El resultado son tres variantes descargables: una ultracompacta All-Q2_0 optimizada para ARM i8mm (7,91 GB en disco, 2,47 GiB de RAM), una variante con escudo Q4_0 para Mac, escritorio y CUDA (11,35 GB, ~3,5 GiB de RAM) y una versión legacy v2. El modelo está pensado para conversación, razonamiento y uso de herramientas en local, no para entrenamiento ni para despliegues en la nube a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), 24 capas, 128 expertos, enrutamiento top-8 |
| Parámetros totales | 26B (según denominación del autor; recuento no verificado) |
| Parámetros activos | no disponible (top-8 de 128 expertos en configuración completa; K=4 en despliegue móvil) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ-Q2_0 (2,25 bpw), Q2_K (variante legacy v2), Q4_0 selectivo en capas gate_up/down |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, un transformer MoE de 24 capas con 128 expertos y enrutamiento top-8, que aplica tres pasadas de bucle (loop passes) sobre las capas. FlashPin parte de ese modelo y lo somete a un proceso de cuatro etapas. Primero, permuta los 40 expertos más activos de cada capa a índices contiguos 0..39 para que queden fijados en la caché MMID de llama.cpp en iPhone. Segundo, entrena LoRAs sobre esos hot-40 expertos, junto con atención densa, routers y compuertas de bucle, mediante GRPO/TSRL con datos multi-entorno y alineación de voz conversacional natural, fusionando los pesos con un "weight soup" FP32 exacto (65% Apex RL + 35% Voice).

La tercera etapa reconstruye las 6.144 matrices de expertos en FP32 y las cuantiza con GPTQ-Q2_0 de Cholesky exacto, que según el autor supera a RTN en las 24 capas (reducción de MSE de gate_up entre el 48% y el 69%, sin fallbacks) y recorta la RAM residente un 36%. La cuarta etapa aplica un escudo selectivo Q4_0 sobre 6 tensores gate_up y 24 tensores down, identificados mediante análisis forense de intercambio recíproco de pesos, que restaura la probabilidad de tool call del 0,005% al 73,5%. El modelo se entrenó con el dataset público kevinexus/inkling-2-flashpin-dataset, que incluye trayectorias de agente.

## Capacidades

- Generación de texto conversacional en inglés con voz natural alineada.
- Razonamiento multi-paso y matemáticas (evaluado en MATH-500 y BBH-Hard).
- Generación de código (evaluado en HumanEval+).
- Tool calling / function calling nativo en la variante con escudo Q4_0 (BFCL v3); en la variante All-Q2_0 el soporte es limitado y se recomienda un arnés XML de tool_call.
- Seguimiento de instrucciones (IFEval).
- Razonamiento lógico (ZebraLogic).
- Capacidad de alternar entre modos P=2/K=4 (chat) y P=1/K=4 (rápido/voz) sin recargar el modelo.
- Capacidades multilingües: solo inglés declarado.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional en iPhone: la variante All-Q2_0 con 2,47 GiB de pico de RAM permite mantener conversaciones multi-turno en un dispositivo de 8 GB, con velocidades de decodificación de 30-40 tok/s en ARM.
- Automatización de agentes con tool calling en Mac o escritorio: la variante con escudo Q4_0 recupera el 73,5% de probabilidad de llamada a herramienta, adecuada para pipelines que necesitan invocar funciones nativas BFCL.
- Razonamiento matemático local: MATH-500 al 85% en la variante Q4_0 Shield permite resolver problemas de matemáticas sin conexión en un portátil Apple Silicon.
- Generación de código en entornos sin nube: HumanEval+ al 67,7% con 495 tokens medios por respuesta, útil para autocompletado y revisión de código en local.
- Seguimiento de instrucciones en aplicaciones de productividad: IFEval al 75% en All-Q2_0 permite implementar asistentes que respetan formatos y restricciones estrictas en el dispositivo.
- Evaluación e investigación de cuantización extrema: el repositorio incluye el arnés de evaluación reproducible y el dataset de trayectorias, útil para estudiar el impacto de Q2_0 y del pinning de expertos.
- Despliegue en dispositivos de gama media con 8 GB: la variante All-Q2_0 con repack i8mm reduce el calor y el consumo térmico, adecuada para aplicaciones móviles de larga duración.

## Benchmarks y rendimiento

| Modelo / variante | Disco / RAM | IFEval | BFCL v3 | MATH-500 | BBH-Hard | HumanEval+ | Core-5 medio |
|---|---|---|---|---|---|---|---|
| Base Inkling-2-Mini sin entrenar (1p, K=4) | 52 GB / nube | 10,0% | — | — | — | — | 11,6% |
| FlashPin v2 (m4_soup6040, P=2, K=4) | 10,08 GB / 3,88 GiB | 52,0% | 58,3% | 73,0% | 80,0% | 57,3% | 64,13% |
| FlashPin v3 All-Q2_0 (ultracompacto) | 7,91 GB / 2,47 GiB | 75,0% | 33,3% | 75,0% | 80,0% | 63,4% | 65,35% |
| FlashPin v3 gu_top6_all24dn (escudo Q4_0) | 11,35 GB / ~3,5 GiB | 67,0% | 41,7% | 85,0% | 80,0% | 67,7% | 68,27% |
| Referencia: BF16 completo (3p, K=8) | 52 GB / nube | ~70% | ~75% | ~75-80% | ~80% | ~65-70% | ~70% |

Eficiencia de tokens de razonamiento (gu_top6_all24dn frente a All-Q2_0): MATH-500 con 582,3 tokens medios (−15,4%) y 85,0% de acierto (+10,0 pp); BFCL v3 con 89,0 tokens medios (−13,4%) y 41,7% (+8,3 pp); HumanEval+ con 495,0 tokens medios (−7,9%) y 67,7% (+4,3 pp); ZebraLogic al 35,0% (21/60, +6,7 pp), con 95,45% de acierto cuando termina antes del límite de 1024 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: 2,47 GiB de pico para All-Q2_0 en iPhone 15 Pro (A17 Pro, 8 GB); ~3,5 GiB para la variante con escudo Q4_0; 3,88 GiB para la legacy v2.
- GPU recomendadas: Apple Silicon (M4 Pro medido), iPhone 15 Pro; para la variante -raw se indica CUDA y x86_64, sin modelos concretos especificados.
- Cabe en GPU de consumo: sí, en dispositivos Apple con 8 GB o más; no se detallan requisitos para GPU NVIDIA de consumo.
- Opciones de despliegue: llama.cpp (versión actualizada del autor con detección automática de inkling2_loop.mmid_prerepacked), con variable GGML_MMID_PREREPACKED=1 para ficheros -i8mm en Apple Silicon.
- Latencia y throughput: 30-40 tok/s de decodificación en ARM (1p) para All-Q2_0-i8mm; sin datos de latencia para la variante Q4_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-FlashPin | 26B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Cuantización extrema para móvil |
| Inkling-2-Mini (base) | 26B (MoE) | no disponible | no disponible | HF (thinkingmachines) | 52 GB BF16, requiere nube |
| FlashPin v2 (legacy) | 26B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Baseline previo, menor calidad |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (26B) no está verificado por el autor; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Solo soporta inglés; no se declaran otros idiomas.
- La cuantización a 2 bits degrada capacidades: BFCL v3 cae al 33,3% en All-Q2_0 frente al 41,7% con escudo Q4_0 y al ~75% del modelo completo.
- El tool calling nativo en All-Q2_0 es limitado; se recomienda usar arneses XML de tool_call o la variante con escudo.
- Riesgo de alucinación inherente a modelos de 26B cuantizados a 2 bits; no se han publicado evaluaciones de sesgo.
- Los ficheros -i8mm requieren una versión específica de llama.cpp o la variable GGML_MMID_PREREPACKED=1; los ficheros -raw son para CUDA/x86_64.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a thinkingmachines y no se detallan posibles restricciones adicionales.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinexus/Inkling-2-FlashPin-26B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Write-up técnico interactivo: https://huggingface.co/spaces/kevinexus/inkling-2-flashpin-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/kevinexus/inkling-2-flashpin-dataset
- Código y arnés de evaluación: https://github.com/kevindechang/halo
