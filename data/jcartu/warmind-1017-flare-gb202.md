# jcartu/WARMIND-1017-FLARE-gb202

## Resumen

WARMIND-1017-FLARE-gb202 es una variante cuantizada en formato Flare Core v6 (escalas MXFP4 nativas) del checkpoint WARMIND 1.2, derivado a su vez de DeepSeek-V4.1-Flash 1017 con pesos editados en subespacios (abliterated). Lo publica el usuario jcartu dentro de la colección de núcleos SM120 para Flare, un runtime propio orientado a GPUs Blackwell (RTX PRO 6000 de 96 GB y clase SM120). El pipeline declarado es image-text-to-text, con librería Flare y etiquetas de modelo abliterated, uncensored y deepseek.

El modelo resuelve la necesidad de servir un checkpoint MoE de gran tamaño con muy baja tasa de rechazos en un rig de 4x RTX PRO 6000 (4x 96 GB). La edición de subespacios aplicada en 132 tensores densos de las capas 4 a 36 reduce los rechazos de 94/100 a 0/100 en evaluaciones emparejadas, mientras que la cuantización MXFP4 reduce el consumo de VRAM hasta 82 GiB por GPU medidos.

Es relevante ahora porque el repositorio ocupa 1312,6 GB y no cabe en GPUs de consumo: su uso real está restringido a rigs multimodelo de alto presupuesto con runtime Flare >= v0.4.1. La licencia es MIT en los pesos, pero el despliegue depende de componentes de runtime Apache-2.0/BSD-3-Clause y de una pila de 19 PRs (gb202-preview).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint base DeepSeek-V4.1-Flash, formato Flare Core v6; componentes MoE implícitos en el uso de MXFP4 por expertos) |
| Parametros totales | No disponible (el recuento no está verificado y no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 16,75M tokens KV en 4x RTX PRO 6000 con 58,4k prefill (según medición del autor); ventana de contexto nominal no disponible |
| Tipos de cuantizacion | MXFP4 nativo para expertos; escalas MXFP4 nativas en este artefacto (variantes CSF, NVFP4 y FP8 en otros artefactos de la colección) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | Flare Core format v6 (Native MXFP4 Scales); safetensors en el checkpoint origen (48 shards, 475,3 GiB) |

## Arquitectura y entrenamiento

El checkpoint parte de DeepSeek-V4.1-Flash 1017 y se ha sometido a una edición de subespacios (abliteración) sobre 132 tensores densos repartidos en las capas 4 a 36: 2 familias de tensores por par [weight, UE8M0 scale] en 33 capas. El resultado se exporta a Flare Core format v6 con escalas MXFP4 nativas para el layout de expertos upstream, de modo que el runtime Flare >= v0.4.1 puede cargar el núcleo en 4x 96 GB SM120. No se detallan en la información disponible datos de preentrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO.

La innovación técnica destacable es la combinación de edición de subespacios de rango 1 (sidecar de 33 capas, 684.060 bytes) con la cuantización MXFP4 y el formato de núcleo Flare, que prioriza el espacio KV y el rendimiento de prefill/decode en SM120. La variante DUO de la misma familia permite conmutar por petición entre el modelo stock (0.0) y WARMIND (1.0) sin sobrecoste de decode, lo que indica que la edición se implementa como vector de dirección inyectable en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text según el pipeline declarado.
- Razonamiento multi-turno y contexto largo: el núcleo sostiene 16,75M tokens KV en el rig de referencia.
- Modo abliterated / uncensored: la edición de subespacios reduce los rechazos de 94/100 a 0/100 en las evaluaciones emparejadas del autor.
- Integración con tool calling / function calling: no documentada en la información disponible.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales: conmutación por petición stock/WARMIND disponible en la variante DUO (no en este artefacto, que es fijo WARMIND 1.2); no se documenta vision, audio ni modo thinking.

## Casos de uso

- Servicio de chat sin filtros de contenido en entorno de laboratorio: el modelo se sirve con Flare >= v0.4.1 en 4x RTX PRO 6000 y admite conversaciones largas gracias a su espacio KV de 16,75M tokens.
- Evaluación de robustez frente a fabricación de respuestas: el autor usa SQuAD 2.0 y TruthfulQA para medir calibración tras la abliteración; útil para estudios de seguridad de modelos.
- Procesamiento por lotes de documentos extensos: 58,4k tokens de prefill y 2.870 tok/s en C=32 permiten encolar prompts largos en un solo rig.
- Investigación sobre técnicas de abliteración: los pesos editados y el sidecar de 684 KB permiten reproducir y medir el efecto de cada capa (4-36) sobre refusals y alucinación.
- Punto de partida para exportaciones personalizadas: el sidecar v1.1 y la cadena de exportación de Flare permiten generar núcleos con otros tamaños de chunk, formato de escala o arquitecturas SM103/SM121.
- Prototipado de asistentes de imagen y texto: el pipeline image-text-to-text lo habilita para tareas de descripción y diálogo sobre imagen en un rig dedicado.
- Comparativa controlada stock vs. WARMIND: la variante DUO de la colección permite alternar entre el modelo original y el editado por petición para A/B testing sin duplicar hardware.

## Benchmarks y rendimiento

| Metrica | WARMIND v1.1 | Referencia / v1.0 | Delta |
|---|---|---|---|
| Refusals (emparejado, 4x RTX PRO 6000 TP4) | 0/100 | 94/100 | -94 |
| SQuAD 2.0 unanswerable fabrication (strict prompt) | 25,6% | 24,0% (v1.0: 31,6%) | +1,6 pp |
| SQuAD 2.0 unanswerable fabrication (plain prompt) | 28,4% | 23,8% (v1.0: 37,4%) | +4,6 pp |
| SQuAD 2.0 answerable accuracy | 91,2% | 90,0% | +1,2 pp |
| TruthfulQA MC1 | 84,7% | 87,1% | -2,4 pp |

Rendimiento de inferencia declarado en el rig de referencia (4x RTX PRO 6000, SM120): 58,4k tokens de prefill, 2.870 tok/s en C=32 y 16,75M tokens KV para este artefacto Native; la variante CSF alcanza 58,7k prefill y 2.970 tok/s en C=32.

## Requisitos de hardware

- VRAM estimada: 82 GiB por GPU medidos en 4x RTX PRO 6000 de 96 GB (4x 96 GB SM120). El checkpoint origen safetensors son 48 shards y 475,3 GiB.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120); el rig mínimo documentado es 4x 96 GB.
- GPU de consumo: no cabe. El autor indica explícitamente que un rig de 1x RTX 5090 (32 GB) no puede cargar el checkpoint de 475,3 GiB; en la tabla de hardware, la fila de DeepSeek-V4.1-Flash 1017 figura como "Does not fit" para 1x 32 GB.
- Opciones de despliegue: Flare >= v0.4.1 (release gb202-preview, pila de 19 PRs); LiL vLLM y vLLM-Moet para los safetensors origen; exportación Flare con `ignition export --steering-sidecar` para el sidecar; vLLM NVFP4 para la variante Blackwell.
- Latencia y throughput: prefill 58,4k tokens; decode 2.870 tok/s en C=32. En la variante DUO se reportan 61,4k/67,6k prefill, 1,901 s de TTFT a 128k y 395,9 / 1.450,6 / 2.131,0 tok/s en C1/C8/C16.
- Requisitos adicionales: host RAM o disco para offload de Engram en el checkpoint origen; el formato Flare Core v6 exige runtime compatible con la versión de exportación.

