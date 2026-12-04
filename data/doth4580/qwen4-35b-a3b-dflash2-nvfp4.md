# doth4580/Qwen4-35B-A3B-Dflash2-NVFP4

## Resumen

`doth4580/Qwen4-35B-A3B-Dflash2-NVFP4` es un drafter de decodificacion especulativa cuantizado en NVFP4, publicado por el usuario doth4580 en Hugging Face. No es un modelo generativo autonomo: es un modelo auxiliar de tipo `DFlash2DraftModel` disenado para acelerar la inferencia del modelo objetivo `Qwen/Qwen4-35B-A3B` mediante decodificacion especulativa con verificacion exacta (rechazo de Leviathan), de forma que la distribucion de salida del modelo objetivo no se altera. Se trata de una cuantizacion "pre-baked" del drafter `RadixArk/Qwen4-35B-A3B-Dflash2`, lista para usarse directamente con la opcion `--draft-dir` sin necesidad de conversion local.

El modelo resuelve un problema muy concreto: acelerar la generacion de tokens del modelo Qwen4-35B-A3B en hardware NVIDIA Blackwell (sm_121a, DGX Spark GB10) mediante el stack `veloGB10` (`gb10_inference`). Frente al drafter BF16 sin cuantizar, esta version NVFP4 reduce el tamano en disco de 0,79 GB a 0,46 GB y ofrece mejoras de throughput medibles en configuraciones TP=1, TP=2 y TP=4, con garantia de que la salida del modelo objetivo permanece matematicamente identica tanto en muestreo con temperatura como en decodificacion greedy.

