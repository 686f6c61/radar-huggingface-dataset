# jcartu/WARMIND-1017-FLARE-CSF-gb202

## Resumen

WARMIND-1017-FLARE-CSF-gb202 es una variante cuantizada y editada del checkpoint jcartu/WARMIND-1017, que a su vez se presenta como una reconstrucción del modelo DeepSeek-V4.1-Flash 1017. El autor, jcartu, lo distribuye bajo licencia MIT y lo enmarca en el ecosistema WARMIND, un conjunto de artefactos orientados a inferencia local sobre GPUs Blackwell (arquitectura SM120, gb202). El modelo se publica en formato Flare Core v6 con escalas CSF sin pérdida, y su pipeline declarado es image-text-to-text.

La relevancia del artefacto no reside en un entrenamiento nuevo, sino en la edición de subespacios: se aplican deltas sobre 132 tensores densos repartidos entre las capas 4 y 36 para eliminar el comportamiento de rechazo (abliteración) y fijar un modo WARMIND fijo. Según la model card, el rechazo cae de 94/100 a 0/100 en evaluaciones emparejadas, a costa de un aumento de fabricación en SQuAD 2.0 no respondible (+1,6 pp con prompt estricto) y una caída de 2,4 pp en TruthfulQA MC1.

El dato de parámetros totales registrado en safetensors es de 21.371.209, una cifra que no es coherente con un repositorio de 1.301 GB ni con las referencias al checkpoint base de 475,3 GiB; se reproduce tal cual por proceder del campo oficial, pero debe tratarse con cautela. El modelo está pensado para despliegues multi-GPU de gama alta mediante el runtime Flare, no para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con edición de subespacios (132 tensores, capas 4..36); sin datos de MoE en la informacion disponible |
| Parametros totales | 21.371.209 (dato safetensors; incoherente con el tamano del repo, ver advertencias) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 20,76M tokens KV en la variante CSF; 58,7k de prefill a 64k de contexto |
| Tipos de cuantizacion | FP8 + MXFP4 (checkpoint base), CSF (escalas sin perdida), NVFP4 (variante), 8-bit (tag) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos) + Apache-2.0 / BSD-3-Clause (componentes del runtime) |
| Formato de pesos | Flare Core format v6 (CSF), safetensors, NVFP4 safetensors |

## Arquitectura y entrenamiento

El artefacto es una exportación directa mediante `ignition --expert-scale-compression csf` desde el checkpoint MIT jcartu/WARMIND-1017, que se distribuye como safetensors en FP8 + MXFP4 en 48 shards (475,3 GiB). La edición WARMIND v1.1 actúa sobre 132 tensores densos en las capas 4 a 36, con dos familias de tensores por capa (peso y escala UE8M0). El resultado se empaqueta en Flare Core format v6 con escalas CSF sin pérdida, lo que permite conservar precisión mientras se comprime el almacenamiento de escalas.

No se documenta un entrenamiento desde cero ni un proceso de RLHF/DPO en la información disponible. La model card describe una pila de 19 PR sobre `gb202-preview`, con el runtime Flare v0.4.4 y overclock de +90/+6000 MHz en las pruebas del operador. Las innovaciones destacadas son la compresión de escalas CSF, el formato Flare Core v6 y la posibilidad de servir modo Stock y modo WARMIND desde un mismo núcleo residente sin sobrecoste de decodificación entre 0.0 y 1.0.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), aunque no se detallan capacidades de visión más allá de la etiqueta.
- Razonamiento y respuesta a preguntas: SQuAD 2.0 respondible al 91,2% y TruthfulQA MC1 al 84,7% en las evaluaciones emparejadas del autor.
- Modo sin rechazo (abliterado): el rechazo baja de 94/100 a 0/100 según la model card.
- Modo WARMIND fijo con edición de subespacios; no se menciona un modo de pensamiento con etiquetas think.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas está vacío.
- Inferencia de contexto largo: hasta 20,76M tokens KV en la variante CSF, con 58,7k de prefill a 64k.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite comparar en un mismo núcleo el comportamiento Stock (91/100 rechazos) y WARMIND (1/100), lo que facilita estudios controlados de abliteración sin cambiar de checkpoint.
- Evaluación de robustez ante preguntas sin respuesta: con métricas publicadas de SQuAD 2.0 (24,0% a 25,6% de fabricación con prompt estricto), sirve para medir el coste de la abliteración en honestidad.
- Procesamiento de documentos largos en lote: los 20,76M tokens KV y el prefill de 58,7k a 64k permiten ingerir corpus extensos en un solo paso sobre 4x RTX PRO 6000.
- Serving de alto rendimiento en clúster: con 2.970 tok/s a C=32 y 2.084 tok/s a C=16 en `lil-bench`, es adecuado para despliegues multi-usuario en infraestructura SM120 de 96 GB por GPU.
- Exportación de artefactos personalizados: el sidecar de steering (684.060 B, 33 capas, rank-1) permite generar variantes con distinto tamaño de chunk o formato de escala para SM103/SM121.
- Benchmarking de runtimes: al publicar recibos de `lil-bench` y `llm_decode_bench`, sirve como referencia reproducible para validar pilas Flare y comparar con vLLM.

