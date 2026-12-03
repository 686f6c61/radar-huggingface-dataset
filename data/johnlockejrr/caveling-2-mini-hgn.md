# johnlockejrr/Caveling-2-Mini-HGN

## Resumen

Caveling-2-Mini-HGN es un empaquetado en formato Halogen (`.hgn`) del modelo Caveling-2-Mini, un fine-tune de atención sobre Inkling-2-Mini desarrollado por caveman-so que reduce la longitud del razonamiento manteniendo la precisión. Este repositorio, publicado por johnlockejrr, convierte los pesos a formato HGN con parches específicos en las proyecciones de atención, orientado a su ejecución en hardware AMD Strix Halo (`gfx1151`) mediante ROCm y el servidor Halogen Flash.

El modelo subyacente es una arquitectura MoE derivada de Thinking Machines Inkling-2-Mini, con torre de visión y cabecera de draft (MTP) para decodificación especulativa. La edición de Caveling afecta únicamente a las proyecciones de atención en BF16 (168 slots en 24 capas), dejando intactos los expertos, el router, las compuertas de bucle, la visión y el MTP respecto al modelo base.

La relevancia de este pack es acotada: no es un modelo de propósito general distribuible en transformers, vLLM o llama.cpp, sino un artefacto de despliegue para una ruta de inferencia concreta (Halogen preview sobre Strix Halo). Su interés principal reside en el ahorro de tokens de razonamiento (aproximadamente un 43% según el autor del fine-tune) y en servir como ejemplo de repack de pesos cuantizados para aceleradores AMD integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Inkling-2-Mini) con torre de vision y cabecera MTP de draft; fine-tune de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (remite a las notas de Peonist inkling-preview) |
| Tipos de cuantizacion | Expertos NVFP4/MXFP8 (passthrough); atencion Q8G32 (RTN, `t ∈ {127,124,121,118}`) y BF16 en `wr`/`wsink` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF, transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) que incluye una torre de visión, compuertas de bucle y una cabecera MTP (multi-token prediction) usada como draft head para decodificación especulativa. Caveling-2-Mini aplica un fine-tune exclusivamente sobre las proyecciones de atención en BF16: 24 capas × 7 proyecciones (`wq`, `wk`, `wv`, `wo`, `wgate`, `wr`, `wsink`), es decir, 168 slots. Los expertos, el router, las compuertas de bucle, la visión y el MTP permanecen byte-idénticos al modelo base.

Este repositorio realiza un repack `bf16-to-hgn inkling-repack`: clona el pack Halogen de Peonist (`halogen-inkling-2-mini`) y parchea los slots de atención que difieren respecto a Caveling. Las proyecciones `wq`/`wk`/`wv`/`wo`/`wgate` se codifican en Q8G32 con cuantización RTN (no bit-exacta respecto a la conversión stock de Peonist, aproximadamente un 85% de coincidencia bit a bit en atención stock), mientras que `wr`/`wsink` se mantienen en BF16. No se dispone de información sobre el volumen de tokens de entrenamiento ni la composición del dataset del fine-tune original.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (`xhigh` y `low`), heredado de Inkling-2-Mini.
- Razonamiento abreviado: el fine-tune de Caveling reduce la longitud de las cadenas de razonamiento manteniendo la precisión reportada por el autor.
- Procesamiento de imágenes mediante la torre de visión incluida (byte-idéntica al base, no reentrenada por Caveling).
- Decodificación especulativa mediante la cabecera MTP y su mapa de vocabulario de draft.
- Etiquetas think para separar razonamiento de respuesta final (según la ruta de inferencia de Inkling).
- Soporte de tool calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el modelo permite seleccionar el nivel de esfuerzo (`xhigh` o `low`) y, según el autor del fine-tune, reduce aproximadamente un 43% los tokens de razonamiento con una precisión cercana al base, lo que resulta adecuado para pipelines con límites de coste por consulta.
- Despliegue en hardware AMD Strix Halo: el pack está diseñado para ejecutarse con el servidor Halogen Flash sobre `gfx1151` vía ROCm, lo que permite servir el modelo en un equipo integrado con acelerador AMD en lugar de GPU dedicada.
- Prototipado de asistentes con visión: la torre de visión incluida permite procesar imágenes junto con texto en la misma API compatible con `/v1/chat/completions`.
- Evaluación de decodificación especulativa: la cabecera MTP y su mapa de vocabulario permiten medir el impacto del draft head en latencia y throughput dentro de la pila Halogen.
- Investigación sobre edición selectiva de atención: el repositorio documenta el plan de parcheo (168 slots, codificaciones Q8G32 y BF16) y sirve como referencia reproducible para estudiar cómo un fine-tune de atención altera el comportamiento de razonamiento sin tocar los expertos.
- Pruebas de compatibilidad de motores de inferencia: útil para validar la ruta Halogen frente a otras pilas (transformers, vLLM, llama.cpp), que no cargan estos pesos, en tareas de benchmarking interno.
- Servicio local de chat con contexto multimodal: mediante la API en el puerto 8731 y el id de modelo `inkling-2-mini`, se puede integrar en aplicaciones locales que requieran texto e imagen sin salir del equipo.

