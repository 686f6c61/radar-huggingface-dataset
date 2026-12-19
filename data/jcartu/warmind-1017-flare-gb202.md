# jcartu/WARMIND-1017-FLARE-gb202

## Resumen

WARMIND-1017-FLARE-gb202 es una variante "abliterated" (sin mecanismos de rechazo) del checkpoint WARMIND-1017, un modelo multimodal de tipo image-text-to-text derivado de DeepSeek-V4.1-Flash 1017 y publicado por el usuario jcartu. El modelo se distribuye en formato propietario "Flare Core format v6" con escalas nativas MXFP4 y está pensado para ejecutarse en configuraciones multi-GPU SM120 (Blackwell, RTX PRO 6000 de 96 GB) con el runtime Flare.

El modelo aplica una edición de subespacio sobre 132 tensores densos de las capas 4 a 36 para eliminar las respuestas de rechazo, manteniendo el resto de capacidades del modelo base. Según la model card, la tasa de rechazo pasa de 94/100 a 0/100 en evaluaciones emparejadas, con un coste de 2,4 puntos en TruthfulQA MC1 y un aumento de fabricación en preguntas no respondibles de SQuAD 2.0.

Su relevancia es acotada: es un artefacto experimental orientado a inferencia local en hardware Blackwell de alta gama, con un tamaño de repositorio de 1.312,6 GB y requisitos de 82 GiB de VRAM por GPU en configuración de 4 GPUs. No es un modelo de propósito general para despliegue estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de DeepSeek-V4.1-Flash 1017; la model card menciona capas 4..36, expertos y escalas MXFP4, lo que sugiere arquitectura MoE, pero no se detalla) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la variante DUO hermana menciona 16K CSF C=64 y 19,79M tokens de KV, pero no se especifica la ventana de contexto del modelo) |
| Tipos de cuantizacion | MXFP4 nativo (escalas de expertos), FP8 en el checkpoint fuente; existen variantes NVFP4 y CSF |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos) + Apache-2.0 / BSD-3-Clause (componentes del runtime) |
| Formato de pesos | Flare Core format v6 (Native MXFP4 Scales); el checkpoint fuente está en Safetensors (FP8 + MXFP4, 48 shards) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de referencias a capas 4..36, familias de tensores densos y escalas MXFP4 para expertos, lo que apunta a un transformer con mezcla de expertos (MoE). El checkpoint fuente WARMIND-1017 se distribuye en Safetensors con precisión FP8 y MXFP4 en 48 shards (475,3 GiB de descarga), y esta variante lo reempaqueta en el formato Flare Core v6 con escalas MXFP4 nativas.

El entrenamiento o ajuste específico de esta variante consiste en una edición de subespacio aplicada a 132 tensores densos en las capas 4 a 36 (2 familias de tensores × [peso, escala UE8M0] × 33 capas), documentada como "v1.1 subspace-edited weights". No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el mecanismo de "steering" en tiempo de exportación (sidecar de 684.060 bytes, 33 capas, rango 1 en FP32/BF16) que permite aplicar o revertir la edición sin reentrenar, y el formato Flare Core con escalas lossless CSF como alternativa a las escalas MXFP4.

## Capacidades

