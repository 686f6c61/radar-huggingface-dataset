# gostar77/qwen4-35b-a3b-iq6r-df2-radiance

## Resumen

Qwen4-35B-A3B IQ6R + DFlash2 es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta ficha corresponde a una conversión creada por el usuario gostar77, publicada en diciembre de 2026, que empaqueta el modelo base junto con el drafter RadixArk DFlash2 en un único contenedor de formato propietario (`.rad`) para el motor de inferencia radiance, orientado a GPUs AMD de la arquitectura RDNA4 bajo ROCm.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño con la máxima fidelidad posible respecto a BF16 en hardware de consumo AMD, manteniendo una ventana de contexto muy amplia. Los expertos enrutados se almacenan a unos 6 bits mediante códigos trellis (TCQ-16) con GPTQ, mientras que el tronco (atención, GatedDeltaNet, experto compartido y lm_head) se guarda como int8 rotado, y la tabla PLE n-gram se mantiene en BF16 completo, lo que explica el gran tamaño del archivo.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco común (trellis-coded quantization sobre MoE) y, por otro, sirve como referencia de evaluación de calidad mediante divergencia KL contra el modelo BF16, con controles cuidadosamente diseñados. El contexto soportado es de 262.144 tokens o más, con entrenamiento hasta 1M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y tabla PLE n-gram |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | Expertos enrutados a ~6 bits (TCQ-16, GPTQ), tronco int8 rotado, PLE y vision tower en BF16, drafter int8 RTN |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención estándar combinada con capas GatedDeltaNet (un mecanismo de estado lineal), hyper-connections para el flujo residual y una tabla PLE (probablemente "positional language embedding" o n-gram embedding) que actúa como componente auxiliar. Incluye además una torre de visión, lo que habilita la modalidad image-text-to-text. La denominación A3B indica que, de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token.

Esta conversión concreta no reentrena el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y del drafter RadixArk/Qwen4-35B-A3B-Dflash2. Aplica cuantización GPTQ contra hessianas por experto para los expertos enrutados (excepto 38 expertos atípicos que se conservan en BF16), rotación FWHT-128 y escalas por fila. El drafter DFlash2 se integra como decodificador especulativo con block_size=8, generando 7 tokens por pasada. La tabla PLE se mantiene íntegra en BF16 (38,15 GiB) y se lee desde RAM del host, lo que reduce la huella en VRAM a 29,0 GiB frente a los 35,1 GiB de la variante IQ8R. No se emplea FP8 en ningún componente del archivo.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto muy largas (262.144+ tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas, heredada del modelo base.
- Decodificación especulativa integrada mediante el drafter DFlash2, que acelera la generación a costa de algo de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Análisis de documentos largos: con más de 262.000 tokens de contexto, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada sin truncamiento.
- Asistencia sobre imágenes técnicas: al conservar la torre de visión en BF16, es adecuado para tareas de image-text-to-text como descripción de diagramas o extracción de datos de capturas.
- Generación de código en pipelines locales: la cuantización a 6 bits de los expertos permite ejecutar un MoE de 35B en GPUs AMD RDNA4 de gama alta, integrándolo en flujos de revisión o autocompletado.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de TCQ-16 y GPTQ sobre MoE, con métricas KL publicadas y controles.
- Despliegue en hardware AMD con ROCm: el contenedor `.rad` está construido específicamente para el motor radiance 2.6.0, lo que facilita entornos homogéneos AMD sin depender de CUDA.
- Evaluación comparativa de fidelidad: útil para equipos que necesitan medir la degradación respecto a BF16 antes de adoptar una cuantización en producción.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad (divergencia KL) contra el modelo BF16, no benchmarks de tareas estándar como MMLU o HumanEval.

| Run | Mean KL | Median KL | p99 | Top-1 agree | Stable-position mean KL | PPL vs BF16 |
|---|---|---|---|---|---|---|
| IQ6R (este repo, 67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 91,15 % | 0,01386 | 1,000× |
| IQ5R (63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 90,75 % | 0,01495 | 1,002× |
| IQ8R (54,2 GiB) | 0,1689 | 0,00448 | 3,52 | 90,77 % | 0,01443 | 0,986× |
| keptn KTQ-v1 m523 (43,8 GiB) | 0,1726 | 0,00504 | 3,55 | 90,52 % | 0,01446 | 0,997× |
| rkcth IQ4.3R (41,6 GiB) | 0,1848 | 0,00687 | 3,60 | 89,77 % | 0,01886 | 1,010× |
| Control BF16 + int8 KV | 0,1366 | 0,00309 | 2,89 | 91,95 % | 0,00146 | — |

La evaluación cubre 223 documentos reservados y 651.762 posiciones puntuadas. El propio autor advierte que el modelo es muy sensible a cualquier cambio y que la columna de posiciones estables (61 % de las posiciones) es la comparación más limpia.

## Requisitos de hardware

- VRAM estimada: 29,0 GiB en GPU; el resto del archivo (38,15 GiB de tabla PLE) se lee desde RAM del host. Tamaño total del archivo: 67,19 GiB.
- GPU recomendadas: GPUs AMD RDNA4 con ROCm (el motor radiance está orientado a esta arquitectura). No hay soporte indicado para CUDA.
- Cabe en GPU de consumo: sí, en tarjetas AMD RDNA4 de gama alta con al menos 29 GiB de VRAM más RAM del sistema suficiente para la tabla PLE.
- Opciones de despliegue: motor radiance 2.6.0 exclusivamente (formato `.rad`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona que la variante IQ5R es "un poco más rápida a 8 streams", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tamano archivo | PLE | Mean KL | Stable KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IQ6R (este repo) | 67,2 GiB | BF16 | 0,1566 | 0,01386 | Apache-2.0 | radiance |
| IQ5R | 63,3 GiB | BF16 | 0,1648 | 0,01495 | Apache-2.0 | radiance |
| IQ8R | 54,2 GiB | E4M3 | 0,1689 | 0,01443 | Apache-2.0 | radiance |
| keptn KTQ m523 | 43,8 GiB | E4M3 | 0,1726 | 0,01446 | Apache-2.0 | radiance + plugins |
| rkcth IQ4.3R | 41,6 GiB | E4M3 | 0,1848 | 0,01886 | Apache-2.0 | radiance |

## Limitaciones y advertencias

- Solo funciona con el motor radiance y en GPUs AMD RDNA4; no es portable a CUDA ni a otros runtimes.
- El modelo base es extremadamente sensible a perturbaciones: incluso mantener los pesos en BF16 y usar KV cache en int8 produce una KL media de 0,137, cercana a la de las cuantizaciones.
- La tabla PLE en BF16 ocupa 38,15 GiB y requiere RAM del host; el rendimiento dependerá del ancho de banda de memoria del sistema.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; conviene verificar antes de uso multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución del modelo base y del drafter.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante IQ5R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2-radiance
- Variante IQ8R: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Cuantización keptn KTQ: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Cuantización rkcth IQ4.3R: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
