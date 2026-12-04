# loom-fun/unsloth-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text distribuido originalmente por unsloth en formato GGUF. Este repositorio, publicado por loom-fun, no contiene un modelo nuevo ni un fine-tuning: es un paquete de despliegue para el runtime Loom sobre GPU AMD, generado a partir del checkpoint sin modificar `Inkling-2-Mini-UD-Q4_K_XL.gguf`. El paquete incluye programas `.loom` y una tarjeta `model.json` que permiten servir el modelo con `loom-serve` en hardware Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S).

La relevancia del artefacto es de infraestructura, no de investigación: demuestra que el mismo GGUF puede ejecutarse en Loom con decodificación especulativa (DSpark) y obtener mejoras de throughput frente a llama.cpp ROCm y Vulkan en la misma máquina. Según la model card, el decode en prompt corto pasa de 30,3 tok/s en llama.cpp a 71,9 tok/s en Loom (+137 %), y el prefill de 32k tokens de 304,5 a 2.411,7 tok/s (+692 %). El modelo base es de tipo vision-language con arquitectura denominada `inkling2_loop` en el ecosistema llama.cpp, aunque los detalles de parámetros y contexto no se especifican en la información disponible.

La licencia del paquete es Apache 2.0 y el repo ocupa 0,1 GB, lo que corresponde únicamente a los artefactos de despliegue, no a los pesos completos. Para usar el modelo es necesario descargar el GGUF base desde `unsloth/Inkling-2-Mini-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language, denominada `inkling2_loop` en llama.cpp; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de rendimiento llegan a 32k tokens de prompt) |
| Tipos de cuantizacion | UD-Q4_K_XL (checkpoint empaquetado); otras variantes en el repo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint base); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base. La arquitectura se identifica en la model card como `inkling2_loop`, un tipo de grafo soportado por llama.cpp a partir de la build Vulkan b12211; el pipeline declarado es image-text-to-text, por lo que se trata de un modelo multimodal con entrada de imagen y texto. No se especifican número de parámetros, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante en este repositorio es el sistema de decodificación especulativa DSpark, con un modelo borrador `dspark-Inkling-2-Mini-Q8_0.gguf` que en Loom se ejecuta con profundidad 7 y en llama.cpp con profundidad 3. La model card indica una tasa de aceptación del 70 % de tokens propuestos. Además, Loom enruta prompts de menos de 49.152 tokens a un borrador alternativo (`loom-fun/Inkling-2-Mini-inco-dflash2-GGUF`) y los de mayor longitud al DSpark incluido, lo que sugiere un contexto efectivo de al menos 49k tokens, aunque el dato exacto no se declara.

## Capacidades

- Generación de texto y conversación multi-turno a través de una API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripción, VQA y razonamiento sobre imágenes.
- Modo de razonamiento opcional controlado mediante `chat_template_kwargs.enable_thinking`; en el ejemplo de la model card se desactiva explícitamente.
- Generación de código: la model card incluye una prueba específica de decode sobre un prompt de código, con 102,8 tok/s en Loom.
- Servicio concurrente: se han medido 4 streams en paralelo con agregado de 124,3 tok/s sin drafting.
- Decodificación especulativa integrada con el modelo borrador DSpark.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Servicio local de asistente multimodal en estaciones de trabajo con Strix Halo: el paquete está optimizado para Ryzen AI Max+ 395 con Radeon 8060S, de modo que un equipo de sobremesa puede servir chat con imagen y texto sin GPU dedicada, usando `loom-serve` y el backend amdgpu.
- Procesamiento de documentos largos: el prefill medido de 32k tokens a 2.411,7 tok/s permite ingerir contratos, informes o artículos extensos en pocos segundos antes de generar respuestas, lo que encaja en flujos de resumen y extracción.
- Generación de código asistida en IDE: el decode sobre prompts de código alcanza 102,8 tok/s con drafting, adecuado para autocompletado interactivo y explicación de fragmentos en un servidor local compatible con OpenAI.
- Atención al cliente con contexto conversacional: la ventana de al menos 32k tokens medida permite mantener historiales largos y adjuntar capturas o documentos en la misma conversación.
- Prototipado de agentes visuales: al aceptar imagen y texto en el mismo endpoint, sirve para experimentar con pipelines que reciben capturas de pantalla y devuelven instrucciones o descripciones.
- Evaluación comparativa de runtimes: el paquete incluye una metodología reproducible (mismo GGUF, misma máquina, misma potencia) que permite contrastar Loom frente a llama.cpp ROCm y Vulkan en cargas de decode y prefill.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos sin obligaciones de copyleft, siempre que se respeten las condiciones de los pesos base.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (halo3 EVO-X2, 120 W), Ubuntu 24.04, mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 30,3 | 71,9 | +137 % | 59,7 | 120 % |
| Decode tok/s, contexto 2k | 37,2 | 57,3 | +54 % | 61,6 | 93 % |
| Decode tok/s, contexto 32k | 28,5 | 52,6 | +85 % | 63,8 | 82 % |
| Decode tok/s, prompt de codigo | 37,2 | 102,8 | +176 % | 63,5 | 162 % |
| Prefill tok/s, documento 1k | 535,1 | 2.210,1 | +313 % | 5.262,2 | 42 % |
| Prefill tok/s, documento 2k | 564,0 | 2.502,0 | +344 % | 5.098,7 | 49 % |
| Prefill tok/s, documento 8k | 530,5 | 2.675,2 | +404 % | 4.939,1 | 54 % |
| Prefill tok/s, documento 16k | 438,0 | 2.537,4 | +479 % | 4.748,6 | 53 % |
| Prefill tok/s, documento 32k | 304,5 | 2.411,7 | +692 % | 4.408,5 | 55 % |
| 4 streams, agregado tok/s (sin drafting) | 66,3 | 124,3 | +87 % | 211,8 | 59 % |
| 4 streams, agregado tok/s (con drafting) | n/a | no disponible | — | 99,3 | — |
| Tokens borrador aceptados (speculative decoding) | — | 70 % | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es UD-Q4_K_XL y el repo base ocupa 0,1 GB, pero los pesos completos no se incluyen en este paquete.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con gráficos Radeon 8060S (Strix Halo), memoria unificada; el paquete se sirve con `--device=amdgpu://`.
- GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB): fuera del alcance de este paquete; sus kernels de atención no compilan para RDNA4 en el SDK 0.3.0.
- GPU NVIDIA: no disponible; la model card solo documenta el backend amdgpu de Loom.
- Cabe en GPU de consumo: sí, en el sentido de que el hardware objetivo es un SoC integrado de consumo; no se documentan requisitos para GPU dedicadas de consumo.
- Opciones de despliegue: `loom-serve` (runtime Loom, `hrx-loom[hf]==0.3.0`), con backend amdgpu y `--pool_backing=elastic`; llama.cpp ROCm b1394 y llama.cpp Vulkan b12211 como alternativas comparadas.
- Latencia y throughput: decode de 52,6 a 102,8 tok/s según contexto y tipo de prompt; prefill de 2.210 a 2.675 tok/s hasta 8k tokens y 2.411,7 tok/s a 32k; 124,3 tok/s agregados con 4 streams sin drafting. Consumo medido de 118 W y 2,80 GHz durante carga.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| loom-fun/unsloth-Inkling-2-Mini-loom | paquete de despliegue para Inkling-2-Mini | no disponible | no disponible (pruebas a 32k) | decode 71,9 tok/s y prefill 2.411,7 tok/s a 32k en Strix Halo | Apache 2.0 | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | checkpoint GGUF del mismo modelo | no disponible | no disponible | referencia base; en llama.cpp ROCm 30,3 tok/s decode corto | no disponible en la información | Hugging Face |
| llama.cpp ROCm b1394 | motor de inferencia | n/a | configurable (`-c 38000`) | 30,3 tok/s decode corto, 304,5 tok/s prefill 32k | MIT (no confirmado en la información) | open source |
| llama.cpp Vulkan b12211 | motor de inferencia | n/a | configurable | no soporta la arquitectura `inkling2_loop` en esta build | MIT (no confirmado en la información) | open source |

