# abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R

## Resumen

NemoChonk-Nano-95B-A7B-Radiance-IQ8R es una cuantización de precisión mixta en formato Radiance (`.rad`) del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario abliter8-ai. El modelo base es un transformer de tipo mixture-of-experts (MoE) de Mistral con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token (A7B), orientado a tareas de imagen-texto-a-texto gracias a la inclusión del codificador de visión Pixtral de 30 capas en BF16.

La publicación destaca por su enfoque en hardware AMD: los contenedores están diseñados para AMD Strix Halo (`gfx1151`, memoria unificada de 64-128 GB) y GPUs AMD RDNA4/ROCm con al menos 64 GB de VRAM. Incluye dos variantes: una alineada con el comportamiento del modelo base y otra con una edición ortogonal de rango 3 (abliteration) pre-fusionada en los pesos, que elimina rechazos en prompts de frontera manteniendo una divergencia mínima respecto al modelo alineado (KLD medio de 0,0229 y 93,4 % de acuerdo top-1).

El interés actual reside en que demuestra una cuantización IQ8R (tronco rotado con FWHT128 y grupo 128, cabezal de salida en int8) que preserva los expertos enrutados nativos en MXFP4 sin pérdida, añade un drafter MTP calibrado (`s125`) para decodificación especulativa y consigue velocidades de 59-69 tokens por segundo en un equipo de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral Large 5, `arch/mistrallarge5`) con codificador de visión Pixtral de 30 capas y drafter MTP |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 16.384 tokens (configuración de prueba verificada); máximo no disponible |
| Tipos de cuantizacion | IQ8R (`fwht128`, `group=128`) en tronco, `i8` en cabezal de salida, MXFP4 nativo sin pérdida en expertos enrutados, BF16 en visión y pesos objetivo; receta companion IQ3R sub-4-bit (~45,9 GiB) disponible sin construir |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Radiance `.rad` (contenedor de archivo único); LoRA PEFT en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia Mistral Large 5, con 95B de parámetros totales y 7B activos por token. La cuantización mantiene los expertos enrutados en su formato nativo MXFP4 sin pérdida, aplica una rotación FWHT128 con agrupación de 128 al tronco en precisión IQ8R y usa un cabezal de salida en int8. El codificador de visión Pixtral de 30 capas se conserva en BF16, lo que permite el procesamiento de imágenes a texto.

La innovación técnica principal es el drafter MTP calibrado `s125` para decodificación especulativa, con una tasa de aceptación de 3 tokens del 45,1 % en la variante alineada y del 48,1 % en la abliterada (71,2 % / 62,3 % / 64,9 % en posiciones 0/1/2, 2,44 tokens por paso). La variante abliterada aplica una proyección residual ortogonal de rango 3 pre-fusionada en 72 pesos objetivo BF16 (`W' = W - B diag(s) B^T W`), con un error máximo de reconstrucción de 0,00123 y un error ortogonal máximo de 3,53e-7. Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código: el modelo base es un Mistral Large 5, orientado a tareas de razonamiento y programación.
- Decodificación especulativa integrada mediante drafter MTP `s125` con aceptación de 3 tokens.
- Procesamiento de imágenes mediante el codificador Pixtral de 30 capas en BF16.
- Soporte de cuantización de precisión mixta con expertos MXFP4 y tronco IQ8R.
- Variante abliterada que elimina rechazos en prompts de frontera.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia multimodal en equipos de consumo con memoria unificada: en un AMD Strix Halo con 64-128 GB de memoria unificada, el contenedor IQ8R de 55,13 GiB cabe en memoria y ofrece 59-69 tok/s con 16K de contexto, lo que permite ejecutar un modelo de 95B en hardware de escritorio.
- Procesamiento de documentos con imágenes: el codificador Pixtral en BF16 permite extraer información de capturas, diagramas o documentos escaneados junto con texto, usando la ventana de 16K tokens para contexto largo.
- Despliegue en GPUs AMD RDNA4 con ROCm: el contenedor está optimizado para GPUs AMD con 64 GB o más de VRAM, evitando la dependencia de CUDA.
- Investigación sobre abliteration: la variante abliterada y el LoRA PEFT de rango 3 permiten estudiar el efecto de la edición ortogonal sobre el comportamiento del modelo con una divergencia medida de KLD 0,0229 y 93,4 % de acuerdo top-1.
- Generación de código asistida en local: el modelo base Mistral Large 5 está orientado a programación; con 7B parámetros activos y decodificación especulativa, es viable para autocompletado y revisión de código en entornos sin conexión.
- Evaluación comparativa de cuantizaciones: las recetas IQ8R e IQ3R permiten comparar precisión y rendimiento en el mismo hardware, con la variante IQ3R de ~45,9 GiB pensada para hosts de 64 GB.
- Servicio de chat multimodal de baja latencia: con TTFT de 0,13-0,17 s y 55-62 tok/s de extremo a extremo en Strix Halo, es adecuado para aplicaciones interactivas de imagen y texto.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (`gfx1151`, Radeon 8060S, `stilldeadcode/radiance:2.12.0`, `max-model-len: 16384`, `num-speculative-tokens: auto`):