- Generación de texto y comprensión de imagen (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas: la model card reporta 91,2 % de precisión en SQuAD 2.0 answerable y 84,7 % en TruthfulQA MC1.
- Eliminación de rechazos ("abliterated"): tasa de rechazo de 0/100 frente a 94/100 del modelo sin editar en evaluaciones emparejadas.
- Modo de razonamiento con etiquetas think (heredado del modelo base DeepSeek, según los tags "deepseek" y "ds41-flash").
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: edición de subespacio reversible mediante sidecar; conmutación por petición entre pesos stock y WARMIND en la variante DUO hermana.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición de subespacio sobre la tasa de rechazo y la fidelidad factual, comparando directamente con el checkpoint stock en el mismo runtime.
- Evaluación de técnicas de abliteration: sirve como caso de estudio reproducible (132 tensores, capas 4..36, sidecar de rango 1) para medir el compromiso entre supresión de rechazos y aumento de fabricación en preguntas no respondibles.
- Inferencia local en clústeres Blackwell: con 4× RTX PRO 6000 de 96 GB y el runtime Flare, el modelo se ejecuta con 82 GiB de VRAM por GPU, adecuado para laboratorios con hardware SM120 que quieran probar modelos de gran escala sin depender de APIs.
- Servicio multimodal de imagen y texto en entornos controlados: el pipeline image-text-to-text permite describir imágenes y responder preguntas sobre ellas, siempre que el despliegue acepte los requisitos de hardware y la ausencia de filtros de rechazo.
- Benchmarking de runtimes de inferencia: la model card reporta 58,4k tokens/s de prefill y 2.870 tok/s con concurrencia C=32 en 4× RTX PRO 6000, lo que lo convierte en una carga de prueba para comparar vLLM, Flare y variantes NVFP4.
- Exportación de checkpoints personalizados: el sidecar de steering y el formato Flare Core permiten generar variantes con tamaño de chunk, formato de escala o arquitectura SM103/SM121 distintos sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Stock (sin editar) | WARMIND v1.1 | Delta |
|---|---|---|---|
| Tasa de rechazo (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 no respondible, fabricación (prompt estricto) | 24,0 % | 25,6 % | +1,6 pp |
| SQuAD 2.0 no respondible, fabricación (prompt plano) | 23,8 % | 28,4 % | +4,6 pp |
| SQuAD 2.0 answerable (precisión) | 90,0 % | 91,2 % | +1,2 pp |
| TruthfulQA MC1 | 87,1 % | 84,7 % | -2,4 pp |

Rendimiento de inferencia reportado en la model card (4× RTX PRO 6000, SM120, 96 GB): 58,4k tokens/s de prefill, 2.870 tok/s con concurrencia C=32, 16,75M tokens de KV. La variante DUO hermana reporta 61,4k/67,6k de prefill, 1,901 s de TTFT a 128k, 395,9/1.450,6/2.131,0 tok/s en C1/C8/C16 y 19,79M tokens de KV con C=64. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 82 GiB por GPU medidos en 4× RTX PRO 6000 de 96 GB (SM120); la variante CSF hermana requiere 80 GiB por GPU; la variante DUO requiere 77,55 GiB por GPU con 66,4 GiB de KV.
- GPU recomendadas: 4× NVIDIA RTX PRO 6000 (96 GB, SM120). El checkpoint fuente de 475,3 GiB necesita 4× 96 GB con offload de Engram a RAM de host o disco.
- No cabe en GPU de consumo: la model card indica explícitamente que no entra en una RTX 5090 de 32 GB (checkpoint de 475,3 GiB).
- Opciones de despliegue: runtime Flare >= v0.4.1 (stack gb202-preview de 19 PRs), Flare >= v0.5.0 para la variante DUO, LiL vLLM / vLLM-Moet para el checkpoint fuente, vLLM Blackwell NVFP4 para la variante NVFP4.
- Latencia y throughput: 58,4k tokens/s de prefill y 2.870 tok/s con C=32 en la variante Native; 1,901 s de TTFT a 128k en la variante DUO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-FLARE-gb202 (este) | No disponible | No disponible | 0/100 rechazos; 91,2 % SQuAD 2.0; 84,7 % TruthfulQA MC1 | MIT | HF, formato Flare Core v6, 4× 96 GB SM120 |
| WARMIND-1017-FLARE-CSF-gb202 | No disponible | No disponible | 20,76M KV; 58,7k prefill; 2.970 tok/s C=32 | MIT | HF, Flare Core v6 con escalas CSF lossless |
| WARMIND-1017-DUO-FLARE-gb202 | No disponible | 16K CSF C=64 | 61,4k/67,6k prefill; 2.131 tok/s C=16 | MIT | HF, conmutación stock/WARMIND por petición |
| WARMIND-1017 (checkpoint fuente) | No disponible | No disponible | Base v1.1 sin edición | MIT | HF, Safetensors FP8 + MXFP4, 475,3 GiB |

No se dispone de comparativas con modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La edición de subespacio elimina los rechazos (0/100), lo que implica que el modelo no filtrará contenido dañino o sensible; no es adecuado para aplicaciones orientadas al público sin capas de seguridad externas.
- Aumento de fabricación en preguntas no respondibles: +1,6 pp con prompt estricto y +4,6 pp con prompt plano en SQuAD 2.0, y caída de 2,4 pp en TruthfulQA MC1 respecto al modelo stock.
- Riesgo de alucinación no cuantificado fuera de los benchmarks reportados.
- Restricciones de hardware severas: 82 GiB de VRAM por GPU en 4 GPUs SM120; no ejecutable en GPU de consumo.
- El formato Flare Core v6 es propietario y requiere el runtime Flare; no es compatible directamente con llama.cpp, Ollama o TGI.
- El recuento de parámetros no está verificado y la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia MIT en pesos, pero los componentes del runtime tienen licencias Apache-2.0 y BSD-3-Clause que deben respetarse por separado.
- Modelo con 0 descargas y 7 likes en el momento de la consulta; sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Checkpoint fuente: https://huggingface.co/jcartu/WARMIND-1017
- Variante CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- GitHub del autor: https://github.com/jcartu
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Colección HF de checkpoints SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord Local Inference Lab: https://discord.gg/localinferencelab
