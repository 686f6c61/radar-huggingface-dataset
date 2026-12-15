# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-6bit es una version cuantizada en 6 bits para Apple Silicon (formato MLX) del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens. El autor, donedynamics, aplica una edicion propia de "abliteracion" de rechazos sobre el modelo original para reducir drasticamente las negativas ante peticiones consideradas daninas: segun la model card, el modelo original rechaza aproximadamente 90 de 100 prompts de un test de comportamientos daninos, mientras que esta variante rechaza 0 de 100.

La relevancia de esta ficha radica en tres factores: el modelo combina una arquitectura MoE eficiente en computo (solo 3B activos), un contexto de un millon de tokens y una cuantizacion de 6 bits que ocupa 45,9 GB en disco con una perplexity practicamente identica a bf16 (9,042 frente a 9,069). Ademas, incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que eleva la velocidad de generacion hasta 196,9 tok/s en un M3 Ultra con oMLX.

Es importante senalar que el modelo es solo texto (sin vision) y que la arquitectura qwen4_moe no esta soportada por la version publicada de mlx-lm (0.32.2), sino en un pull request abierto, lo que obliga a instalar una rama concreta del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cuatro flujos residuales y mezcladores hyper-connection; cabeza MTP de prediccion multi-token |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); la familia incluye builds de 4, 8 y bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas de cordura en turco y ruso, pero no publica lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una variante editada de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La model card menciona que la arquitectura emplea cuatro flujos residuales combinados mediante mezcladores hyper-connection, modulos pequenos que resultan especialmente sensibles a la cuantizacion. Sobre esa base, el autor aplica una edicion de abliteracion: lee las direcciones de rechazo del modelo original y busca la intensidad de edicion contra un presupuesto de deriva medido, verificando el resultado en cada precision con el modo de razonamiento activado y desactivado. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion es un punto tecnico destacado. La model card indica que una cuantizacion uniforme de 4 bits cuesta a esta arquitectura aproximadamente un tercio de su perplexity, y que el dano se concentra en los mezcladores hyper-connection; por eso el build de 4 bits los mantiene en bf16 y pone embeddings y lm_head en 8 bits, mientras que los builds de 6 y 8 bits son uniformes porque ya igualan a bf16. El build de 6 bits ocupa 45,9 GB en disco con 6,5 bits por peso. Ademas, el checkpoint incluye la cabeza MTP de Qwen (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07), que propone varios tokens por adelantado y deja que el modelo completo los verifique en una sola pasada; la edicion no modifica esta cabeza.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo solo texto (sin vision).
- Razonamiento con modo "thinking": la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Codigo, matematicas, JSON e instrucciones: la model card reporta 6/6 en una prueba de cordura con prompts de aritmetica, turco, ruso, codigo, JSON e instrucciones.
- Multilingue parcial: se verifican respuestas en turco y ruso en las pruebas de cordura, aunque no hay lista oficial de idiomas.
- Decodificacion especulativa mediante la cabeza MTP, con soporte en oMLX.
- Comportamiento sin rechazos: 0 de 100 en el test harmful_behaviors, frente a aproximadamente 90 de 100 del modelo original.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar el efecto de la abliteracion de rechazos, comparando su comportamiento con el modelo original en tests de prompts daninos y midiendo la deriva de calidad mediante perplexity.
- Generacion de texto en local en Apple Silicon: con 45,9 GB en disco y 47,8 GB de pico de memoria a 16K de contexto, cabe en un Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada, lo que permite inferencia privada sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar libros, expedientes o bases de codigo completas en una sola pasada, con un prefill medido de 2.542,3 tok/s a 16K.
- Generacion de codigo y JSON: las pruebas de cordura confirman respuestas correctas en codigo y JSON, y el modo thinking permite razonamiento previo antes de emitir la salida estructurada.
- Asistentes conversacionales sin filtros: para casos donde se necesita una respuesta directa sin negativas (por ejemplo, redaccion creativa sobre temas sensibles o simulacion de escenarios), el modelo responde sin rechazos en el 100% de los prompts del test.
- Servicio de inferencia con oMLX: la integracion con oMLX y la cabeza MTP permiten servir el modelo con decodificacion especulativa, alcanzando 196,9 tok/s en un M3 Ultra con prompts de 4K y razonamiento desactivado.
- Evaluacion de cuantizacion: la familia de builds (4, 6, 8 y bf16) con perplexity medida sobre 64 muestras fijas de 512 tokens permite comparar recetas de cuantizacion en un caso real de arquitectura MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica mediciones propias de perplexity, velocidad y memoria en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

La perplexity se mide sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. Con MTP activado en oMLX, la model card reporta 125,7 tok/s de decode y 196,9 tok/s con MTP (M3 Ultra, prompt de 4K, razonamiento desactivado).

## Requisitos de hardware

- Memoria: el build de 6 bits ocupa 45,9 GB en disco y alcanza 47,8 GB de memoria pico a 16K de contexto; se recomienda un equipo Apple Silicon con al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple M3 Ultra (medido por el autor); no hay datos para GPUs NVIDIA ni para otros chips Apple.
- Cabe en consumer GPU: no aplica en el sentido habitual, ya que el formato MLX esta disenado para Apple Silicon; no hay informacion sobre ejecucion en GPUs de consumo NVIDIA.
- Despliegue: mlx-lm (rama qwen4-moe del pull request ml-explore/mlx-lm#2140, commit 7b35ab57159442082a64f0a8282ea61b4940cd17, con `trust_remote_code`) y oMLX con MTP activado. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,2 tok/s de decode y 2.542,3 tok/s de prefill a 16K en M3 Ultra con mlx 0.32.5; hasta 196,9 tok/s con MTP en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (medida propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-6bit | 35B totales / 3B activos | 1.048.576 | 9,042 | Apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.048.576 | 9,173 | Apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.048.576 | 9,042 | Apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | 9,069 | Apache-2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | 8,913 (bf16, 64 muestras x 512 tokens) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos (0 de 100 en el test harmful_behaviors), lo que implica que el modelo puede generar contenido danino o inapropiado; no es apto para despliegues publicos sin moderacion externa.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad adicionales; la deriva de calidad se controla solo mediante perplexity y una prueba de cordura de seis prompts.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion.
- Limitacion de contexto: aunque la ventana es de 1M tokens, las mediciones de memoria y velocidad solo llegan a 16K; el comportamiento a contextos muy largos no esta verificado en la informacion disponible.
- El modelo es solo texto; para imagenes hay que usar la variante VL, segun la model card.
- La arquitectura qwen4_moe no esta soportada por mlx-lm 0.32.2; es necesario instalar la rama qwen4-moe del pull request #2140 y pasar `trust_remote_code`, lo que anade riesgo de dependencia de codigo remoto.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` pequenos se puede devolver solo razonamiento sin respuesta final.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado en produccion.
- Las mediciones de rendimiento provienen de una sola maquina (M3 Ultra) y de ejecuciones unicas, por lo que son orientativas y no constituyen una suite de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de builds y scripts: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados de mediciones: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
