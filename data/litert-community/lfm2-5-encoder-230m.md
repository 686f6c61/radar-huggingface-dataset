# litert-community/LFM2.5-Encoder-230M

## Resumen

LFM2.5-Encoder-230M es un encoder bidireccional multilingue de 230 millones de parametros desarrollado por LiquidAI sobre la columna vertebral hibrida LFM2 (convoluciones cortas con compuerta y atencion de consultas agrupadas). Este repositorio concreto es la conversion a LiteRT (`.tflite`) realizada por la comunidad `litert-community`, pensada para inferencia totalmente offline en CPU de dispositivos moviles y de escritorio.

El modelo resuelve tareas de representacion de texto: generacion de embeddings para recuperacion y similitud semantica, cabezas de clasificacion y prediccion de tokens enmascarados (fill-mask). Su interes actual radica en que ofrece un encoder bidireccional de 15 idiomas con pesos cuantizados en int8 de 246 MB que se ejecuta en un iPhone 17 Pro en torno a 27 ms para `encode_128` y 93 ms para `encode_512`, sin GPU ni conexion de red.

Esta variante de 230M es el hermano ligero del modelo de 350M, orientado a presupuestos de latencia y memoria mas ajustados. La dimension oculta de los estados de salida es 1024 y el vocabulario del cabezal MLM es de 65536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional sobre backbone hibrido LFM2 (convoluciones cortas con compuerta + atencion de consultas agrupadas) |
| Parametros totales | 230M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | No es autoregresivo; las firmas exportadas cubren secuencias estaticas de 64, 128, 256 y 512 tokens |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`: lineales y embedding en int8, convoluciones en float) y fp16 (pesos fp16, computo float) |
| Idiomas soportados | 15: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh |
| Licencia | lfm1.0 (etiquetada como `other` en la model card) |
| Formato de pesos | LiteRT `.tflite` (int8 dynamic-range de 246 MB y fp16 de 463 MB); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional construido sobre el backbone hibrido LFM2, que combina convoluciones cortas con compuerta y atencion de consultas agrupadas (grouped-query attention). Al ser bidireccional, atiende tanto al contexto izquierdo como al derecho, lo que lo hace adecuado para representaciones de frase y para prediccion de tokens enmascarados.

La exportacion a LiteRT impone formas estaticas de batch 1 y relleno por la derecha: `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]`, con 1 para token real y 0 para relleno. Las posiciones de relleno se enmascaran por completo dentro del grafo, tanto en la ruta convolucional como en la de atencion, de modo que la salida en posiciones validas no depende de cuanta cola de relleno haya: `encode_64`, `encode_128` y `encode_256` coinciden bit a bit en la misma frase y con la referencia de PyTorch sin relleno.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa, al no tratarse de un modelo generativo autoregresivo.

## Capacidades

- Generacion de embeddings de frase y documento mediante `last_hidden_state` float32 `[1, S, 1024]`, con posiciones de relleno puestas a cero.
- Recuperacion y similitud semantica: las firmas `encode_64`, `encode_128`, `encode_256` y `encode_512` permiten emparejar consultas y candidatos por producto escalar o coseno.
- Prediccion de tokens enmascarados (fill-mask) mediante la firma `mlm_128`, con logits float32 `[1, 128, 65536]`; se leen los logits en la posicion `[MASK]`.
- Cabezas de clasificacion: los estados del encoder sirven como entrada a cabezas de clasificacion entrenadas o ajustadas por el usuario.
- Capacidades multilingues en 15 idiomas: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi y zh.
- Inferencia totalmente offline en CPU con el runtime LiteRT y XNNPACK, sin GPU.
- Compatibilidad con el tokenizer estandar de Hugging Face `tokenizer.json`, legible por los bindings de Rust, Swift y Kotlin.
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica local en aplicaciones moviles: el modelo genera embeddings de consultas y documentos en el dispositivo con `encode_128` o `encode_256` y se ordenan por similitud coseno. El ejemplo de la model card muestra una consulta sobre politica de devoluciones puntuando 0.717 frente a la frase relevante, 0.668 frente a una frase de recuperacion de contrasenas y 0.576 frente a una frase sobre el clima.
- Deduplicacion y agrupamiento de contenido offline: al ejecutarse en CPU con 246 MB de pesos int8, permite agrupar noticias, tickets o mensajes por similitud sin enviar datos a la nube, lo que resulta util en escenarios con requisitos de privacidad.
- Clasificacion de texto con cabezas propias: los estados de 1024 dimensiones se usan como entrada a una cabeza de clasificacion ajustada para moderacion de contenido, enrutado de tickets o etiquetado de resenas en los 15 idiomas soportados.
- Rellenado de huecos y asistencia de escritura (fill-mask): la firma `mlm_128` permite predecir tokens enmascarados en tareas de completado o correccion, con latencia de 36,2 ms en Apple M4 Max.
- Filtrado y recuperacion previa en asistentes de voz o chatbots de dispositivo: un primer paso de recuperacion local con embeddings reduce el contexto que se envia a un modelo generativo mayor, ahorrando latencia y coste.
- Indexado semanticamente de notas y correo en escritorio: con la variante fp16 de 463 MB en equipos de escritorio y la int8 de 246 MB en movil, se puede mantener un indice vectorial actualizado incrementalmente sin servicios externos.
- Procesamiento de documentos multilingues en el borde: el soporte de arabe, hindi, japones, ruso, chino y nueve idiomas europeos permite construir pipelines de extraccion de caracteristicas para documentos en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB, GLUE u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de latencia en CPU con el fichero int8 (`wi8fc`):

| Dispositivo | Hilos | `encode_128` | `encode_512` | `mlm_128` |
|---|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 28,1 ms | 87,4 ms | 36,2 ms |
| iPhone 17 Pro | 6 | 27 ms | 93 ms | 47 ms |

Las cifras de Mac son la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK. Las de iPhone provienen de la comprobacion en dispositivo con la API C de TFLite, SignatureRunner y XNNPACK, y corresponden a la ultima de tres mediciones consecutivas, no a una mediana. La primera inferencia tras cargar el modelo paga una preparacion del grafo: 592 ms en Mac frente a 28,1 ms en regimen estable, y en iPhone las tres mediciones consecutivas de `encode_128` fueron 43, 29 y 27 ms, y las de `encode_512` 109 y 93 ms (la tercera no aparece en la informacion disponible).

## Requisitos de hardware

- VRAM/tamano en disco: 246 MB para el fichero int8 dynamic-range (`LFM2.5-Encoder-230M_wi8fc.tflite`) y 463 MB para el fp16 (`LFM2.5-Encoder-230M_fp16.tflite`). El repositorio completo ocupa 2,2 GB.
- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU mediante LiteRT y XNNPACK.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU.
- Compatibilidad con hardware de consumo: si, cabe en moviles y equipos de escritorio. La variante fp16 se recomienda para escritorio porque el desempaquetado fp32 por firma de XNNPACK excede los limites de memoria del iPhone.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` en Python, API C de TFLite en dispositivo, SignatureRunner en Android e iOS) con XNNPACK. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder `.tflite`.
- Latencia y throughput: 28,1 ms por llamada `encode_128` en Apple M4 Max con 8 hilos y 27 ms en iPhone 17 Pro con 6 hilos; 87,4 ms y 93 ms respectivamente para `encode_512`; 36,2 ms y 47 ms para `mlm_128`. El throughput no se reporta de forma explicita.
- Dependencias: `ai-edge-litert`, `numpy`, `tokenizers<1` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Idiomas | Licencia | Formato y despliegue |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-230M | 230M | Firmas estaticas de 64 a 512 tokens | 15 | lfm1.0 | LiteRT `.tflite`, CPU on-device |
| litert-community/LFM2.5-Encoder-350M | 350M | no disponible | no disponible | lfm1.0 (heredada del modelo base) | LiteRT `.tflite`, CPU on-device |
| LiquidAI/LFM2.5-Encoder-230M | 230M | no disponible | 15 (segun el repo derivado) | lfm1.0 | Pesos originales (no LiteRT); detalles no disponibles |

