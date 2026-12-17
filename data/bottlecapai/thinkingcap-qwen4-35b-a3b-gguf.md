# bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-GGUF es la distribucion en formato GGUF del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un ajuste fino sobre el modelo base Qwen4-35B-A3B del equipo Qwen (2026). El objetivo declarado del ajuste es reducir el numero de tokens de salida un 29 % de media manteniendo una precision media del 76,7 % frente al 77,9 % del modelo base, ambos medidos en la version bf16. Se trata, por tanto, de un modelo orientado a la eficiencia de razonamiento ("efficient thinking") mas que a superar al base en precision.

El modelo es de arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B del nombre. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto). Los pesos completos en el Hub suman 56.376.690.560 parametros, un dato que no coincide con la nomenclatura del nombre y que conviene tener en cuenta al planificar el despliegue.

Esta ficha cubre especificamente la cuantizacion GGUF, pensada para ejecucion local con llama.cpp y runtimes compatibles como Ollama o LM Studio. El repositorio ocupa 550,3 GB e incluye varias cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS) junto con la cabeza MTP actualizada que Qwen publico el 2026-12-07 para mejorar la velocidad de generacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; etiqueta `qwen4_moe` |
| Parametros totales | 35B (segun nombre); pesos completos en el Hub: 56.376.690.560 |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano por cuantizacion (todos los pesos) | BF16: 112,8 GB; Q8_0: 60,0 GB; Q6_K: 51,3 GB; Q4_K_M: no disponible en el extracto; IQ4_XS: no disponible en el extracto |
| Tamano solo modelo de lenguaje (sin tabla n-gram ni cabeza MTP) | BF16: 70,1 GB; Q8_0: 37,3 GB; Q6_K: 28,8 GB |
| Cabeza MTP (`blk.40`) | BF16 en BF16; Q8_0 en Q8_0; Q6_K en Q6_K; Q5_K en Q4_K_M e IQ4_XS (normas en F32) |
| Herramienta de conversion | llama.cpp, commit `0a06981` |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 550,3 GB |
| Descargas / likes | 28.372 descargas, 33 likes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Qwen4: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El pipeline declarado como image-text-to-text implica que el modelo acepta entradas de imagen y texto, aunque la model card de esta cuantizacion no detalla el modulo de vision ni el numero de tokens de contexto.

El ajuste fino de BottleCap AI se centra en la eficiencia de razonamiento: segun la model card, reduce los tokens de salida un 29 % de media a cambio de una perdida de 1,2 puntos de precision media (76,7 % frente a 77,9 % del base, ambos en bf16). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion GGUF se genero con llama.cpp `0a06981`; las variantes Q4_K_M e IQ4_XS usan los mismos tipos por tensor que las cuantizaciones dinamicas de Unsloth para el modelo base, pero con una matriz de importancia propia calculada a partir de estadisticas de activacion sobre un corpus de calibracion con plantilla de chat. Los archivos incorporan la cabeza MTP actualizada que Qwen publico el 2026-12-07 para mejorar la velocidad de generacion.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Razonamiento con modo de pensamiento eficiente: el ajuste esta disenado para reducir tokens de salida en un 29 % de media.
- Decodificacion especulativa mediante la cabeza MTP incluida en los archivos GGUF, orientada a mejorar la velocidad de generacion.
- Ejecucion local con llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de gran memoria: las cuantizaciones Q6_K (28,8 GB solo LM) y Q8_0 (37,3 GB solo LM) permiten ejecutar el modelo en una unica GPU de 48 GB o en dos GPU de 24 GB, con la cabeza MTP activa para acelerar la generacion.
- Asistentes conversacionales con requisito de coste por token: el ajuste reduce los tokens de salida un 29 % de media, lo que abarata la facturacion por token en servicios de chat de alto volumen a cambio de 1,2 puntos de precision media.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados en flujos locales sin enviar datos a la nube.
- Inferencia en entornos con requisitos de soberania de datos: al ser GGUF y licencia Apache 2.0, el modelo se puede ejecutar integramente en infraestructura propia con llama.cpp, sin dependencia de API externas.
- Prototipado rapido con Ollama o LM Studio: las cuantizaciones Q4_K_M e IQ4_XS, con matriz de importancia propia, estan pensadas para equipos con menos VRAM y permiten validar el modelo antes de pasar a cuantizaciones mayores.
- Evaluacion comparativa de eficiencia de razonamiento: el modelo sirve como referencia para medir el compromiso entre tokens de salida y precision frente al Qwen4-35B-A3B base en tareas de razonamiento.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del modelo bf16, no de las cuantizaciones GGUF:

| Metrica | ThinkingCap-Qwen4-35B-A3B | Qwen4-35B-A3B (base) |
|---|---|---|
| Precision media | 76,7 % | 77,9 % |
| Tokens de salida | -29 % de media | referencia |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo modelo de lenguaje, sin tabla n-gram ni cabeza MTP): BF16 70,1 GB; Q8_0 37,3 GB; Q6_K 28,8 GB. Para Q4_K_M e IQ4_XS no se dispone del tamano exacto en el extracto, aunque por el patron de la tabla deberian situarse por debajo de Q6_K.
- Tamano de los archivos completos (todos los pesos): BF16 112,8 GB; Q8_0 60,0 GB; Q6_K 51,3 GB.
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 48 GB (A6000, L40S) o configuraciones multi-GPU de 2x24 GB; para BF16, configuraciones de 80 GB (A100/H100) o multi-GPU.
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS son las candidatas para GPU de consumo de 24 GB, aunque el tamano exacto no esta disponible en el extracto; Q6_K (28,8 GB) no cabe en una RTX 4090 de 24 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF; el repositorio tambien ofrece variantes FP8, NVFP4 y Basalt en repos separados.
- Latencia y throughput: no disponible. La model card menciona que la cabeza MTP actualizada "improves generation speed", pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / eficiencia | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | 76,7 % precision media, -29 % tokens de salida | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | 77,9 % precision media | no disponible en la informacion | bf16 (referencia) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | no disponible | no disponible en la informacion | GGUF |

La comparativa se limita a estos tres modelos porque son los unicos mencionados en la informacion proporcionada. No se dispone de datos de benchmarks ni de contexto para establecer comparaciones con otras familias.

## Limitaciones y advertencias

- El ajuste sacrifica precision: 76,7 % frente al 77,9 % del base, una perdida de 1,2 puntos medios. En tareas donde la exactitud sea critica, el modelo base puede ser preferible.
- Los datos de evaluacion publicados corresponden al modelo bf16; no hay cifras de precision para las cuantizaciones GGUF, que pueden degradar el rendimiento respecto a bf16.
- La longitud de contexto no esta disponible en la informacion, lo que impide planificar cargas de trabajo con ventanas largas.
- Los idiomas soportados no estan disponibles en la informacion.
- Existe una discrepancia entre los 35B del nombre y los 56.376.690.560 parametros de los pesos completos en el Hub; conviene verificar el tamano real antes de dimensionar hardware.
- El repositorio ocupa 550,3 GB, por lo que descargar todas las cuantizaciones no es practico; se debe seleccionar una sola variante.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se detalla en la informacion disponible; conviene verificarla antes de un despliegue comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Variante NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Variante Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo Qwen4-35B-A3B (Qwen Team): https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth para el base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio de BottleCap AI: https://www.bottlecapai.com/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Especificacion del formato GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