## Benchmarks y rendimiento

Los datos disponibles provienen del autor del fine-tune (caveman-so) y no han sido re-medidos sobre el pack Halogen:

| Metrica | Resultado reportado |
|---|---|
| Precision de texto (esfuerzo `xhigh`) | ~100,5% del modelo base |
| Tokens de razonamiento | ~43% menos que Inkling-2-Mini |
| TTFA estimado | ~1,71× respecto al base |
| Retencion en vision (sin entrenar) | ~99,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,4 GB en total; el peso principal `inkling2-mini.hgn` son 17.755.012.160 bytes (~16,5 GiB), la torre de visión ~0,6 GiB y la cabecera MTP ~0,2 GiB. Se recomienda reservar memoria adicional para el runtime y el contexto.
- GPU objetivo: AMD Strix Halo con `gfx1151` y ROCm; el pack está pensado para memoria unificada de APU, no para GPU discreta convencional.
- GPU NVIDIA: no disponible; los pesos `.hgn` no cargan en vLLM ni llama.cpp, por lo que no se contemplan A100, H100 ni RTX 4090 en esta ruta.
- Consumer GPU: no aplica en el sentido habitual; el hardware de referencia es una APU AMD Strix Halo.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview` con Podman o Docker, pasando dispositivos `/dev/kfd` y `/dev/dri` y los grupos adecuados (`keep-groups` en Podman, `video` y `render` en Docker).
- Latencia y throughput: no disponible; solo se reporta el TTFA relativo (~1,71× del base según el autor del fine-tune), sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Caveling-2-Mini-HGN (este) | no disponible | no disponible | `.hgn` | Apache-2.0 + AUP | Solo Halogen/Strix Halo; atencion Q8G32/BF16 |
| caveman-so/caveling-2-mini | no disponible | no disponible | safetensors BF16 (atencion) | Apache-2.0 + AUP | Fine-tune de atencion, sin repack HGN |
| peonist-ai/halogen-inkling-2-mini | no disponible | no disponible | `.hgn` | Apache-2.0 + AUP | Base Halogen preview sin edicion de atencion |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | NVFP4/MXFP8 + BF16 | Apache-2.0 + AUP | Modelo fundacional original |

## Limitaciones y advertencias

- Los pesos son exclusivos de Halogen: no cargan en transformers, vLLM ni llama.cpp; requieren el servidor `halogen-flash-server` en su variante inkling-preview.
- Ruta de preview: el propio autor advierte de asperezas e inestabilidad esperables en el motor y en el empaquetado.
- La cuantización Q8G32 de la atención es RTN y no bit-exacta respecto a la conversión stock de Peonist; puede introducir diferencias numéricas frente al modelo original.
- Los datos de rendimiento (precisión, ahorro de tokens, TTFA) provienen del autor del fine-tune y no han sido re-validados sobre Halogen; deben re-medirse para cada caso de uso.
- No es una barrera de seguridad: los autores indican tratar las salidas como no confiables.
- La torre de visión no fue reentrenada por Caveling; su comportamiento es el del modelo base.
- No se debe usar el repositorio GGUF como fuente para Halogen; hay que partir de los safetensors NVFP4.
- Licencia Apache-2.0 sujeta a la Model Acceptable Use Policy de Thinking Machines, que puede restringir ciertos usos comerciales o de despliegue.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Caveling-2-Mini-HGN
- Modelo base fundacional: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack Halogen de referencia: https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Fine-tune de atención: https://huggingface.co/caveman-so/caveling-2-mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview
