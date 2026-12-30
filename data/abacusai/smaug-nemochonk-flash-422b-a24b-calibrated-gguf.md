# abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF

## Resumen

Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF es una version cuantizada en GGUF del modelo Mixtral NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por Abacus.AI para su uso con llama.cpp. El modelo mantiene la arquitectura MoE del checkpoint original (422.234.747.987 parametros totales, con expertos enrutados en formato 4-bit MXFP4) y anade un fichero de calibracion DIAL (Dynamic Inference-Time Activation Levels, 1,4 MB) que modifica el comportamiento del modelo sin reentrenar pesos.

La innovacion principal es la reduccion de alucinaciones factologicas: segun la model card del autor, la tasa de alucinacion cae del 49,2% al 7,7% en AA-Omniscience (indice de omnisciencia de 6,5 a 20,8), a costa de declinar mas preguntas (del 31,2% al 67,3%). Los expertos enrutados, aproximadamente el 96% del modelo, permanecen identicos bit a bit al checkpoint original; solo cambian 40 de los 77.432 tensores.

Su relevancia radica en combinar un modelo MoE de gran escala con una modificacion ligera en tiempo de inferencia para mitigar alucinaciones, y en distribuir una build lista para llama.cpp con soporte de imagenes mediante el proyector multimodal incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según modelo base Mistral NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 422.234.747.987 |
| Parametros activos | 24B (indicado en el nombre del modelo: A24B) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia indicada en la model card) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados a 4 bits; resto de tensores grandes en Q8_0); proyector mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (6 particiones MXFP4, 233,3 GB; proyector mmproj F16, 3,39 GB) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revision `5941d164b2d55751022d52304750b9878eafac29`), un transformer con arquitectura de mezcla de expertos (MoE) de 422.234.747.987 parametros totales y 24B activos segun el nombre del modelo. La build enchufa la cuantizacion MXFP4: los expertos enrutados conservan los codigos de 4 bits de los expertos originales de Mistral y los demas tensores grandes se cuantizan a Q8_0. Incluye un proyector multimodal `mmproj-Smaug-NemoChonk-Flash-422B-A24B-calibrated-F16.gguf` de 3,39 GB para entrada de imagen.

Sobre esa base, Abacus.AI aplica un DIAL (Dynamic Inference-Time Activation Levels), un fichero de 1,4 MB con niveles de activacion que altera el comportamiento del modelo sin fine-tune, adaptador ni system prompt. Segun la model card, frente al checkpoint base cambian 40 de 77.432 tensores y los 75.776 tensores de expertos enrutados son identicos byte a byte; frente al GGUF base de ggml-org, los tipos y formas de tensor son los mismos. No se proporcionan datos sobre conjunto de entrenamiento, numero de tokens, RLHF/DPO ni detalles del preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y resolucion de problemas matematicos: la model card reporta 198 de 200 en GSM8K con el checkpoint base frente a 199 de 200 con el DIAL.
- Comprension de entrada de imagen mediante el proyector multimodal F16 (se verifico en llama-server con una peticion de imagen).
- Soporte de tool calling / function calling (verificado en llama-server con una peticion de tool call).
- Modo de razonamiento con "reasoning effort max" (usado para medir los resultados de AA-Omniscience).
- Mitigacion de alucinaciones: el DIAL hace que el modelo decline responder cuando no esta seguro, reduciendo respuestas erroneas del 30,8% al 5,7% de las preguntas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto puede sostener conversaciones multi-turno extensas con historial largo, y el DIAL reduce respuestas inventadas sobre politicas o datos que no conoce, declinando en su lugar.
- Asistentes de conocimiento factual: para entornos donde una respuesta erronea tiene alto coste, el perfil calibrado (5,7% de respuestas erroneas frente al 30,8% base) permite desplegar el modelo con menor riesgo de alucinacion.
- Generacion de codigo asistida con herramientas: el soporte de tool calling en llama.cpp permite integrarlo en pipelines de CI/CD o agentes que invocan APIs y ejecutan funciones.
- Analisis de documentos con imagenes: el proyector mmproj F16 habilita tareas de vision como extraccion de informacion de capturas, diagramas o documentos escaneados.
- Razonamiento matematico y tutorizacion: su rendimiento en GSM8K (199/200 con el DIAL) lo hace adecuado para resolver problemas aritmeticos paso a paso en entornos educativos.
- Agentes multi-paso con razonamiento extendido: el modo de razonamiento max permite descomponer tareas complejas antes de responder, util en flujos de automatizacion.
- Despliegue local en infraestructura propia con llama.cpp: al distribuirse como GGUF en 6 particiones y funcionar en llama-server, se puede servir en clústeres con GPU de 80 GB sin depender de frameworks adicionales.

