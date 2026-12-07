# davidxifeng/Inkling-2-Mini-Ora-GGUF

## Resumen

Inkling-2-Mini-Ora-GGUF es un paquete de cuantizacion GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido aqui por el usuario davidxifeng. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y 3.000 millones activos, con 128 expertos y enrutamiento Top-8, disenado para un contexto de hasta 1 millon de tokens. Esta version concreta empaqueta el backbone de texto cuantizado a aproximadamente 2,6 bits por peso junto con la torre de vision en BF16 y un drafter de decodificacion especulativa DFlash2 en 4 bits.

El paquete resuelve el problema de desplegar un modelo multimodal grande en hardware de consumo, en particular en Apple Silicon. Incluye tres ficheros GGUF: el backbone de texto mixto de 7,87 GiB, el proyector visual BF16 de 612 MiB y el drafter especulativo de 407 MiB. Los tres son compatibles con llama.cpp estandar y con el motor kikyo, que los descubre automaticamente.

La relevancia actual radica en la combinacion de tres elementos poco frecuentes en un mismo paquete: arquitectura MoE con nucleo recurrente (loop), vision multimodal integrada y decodificacion especulativa, todo ello con licencia Apache 2.0 y pesos en formato GGUF listos para ejecutar en un portatil con GPU integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (looped MoE), 24 capas fisicas con 3 pasadas recurrentes = 48 capas logicas; torre de vision ViT de 23 capas |
| Parametros totales | 26.000 millones (segun model card); 164.285.696 en el fichero safetensors reportado (dato parcial, probablemente solo un subconjunto) |
| Parametros activos | 3.000 millones (128 expertos, Top-8) |
| Longitud de contexto | Diseno de hasta 1.000.000 de tokens |
| Tipos de cuantizacion | Mixta: Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ2_S, IQ1_M, Q2_0, NVFP4 (media ~2,6 bpw); vision en BF16; drafter en 4-bit MLX affine (group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con un nucleo recurrente: 24 capas fisicas que se ejecutan en tres pasadas, dando lugar a 48 capas logicas efectivas. El enrutamiento Top-8 sobre 128 expertos mantiene solo 3.000 millones de parametros activos por token, lo que reduce el coste computacional en inferencia pese a los 26.000 millones totales. La torre de vision es un ViT de 23 capas con un merger espacial 2x2 que proyecta las representaciones visuales al espacio del modelo de lenguaje. El vocabulario del `lm_head` alcanza las 200.058 entradas.

El paquete incluye un drafter de decodificacion especulativa DFlash2 de 5 capas con bloque 8, exportado en 4 bits. Este drafter propone tokens que el modelo principal verifica, acelerando la decodificacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort`.
- Respuesta a preguntas visuales (VQA) y descripcion de imagenes mediante la torre ViT integrada.
- Soporte de tool calling y uso de herramientas, segun las etiquetas del modelo.
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa con DFlash2, que propone tokens sobre el vocabulario completo de 200.058 entradas sin truncamiento de shortlist.
- Pasadas de bucle variables (1 a 5) para ajustar el equilibrio entre calidad y coste.
- Carga diferida de la vision: los workloads solo de texto no consumen memoria GPU de vision.
- Soporte de adaptadores LoRA (PEFT / vLLM) con intercambio en caliente sin recargar los pesos base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de escritorio en Apple Silicon: el paquete completo ocupa unos 8,9 GiB y cabe en un Mac con 24 GB de memoria unificada, permitiendo un asistente local con vision y razonamiento sin conexion.
- Descripcion y analisis de imagenes en local: con `llama-mtmd-cli` o kikyo se puede procesar una imagen y generar descripciones o responder preguntas sobre ella, util para catalogacion de fotos o accesibilidad.
- Generacion de codigo asistida con tool calling: el modelo puede integrarse en un servidor compatible con OpenAI mediante `kikyo serve` y conectarse a herramientas externas para tareas de desarrollo.
- Agentes multi-paso en el borde: gracias al contexto de hasta 1 millon de tokens de diseno y al soporte de razonamiento multi-paso, puede mantener cadenas largas de acciones en un dispositivo local.
- Prototipado de investigacion en vision-lenguaje: investigadores pueden experimentar con un modelo MoE multimodal cuantizado sin infraestructura de GPU dedicada.
- Servicio de inferencia con intercambio de LoRA: en `kikyo serve` se pueden adjuntar y retirar adaptadores LoRA en caliente (~175 ms adjuntar, ~3 ms retirar) para servir multiples tareas especializadas sobre una sola base.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 incluido permite medir el impacto de la decodificacion especulativa en throughput sobre hardware de consumo.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 con 24 GB y 100 GB/s de ancho de banda, con `temp=0` y `reasoning_effort="none"`:

| Motor / modo | Prefill | Throughput de decodificacion | Notas |
|---|---:|---:|---|
| `llama-cli` (b12906) baseline | 9,2 tok/s (25 tok) / 93,7 tok/s (323 tok) | 12,5-14,8 tok/s | Backend Metal de referencia |
| `kikyo run` serial (`--drafter off`) | 46,7 tok/s (23 tok) / 155-164 tok/s (323-743 tok) | 23,9-25,5 tok/s | 1,72x-1,91x frente a llama-cli |
| `kikyo serve` serial (caliente) | 46-55 tok/s (corto) / 168,5 tok/s (423 tok) | 18,8-22,0 tok/s | Logits completos de 200K |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 7,87 GiB para el backbone de texto, 612 MiB para la vision (cargada de forma diferida) y 407 MiB para el drafter; en total unos 8,9 GiB si se cargan los tres.
- Cabe en GPU de consumo con 12 GB o mas de VRAM, y en Mac con memoria unificada de 16 GB o superior (los benchmarks se hicieron en un M3 de 24 GB).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con Metal; en el lado NVIDIA, tarjetas con al menos 12 GB como RTX 3060 12 GB, RTX 4070, RTX 4090; A100 y H100 para despliegues de mayor escala.
- Opciones de despliegue: kikyo (Apple Silicon Metal 4, con descubrimiento automatico de companions y servidor compatible con OpenAI/Anthropic), llama.cpp (`llama-cli`, `llama-mtmd-cli`).
- Latencia y throughput medidos: 23,9-25,5 tok/s en decodificacion serial con kikyo en M3; 12,5-14,8 tok/s con llama-cli; prefill de hasta 168,5 tok/s en kikyo serve.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Ora-GGUF | 26B totales / 3B activos (MoE) | 1M (diseno) | Si | Apache 2.0 | GGUF |
| Modelos MoE de ~20-30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables directos en la documentacion proporcionada. El modelo base es de Thinking Machines, y existen variantes derivadas como oracomputing/Inkling-2-Mini-Ora-GGUF e incoai/Inkling-2-Mini-DFlash2, que son las fuentes de este paquete.

## Limitaciones y advertencias

- La cuantizacion mixta a ~2,6 bpw puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones de calidad que cuantifiquen esta perdida.
- El dato de parametros del fichero safetensors (164 millones) no concuerda con los 26.000 millones indicados en la model card; conviene tratar la cifra con cautela.
- No hay informacion sobre sesgos, datos de entrenamiento ni idiomas soportados, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- El contexto de 1 millon de tokens es un diseno del modelo base; el rendimiento real con contextos muy largos en esta cuantizacion no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados deben verificarse por separado.
- El drafter DFlash2 solo se descubre automaticamente en kikyo; en llama.cpp no se aprovecha la decodificacion especulativa.
- La vision se carga de forma diferida en kikyo, pero en llama.cpp requiere pasar `--mmproj` explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/davidxifeng/Inkling-2-Mini-Ora-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Ora: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Variante DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio kikyo (qwen-image-zig): https://github.com/davidxifeng/qwen-image-zig
- Script de exportacion de companions: https://github.com/davidxifeng/qwen-image-zig/blob/main/tools/export_inkling2_gguf_companions.py
