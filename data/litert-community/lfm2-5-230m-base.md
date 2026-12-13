# litert-community/LFM2.5-230M-Base

## Resumen

LFM2.5-230M-Base es un modelo de lenguaje de tipo decoder, preentrenado y de pequeno tamano (0,230 mil millones de parametros), desarrollado originalmente por LiquidAI dentro de la familia LFM2.5. Esta ficha concreta corresponde a la republicacion que el equipo litert-community ha hecho en Hugging Face para su despliegue on-device mediante LiteRT-LM, el runtime de Google AI Edge. El modelo base es LiquidAI/LFM2.5-230M-Base, y esta version se distribuye empaquetada en formato `.litertlm` para CPU portable y para NPU con compilacion AOT.

El modelo resuelve el problema de ejecutar generacion de texto en dispositivos de borde (moviles Android, macOS, Linux) con un consumo de almacenamiento muy reducido: los bundles ocupan entre 251,5 MB y 466,0 MB segun el backend. Su interes actual radica en que demuestra la viabilidad de llevar un transformer hibrido de 14 capas a NPUs comerciales (Qualcomm Snapdragon SM8850 y Google Tensor G6) con un offload de operadores del 100 % en una sola particion.

Arquitectura hibrida LFM2.5 (8 capas de convolucion corta y 6 capas de atencion GQA completa), hidden de 1.024, vocabulario de 65.536 y ventana de contexto de 2.048 tokens. Se trata de un modelo `-Base`, es decir, preentrenado sin ajuste de instrucciones, por lo que su uso previsto es la continuacion de texto y no el dialogo asistencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido LFM2.5: 14 capas (8 short-conv, 6 full GQA), hidden 1.024, vocab 65.536 |
| Parametros totales | 0,230 B (230 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache `ekv2048`) |
| Tipos de cuantizacion | int8 (pesos dinamicos `dynamic_wi8_afp32` en CPU); bundles AOT para NPU con embedder sin `DEQUANTIZE` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM bundle, manifest 0.1.3); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repo | 1,0 GB |
| Backends soportados | CPU/XNNPACK (Android arm64, Linux, macOS), Qualcomm SM8850 (Hexagon HTP v81), Google Tensor G6 |
| Descargas | 73 |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura es un decoder hibrido de 14 capas que combina 8 capas de convolucion corta con 6 capas de atencion completa con GQA (grouped-query attention). El estado oculto es de 1.024 dimensiones y el vocabulario de 65.536 tokens. Esta mezcla de convoluciones y atencion reduce el coste computacional y de memoria frente a un transformer puramente atencional, lo que facilita su ejecucion en NPUs y CPUs de movil. El contexto maximo es de 2.048 tokens, reflejado en el KV cache `ekv2048` de los bundles.

El modelo es un `-Base` preentrenado: no ha pasado por ajuste de instrucciones ni por fases de RLHF o DPO segun la informacion disponible. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni los procesos de alineacion. La innovacion tecnica principal de esta republicacion es el empaquetado para LiteRT-LM: los bundles para NPU estan compilados AOT con un unico `DISPATCH_OP` por subgrafo y logran un offload del 100 % de operadores en una sola particion (prefill_128: 1.935/1.935 en SM8850 y 2.014/2.014 en Tensor G6; decode: 939/939 y 1.023/1.023 respectivamente), con `vtcm_size=4` en el caso de Qualcomm.

## Capacidades

- Generacion de texto y continuacion de prompts en modo `Session` (sin plantilla de chat), que es el modo previsto para un modelo base.
- Razonamiento y generacion de codigo basicos, limitados por el tamano de 230 M de parametros.
- Capacidades multilingues declaradas para nueve idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol y portugues.
- Ejecucion on-device en CPU portable (Android arm64, Linux, macOS) mediante XNNPACK.
- Ejecucion acelerada en NPU en Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No dispone de modo de razonamiento explicito ni de etiquetas think: es un modelo base sin ajuste instruct.

## Casos de uso