## Benchmarks y rendimiento

| Metrica | Checkpoint base | Con DIAL (strength 0,75) |
|---|---|---|
| AA-Omniscience – tasa de alucinacion | 49,2% | 7,7% |
| AA-Omniscience – indice de omnisciencia | 6,5 | 20,8 |
| AA-Omniscience – respuestas erroneas | 30,8% | 5,7% |
| AA-Omniscience – preguntas no intentadas | 31,2% | 67,3% |
| AA-Omniscience – respuestas correctas | 37,3% | 26,5% |
| GSM8K | 198/200 | 199/200 |

Nota de la model card: las cifras de AA-Omniscience son una evaluacion propia sobre 300 preguntas publicas, ejecutada sobre el checkpoint BF16 con el DIAL a strength 0,75, reasoning effort max y el grader oficial; no se midieron sobre los ficheros GGUF y no constituyen una entrada oficial en el leaderboard.

## Requisitos de hardware

- VRAM estimada: 224,1 GiB para MXFP4 con un slot y contexto de 32.768 tokens, con todas las capas en cuatro GPU de 80 GB y sin proyector (segun la model card).
- GPU recomendadas: cuatro GPU de 80 GB (A100 80GB, H100 80GB) para el contexto de referencia de 32K.
- GPU consumer: no cabe en GPU consumer (el tamano de pesos es de 233,3 GB en 6 particiones mas 3,39 GB de proyector).
- Despliegue: llama.cpp b13448 o superior; ejemplo de arranque: `llama-server -hf abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF:MXFP4 --jinja -c 32768 --temp 1.0 --min-p 0.005`; para imagenes, anadir `--mmproj mmproj-Smaug-NemoChonk-Flash-422B-A24B-calibrated-F16.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF | 422B totales / 24B activos | 32.768 tokens (config. referencia) | AA-Omniscience alucinacion 7,7%; GSM8K 199/200 | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF MXFP4 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | AA-Omniscience alucinacion 49,2%; GSM8K 198/200 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF | 422B totales / 24B activos | no disponible | no disponible | licencia del modelo base | Hugging Face, GGUF |

## Limitaciones y advertencias

- La reduccion de alucinaciones se consigue declinando responder cuando el modelo no esta seguro: las preguntas no intentadas suben del 31,2% al 67,3% y las respuestas correctas bajan del 37,3% al 26,5%. Es un sesgo hacia la abstención que puede degradar la utilidad en tareas abiertas.
- Riesgo de alucinacion residual: aun con el DIAL, la tasa reportada es del 7,7% en AA-Omniscience; en otros dominios el comportamiento puede diferir.
- Los resultados de benchmarks se midieron sobre el checkpoint BF16, no sobre los GGUF cuantizados MXFP4; la alucinacion y el indice de omnisciencia de los ficheros publicados no se han medido directamente.
- Requiere llama.cpp b13448 o superior; versiones anteriores no cargan el modelo.
- Licencia `mistral-5-ecosystem-open-weight-license`: el modelo es una version modificada del checkpoint de Mistral y conserva la licencia del base, incluida la seccion 2 sobre ofrecer el modelo como servicio. No esta avalado por Mistral; consultar `LICENSE.md` y `NOTICE` antes de uso comercial.
- Idiomas soportados: no disponibles.
- Contexto y rendimiento: solo se documenta la configuracion de referencia de 32.768 tokens; latencia y throughput no disponibles.
- Descargas registradas: 0; el modelo se ha publicado el mismo dia de la fecha de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- DIAL de calibracion: https://huggingface.co/abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibration-dial
- GGUF base de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Licencia: LICENSE.md (en el repositorio)
- Abacus.AI: https://abacus.ai
