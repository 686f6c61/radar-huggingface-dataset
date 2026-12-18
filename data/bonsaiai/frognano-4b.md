# bonsaiai/FrogNano-4B

## Resumen

FrogNano-4B es un modelo de generacion de texto de 4.000 millones de parametros derivado de `microsoft/FrogNano-4B-2609` (a su vez basado en Qwen3.5-4B, segun la model card) y adaptado por bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) de distintos fabricantes. El modelo original fue entrenado por Microsoft como agente de programacion, con enfasis en ingles y Python, y esta version redistribuye los pesos cuantizados en formatos especificos para aceleradores de AMD, Apple y Qualcomm.

La relevancia de esta ficha radica en que no se trata de un checkpoint estandar de transformers ni de un GGUF convencional para llama.cpp: los ficheros solo funcionan con la libreria `bonsaiai`, que selecciona automaticamente el formato adecuado para la NPU de la maquina. El repositorio ocupa 42,8 GB e incluye exportaciones para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73 y v81) y ggml sobre Hexagon, con contextos de hasta 32.768 tokens y cuantizacion en 4 y 8 bits.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales siempre que se respeten las condiciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, segun la model card); incluye capa de prediccion multi-token (MTP) y drafter DFlash2 en AMD |
| Parametros totales | 4B (segun el nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits y 8 bits (tablas LUT4/LUT6/LUT8 en Core AI; Q8 en capas finales; 4 bits en AMD y ggml) |
| Idiomas soportados | no disponible (la model card menciona ingles y Python como prioridad del entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai: IRON (AMD NPU), Core AI (Apple), QNN (Qualcomm), GGUF (ggml-hexagon), tablas safetensors en `any/` |

## Arquitectura y entrenamiento

El modelo base `microsoft/FrogNano-4B-2609` es, segun la model card de bonsaiai, un Qwen3.5-4B entrenado adicionalmente como agente de programacion, con ingles y Python como idiomas prioritarios. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion no esta en el modelo en si, sino en el proceso de conversion: bonsaiai exporta los pesos a formatos especificos para cada NPU, incluyendo tablas de cuantizacion (LUT4, LUT6, LUT8) para Core AI, grafos IRON para AMD XDNA2, paquetes QNN precompilados para Hexagon y grafos ggml para el backend Hexagon. Ademas, se incluye una capa de prediccion multi-token (MTP) y un drafter DFlash2 que permiten decodificacion especulativa en AMD, y variantes con y sin prefill para Qualcomm.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en tareas de programacion en Python.
- Razonamiento y generacion de codigo como agente (la model card describe el modelo base como "coding agent").
- Decodificacion especulativa mediante capa MTP y drafter DFlash2 (en la exportacion para AMD).
- Ejecucion en NPU con contextos de hasta 32.768 tokens.
- Soporte de cuantizacion en 4 y 8 bits segun el acelerador.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en portatiles con NPU AMD Ryzen AI: el modelo se ejecuta en la XDNA2 con 4,9 GB de memoria y descarga de 4,42 GB, permitiendo autocompletado y generacion de codigo Python sin GPU dedicada.
- Agente de codigo en Mac con Apple Silicon: mediante la exportacion Core AI (2,79-4,25 GB segun variante), se puede integrar en flujos de edicion de codigo en macOS 27 o superior aprovechando el Neural Engine.
- Asistente conversacional en dispositivos Windows on Arm: los paquetes QNN v73/v81 (2,62-10,71 GB) permiten desplegar el modelo en Snapdragon X y X2 con contexto de 32.768 tokens.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse localmente en NPU, los datos no salen del dispositivo, lo que resulta adecuado para entornos corporativos con codigo sensible.
- Prototipado de agentes de programacion en Linux con Ryzen AI: la exportacion IRON es identica en Linux y Windows, facilitando pipelines de desarrollo reproducibles.
- Evaluacion de modelos en hardware heterogeneo: el repositorio permite comparar el mismo modelo base en NPU de AMD, Apple y Qualcomm sin reconvertir pesos, util para estudios de rendimiento y portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 4,9 GB de memoria en ejecucion, 4,42 GB de descarga; carpetas `amd-xdna2`. Linux verificado; Windows mediante XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o superior): 6,1 GB de memoria, 5,64 GB de descarga; carpetas `coreai` y `coreai-<chip>` (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Qualcomm Hexagon NPU (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2): 5,7 GB de memoria, 2,62 GB de descarga; carpetas `qnn-v73`, `qnn-v81`.
- Qualcomm Hexagon via ggml (cualquier HTP): 5,7 GB de memoria, 2,62 GB de descarga; carpeta `ggml-hexagon`.
- Despliegue: exclusivamente mediante la libreria `bonsaiai` (`bonsaiai-chat -m FrogNano-4B`). No es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/FrogNano-4B | 4B | 32768 | Apache 2.0 | NPU AMD, Apple, Qualcomm via bonsaiai |
| microsoft/FrogNano-4B-2609 | 4B | no disponible | Apache 2.0 | Hugging Face (checkpoint original) |
| Qwen3.5-4B | 4B | no disponible | no disponible | Hugging Face (modelo base citado) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros solo funcionan con la libreria `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y `config.json` no es un config de transformers.
- El modelo esta orientado a ingles y Python; el soporte de otros idiomas no esta documentado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a otros modelos de 4B no puede verificarse.
- La cuantizacion en 4 bits puede degradar la calidad respecto al checkpoint original en tareas de razonamiento o codigo complejo.
- Riesgo de alucinacion inherente a modelos de 4B sin datos de evaluacion publicados.
- La exportacion para Windows en AMD XDNA2 mediante XRT no ha sido verificada por el autor.
- El uso comercial esta permitido por Apache 2.0, pero se deben mantener las atribuciones y avisos de la licencia.
- El repositorio ocupa 42,8 GB en total; la descarga efectiva depende de la NPU de la maquina (2,62-5,64 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/FrogNano-4B
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