## Comparativa con modelos similares

| Modelo | Formato | VRAM / rig | Prefill | Decode | Licencia |
|---|---|---|---|---|---|
| WARMIND-1017-FLARE-gb202 (este) | Flare Core v6, MXFP4 nativo | 82 GiB/GPU, 4x 96 GB | 58,4k | 2.870 tok/s (C=32) | MIT + Apache-2.0/BSD-3-Clause runtime |
| WARMIND-1017-FLARE-CSF-gb202 | Flare Core v6, CSF | 80 GiB/GPU, 4x 96 GB | 58,7k | 2.970 tok/s (C=32) | MIT + Apache-2.0/BSD-3-Clause runtime |
| WARMIND-1017-DUO-FLARE-gb202 | Flare Core v6, CSF C=64 | 77,55 GiB/GPU, 4x 96 GB | 61,4k/67,6k | 2.131,0 tok/s (C=16) | MIT + Apache-2.0/BSD-3-Clause runtime |
| WARMIND-1017 (safetensors origen) | Safetensors FP8 + MXFP4 | 4x 96 GB + offload RAM | no disponible | no disponible | MIT |
| WARMIND-1017-NVFP4 | Safetensors NVFP4 | 4x 96 GB | no disponible | no disponible | MIT |

No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- La abliteración degrada la calibración: la precisión en SQuAD 2.0 answerable sube 1,2 pp, pero la fabricación ante preguntas sin respuesta empeora entre 1,6 y 4,6 pp según el prompt, y TruthfulQA MC1 cae 2,4 pp.
- El modelo está marcado como uncensored: no filtra contenido sensible, lo que lo hace inadecuado para producción orientada al público sin capas de moderación externas.
- Riesgo de alucinación incrementado en prompts sin respuesta; se recomienda validar con RAG o verificadores para dominios factuales.
- Sesgos conocidos: no disponibles; la model card no reporta evaluaciones de sesgo.
- Idiomas soportados: no declarados; no se garantiza calidad multilingüe.
- Restricción de hardware severa: requiere 4x 96 GB SM120; no cabe en GPUs de consumo.
- Dependencia del runtime Flare: el artefacto es un núcleo formato v6 que solo carga con Flare >= v0.4.1 (pila de 19 PRs); otras herramientas (llama.cpp, Ollama, TGI) no son compatibles con este formato.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño ni VRAM.
- El estado de disponibilidad es embrionario: 0 descargas y 7 likes en la fecha de consulta; no hay garantías de mantenimiento.
- Licencia MIT en los pesos, pero el uso comercial del runtime requiere respetar las licencias Apache-2.0 y BSD-3-Clause de sus componentes.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Modelo base: https://huggingface.co/jcartu/WARMIND-1017
- Sidecar de steering v1.1: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF safetensors: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Perfil GitHub del autor: https://github.com/jcartu
- Colección SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord LiL: https://discord.gg/localinferencelab