No se dispone de datos de otros modelos de la misma categoría (vision-language de tamaño Mini) en la información proporcionada, por lo que la comparativa se limita a motores de inferencia y al checkpoint base.

## Limitaciones y advertencias

- Este repositorio no contiene los pesos del modelo: es un paquete de despliegue que depende del GGUF de `unsloth/Inkling-2-Mini-GGUF`.
- El soporte está limitado a AMD Strix Halo con backend amdgpu; la Radeon AI PRO R9700 queda fuera de alcance porque sus kernels de atención no compilan para RDNA4 en el SDK 0.3.0.
- llama.cpp Vulkan b12211 no soporta la arquitectura `inkling2_loop`, por lo que las comparaciones con ese backend no son válidas para este modelo.
- Las cifras de rendimiento superan la roofline en dos filas (decode corto al 120 % y decode de código al 162 %), lo que la propia model card marca con el símbolo ‡; conviene tratarlas con cautela.
- El contexto máximo exacto no se declara; el enrutado de borradores cambia en 49.152 tokens, pero no se confirma que ese sea el límite del modelo.
- No hay información sobre sesgos, tasa de alucinación ni calidad multilingüe del modelo base.
- La licencia Apache 2.0 se aplica al paquete; deben verificarse las condiciones del checkpoint base y del modelo borrador DSpark antes de uso comercial.
- El rendimiento se midió en un equipo concreto (halo3 EVO-X2, 120 W, Ubuntu 24.04) y no en los runners de AMD DevLab a 85 W, por lo que los valores no son directamente trasladables a otros perfiles de potencia.
- El modo de razonamiento está desactivado en el ejemplo de la model card; su comportamiento con `enable_thinking` activo no se documenta.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Checkpoint base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Borrador alternativo para prompts largos: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Referencias arXiv citadas en los tags: arxiv:2408.07978, arxiv:2506.05632, arxiv:2605.00342, arxiv:2607.05147, arxiv:2307.08691, arxiv:2605.11581, arxiv:2602.06036, arxiv:2410.18351, arxiv:2403.02310 (los títulos y contenidos no están disponibles en la información proporcionada).
