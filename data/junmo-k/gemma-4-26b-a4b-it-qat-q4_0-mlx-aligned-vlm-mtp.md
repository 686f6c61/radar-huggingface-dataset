# junmo-k/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp

## Resumen

Gemma 4 26B-A4B es un modelo de lenguaje multimodal desarrollado por Google, distribuido originalmente como checkpoint con cuantizacion consciente del entrenamiento (QAT) a 4 bits. Esta ficha describe una conversion especifica publicada por el usuario junmo-k bajo el identificador `gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp`, que adapta el checkpoint oficial de Google al formato MLX de Apple para su ejecucion nativa en hardware Apple Silicon (chips M-series). La conversion preserva los pesos de texto exactamente sobre la reticula q4_0 del QAT original, conserva la torre de vision en bf16 y anade la cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El modelo base es una arquitectura Mixture-of-Experts (MoE) con 26.225 millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token (de ahi la denominacion A4B). Esta orientado a conversacion multimodal imagen-texto y a tareas de agente con llamadas a herramientas. La relevancia de esta conversion concreta reside en que mantiene la calidad del QAT de Google (0,18-0,20 % de RMSE relativo frente a los pesos bf16) en lugar de re-cuantizar de forma ingenua, que degradaria la calidad hasta un 7,0-8,6 % de RMSE, y en que incorpora la cabeza MTP que acelera hasta un 89 % la generacion de llamadas a herramientas en contextos de 16K tokens.

La licencia declarada es Apache-2.0, aunque el modelo base remite a la licencia propia de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El repositorio ocupa 17,8 GB y esta pensado para el motor oMLX y la libreria mlx-vlm, no para despliegues CUDA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision y cabeza MTP |
| Parametros totales | 26.225.647.442 |
| Parametros activos | aproximadamente 4 mil millones (denominacion A4B) |
| Longitud de contexto | no disponible (las pruebas de rendimiento llegan a 30K tokens) |
| Tipos de cuantizacion | 4-bit affine (group size 32) sobre reticula q4_0 QAT; router MoE y torre de vision en bf16; cabeza MTP en bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas en coreano e ingles) |
| Licencia | apache-2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal. La conversion aqui descrita no reentrena el modelo: parte de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un checkpoint que Google entreno con cuantizacion consciente del entrenamiento a 4 bits (q4_0). El proceso de conversion recupera los pesos de texto exactamente de la reticula QAT (`w = code · s`, con `code ∈ [-8, 7]` en bloques de 32 elementos) y los almacena como parametros affine de MLX (`scale = s`, `bias = -8·s`). El router del MoE (`router.proj`) se mantiene en bf16, la torre de vision se conserva sin cuantizar en bf16 y la cabeza MTP se fusiona como `language_model.mtp.*` en `model-mtp.safetensors`, con la configuracion correspondiente en `config.json`.

La innovacion tecnica destacable es la combinacion de tres elementos: fidelidad a la reticula QAT (RMSE relativo de 0,178-0,201 % por clase de tensor frente a bf16, frente al 7,0-8,6 % de una conversion `mlx_lm convert -q` por defecto), conservacion de la vision (que la conversion alineada de mlx-community descarta) y la cabeza MTP para decodificacion especulativa con profundidad adaptativa. Los pesos de texto son identicos byte a byte a los de `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` (revision `745a97a7`), con 1.279 tensores coincidentes y 404 tensores adicionales correspondientes a vision, `embed_vision` y MTP. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct (`-it`).
- Comprension de imagenes: pipeline `image-text-to-text` con torre de vision en bf16 operativa en oMLX y mlx-vlm.
- Razonamiento y generacion de codigo, incluida la emision de llamadas a herramientas (`edit_file`, `read_file`) en flujos de agente.
- Soporte de tool calling y function calling en el contexto de agentes de codigo.
- Decodificacion especulativa mediante cabeza MTP con profundidad adaptativa (aceptacion del 64,7 % en las pruebas).
- Capacidades multilingues: la model card verifica salida en coreano sin fugas de caracteres Han ni kana en 10 prompts abiertos.
- Modo de copia de contenido extenso (funciones, fragmentos de codigo) con aceleracion por MTP.