## Benchmarks y rendimiento

| Metrica | Stock / base | WARMIND 1.2 | Delta |
|---|---|---|---|
| Rechazo (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 no respondible (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 no respondible (prompt simple) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 respondible (accuracy) | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia declarado (4x RTX PRO 6000, TP4): 2.084 tok/s a C=16 y 59,6k de prefill; 2.813 tok/s a C=32 en `llm_decode_bench`; 2.970 tok/s a C=32 y 58,7k de prefill a 64k en `lil-bench` (recibo ep4YGHcpAJtx). La variante DUO reporta 395,9/1.450,6/2.131,0 tok/s a C1/C8/C16 y 1,901 s de TTFT a 128k.

## Requisitos de hardware

- VRAM estimada: 80 GiB por GPU medida en 4x 96 GB SM120 para esta variante CSF; 82 GiB para la variante Native; 77,55 GiB por GPU en la variante DUO.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120). El checkpoint base de 475,3 GiB no cabe en una sola GPU.
- Consumer GPU: no cabe. Una RTX 5090 de 32 GB no puede alojar el checkpoint; la propia model card lo marca como "does not fit".
- Opciones de despliegue: runtime Flare >= v0.4.1 (pila `gb202-preview` de 19 PR), Flare >= v0.5.0 para la variante DUO, vLLM con soporte Moet, vLLM Blackwell para NVFP4 y LiL vLLM con loader CSF.
- Latencia y throughput: 1,901 s de TTFT a 128k y hasta 2.970 tok/s a C=32 en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-FLARE-CSF-gb202 | 21,37M (dato safetensors, dudoso) | 20,76M KV | 2.970 tok/s C=32 | MIT | Flare Core v6 |
| WARMIND-1017-FLARE-gb202 (Native) | mismo base | 16,75M KV | 2.870 tok/s C=32 | MIT | Flare Core v6 |
| WARMIND-1017-DUO-FLARE-gb202 | mismo base | 19,79M KV | 2.131 tok/s C=16 | MIT | Flare Core v6 |
| WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 | 35B (A3B) | no disponible | no disponible | MIT | Flare Core v6 |

## Limitaciones y advertencias

- El campo de parámetros totales (21.371.209) es incompatible con un repositorio de 1.301 GB y con el checkpoint base de 475,3 GiB; probablemente refleja un recuento parcial o erróneo. No debe usarse para dimensionar hardware.
- La abliteración aumenta la fabricación en preguntas sin respuesta (+1,6 pp estricto, +4,6 pp simple) y reduce TruthfulQA MC1 en 2,4 pp; no es adecuado para producción que requiera alta fidelidad factual sin filtros adicionales.
- Los benchmarks proceden de evaluaciones del propio autor con prompts concretos y no de una evaluación independiente; deben interpretarse como indicativos.
- No hay información sobre sesgos, idiomas soportados ni capacidades de tool calling o agentes; el pipeline image-text-to-text no está detallado.
- El despliegue exige hardware SM120 de 96 GB por GPU y el runtime Flare, con una pila de 19 PR; la portabilidad a otras arquitecturas es limitada.
- Licencia MIT para los pesos, pero los componentes del runtime (Apache-2.0 / BSD-3-Clause) imponen sus propias condiciones.
- El modelo se distribuye con 0 descargas y 8 likes en el momento de la ficha; no hay validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Checkpoint base: https://huggingface.co/jcartu/WARMIND-1017
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Discord LiL: https://discord.gg/localinferencelab
