# jacgalnot/Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario jacgalnot, que combina tres intervenciones: una fusion de un LoRA de destilacion en codigo (Fable-5, rango 32, procedente de banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF) sobre un backbone "Unbound" sin censura, y una cuantizacion nativa para el runtime QEngine 2.1.0 en formato INT6-DenseINT8. El resultado es un paquete autonómo de 55 GB orientado a generacion de codigo y razonamiento, con decodificacion especulativa DFlash2 incluida.

La arquitectura subyacente es un transformer MoE de 35B parametros totales con 3B parametros activos por token y 256 expertos, segun los tags y la model card. El modelo se distribuye en safetensors con expertos MoE en 6 bits, capas densas (atencion y shared layers) en 8 bits y una tabla PLE n-gram en INT8, lo que permite ejecutarlo en unos 48 GB de VRAM (por ejemplo, 2x RTX 3090 o 2x RTX 4090). La licencia declarada es Apache 2.0.

Su relevancia actual es limitada pero especifica: se trata de un build de nicho para el runtime QEngine, con metricas publicadas en AIME 2025 (90,0 %, 27/30) y HumanEval (95,1 % Pass@1) medidas localmente por el autor, y con un enfoque en respuestas mas concisas que el checkpoint Unbound base. No es un modelo oficial de Qwen ni cuenta con validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 256 expertos, con GatedDeltaNet y capas shared_expert |
| Parametros totales | 35B (segun denominacion del modelo base; no verificado) |
| Parametros activos | 3B por token (segun denominacion del modelo base; no verificado) |
| Longitud de contexto | 327.680 tokens (valor de `--max-ctx` en el comando de lanzamiento recomendado) |
| Tipos de cuantizacion | INT6 (expertos MoE), DenseINT8 (atencion y capas compartidas), INT8 (tabla PLE n-gram), DFlash2 drafter (`block=8`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (paquete nativo QEngine 2.1.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos y 3B parametros activos por token. Sobre un backbone "Unbound" en BF16 (variante sin censura del base) se fusiona un LoRA de rango 32 en BF16 procedente de banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF: concretamente 250 tensores de atencion, GatedDeltaNet y shared_expert, fusionados en FP32. El LoRA aporta trayectorias de codigo y depuracion estructuradas del tipo `read -> reason -> fix -> explain` (Fable-5).

Tras la fusion, el paquete se exporta para QEngine 2.1.0 con cuantizacion nativa: expertos MoE en INT6, capas densas en INT8, tabla PLE n-gram en INT8 y un drafter especulativo DFlash2 con `block=8` (`ngram_int8.safetensors`). La decodificacion especulativa DFlash2 y el ajuste `FLASH_ROPE_ACC=1` son las innovaciones tecnicas destacadas por el autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (thinking mode implicito en el modelo base Qwen4; la model card no detalla etiquetas think).
- Generacion de codigo y depuracion estructurada, con trayectorias `read -> reason -> fix -> explain` aportadas por la destilacion Fable-5.
- Razonamiento matematico competitivo: 90,0 % en AIME 2025 (27/30) segun evaluacion local del autor.
- Capacidades "uncensored": el backbone Unbound reduce los rechazos en instrucciones, segun la model card.
- Razonamiento mas conciso: ~20 % menos tokens de salida que el checkpoint Unbound base en AIME 2025 (6.239 vs 7.841 tokens por problema).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y corregir codigo con un Pass@1 del 95,1 % en HumanEval y una latencia media de 1,617 s por tarea en 2x RTX 3090, adecuado para entornos con requisitos de privacidad donde no se puede enviar codigo a APIs externas.
- Depuracion automatizada en pipelines de CI: las trayectorias Fable-5 (`read -> reason -> fix -> explain`) permiten integrar el modelo como paso de analisis de fallos en tests, con salidas mas cortas (379 tokens medios frente a 534 del base) que reducen el coste de post-procesado.
- Razonamiento matematico asistido: con 90,0 % en AIME 2025 y 327.680 tokens de contexto, puede resolver problemas largos con derivaciones extensas y concatenar enunciados de varios ejercicios en una sola ventana.
- Generacion de codigo sensible a latencia: el throughput de 234,24 tok/s (c=4) y la reduccion del 35,4 % en latencia frente al checkpoint Unbound lo hacen apto para autocompletado o revision en tiempo casi real sobre hardware de doble GPU consumer.
- Evaluacion comparativa de variantes de codigo: al estar empaquetado para QEngine con drafter DFlash2, sirve como referencia reproducible en estudios de trade-off velocidad/calidad frente al base Unbound.
- Prototipado de agentes con instrucciones sin filtros: el backbone Unbound permite explorar tareas de red teaming o generacion de contenido tecnico sin rechazos, siempre bajo la responsabilidad del operador.
- Servicio de inferencia local con contexto muy largo: el comando de lanzamiento con `--max-ctx 327680` y `--devices 0,1` permite desplegar un endpoint compatible con la API de QEngine en dos GPUs de 24 GB.

## Benchmarks y rendimiento

Evaluacion local del autor con `evalscope` en 2x RTX 3090, QEngine 2.1.0 (`temperature=0.6`, `top_p=0.95`, `max_tokens=32768`, `batch_size=4`, `TOPK=8`, `FLASH_DFLASH_B=8`, `FLASH_HEAD_INT8=1`):

| Modelo (QEngine INT6-DenseINT8 / Dense) | AIME 2025 | Throughput medio (c=4) | Throughput total batch | Tokens de salida medios | Tiempo total de evaluacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fable5 (INT6) | 90,0 % (27/30) | 212,87 tok/s | ~788 tok/s | 6.239 tok | 4 min 10 s |
| Qwen4-35B-A3B-Unbound (INT6, base) | 93,3 % (28/30) | 212,43 tok/s | ~797 tok/s | 7.841 tok | 5 min 24 s |
| Qwen3.8 (Dense) | 93,3 % (28/30) | 95,19 tok/s | ~380 tok/s | 13.700 tok | 19 min 51 s |

HumanEval (164 tareas, Pass@1, EvalScope):

| Metrica | unbound | fable | Delta (fable vs unbound) |
|---|---|---|---|
| Accuracy (Pass@1) | 97,6 % (160/164) | 95,1 % (156/164)* | -2,5 pp (-4 tareas) |
| Latencia media | 2,503 s | 1,617 s | -35,4 % |
| Throughput medio | 213,18 tok/s | 234,24 tok/s | +9,9 % |
| Longitud de salida media | 534 tokens | 379 tokens | -29,0 % |
| Longitud de entrada media | 191 tokens | 191 tokens | 0,0 % |
| Duracion de la evaluacion | 2 min 27 s | 1 min 50 s | -25,2 % |

*El autor indica que 2 de los 8 fallos de fable (HumanEval/0 y HumanEval/41) tenian implementaciones validas pero fallaron la extraccion de sintaxis por una valla Markdown sin cerrar; excluyendo artefactos de formato, la precision funcional de fable alcanza 96,3 % (158/164). Fallos compartidos: HumanEval/118 y HumanEval/145. Fallos solo de unbound: HumanEval/92 y HumanEval/132. Fallos solo de fable: HumanEval/0, /41 (formato), /84, /97, /110 y /120 (logica).

## Requisitos de hardware

- VRAM estimada: ~48 GB para el paquete INT6-DenseINT8 completo, segun la model card (ejemplos citados: 2x RTX 3090, 2x RTX 4090 o A6000).
- GPU recomendadas: 2x RTX 3090 o 2x RTX 4090 (24 GB cada una) para consumer; A6000 (48 GB) como alternativa de una sola tarjeta; A100/H100 no mencionadas por el autor pero compatibles en principio con el requisito de 48 GB.
- Cabe en consumer GPU: si, en configuracion de doble GPU de 24 GB; no cabe en una unica RTX 4090 de 24 GB.
- Opciones de despliegue: QEngine 2.1.0 es el runtime nativo del formato (comando `python server/app.py` con `--devices 0,1`, `--max-ctx 327680`, `--temperature 0.65`, `--top-p 0.85`, `--top-k 15`, `--presence-penalty 0.3`); variables `FLASH_NGRAM=int8`, `FLASH_HEAD_INT8=1`, `FLASH_DFLASH_B=8`, `FLASH_ROPE_ACC=1`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el modelo base tiene una variante GGUF publicada por banyohavlusu23.
- Latencia y throughput: 234,24 tok/s medios en HumanEval (c=4) y 212,87 tok/s medios en AIME 2025 (c=4) sobre 2x RTX 3090; latencia media por tarea HumanEval de 1,617 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2025 | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fable5 INT6 (este) | 35B MoE, 3B activos | 327.680 | 90,0 % | 95,1 % (96,3 % sin artefactos de formato) | Apache 2.0 | Hugging Face, formato QEngine |
| Qwen4-35B-A3B-Unbound INT6 (base) | 35B MoE, 3B activos | 327.680 | 93,3 % | 97,6 % | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.8 (Dense) | no disponible | no disponible | 93,3 % | no disponible | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor; no hay informacion independiente sobre el modelo base Qwen4-35B-A3B ni sobre Qwen3.8 que permita contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no publica evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo es "uncensored", lo que reduce los rechazos y puede aumentar la generacion de contenido erroneo o inapropiado sin aviso.
- El checkpoint Fable-5 pierde 2,5 puntos de Pass@1 en HumanEval frente al base Unbound (95,1 % vs 97,6 %) y 3,3 puntos en AIME 2025 (90,0 % vs 93,3 %) a cambio de menor latencia y concision; el autor detecta ademas fallos de formato Markdown en 2 de 164 tareas, que requieren post-procesado estricto de vallas de codigo.
- Limitaciones de contexto o idioma: los idiomas soportados no estan informados; el contexto de 327.680 tokens es un valor de configuracion del runtime, no validado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion "Unbound" y la fusion de LoRA no cuentan con auditoria de seguridad; el operador asume la responsabilidad del contenido generado.
- Caveats de produccion: el paquete solo es compatible con QEngine 2.1.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El modelo tiene 69 descargas y 0 likes en el momento de la consulta, sin validacion independiente. La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset.
- El recuento de parametros no esta verificado por la plataforma; las cifras de 35B totales y 3B activos proceden de la denominacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-Fable-5-Coding-Distilled-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de destilacion Fable-5 (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Repositorio de QEngine (referencia del autor, sin URL directa en la model card): https://huggingface.co/bpx03