## Casos de uso

- Agentes de codigo con edicion de ficheros: el modelo emite llamadas `edit_file` y `read_file` sobre fuentes Python; con MTP activado en contextos de 16K alcanza 222,9 tok/s frente a 118,0 sin MTP (+89 %), lo que lo hace adecuado para bucles de agente que copian y modifican codigo.
- Asistente de revision de codigo en local sobre Apple Silicon: la ventana de contexto permite cargar ficheros de hasta 30K tokens como resultado de herramienta y mantener 101,2 tok/s con MTP desactivado, suficiente para iteraciones interactivas en un Mac Studio.
- Analisis de imagenes en flujos de documentacion tecnica: la torre de vision en bf16 permite describir diagramas o capturas y combinarlas con texto en la misma conversacion, verificado con una imagen sintetica servida por `VLMBatchedEngine`.
- Chat conversacional de proposito general: con MTP desactivado mantiene 159,2 tok/s a 128 tokens de contexto y 118,2 tok/s a 16K, adecuado para asistencia en tiempo real en escritorio.
- Procesamiento de documentos largos en ingles y coreano: las pruebas de calidad con NLL sobre corpus de novela en ambos idiomas confirman salida fluida y sin degradacion significativa frente a bf16.
- Prototipado de pipelines multimodales en MLX: al ser compatible con mlx-vlm y oMLX, sirve para validar aplicaciones imagen-texto antes de migrar a despliegues CUDA.
- Generacion de codigo con decodificacion especulativa en produccion local: la cabeza MTP con profundidad adaptativa (2,18 tokens por ciclo de verificacion) reduce la latencia en tareas de copia sin requerir infraestructura adicional.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos publicados son mediciones de fidelidad de cuantizacion y velocidad en un Mac Studio (Apple M5 Ultra, 256 GB) con oMLX v0.8.5, mlx 0.32.5 y mlx-vlm 0.8.1.

Fidelidad de la cuantizacion (RMSE relativo frente a bf16 QAT):

| Clase de tensor | relRMSE (min-max) |
|---|---|
| Expertos MoE (gate/up/down) | 0,178-0,184 % |
| MLP denso (gate/up/down) | 0,178-0,186 % |
| Atencion q/k/v/o | 0,175-0,190 % |
| embed_tokens | 0,201 % |

Calidad del modelo de lenguaje: NLL medio con teacher forcing sobre 48 ventanas de 1.024 tokens (24 en coreano, 24 en ingles) cambia un -0,13 % (IC 95 % bootstrap: -0,77 % a +0,35 %) y la coincidencia top-1 con bf16 es del 82,7 %.

Velocidad de decodificacion (tok/s, mediana de 3, temperatura 1.0, top_p 0.95, top_k 64):

| Celda | MTP off | MTP on | MTP on vs off | OptiQ 4-bit (MTP off) |
|---|---|---|---|---|
| P128 | 159,2 | 119,9 | -24,7 % | 142,8 |
| P4K | 145,4 | 126,1 | -13,3 % | 128,0 |
| P16K | 118,2 | 108,9 | -7,8 % | 105,3 |
| P30K | 102,9 | 94,0 | -8,6 % | 92,8 |
| Gcopy16K | 118,7 | 176,1 | +48,3 % | 105,5 |
| Gtool16K | 118,0 | 222,9 | +89,0 % | 104,6 |
| Gcopy30K | 102,4 | 105,2 | +2,8 % | 92,3 |
| Gtool30K | 101,2 | 101,4 | +0,1 % | 91,5 |

