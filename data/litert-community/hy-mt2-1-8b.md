# litert-community/Hy-MT2-1.8B

## Resumen

Hy-MT2-1.8B es un modelo de traduccion multilingue desarrollado por Tencent, disenado especificamente para seguir instrucciones de traduccion y no como modelo conversacional generico. Esta ficha corresponde a la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), pensada para inferencia en dispositivo (on-device) y entornos edge mediante el runtime LiteRT-LM de Google. El modelo cubre 33 idiomas y esta construido sobre una pila densa `hunyuan_v1_dense` de 2.04B parametros con 32 capas, hidden size 2048, atencion con 16 cabezas de consulta y 4 de KV (GQA) con QK-norm, head_dim 128 y vocabulario de 120,818 tokens con embeddings atados.

Su relevancia actual radica en que ofrece traduccion de calidad en un tamano que cabe en moviles y equipos de escritorio: la version cuantizada int8 ocupa 1.83 GB y se ejecuta en un Galaxy S26 a 27.4 tok/s en GPU y 14.4 tok/s en CPU, y en un Mac Studio M4 Max a 150.7 tok/s. La licencia Apache 2.0 y la disponibilidad de un demo web con WebGPU lo hacen accesible para prototipado rapido y despliegue en produccion sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), 32 capas, hidden 2048, GQA 16Q/4KV con QK-norm, head_dim 128 |
| Parametros totales | 2.04B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico en tiempo de exportacion (linears + embedding) |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors (tencent/Hy-MT2-1.8B) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia `hunyuan_v1_dense` con 32 capas, dimension oculta de 2048, atencion con 16 cabezas de consulta y 4 de clave/valor (GQA), normalizacion QK, head_dim de 128 y vocabulario de 120,818 tokens con embeddings atados, sumando 2.04B parametros. Esta afinado especificamente para tareas de traduccion: sigue instrucciones de traduccion en lugar de mantener conversaciones abiertas, lo que se refleja en su plantilla de chat y en el comportamiento medido (por ejemplo, falla en preguntas de sentido comun como el opuesto de "hot" o rimas, pero acierta en aritmetica, datos factuales y traduccion).

La conversion a LiteRT-LM aplica cuantizacion int8 dinamica en tiempo de exportacion sobre linears y embedding, generando un unico archivo `Hy-MT2-1.8B_int8.litertlm` de 1.83 GB (1,827,026,224 bytes). La version del 2026-10-06 incorpora una reescritura del grafo GPU: las dos escrituras `DYNAMIC_UPDATE_SLICE` de KV-cache por capa se fusionan en una `STABLEHLO_COMPOSITE` `odml.cache_update`, los productos de atencion `BATCH_MATMUL(adjY)` pasan a `odml.runtime_bmm`, se anade una entrada de firma `param_tensor` INT32[1,1,1,7] y una firma `prefill_16` que comparte buffers de pesos con `prefill_128`. Ademas, el bundle elimina el token de inicio duplicado que el runtime anadia junto al BOS de la plantilla, alineando el flujo de tokens en dispositivo con el de entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Traduccion multilingue entre 33 idiomas, incluyendo pares poco frecuentes como tibetano (bo), kazajo (kk), mongol (mn) y uigur (ug).
- Seguimiento de instrucciones de traduccion (tono, estilo, idioma destino) en lugar de conversacion abierta.
- Razonamiento basico y aritmetica: en la comprobacion de 8 preguntas acierta items aritmeticos y factuales.
- Generacion de texto en el idioma destino con decodificacion greedy reproducible.
- Ejecucion on-device en GPU y CPU mediante LiteRT-LM, con todas las operaciones delegadas (1518 ops en GPU).
- Soporte de plantilla de chat compatible con la forma de content-parts 0.18 (forma string sin cambios).
- No dispone de tool calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Traduccion en tiempo real en movil sin conexion: el modelo cabe en un telefono (1.83 GB) y corre a 27.4 tok/s en GPU de Galaxy S26, adecuado para subtitular o traducir mensajes localmente sin enviar datos a la nube.
- Traduccion de documentos en el navegador: el demo web con WebGPU carga el `.litertlm` y permite traducir texto directamente en el cliente, util para herramientas de privacidad donde el contenido no debe salir del dispositivo.
- Localizacion de interfaces y contenido de producto: con 33 idiomas y licencia Apache 2.0, se puede integrar en pipelines de localizacion para generar borradores de traduccion de cadenas de UI, descripciones y documentacion.
- Traduccion de soporte al cliente en edge: en un Mac Studio M4 Max el modelo alcanza 150.7 tok/s con TTFT de 116 ms, suficiente para traducir tickets y conversaciones en tiempo real en un servidor local.
- Traduccion de contenidos para comunidades linguisticas de bajos recursos: el soporte de bo, kk, mn, ug, km, my, gu, ur, te y mr lo hace util para proyectos de preservacion y accesibilidad linguistica.
- Prototipado rapido de funciones de traduccion: el demo web y la disponibilidad en LiteRT-LM permiten evaluar calidad de traduccion antes de comprometerse con un despliegue en produccion.
- Traduccion por lotes en Raspberry Pi 5: el modelo se ha medido en Raspberry Pi 5 (datos de rendimiento en la model card), adecuado para dispositivos de bajo consumo en tareas de traduccion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU/COMET) en la informacion disponible. La model card reporta mediciones de rendimiento en dispositivo y una comprobacion de correccion:

