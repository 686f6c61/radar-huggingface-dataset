# Jerome-Dej/Caveling-2-Mini-Gufo-GGUF

## Resumen

Caveling-2-Mini-Gufo-GGUF es una conversion no oficial del modelo caveman-so/caveling-2-mini en formato GGUF, publicada por Jerome-Dej bajo licencia Apache-2.0. No se trata de un modelo nuevo ni de un reentrenamiento: el autor parte del fichero `Caveling-2-Mini-NVFP4-attnQ8.gguf` publicado por caveman-so y modifica unicamente 32 tensores, convirtiendolos de Q8_0 a F32. Con 26.070.390.272 parametros totales (unos 26 mil millones), el modelo base es un transformer de gran tamano orientado a generacion conversacional y codigo agentico.

La motivacion de esta variante es muy concreta: el motor de inferencia Gufo 0.39.0, a traves de su extension `inkling2`, solo activa el procesamiento por lotes de sesiones concurrentes y la verificacion de borradores especulativos cuando todas las capas cumplen el predicado `BatchCapable()`. Ese predicado exige las proyecciones de atencion en Q8_0 y los tensores pequenos (`attn_sink_proj`, `attn_k_conv_proj`, `attn_v_conv_proj`) en F32, F16 o BF16. Ningun GGUF publicado por caveman-so cumplia ambas condiciones, de modo que Gufo caia silenciosamente en un plan serie (`serial-fallback`) sin aprovechar el batching ni la decodificacion especulativa.