Aceptacion MTP con profundidad adaptativa: 64,7 % (3.549 de 5.482 tokens redactados, 2,18 tokens por ciclo de verificacion en 44 peticiones). En decodificacion greedy (temperatura 0, 128 tokens) con profundidad fija de 3, la salida coincide exactamente con MTP off en 6 de 10 prompts; los otros 4 divergen tras 118-337 caracteres en elecciones de palabras casi empatadas y mantienen fluidez.

## Requisitos de hardware

- VRAM equivalente: 16,9 GB para los shards de backbone y vision, mas 0,84 GB para la cabeza MTP (17,8 GB de repositorio). En Apple Silicon se asigna memoria unificada, no VRAM dedicada.
- Hardware verificado: Mac Studio con Apple M5 Ultra y 256 GB de memoria unificada.
- No esta pensado para GPU CUDA convencionales: el formato es MLX y la libreria declarada es `mlx`; para A100, H100 o RTX 4090 habria que recurrir a otras conversiones del modelo base (por ejemplo, GGUF o las variantes de mlx-community).
- Cabe en equipos Apple Silicon de gama alta con memoria unificada suficiente para los aproximadamente 18 GB de pesos mas el contexto; no se dispone de datos para configuraciones de menor memoria.
- Despliegue: oMLX (v0.8.5 verificado) y mlx-vlm (0.8.1 verificado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Rendimiento: 159,2 tok/s en decodificacion de prosa corta (128 tokens) y 222,9 tok/s en llamadas a herramientas a 16K con MTP; 101,2 tok/s en contexto de 30K sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (junmo-k, MLX VLM + MTP) | 26,2B totales / ~4B activos | no disponible (probado a 30K) | 4-bit QAT + vision bf16 + MTP bf16 | apache-2.0 | Hugging Face, MLX |
| mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned | 26,2B totales / ~4B activos | no disponible | 4-bit QAT alineado, sin vision | Apache-2.0 | Hugging Face, MLX |
| mlx-community/gemma-4-26B-A4B-it-qat-OptiQ-4bit | 26,2B totales / ~4B activos | no disponible | OptiQ 4-bit | no disponible | Hugging Face, MLX |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26,2B totales / ~4B activos | no disponible | QAT q4_0 sin cuantizar | licencia Gemma 4 | Hugging Face |

Frente a la conversion alineada de mlx-community, este repositorio anade vision y MTP con pesos de texto identicos. Frente a OptiQ 4-bit, la decodificacion es un 10,6-13,6 % mas rapida en todas las celdas medidas, la coincidencia top-1 con bf16 es del 82,7 % frente al 79,1 % y la NLL media queda dentro del ruido (-0,16 %, IC 95 %: -0,84 % a +0,30 %).

## Limitaciones y advertencias

- La licencia declarada es Apache-2.0, pero el modelo base remite a la licencia Gemma 4 de Google; es necesario revisar los terminos de uso comercial de dicha licencia antes de desplegar en produccion.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es directamente utilizable en CUDA ni en servidores x86 convencionales.
- MTP penaliza la prosa libre entre un 7,8 % y un 24,7 % segun el contexto; debe activarse por carga de trabajo (agentes de codigo) y desactivarse para chat.
- En contextos de 30K el controlador adaptativo de oMLX aparca el drafter parte de la ejecucion, por lo que la aceleracion MTP practicamente desaparece (+0,1 % a +2,8 %).
- La decodificacion greedy con MTP puede divergir de la salida sin MTP en elecciones de palabras casi empatadas, aunque mantiene fluidez.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Los idiomas soportados no estan documentados formalmente; las pruebas se limitan a coreano e ingles.
- El modelo tiene solo 41 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La torre de vision se ha verificado con una unica imagen sintetica; no hay evaluacion sistematica de calidad visual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junmo-k/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Conversion alineada de referencia: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned
- Conversion OptiQ 4-bit: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-OptiQ-4bit
- Cabeza asistente MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor oMLX: https://github.com/jundot/omlx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
