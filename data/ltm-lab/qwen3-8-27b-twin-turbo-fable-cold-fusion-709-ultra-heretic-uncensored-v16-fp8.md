# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab, derivado del checkpoint de DavidAU Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored. Se trata de una conversión a la arquitectura que el autor denomina "V16 episodic memory" (`Qwen3_5V16ForConditionalGeneration`), que añade un mecanismo de memoria episódica persistente sobre las capas de atención completa del modelo base de 64 capas, manteniendo el vision tower y la cabeza MTP originales.

El modelo conserva los pesos de la familia Qwen3.8 con 27.781.427.952 parámetros reales en safetensors, cuantizados en FP8 (E4M3 con una escala inversa BF16 por bloque de 128×128), lo que reduce el repo a 30,9 GB incluyendo el fichero de pesos MTP. La propuesta técnica diferencial es que las claves y valores de las capas de atención completa se almacenan como "eventos" con posiciones de token y factores de estado recurrente, de modo que un prompt nuevo puede recuperar span KV de observaciones anteriores mediante votación de queries, incluso tras reinicios del servidor o correcciones posteriores.

Su relevancia actual reside en la combinación de contexto largo declarado (262.144 tokens en la configuración de SGLang), memoria episódica direccionable por ID, soporte de decodificación especulativa EAGLE y un pipeline de despliegue documentado con SGLang en Docker. La licencia es Apache 2.0 y el autor lo etiqueta como "uncensored" y "heretic", lo que condiciona su uso responsable en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con capas de atención completa y capas recurrentes; variante V16 episodic memory (`Qwen3_5V16ForConditionalGeneration`), vision tower y cabeza MTP |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuración de servicio SGLang) |
| Tipos de cuantización | FP8 (E4M3 con escala inversa BF16 por bloque 128×128); embeddings, output head y vision tower en precisión original; edición BF16 disponible por separado |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 30,9 GB, incluye `model-mtp-restored.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de DavidAU de 64 capas "TWIN TURBO" y se convierte a la arquitectura V16, que registra en `config.json` la configuración `qwen_dense_v16_memory_config` junto con dos ficheros de código remoto (`configuration_qwen_dense_v16.py` y `modeling_qwen_dense_v16.py`). Dieciséis capas de atención completa alimentan las claves y valores que se almacenan como eventos episódicos; el resto de capas mantienen comportamiento recurrente con factores de estado que también pueden reinstaurarse al recuperar un evento. Los pesos principales se cuantizan en FP8 E4M3 con una escala inversa BF16 por bloque de 128×128, mientras que embeddings, cabeza de salida y vision tower conservan su precisión original. El tokenizador y el processor provienen del checkpoint fuente.

El mecanismo de memoria funciona en inferencia: las queries del prompt nuevo votan por eventos anteriores, el lector carga los span KV seleccionados en la atención y puede reinstaurar el estado recurrente de los eventos recuperados directamente. Además, el llamante puede direccionar un evento por su ID almacenado. Cuando el servicio SGLang está inactivo, el modelo congelado reproduce nuevas observaciones y verifica ejemplos antiguos potencialmente confundibles, registrando los pasajes que sustentan una relación o corrección; la corrección se aplica al campo afectado y la versión previa permanece disponible. El entrenamiento se describe como multi-stage tuning con "GAIN Training" y "Cold Fusion", sobre los datasets DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets y DavidAU/THE-DECKARD-Datasets, aunque la model card no detalla número de tokens ni composición exacta del corpus.

## Capacidades

- Generación de texto conversacional multi-turno en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Procesamiento image-text-to-text: el vision tower original se conserva, por lo que acepta entradas de imagen junto a texto.
- Memoria episódica persistente: almacena eventos con posiciones de token y factores de estado recurrente, recuperables por votación de queries o por ID, con supervivencia a reinicios del servidor mediante volumen Docker.
- Corrección versionada: las correcciones sobre observaciones previas se registran manteniendo la versión anterior accesible.
- Tool calling y function calling: el servicio SGLang se configura con `--tool-call-parser qwen3_coder`.
- Razonamiento con parser dedicado: `--reasoning-parser qwen3-thinking`, compatible con etiquetas think.
- Decodificación especulativa EAGLE con 3 pasos especulativos, top-k 1 y 4 tokens draft.
- Soporte de atención lineal con backend Triton y replays SSM (`--enable-linear-replayssm-spec`).
- Modo "sleep" en reposo para consolidación y verificación de observaciones.

## Casos de uso

- Asistentes con memoria de usuario a largo plazo: el modelo puede recordar códigos, preferencias o datos concretos entre sesiones (el ejemplo de la model card recupera un código de taquilla tras una llamada previa) gracias al almacén de eventos persistente en volumen Docker, sin reentrenar pesos.
- Atención al cliente multi-turno: con 262.144 tokens de contexto y recuperación episódica, puede gestionar historiales largos de conversación y recuperar interacciones previas del mismo cliente identificando el evento fuente aunque el texto sea idéntico a otro.
- Sistemas de agentes con estado: la dirección por ID de evento y la reinstauración de estado recurrente permiten construir agentes que retoman tareas tras reinicios del servicio, manteniendo el hilo de razonamiento y las observaciones intermedias.
- Análisis documental multimodal: al conservar el vision tower, puede procesar imágenes junto a texto en flujos de extracción y respuesta sobre documentos escaneados o capturas.
- Generación de código asistida: el parser `qwen3_coder` y el soporte de tool calling permiten integrarlo en pipelines de CI/CD o IDE para autocompletado y llamadas a herramientas externas.
- Investigación sobre memoria en LLM: la arquitectura V16 con eventos KV direccionables y consolidación en reposo es un banco de pruebas para estudiar recuperación episódica, corrección versionada y olvido selectivo en modelos densos de 27B.
- Despliegue de inferencia FP8 en una sola GPU: el perfil documentado con SGLang, cuantización FP8 y decodificación especulativa EAGLE está pensado para servir el modelo con un solo acelerador y 8 peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos; únicamente describe la configuración de servicio y el funcionamiento de la memoria episódica.

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 30,9 GB, por lo que la inferencia requiere al menos ~31 GB solo para pesos, más espacio para KV cache FP8, estado recurrente y overhead de SGLang; con `--mem-fraction-static 0.78` y contexto de 262.144 tokens se recomienda una GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para el perfil documentado de contexto completo; GPUs de 48 GB pueden servir con contexto reducido y menor concurrencia.
- Cabe en consumer GPU: no de forma holgada en el perfil documentado; una RTX 4090 de 24 GB no admite los pesos FP8 completos sin offloading o cuantización adicional a 4 bits, que no está descrita en la información disponible.
- Opciones de despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v16:nightly-dev-cu13-20260924-ffac53d7-v16`, con backend de atención FlashInfer, backend de atención lineal Triton, `mamba-ssm-dtype float32`, caché KV `fp8_e4m3`, `--max-running-requests 8` y `--max-prefill-tokens 32768`. La librería transformers es compatible con `trust_remote_code` y los ficheros de código remoto incluidos; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona "earlier measurements" del perfil TWIN TURBO pero no reproduce cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria episódica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTM-Lab Qwen3.8-27B-TWIN-TURBO-...-v16-FP8 | 27,78 B (denso) | 262.144 tokens | Sí, eventos KV direccionables y consolidación en reposo | Apache 2.0 | Hugging Face, 79 descargas |
| LTM-Lab Qwen3.8-27B-TWIN-TURBO-...-v16 (BF16) | 27,78 B (denso) | No disponible | Sí, misma arquitectura V16 | Apache 2.0 | Hugging Face (edición BF16 separada) |
| LTM-Lab Qwen3.8-27B-TWIN-TURBO-...-v15-FP8 | 27,78 B (denso) | No disponible | No (checkpoint fuente previo a V16) | Apache 2.0 | Hugging Face (checkpoint fijado por hash) |
| DavidAU Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored | 27,78 B (denso) | No disponible | No | No disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El etiquetado "uncensored" y "heretic" indica que el ajuste ha reducido deliberadamente los filtros de seguridad del modelo base; no es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual, y el mecanismo de memoria episódica puede recuperar eventos irrelevantes si la votación de queries falla.
- La memoria episódica requiere un volumen Docker persistente por usuario; mezclar historiales en un mismo store puede filtrar información entre usuarios, como advierte la propia model card.
- El contexto de 262.144 tokens solo es alcanzable con hardware de 80 GB y la configuración SGLang documentada; en GPUs menores hay que reducirlo y el rendimiento de recuperación episódica en contextos largos no está medido.
- Dependencia de código remoto (`trust_remote_code`) y de una imagen Docker concreta de SGLang; la reproducibilidad futura depende de que esos artefactos sigan disponibles.
- El intervalo de consolidación en reposo se controla con `SGLANG_V16_SLEEP_AFTER`, pero no se documentan garantías de consistencia ante caídas durante la escritura de eventos.
- Aunque la licencia es Apache 2.0, los datasets de ajuste (DavidAU/Polar-STRICT-Datasets, F451-STRICT-Datasets, THE-DECKARD-Datasets) no detallan su procedencia ni sus condiciones, lo que conviene revisar antes de un uso comercial.
- El modelo tiene 79 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8
- Edición BF16: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16
- Checkpoint fuente fijado (v15-FP8): https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-FP8/tree/22e08211bbc55c5371319f34a494946ef0114649
- Modelo base original: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Imagen SGLang V16 en Docker Hub: https://hub.docker.com/r/lovewin10/sglang-v16
- Dataset de ajuste: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset de ajuste: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Dataset de ajuste: https://huggingface.co/datasets/DavidAU/THE-DECKARD-Datasets