El resultado es un fichero que computa exactamente los mismos valores numericos que el original (los F32 son la dequantizacion exacta de los Q8_0) pero que desbloquea el batching y la decodificacion especulativa DFlash2 en Gufo, con incrementos medidos de throughput de hasta 3,5x en escenarios multiusuario. Es relevante para quienes despliegan el modelo base con Gufo sobre hardware AMD (Strix Halo) y necesitan servir varias sesiones concurrentes sin degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (extension `inkling2` en Gufo); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 26.070.390.272 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | NVFP4 en la mayoria de tensores; Q8_0 en proyecciones de atencion; F32 en 32 tensores pequenos (`attn_sink_proj`, `attn_k_conv_proj`, `attn_v_conv_proj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (744 tensores en total; 32 modificados respecto al original) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base caveman-so/caveling-2-mini ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en los datos proporcionados. Lo unico documentado es que el modelo base se distribuye con soporte para la extension `inkling2` del motor Gufo, lo que sugiere una arquitectura de transformer con atencion de tipo sink y convoluciones en las proyecciones K y V, ademas de capas globales (4 capas globales mencionadas en la model card).

La innovacion tecnica de esta ficha no reside en el entrenamiento sino en la conversion: el autor reescribe 32 tensores de Q8_0 a F32 manteniendo los valores dequantizados exactos, de forma que el resultado numerico es identico al original. Los otros 712 tensores y las 63 claves de metadatos son byte a byte identicos al fichero de origen. El objetivo es satisfacer el predicado `BatchCapable()` de Gufo, que permite el batching de sesiones y la verificacion de borradores DFlash2. La model card incluye scripts de reproduccion (`tiny_to_f32.py` y `verify.py`) y un SHA-256 del fichero resultante.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en Hugging Face).
- Razonamiento y codigo agentico: la model card menciona una "agentic coding suite" en proceso de medicion.
- Soporte de decodificacion especulativa DFlash2 con el drafter `gufo-org/Inkling-2-Mini-DFlash2-GGUF`, con tasas de aceptacion medidas del 70-85 %.
- Procesamiento por lotes de hasta 8 sesiones concurrentes en Gufo (plan `batched-w4` y `batched-w8`).
- Capacidades multimodales: el comando de ejemplo carga `mmproj-BF16.gguf`, lo que indica soporte de proyeccion multimodal (vision) en el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multiusuario con Gufo: el modelo permite pasar de `serial-fallback` a `batched-w4`/`batched-w8`, sirviendo hasta 8 sesiones concurrentes con un throughput total medido de 120-167 tok/s frente a 47 tok/s del fichero original.
- Asistencia de codigo en produccion con decodificacion especulativa: el uso del drafter DFlash2 con 70-85 % de aceptacion acelera la generacion en tareas de codigo (107,5 / 95,5 / 76,9 tok/s en las tres tareas medidas, frente a 44,3 / 43,5 / 38,2 tok/s).
- Despliegue en hardware AMD consumer/workstation: las mediciones se realizaron en AMD Strix Halo gfx1151 con ROCm, un escenario donde el batching eficiente es critico por la limitacion de ancho de banda de memoria.
- Backend de agentes con contexto largo: la ventana de 262.144 tokens permite mantener historiales de conversacion y estados de agente extensos sin truncar.
- Evaluacion comparativa de motores de inferencia: el par de ficheros (original y variante) permite medir el impacto del batching y de la decodificacion especulativa manteniendo la calidad constante por construccion.
- Prototipado de pipelines multimodales: la carga del `mmproj-BF16.gguf` habilita entrada de imagenes para tareas de descripcion o razonamiento visual, aunque las capacidades exactas no estan documentadas.

## Benchmarks y rendimiento

Las unicas mediciones publicadas son de throughput con Gufo 0.39.0 en AMD Strix Halo gfx1151 (Linux, ROCm) con el drafter DFlash2:

| Metrica | `NVFP4-attnQ8` publicado | Este fichero |
|---|---|---|
| Plan de ejecucion (4-12 peticiones) | `serial-fallback` | `batched-w4`, `batched-w8` |
| Borradores DFlash2 | ninguno propuesto | 70-85 % aceptados |
| Generacion, 1 peticion, tarea 1 (tok/s) | 44,3 | 107,5 |
| Generacion, 1 peticion, tarea 2 (tok/s) | 43,5 | 95,5 |
| Generacion, 1 peticion, tarea 3 (tok/s) | 38,2 | 76,9 |
| Total con 4 peticiones simultaneas (tok/s) | 47 | 120 |
| Total con 8 peticiones simultaneas (tok/s) | 47 | 157 |
| Total con 12 peticiones simultaneas (tok/s) | 47 | 167 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica que la suite de codigo agentico esta pendiente de medicion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,6 GB en cuantizacion NVFP4 con los tensores pequenos en F32; se requiere al menos esa cantidad mas el espacio para el contexto KV y el `mmproj`.
- GPU validadas: AMD Strix Halo gfx1151 (iGPU con memoria unificada) bajo ROCm; no se documentan pruebas en otras GPU.
- GPU consumer: el tamano de 17,6 GB permite, en principio, ejecucion en GPUs consumer con 24 GB o mas (RTX 4090, RTX 3090), aunque no hay mediciones publicadas en esas plataformas.
- Despliegue: motor Gufo 0.39.0 o superior con la extension `inkling2`; el fichero esta disenado especificamente para esa ruta. No se documenta compatibilidad con llama.cpp, vLLM, TGI u Ollama en la informacion disponible.
- Throughput medido: 76,9-107,5 tok/s en generacion de una sola peticion y 120-167 tok/s totales con 4-12 peticiones concurrentes en Strix Halo.
- Nota: Gufo agrupa como maximo 8 peticiones; por encima de `--sessions 8` el throughput total apenas crece.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Batching en Gufo |
|---|---|---|---|---|---|
| Caveling-2-Mini-NVFP4-attnQ8 (original) | 26,07 mil millones | 262.144 | GGUF NVFP4 + Q8_0 | Apache-2.0 | No (`serial-fallback`) |
| Caveling-2-Mini-NVFP4 (original) | 26,07 mil millones | 262.144 | GGUF NVFP4 + BF16 | Apache-2.0 | No (proyecciones en BF16) |
| Caveling-2-Mini Q4_K_M (original) | 26,07 mil millones | 262.144 | GGUF Q4_K_M | Apache-2.0 | No |
| Caveling-2-Mini-Gufo-GGUF (esta ficha) | 26,07 mil millones | 262.144 | GGUF NVFP4 + Q8_0 + F32 | Apache-2.0 | Si (`batched-w4`/`batched-w8`) |

No se dispone de datos de benchmarks de calidad que permitan comparar con modelos de la misma categoria (mismo tamano o misma tarea). La comparativa se limita a las variantes del mismo modelo base y a su comportamiento en el motor Gufo.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por caveman-so ni por los autores de Gufo; el modelo y los pesos son de caveman-so bajo Apache-2.0.
- Dependencia estricta del motor Gufo 0.39.0 con la extension `inkling2`; no se documenta su funcionamiento en otros motores de inferencia.
- El beneficio de rendimiento solo se materializa en hardware y configuracion probados (AMD Strix Halo gfx1151, ROCm); en otras plataformas el comportamiento no esta verificado.
- El batching esta limitado a 8 sesiones; no escala linealmente por encima de ese umbral.
- La calidad es identica al original por construccion, pero no se han publicado benchmarks de calidad que lo verifiquen de forma independiente.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni restricciones adicionales de la licencia Apache-2.0 para uso comercial (la licencia Apache-2.0 permite uso comercial con atribucion).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Los idiomas soportados y las capacidades de tool calling no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Jerome-Dej/Caveling-2-Mini-Gufo-GGUF
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- GGUF original de caveman-so: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Drafter DFlash2: https://huggingface.co/gufo-org/Inkling-2-Mini-DFlash2-GGUF
- Repositorio de reproduccion y analisis: https://github.com/jeromedejaegher/caveling-gufo-batch-fix
