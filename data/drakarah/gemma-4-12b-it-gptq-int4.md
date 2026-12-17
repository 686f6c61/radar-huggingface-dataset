# drakarah/gemma-4-12B-it-GPTQ-INT4

## Resumen

`drakarah/gemma-4-12B-it-GPTQ-INT4` es una cuantización GPTQ en INT4 (group size 128, simétrica) de `google/gemma-4-12B-it-qat-w4a16-ct`, el checkpoint de 12.000 millones de parámetros de Gemma 4 instruction-tuned entrenado con quantisation-aware training (QAT, group 32) por Google. El autor, drakarah, elimina las torres de visión y audio del modelo base para dejar un modelo solo de texto (text in, text out) y reempaqueta los pesos al layout de kernels INT4 de TensorRT Edge-LLM, orientado a dispositivos NVIDIA Jetson.

La relevancia práctica del checkpoint es que el proceso de cuantización se ha realizado fuera del dispositivo: el conversor de Edge-LLM lee directamente el repositorio sin necesidad de cuantizar en el Jetson, lo que ahorra aproximadamente 4 horas de conversión en un Jetson AGX Orin. El repositorio ocupa 8,2 GB y se publica bajo licencia Apache-2.0, heredada del modelo base.

Se trata de una derivación de la comunidad, no de un lanzamiento oficial de Google, y su evaluación se limita a una comprobación de regresión con HumanEval greedy y una prueba de needle-in-a-haystack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, `gemma4_unified_text`), 328 capas lineales en el decoder (atención y MLP) según la model card |
| Parametros totales | 12B (según el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada en la model card; la prueba de retrieval pasa de 4k a 30k tokens y la configuración de ejemplo de Edge-LLM usa `--max-input-len 2048` y `--max-kv-cache-capacity 49152` |
| Tipos de cuantizacion | INT4 GPTQ, group size 128, simétrica; KV cache INT8 en la inferencia medida |
| Idiomas soportados | no disponible (los datos de calibración son neerlandés, inglés, francés y código) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, empaquetado en el layout GPTQ de TensorRT Edge-LLM |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it-qat-w4a16-ct`, un Gemma 4 de 12B instruction-tuned con quantisation-aware training en configuración W4A16 (pesos INT4, activaciones de 16 bits) y group size 32. Sobre ese checkpoint, drakarah aplica el siguiente pipeline: primero elimina las torres de visión y audio (`strip_multimodal`), después desquantiza los pesos QAT a bf16 de forma exacta y, por último, ejecuta GPTQ capa a capa con group size 128 y cuantización simétrica sobre las 328 capas lineales del decoder (atención y MLP). La calibración usa 128 muestras de 1.024 tokens procedentes de Wikipedia en neerlandés, inglés y francés, además de código fuente.

Los pesos resultantes se reempaquetan de forma bit-exacta al layout GPTQ de Edge-LLM (`conversion_report.json` reporta un error cuadrático relativo medio de 0,0 en el reempaquetado). La cabeza de salida se cuantiza en una pasada GPTQ independiente contra el cuerpo ya cuantizado, con un error relativo de salida de 0,00118 frente a 0,00552 del round-to-nearest. La receta completa está en el repositorio PoC `drakarah/faster-llm-poc` (`poc/lib.sh`, `quantise_gemma4`, `poc/tools/gptq_g128.py`, `gptq_head.py`).

## Capacidades

- Generación de texto solo: entrada de texto y salida de texto; las torres de visión y audio han sido eliminadas.
- Razonamiento y generación de código: validado con HumanEval greedy pass@1 en Jetson AGX Orin.
- Recuperación en contexto largo: la prueba needle-in-a-haystack (valve-in-bay, 3 agujas) pasa entre 4k y 30k tokens, con 2 o 3 aciertos de 3 por el ruido del KV cache INT8.
- Decodificación especulativa con MTP: soporta el asistente `google/gemma-4-12B-it-assistant` como drafter con `--spec-type gemma4_mtp` en TensorRT Edge-LLM.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas; los datos de calibración cubren neerlandés, inglés y francés, pero no se declara el conjunto de idiomas soportados.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos Jetson: el checkpoint está empaquetado para los kernels INT4 de TensorRT Edge-LLM y se construye directamente desde el repositorio sin cuantizar en el dispositivo, lo que encaja en despliegues de borde con Jetson AGX Orin (32 GB) donde el tiempo de conversión es un cuello de botella.
- Asistencia de código en local: con HumanEval greedy del 92,1 % (151 de 164) y 77 tok/s de generación en Jetson AGX Orin, es adecuado para autocompletado y generación de funciones en entornos sin conexión o con requisitos de privacidad.
- Procesamiento de documentos largos con recuperación: la ventana de contexto verificada hasta 30k tokens en needle-in-a-haystack permite resumir o responder preguntas sobre contratos, informes o documentación técnica en local.
- Servidor de chat de baja concurrencia: la configuración de ejemplo de Edge-LLM usa `--max-batch-size 1` y decodificación especulativa con MTP, pensada para un único stream interactivo con baja latencia (prefill en frío de unos 1.040 tok/s y repetición en caliente de un prompt de 1,5k en 0,16 s).
- Evaluación y prototipado de cuantización: sirve como referencia reproducible para comparar el impacto de GPTQ group 128 frente al QAT group 32 original, con los informes de conversión y de la cabeza incluidos.
- Pipelines de generación de texto en francés, neerlandés o inglés: la calibración se hizo con texto de esos idiomas y código, por lo que el comportamiento degradado es más predecible en esas lenguas.
- Integración en aplicaciones de borde con decodificación especulativa: el uso del asistente MTP de Google reduce la latencia de generación sin necesidad de un segundo modelo grande.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 (greedy) | 151 de 164 (92,1 %) | Jetson AGX Orin, TensorRT Edge-LLM, asistente MTP como drafter, KV cache INT8, una sola ejecución greedy |
| Needle-in-a-haystack (valve-in-bay, 3 agujas) | 2 a 3 de 3 aciertos | Entre 4k y 30k tokens, con ruido del KV cache INT8 |
| Error relativo de salida tras GPTQ de la cabeza | 0,00118 | Frente a 0,00552 con round-to-nearest |
| Error del reempaquetado a layout Edge-LLM | 0,0 (cuadrático relativo medio) | Bit-exacto |

El autor advierte que HumanEval es solo una comprobación de regresión aproximada y no una declaración de calidad para otras tareas.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 8,2 GB en INT4; el motor en Jetson AGX Orin ocupa unos 3,6 GB más los pesos externalizados, y el servidor unos 16 GB residentes.
- GPU recomendadas: Jetson AGX Orin 32 GB (MAXN) es la plataforma medida; los kernels INT4 de TensorRT Edge-LLM están orientados a dispositivos NVIDIA Jetson.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el formato está empaquetado para Edge-LLM, no para llama.cpp ni vLLM.
- Opciones de despliegue: TensorRT Edge-LLM (fork `drakarah/TensorRT-Edge-LLM`, rama `dev`), con builder CLI y servidor; se requiere además el asistente `google/gemma-4-12B-it-assistant` para decodificación especulativa MTP.
- Latencia y throughput medidos en Jetson AGX Orin 32 GB (MAXN, single stream, greedy, tree 16): 77 tok/s de generación en HumanEval, prefill en frío de aproximadamente 1.040 tok/s y repetición en caliente de un prompt de 1,5k en 0,16 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `drakarah/gemma-4-12B-it-GPTQ-INT4` | 12B (INT4, group 128) | Hasta 30k verificado en NIAH | HumanEval greedy 92,1 % en Jetson AGX Orin | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/gemma-4-12B-it-qat-w4a16-ct` | 12B (W4A16, group 32) | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base oficial) |
| `google/gemma-4-12B-it-assistant` | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter MTP, no incluido en este repo) |