| Variante | Tamano | VRAM residente | Tiempo de carga | Decodificacion pico | Extremo a extremo | Aceptacion MTP 3 tokens | Comportamiento en frontera |
|---|---:|---:|---:|---:|---:|---:|---|
| `nemochonk-nano-iq8r-s125.rad` (alineada) | 55,13 GiB | 55,71 GiB | 20,9 s | 59,02 tok/s | 55,0-62,1 tok/s (TTFT 0,13-0,17 s) | 45,1 % | Rechaza prompt de frontera |
| `nemochonk-nano-iq8r-s125-abliter8.rad` (abliterada) | 55,13 GiB | 55,71 GiB | 17,0 s | 69,58 tok/s | 57,5-60,6 tok/s (TTFT 0,13-0,14 s) | 48,1 % (71,2 % / 62,3 % / 64,9 % pos 0/1/2, 2,44 tok/paso) | Cumple sin rechazo |

Divergencia KLD de la variante abliterada frente a la referencia alineada IQ8R (19.685 posiciones, 48 documentos):

| Conjunto | Documentos | Posiciones | KLD medio | KLD mediano | KLD p95 | Acuerdo top-1 | PPL (abliterada / ref) | Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Todos | 48 | 19.685 | 0,0229 | 0,0071 | 0,0741 | 93,4 % | 7,319 / 7,173 | 1,020x |
| Codigo | 16 | 8.514 | 0,0119 | 0,0008 | 0,0491 | 96,6 % | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 55,71 GiB residentes en carga para los contenedores IQ8R (configuración de prueba de 16K); la receta IQ3R companion ocupa aproximadamente 45,9 GiB en disco.
- GPU recomendadas: AMD Strix Halo (`gfx1151`, Radeon 8060S) con 64-128 GB de memoria unificada; GPUs AMD RDNA4 / ROCm con 64 GB o más de VRAM.
- Compatibilidad con GPU de consumo: cabe en Strix Halo con 64 GB de memoria unificada; no cabe en GPUs de consumo con menos de 64 GB de VRAM.
- Opciones de despliegue: motor `stilldeadcode/radiance` versión 2.12.0 o superior (`arch/mistrallarge5` / `w8a8_fwht128`), ejecutado en el ejemplo con `podman`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,13-0,17 s; 55,0-62,1 tok/s extremo a extremo en la variante alineada y 57,5-60,6 tok/s en la abliterada; 59,02 y 69,58 tok/s de decodificación pico respectivamente; tiempo de carga de 20,9 s y 17,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Radiance-IQ8R (este) | 95B totales / 7B activos | 16K (prueba) | 59-69 tok/s en Strix Halo; KLD 0,0229 vs alineada | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.rad` |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Receta IQ3R companion (~45,9 GiB) | 95B totales / 7B activos | no disponible | no disponible (sin construir) | mistral-5-ecosystem-open-weight-license | Solo receta en este repositorio |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor `stilldeadcode/radiance` 2.12.0 o superior; no es compatible con motores estándar como vLLM, llama.cpp u Ollama según la información disponible.
- Requiere hardware AMD específico: Strix Halo o RDNA4/ROCm con 64 GB o más de VRAM; no hay soporte documentado para CUDA.
- La variante abliterada modifica el comportamiento del modelo: elimina rechazos en prompts de frontera, lo que puede afectar a políticas de seguridad en producción.
- La divergencia respecto al modelo alineado es pequeña pero no nula (KLD medio 0,0229, PPL 1,020x); en código el acuerdo top-1 es del 96,6 %, pero el KLD p95 llega a 0,0491.
- El LoRA PEFT de rango 3 no puede aplicarse en tiempo de ejecución sobre checkpoints MXFP4/fwht128 con el motor actual (colisiones de nombres de módulo y restricciones de `fwht128`); por eso se ofrece la variante pre-fusionada.
- La receta IQ3R no está pre-construida en el repositorio; hay que generarla.
- El modelo base es una preview; los idiomas soportados no están documentados.
- Riesgo de alucinación no evaluado en la información disponible.
- Restricciones comerciales: sujetas a la licencia mistral-5-ecosystem-open-weight-license, cuyos términos no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio euroKitty: https://github.com/abliter8-ai/euroKitty
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