- Autocompletado de texto en aplicaciones Android: el bundle int8 de 251,5 MB puede embeberse en una app y generar continuaciones de prompt en local con 4 hilos de XNNPACK, sin conexion a red.
- Procesamiento de texto en el propio dispositivo por privacidad: al ejecutarse en CPU o NPU local, los datos del usuario no salen del terminal, lo que encaja en escenarios regulados (sanidad, finanzas) donde no se permite enviar texto a la nube.
- Prototipado de pipelines de generacion en macOS y Linux: la version Python de `litert-lm` permite crear una sesion con `engine.create_session()` y validar continuaciones de texto sin infraestructura GPU.
- Demostraciones de IA en el borde para fabricantes de dispositivos: los bundles AOT para SM8850 y Tensor G6 sirven para verificar el rendimiento de la NPU en tareas de generacion con contexto de 2.048 tokens.
- Filtrado y etiquetado ligero de texto en el dispositivo: con 230 M de parametros y contexto de 2.048 tokens puede clasificar o completar fragmentos cortos en tiempo casi real dentro de una app movil.
- Investigacion sobre modelos hibridos conv-atencion: al ser un base pequeno y con pesos empaquetados, es util para estudiar el comportamiento de las capas short-conv frente a las de atencion GQA en tareas de continuacion.
- Generacion de texto offline en entornos sin conectividad (kioscos, dispositivos industriales) gracias al bajo peso del bundle y a la ausencia de dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de offload de operadores en NPU (100 % en una sola particion para SM8850 y Tensor G6) y los tamanos exactos de cada bundle, no resultados de calidad como MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle CPU int8 ocupa 251,5 MB en disco; el de Qualcomm SM8850, 313,9 MB; el de Google Tensor G6, 466,0 MB. La memoria en ejecucion depende del backend y del KV cache de 2.048 tokens, no cuantificado en la informacion disponible.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU y NPU, no se documenta backend GPU.
- CPU: Android arm64, Linux y macOS con XNNPACK; la model card usa 4 hilos de CPU en el ejemplo de Android.
- NPU: Qualcomm Snapdragon SM8850 (Hexagon HTP v81, p. ej. Galaxy S26 Ultra) y Google Tensor G6, con runtime NPU de Google (`com.google.ai.edge.litert:litert-npu-runtime-google-tensor`) y Play for On-Device AI.
- Cabe en cualquier dispositivo movil moderno: el bundle mas grande es de 466,0 MB.
- Opciones de despliegue: CLI `litert_lm_advanced_main` (compilado con Bazel para `android_arm64`), SDK Kotlin/C++ de LiteRT-LM, y paquete Python `litert-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM2.5-230M-Base (esta ficha) | 0,230 B | 2.048 | `.litertlm` | LFM Open License v1.0 | CPU, NPU SM8850, NPU Tensor G6 |
| LiquidAI/LFM2.5-230M-Base (original) | 0,230 B | 2.048 | no disponible en esta informacion | LFM Open License v1.0 | no disponible |
| Otros modelos de ~200-300 M para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo original de LiquidAI, del que esta republicacion es una cuantizacion empaquetada. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo `-Base` preentrenado, no un asistente ajustado: no sigue instrucciones de forma fiable y requiere modo `Session` (`--use_session=true --async=false` en CLI, `engine.create_session()` en Python) para continuar texto sin plantilla de chat.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo de 230 M de parametros sin alineacion.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no pueden descartarse sesgos en los nueve idiomas declarados.
- La licencia LFM Open License v1.0 es distinta de las licencias open source estandar; conviene revisar sus condiciones antes de un uso comercial.
- Los bundles para NPU estan compilados AOT para SoCs concretos (SM8850 y Tensor G6); no son portables a otros chips sin recompilacion.
- El rendimiento en calidad no esta verificado con benchmarks publicos; las unicas metricas disponibles son de offload de operadores.
- El repo no incluye safetensors ni GGUF, por lo que no puede cargarse directamente en frameworks como transformers, vLLM o llama.cpp sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-230M-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Documentacion de NPU en LiteRT: https://developers.google.com/edge/litert/next/npu
- Licencia: LICENSE dentro del repositorio (LFM Open License v1.0)
