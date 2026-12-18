# getroundhouse/nemotron-labs-unified-asr-0.6b

## Resumen

`getroundhouse/nemotron-labs-unified-asr-0.6b` es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) `nvidia/nemotron-labs-unified-asr-0.6b` de NVIDIA, publicada por el usuario getroundhouse para su uso dentro de la aplicación de dictado Roundhouse. El modelo original tiene 0,6 mil millones de parámetros y está orientado a transcripción de voz multilingüe en 25 idiomas europeos. Esta versión redistribuye los pesos en formatos optimizados para inferencia en dispositivo: un encoder en ONNX con operaciones de matriz en 8 bits para CPU (Windows y Linux) y un encoder compilado en Core ML para Neural Engine (macOS e iOS), junto con las redes de predicción y joint del transductor en fp16 (safetensors).

La relevancia de esta ficha radica en que no es la publicación oficial de NVIDIA, sino un artefacto derivado con un contrato de ficheros explícito (`CONTRACT.md`) y verificado frente a NeMo. Esto lo hace útil para desarrolladores que necesiten integrar ASR en local sin depender de servicios en la nube, pero también obliga a advertir que el mantenimiento, la licencia y las garantías recaen sobre el modelo base de NVIDIA y sobre la conversión de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (encoder + red de predicción + red joint), según la estructura de ficheros del repo |
| Parametros totales | 0,6 B (según el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder en int8 (ONNX Runtime y Core ML); redes de predicción y joint en fp16 |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | ONNX (`encoder-int8.onnx`), Core ML (`encoder-int8.mlmodelc`), safetensors (`transducer.safetensors`), vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

La model card describe un transductor compuesto por un encoder, una red de predicción y una red joint. El encoder se exporta en dos variantes: una para ONNX Runtime con cada multiplicación de matrices en 8 bits, pensada para ejecutarse en CPU en Windows y Linux, y otra compilada para Core ML con pesos en 8 bits, pensada para el Neural Engine en macOS e iOS. En la variante Core ML, el modelo expone dos funciones que comparten pesos, `live_70_2_5` y `offline_15s`, correspondientes a dos ventanas de procesamiento distintas (streaming y offline de 15 segundos). En la variante ONNX, el encoder sirve tanto para texto en vivo como para el texto final de cada fragmento mediante el parámetro `attention_mask`, que selecciona la ventana.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión fue realizada por la herramienta `nemotron-export` de Roundhouse a partir del checkpoint de NVIDIA en la revisión `023ce907267a09a308a5cb69239447cb3d0c1597`, y sus resultados se verificaron contra la implementación NeMo de NVIDIA. Los ficheros en fp16 y fp32 del encoder existen en el export pero no se incluyen en este repositorio.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con etiqueta de pipeline `automatic-speech-recognition`.
- Modo streaming: la función `live_70_2_5` y el `attention_mask` del encoder ONNX permiten transcripción en vivo.
- Modo offline por fragmentos: la función `offline_15s` procesa ventanas de 15 segundos.
- Ejecución en dispositivo: inferencia local en CPU (ONNX Runtime) y en Neural Engine (Core ML), sin envío de audio a servidores.
- Dictado en la aplicación Roundhouse, que descarga el encoder, los pesos y el vocabulario en una revisión fijada.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Dictado en escritorio: la aplicación Roundhouse integra el encoder ONNX en CPU para Windows y Linux y el encoder Core ML en Neural Engine para macOS, de modo que el usuario dicta texto sin que el audio salga del dispositivo. Es adecuado porque el modelo está empaquetado específicamente para ese flujo y el contrato de ficheros fija las entradas y salidas.
- Dictado en móvil (iOS): la variante Core ML compilada con funciones de ventana fija permite transcripción en el Neural Engine, reduciendo el consumo energético frente a ejecución en CPU.
- Transcripción en vivo de reuniones o notas de voz: el modo streaming (`live_70_2_5`) permite mostrar texto parcial mientras se habla, con la ventana seleccionada por `attention_mask` en la variante ONNX.
- Subtitulado offline de fragmentos cortos: la función `offline_15s` procesa bloques de 15 segundos, adecuada para generar subtítulos de clips o audios pregrabados.
- Aplicaciones de privacidad estricta (sanidad, legal, administración): al no requerir red, el modelo encaja en entornos donde el audio no puede salir del equipo; la ejecución en CPU con int8 reduce requisitos de hardware.
- Procesamiento multilingüe en Europa: con 25 idiomas cubiertos, sirve para transcripción de audio en distintos mercados sin desplegar un modelo por idioma.
- Integración en pipelines de accesibilidad: transcripción local de audio para personas con dificultades auditivas o para generar actas automáticas en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,6 B de parámetros y encoder en int8, el peso de los ficheros es de 1,3 GB en el repositorio completo; la huella en memoria será del orden de cientos de MB a algo más de 1 GB según el backend.
- GPU recomendadas: no se documentan. El diseño apunta a CPU (ONNX Runtime) y a Neural Engine (Core ML), no a GPU dedicada.
- Cabe en GPU de consumo: no se especifica; el modelo está orientado a CPU y Neural Engine, por lo que no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (encoder int8, Windows y Linux), Core ML (encoder int8 compilado, macOS e iOS), y carga directa de `transducer.safetensors` en fp16 para las redes de predicción y joint. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| getroundhouse/nemotron-labs-unified-asr-0.6b | 0,6 B | No disponible | 25 | OpenMDW 1.1 | ONNX, Core ML, safetensors | Conversión cuantizada de terceros, verificada contra NeMo |
| nvidia/nemotron-labs-unified-asr-0.6b | 0,6 B | No disponible | 25 | OpenMDW 1.1 | No disponible en esta ficha | Modelo base oficial de NVIDIA |
| Otros modelos ASR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Esta publicación no es el lanzamiento oficial de NVIDIA; es una conversión de getroundhouse para Roundhouse. El soporte y la evolución dependen del proyecto Roundhouse y del modelo base.
- La licencia OpenMDW 1.1 exige que cualquier redistribución incluya el texto de la licencia y los avisos de NVIDIA; debe revisarse `LICENSE.md` antes de uso comercial.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento en precisión (WER) no está cuantificado aquí.
- El encoder está cuantizado a int8, lo que puede introducir degradación de precisión frente al modelo en fp16 o fp32; los ficheros en fp16 y fp32 existen en el export pero no se incluyen en este repositorio.
- La variante Core ML usa formas fijas (`live_70_2_5` y `offline_15s`), lo que limita la flexibilidad de ventanas frente a la variante ONNX.
- El modelo cubre 25 idiomas europeos; no se documenta soporte para idiomas fuera de esa lista.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de ASR.
- Riesgo de alucinación en transcripción: no se aportan datos sobre tasas de error ni sobre comportamiento en audio ruidoso o con acentos no representados.
- La fecha de creación del repositorio (2026-12-07) y el estado de mantenimiento deben verificarse antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/getroundhouse/nemotron-labs-unified-asr-0.6b
- Modelo base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Revisión del checkpoint base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b/tree/023ce907267a09a308a5cb69239447cb3d0c1597
- Repositorio Roundhouse: https://github.com/getroundhouse/roundhouse
- Herramienta de exportación: https://github.com/getroundhouse/roundhouse/tree/main/tools/nemotron-export