La comparativa se limita a las variantes de la misma familia presentes en la informacion proporcionada. No hay datos de benchmarks que permitan comparar calidad frente a encoders de terceros, y no se dispone de especificaciones de modelos alternativos en el material consultado.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad en la informacion disponible, por lo que no hay evidencia cuantitativa de su rendimiento en tareas de recuperacion o clasificacion frente a alternativas.
- El pooling por media de los estados en bruto es la representacion mas simple y es la usada en el ejemplo de la model card; para recuperacion de calidad el propio autor indica que lo normal es entrenar una cabeza de pooling o ajustar el modelo con pares propios.
- Las firmas exportadas tienen batch 1 y formas estaticas: no admiten lotes mayores ni longitudes arbitrarias, solo 64, 128, 256 o 512 tokens. Las entradas mas largas deben truncarse o rechazarse.
- El relleno debe ser por la derecha y las posiciones de relleno se enmascaran en el grafo; un uso incorrecto de la mascara de atencion degrada la salida.
- La primera inferencia tras cargar el modelo incurre en una preparacion de grafo de aproximadamente 592 ms en Apple M4 Max, muy superior al regimen estable; hay que presupuestarlo en aplicaciones interactivas.
- La variante fp16 no es adecuada para iPhone segun la model card, por el desempaquetado fp32 por firma de XNNPACK.
- La licencia es `lfm1.0`, etiquetada como `other` en Hugging Face; las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio.
- Riesgo de sesgos y de alucinacion en tareas de fill-mask no cuantificado: no hay informacion sobre evaluaciones de sesgo ni sobre la composicion del corpus de entrenamiento.
- El soporte de 15 idiomas esta declarado, pero no se aportan metricas por idioma que permitan asumir calidad uniforme, especialmente en arabe, hindi, japones, ruso, turco, vietnamita y chino.
- El modelo no es generativo ni conversacional: no dispone de tool calling, agentes ni modo de razonamiento, por lo que no debe emplearse como sustituto de un LLM en tareas de dialogo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-230M
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-Encoder-230M
- Hermano de mayor tamano en LiteRT: https://huggingface.co/litert-community/LFM2.5-Encoder-350M
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/litert-community/LFM2.5-Encoder-230M/blob/main/LICENSE