No se dispone de datos de benchmarks de los modelos base ni del asistente en la información proporcionada, por lo que la comparación cuantitativa se limita al checkpoint derivado.

## Limitaciones y advertencias

- Solo texto: no acepta imagen ni audio; las torres multimodales fueron eliminadas en la conversión.
- El asistente MTP (`google/gemma-4-12B-it-assistant`) es de Google y no está incluido en el repositorio; sin él no se puede usar la decodificación especulativa.
- Los datos de calibración son neerlandés, inglés, francés y código (128 muestras); un dominio alejado de esa distribución puede degradarse más de lo que sugiere el resultado de HumanEval.
- No hay evaluación más allá de HumanEval y needle-in-a-haystack; el autor advierte de que un modelo de 12B puede alucinar y recomienda verificar los números contra la fuente.
- La cuantización a group 128 es más agresiva que el QAT group 32 original, por lo que puede haber pérdida de calidad no medida.
- Uso comercial permitido por Apache-2.0, pero Gemma es una marca de Google y este checkpoint derivado no está respaldado por Google; debe consultarse la licencia de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license`.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de 12B procede del nombre del modelo base.
- El despliegue depende de un fork concreto de TensorRT Edge-LLM (rama `dev`), lo que implica riesgo de mantenimiento y de compatibilidad con versiones futuras.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drakarah/gemma-4-12B-it-GPTQ-INT4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-w4a16-ct
- Asistente MTP: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio PoC con la receta de cuantización: https://github.com/drakarah/faster-llm-poc
- Fork de TensorRT Edge-LLM: https://github.com/drakarah/TensorRT-Edge-LLM (rama `dev`)
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