| Prueba | Resultado |
|---|---|
| Sanity check 8 preguntas (CPU y GPU) | 6/8, mismos dos fallos en ambos backends |
| Traduccion greedy A/B vs referencia HF (bf16) | Identico byte a byte en 1 de 3 entradas; las otras dos son alternativas fluidas propias de int8 vs bf16 |
| Duplicado de token BOS | Eliminado; el flujo en dispositivo coincide con el de entrenamiento |

Rendimiento medido en dispositivo (2026-10-05, archivo previo salvo indicacion):

| Dispositivo | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 | GPU | 27.4 | 579 | 1.80 s |
| Galaxy S26 | CPU | 14.4 | 237 | 4.43 s |
| Mac Studio M4 Max | GPU | 150.7 | 2332 | 116 ms |

En el Mac Studio M4 Max con el archivo nuevo (2026-10-06), prefill de 256 tokens: 2332 tok/s; decode de 256 tokens: 150.7 tok/s; TTFT con prefill de 16 tokens: 0.031 s (frente a 0.076 s del archivo anterior). En GPU todas las operaciones (1518) estan delegadas.

## Requisitos de hardware

- VRAM/RAM estimada: 1.83 GB para el archivo int8; el modelo base en bf16 requiere aproximadamente 4 GB.
- GPU recomendadas: Mac Studio M4 Max (GPU, 150.7 tok/s decode), Galaxy S26 (GPU, 27.4 tok/s decode). No se especifican GPUs de datacenter como A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo y en moviles: si, el archivo int8 de 1.83 GB es apto para telefonos de gama alta y equipos de escritorio con GPU integrada o dedicada.
- Opciones de despliegue: LiteRT-LM (runtime oficial), demo web con WebGPU, y el modelo base `tencent/Hy-MT2-1.8B` puede ejecutarse con frameworks estandar de Hugging Face (PyTorch bf16 como referencia).
- Latencia y throughput: TTFT de 116 ms en Mac Studio M4 Max GPU y 1.80 s en Galaxy S26 GPU; en CPU de Galaxy S26, TTFT de 4.43 s. En Raspberry Pi 5 se midio el archivo anterior (datos en la model card).
- Nota: en Mac CPU sin cache de pesos, el archivo nuevo tarda mas en cargar y usa mas memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas con modelos de traduccion comparables en la informacion proporcionada. Como referencia estructural, el modelo base `tencent/Hy-MT2-1.8B` es el unico punto de comparacion documentado (misma arquitectura, misma licencia Apache 2.0, formato safetensors frente a `.litertlm`). No se han encontrado en la informacion disponible alternativas como NLLB, M2M-100 o SeamlessM4T con datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un modelo de traduccion, no de chat: no mantiene conversaciones multi-turno; un segundo mensaje en el mismo chat falla. Cada texto debe enviarse en un mensaje nuevo con la instruccion y el texto juntos.
- Sesgos y errores de sentido comun: falla en preguntas simples como el opuesto de "hot" o rimas, segun la sanity check de 8 preguntas (6/8).
- Riesgo de alucinacion en tareas fuera de traduccion: el modelo esta afinado para traducir, por lo que su uso como generador general no es recomendable.
- Diferencias int8 vs bf16: la traduccion greedy puede diferir de la referencia bf16 en alternativas fluidas (por ejemplo, "spectaculaire" frente a "significative").
- Longitud de contexto no documentada: no se especifica en la informacion disponible, lo que limita el diseno de pipelines con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `tencent/Hy-MT2-1.8B` en su repositorio original.
- Caveat de despliegue: en Mac CPU sin cache de pesos, el archivo nuevo tiene mayor tiempo de carga y consumo de memoria; en Raspberry Pi 5 los datos de rendimiento corresponden al archivo anterior.
- El bundle elimina el token de inicio de metadata para evitar BOS duplicado; si se integra con otro runtime, hay que replicar ese comportamiento.

## Enlaces

- Repositorio Hugging Face (conversion LiteRT-LM): https://huggingface.co/litert-community/Hy-MT2-1.8B
- Modelo base original: https://huggingface.co/tencent/Hy-MT2-1.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Hy-MT2-1.8B
- Registro edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/hy-mt2-1.8b-int8/CARD.md