El repositorio tiene un tamano de 0,5 GB y 153.986.304 parametros segun los safetensors publicados (aunque la model card cita 395.158.784 parametros para el drafter BF16 de origen y 144 MiB para el fichero NVFP4). La licencia es Apache 2.0. El modelo se publico el 4 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`: transformer causal GQA de 5 capas, hidden 2048, 16 cabezas Q / 2 KV (hd=128), RoPE NeoX (theta=1e7), SwiGLU (inter=6144), block_size=8 (1 ancla + 7 propuestas) |
| Parametros totales | 153.986.304 (safetensors del repo); la model card cita 395.158.784 para el drafter BF16 de origen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sliding_window de 2048 tokens en el drafter; verificado con contexto de 65536 tokens en el modelo objetivo |
| Tipos de cuantizacion | NVFP4 weight-only con receta `4/6-MSE` por bloque de 16 (E2M1 + escala F8_E4M3 + escala global FP32); 46 tensores preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`nvfp4.safetensors` + `model.safetensors`) |

## Arquitectura y entrenamiento

El drafter es un transformer causal compacto de 5 capas con atencion GQA causal (16 cabezas de consulta, 2 de clave/valor, dimension de cabeza 128, RoPE NeoX con theta 1e7) y ventana deslizante de 2048 tokens. Toma lecturas de 5 capas del modelo objetivo (`[19, 23, 27, 31, 35]`, concatenadas de 10240 a 2048 dimensiones) y reutiliza `embed_tokens` y `lm_head` del tronco objetivo (vocabulario de 248.320). Genera bloques de 8 tokens: 1 ancla y 7 propuestas, usando el token mascara 248077 (`<|MASK|>`).

La cuantizacion aplica una receta NVFP4 weight-only sobre 46 proyecciones lineales, empaquetadas en `nvfp4.safetensors` (144 MiB, 0,15 GB, reduccion de 3,5x frente a los 0,53 GB en BF16). Se preservan 46 tensores en BF16 exacto dentro de `model.safetensors` (294 MiB): RMSNorms, tensores de alta precision de selector/proyeccion y gemelos de prefill-priming. La garantia de perdida cero se apoya en verificacion exacta del modelo objetivo bajo rechazo de Leviathan (T > 0) y coincidencia greedy exacta (T = 0). No se dispone de informacion sobre el dataset de entrenamiento del drafter ni sobre el proceso de alineacion del modelo objetivo.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo `Qwen/Qwen4-35B-A3B` en hardware Blackwell (sm_121a, GB10).
- Verificacion exacta: la cuantizacion no altera la distribucion de salida del modelo objetivo, tanto en muestreo con temperatura como en greedy.
- Compatibilidad con los cinco packs `doth4580/Qwen4-35B-A3B-Asym-TFQ5-*` (4.00, 3.33, 3.00, 2.67, 2.33 bpw), con `RadixArk/Qwen4-35B-A3B-NVFP4` y con BF16 sin cuantizar.
- Generacion de propuestas en bloques de 8 tokens con mascara dedicada.
- Soporte de contexto largo en el modelo objetivo: verificado a 65536 tokens con atencion dispersa QSA y recall exacto 8/8 en Needle-in-a-Haystack.
- No es un modelo de chat ni de generacion autonoma: no incorpora tool calling, agentes ni capacidades multimodales propias.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en DGX Spark GB10: desplegar este drafter junto al modelo objetivo con `--draft-dir` para obtener entre 74 y 114 tok/s en TP=1 y TP=2 segun pack, frente a los 61,8 tok/s del drafter nativo MTP.0.
- Despliegue en TP=4 para maximizar throughput: con el pack `Asym-TFQ5-3.00bpw` se alcanzan 159,3 tok/s de media en modo code/math y 190,3 tok/s agregados con concurrencia c=4, lo que lo hace adecuado para servir cargas concurrentes.
- Generacion de codigo interactiva: en modo Think-OFF la media de code/math llega a 108,4 tok/s (TP=1) y 159,3 tok/s (TP=4), apropiado para asistentes de autocompletado o revision en IDE.
- Razonamiento matematico con modo Think-ON: 74,0 tok/s de media (TP=1) y 113,4 tok/s (TP=4), util para pipelines de resolucion de problemas paso a paso donde la latencia por token importa.
- Procesamiento de documentos largos: con contexto de 65536 tokens, prefilling en frio de 1.894 tok/s y TTFT de 262,6 ms con acierto de prefijo, adecuado para analisis de contratos, informes o bases de codigo extensas.
- Evaluacion comparativa de cuantizaciones: al ser compatible con los cinco packs Asym-TFQ5, permite medir el impacto del bitrate del objetivo sobre la velocidad final sin tocar el drafter.
- Reproduccion de experimentos de decodificacion especulativa: la garantia de perdida cero permite usar este drafter como referencia para validar tecnicas de aceleracion sin introducir desviacion en la salida.

## Benchmarks y rendimiento

Rendimiento medido en vivo sobre HTTP OpenAI (ctx=8192, max-batch 4, prefix-cache on, T=1.0, top_p=0.95, top_k=20, c=4 concurrente; referencia greedy T=0.0):

| Topologia y pack objetivo | Drafter | T=1.0 Think-ON media (math) | T=1.0 Think-OFF media (code/math) | T=1.0 c=4 agregado | T=0.0 greedy |
|---|---|---|---|---|---|
| TP=1, Asym-TFQ5-3.00bpw | MTP.0 nativo (base) | 61,8 (73,7) tok/s | 69,5 (72,9 / 73,8) tok/s | 119,5 tok/s | 77,9 tok/s |
| TP=1, Asym-TFQ5-3.00bpw | DFlash2 BF16 | 78,0 (118,2) tok/s | 97,3 (121,4 / 116,4) tok/s | 120,6 tok/s | 133,1 tok/s |
| TP=1, Asym-TFQ5-3.00bpw | DFlash2-NVFP4 (este repo) | 74,0 (104,6) tok/s | 108,4 (121,2 / 144,7) tok/s | 122,7 tok/s | 132,2 tok/s |
| TP=1, Asym-TFQ5-4.00bpw | DFlash2-NVFP4 | 68,6 (87,2) tok/s | 102,7 (102,0 / 151,2) tok/s | 121,2 tok/s | 132,2 tok/s |
| TP=1, Asym-TFQ5-3.33bpw | DFlash2-NVFP4 | 77,5 (110,3) tok/s | 113,5 (129,0 / 142,6) tok/s | 121,0 tok/s | 131,2 tok/s |
| TP=1, Asym-TFQ5-2.67bpw | DFlash2-NVFP4 | 73,3 (105,9) tok/s | 106,0 (127,5 / 135,4) tok/s | 121,8 tok/s | 122,5 tok/s |
| TP=1, Asym-TFQ5-2.33bpw | DFlash2-NVFP4 | 75,2 (101,0) tok/s | 99,6 (124,2 / 121,6) tok/s | 111,8 tok/s | 129,0 tok/s |
| TP=1, RadixArk-NVFP4 (46,9 GB) | DFlash2-NVFP4 | 57,2 (78,3) tok/s | 82,4 (97,3 / 97,3) tok/s | 112,9 tok/s | 92,3 tok/s |
| TP=2, Asym-TFQ5-3.00bpw | DFlash2-NVFP4 | 114,3 (132,7) tok/s | 115,0 (134,9 / 135,9) tok/s | 160,8 tok/s | 180,4 tok/s |
| TP=2, RadixArk-NVFP4 | DFlash2-NVFP4 | 86,1 (99,3) tok/s | 116,1 (141,3 / 129,0) tok/s | 154,8 tok/s | 140,8 tok/s |
| TP=4, Asym-TFQ5-3.00bpw | DFlash2-NVFP4 | 113,4 (145,6) tok/s | 159,3 (182,3 / 190,6) tok/s | 190,3 tok/s | 162,5 tok/s |
| TP=4, RadixArk-NVFP4 | DFlash2-NVFP4 | 98,0 (123,0) tok/s | 131,1 (147,9 / 163,8) tok/s | 186,4 tok/s | 169,7 tok/s |

A 40K de contexto (ctx=65536, T=1.0, atencion dispersa QSA): recall exacto 8/8 en Needle-in-a-Haystack, 89,8 tok/s de decodificacion y 1.894 tok/s de prefilling en frio en TP=4; TTFT de 262,6 ms con acierto de prefijo en caliente (75.374 tok/s efectivos).

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell sm_121a; probado en DGX Spark GB10. No hay soporte indicado para arquitecturas anteriores.
- Tamano del drafter en disco: 0,46 GB (438 MiB) frente a 0,79 GB (754 MiB) del BF16 de origen.
- VRAM adicional para el drafter: no disponible de forma explicita; por el tamano del fichero se estima por debajo de 1 GB, ademas del modelo objetivo (que ocupa desde 46,9 GB en el pack RadixArk-NVFP4).
- Despliegue: stack `veloGB10` / `gb10_inference`, cargando el drafter con `--draft-dir`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: entre 57,2 y 159,3 tok/s segun topologia y pack; agregado de hasta 190,3 tok/s con c=4 en TP=4.
- Prefilling en frio: 1.894 tok/s a contexto 65536 en TP=4; TTFT en caliente de 262,6 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (TP=1, T=1.0 code/math) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2-NVFP4 (este repo) | Drafter especulativo NVFP4 | 153.986.304 (safetensors) | ventana 2048 en drafter | 108,4 tok/s | Apache 2.0 | Hugging Face |
| DFlash2 BF16 (RadixArk) | Drafter especulativo BF16 | 395.158.784 | ventana 2048 en drafter | 97,3 tok/s | no disponible | Hugging Face |
| MTP.0 nativo (Qwen) | Drafter integrado en el modelo objetivo | no disponible | no disponible | 69,5 tok/s | Apache 2.0 (modelo base) | integrado en Qwen4-35B-A3B |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y el stack `veloGB10`; no funciona de forma independiente ni en frameworks genericos.
- Dependencia de hardware: solo soportado en NVIDIA Blackwell sm_121a (GB10). No hay indicacion de compatibilidad con otras GPU.
- Idiomas soportados no declarados en la model card.
- El repositorio no registra descargas ni likes y tiene una unica revision (creado y actualizado el mismo dia), por lo que no hay evidencia de validacion por terceros.
- La model card mezcla cifras de parametros (153.986.304 en safetensors frente a 395.158.784 del BF16 de origen); conviene verificar el contenido real de los ficheros antes de desplegar.
- Aunque la verificacion es exacta respecto al objetivo, el rendimiento depende del pack de cuantizacion del objetivo elegido y de la topologia (TP=1, TP=2, TP=4); los valores de throughput no son extrapolables a otros entornos.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento multilingue del drafter, ya que su funcion es proponer tokens verificados por el modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Drafter de origen (RadixArk, BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Packs Asym-TFQ5 del autor: https://huggingface.co/doth4580 (variantes 4.00, 3.33, 3.00, 2.67 y 2.33 bpw)
