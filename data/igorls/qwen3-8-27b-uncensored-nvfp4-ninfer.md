# igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-NInfer es un artefacto de inferencia empaquetado en formato propietario `.ninfer` (version 3) por el desarrollador igorls, a partir de los pesos del modelo abliterado Qwen3.8-27B-Uncensored-NVFP4 publicado por OrcaRouter, con el complemento de decodificacion especulativa DFlash2 de Inco AI incluido. No es un modelo entrenado desde cero ni un ajuste fino nuevo: es una conversion y reempaquetado de pesos mixtos NVFP4/FP8 con embeddings de tokens y cabeza de salida completas en BF16, orientado exclusivamente al motor NInfer (fork de igorls) sobre GPUs Blackwell.

El modelo subyacente es un transformer multimodal de 27.000 millones de parametros derivado de la familia Qwen3.8, con capacidades de imagen-texto-a-texto, modo de razonamiento y soporte de decodificacion especulativa mediante dos backends alternativos (MTP con cabeza de propuesta optimizada y DFlash2). El empaquetado incluye el modelo objetivo, los componentes de vision y MTP, la cabeza de propuesta optimizada, el companion DFlash2 y los seis recursos de tokenizer, plantilla y medios, de modo que no hace falta descargar checkpoints separados ni empalmar componentes.

Su relevancia es acotada pero concreta: demuestra un flujo de cuantizacion NVFP4 nativa para hardware Blackwell (sm_120a) con un unico fichero de 26,27 GB, validado en una RTX PRO 6000 Workstation Edition de 96 GB bajo Windows. La contrapartida es fuerte: el formato `.ninfer` no lo cargan Transformers, vLLM, Ollama ni llama.cpp, por lo que su utilidad practica queda restringida a quien adopte el fork NInfer en su revision exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.8), con componentes de vision y MTP; decodificacion especulativa opcional (MTP o DFlash2) |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo del autor; el maximo no esta cualificado para esta release |
| Tipos de cuantizacion | Pesos mixtos NVFP4/FP8; embeddings de tokens y cabeza de salida en BF16; KV cache en FP8 (`--kv-dtype fp8`) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario, magic `NINFER\x00\x03`); no compatible con safetensors, GGUF ni otros formatos estandar |

Otros datos del artefacto: fichero `qwen3_8_27b_orcarouter_nvfp4.ninfer`, 26.268.683.012 bytes (26,27 GB / 24,46 GiB), SHA-256 `50f2e407a2a6ee6b049a41de2724119cb4bbcb189ba14445babdd2ff5d56a384`, identidad de motor `qwen3.8-27b-orcarouter/nvfp4`, target CUDA `sm_120a`, tamano del repositorio 52,5 GB.

## Arquitectura y entrenamiento

La arquitectura de base es un transformer multimodal de la familia Qwen3.8, con torre de vision para entrada de imagen y video y un modulo MTP (multi-token prediction) para decodificacion especulativa. El autor no documenta la composicion del dataset de preentrenamiento ni el numero de tokens, y no se realizo ningun ajuste fino adicional durante esta conversion: el trabajo de abliteracion (eliminacion de rechazos) y la produccion de los pesos mixtos NVFP4/FP8 corresponde a OrcaRouter. La conversion a `.ninfer` v3 se hizo con la receta `qwen3_8_27b_orcarouter_nvfp4`, explicitamente distinta del script de actualizacion `upgrade_ninfer_v2_to_v3.py`, y preserva embeddings de tokens y cabeza de salida completas en BF16.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y el runtime. El fichero integra en un solo contenedor el modelo objetivo, vision, MTP, una cabeza de propuesta optimizada, el companion DFlash2 y todos los recursos auxiliares. Sobre esa base, NInfer ofrece dos vias de decodificacion especulativa: MTP con 5 tokens de borrador (`--spec mtp --draft-tokens 5 --lm-head-draft`) y DFlash2 con 7 tokens de borrador, bien con cabeza optimizada (`--lm-head-draft`) o con cabeza de propuesta completa en BF16. El modelo objetivo verifica cada token propuesto, y el autor advierte que distintas anchuras de verificacion seleccionan rutas de kernel en coma flotante diferentes, por lo que no se garantiza una salida identica byte a byte respecto a la decodificacion ordinaria.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento configurable mediante `reasoning_effort` (el ejemplo de la model card usa `"none"` para desactivarlo).
- Entrada multimodal imagen-texto-a-texto: requiere compilar NInfer con `NINFER_BUILD_MEDIA=ON`, aportar FFmpeg y libcurl con sus DLLs, y arrancar con `--vision`. Tambien se menciona entrada de video en la descripcion de esa ruta de compilacion.
- Decodificacion especulativa con dos backends intercambiables (MTP y DFlash2), con cabeza de propuesta optimizada o completa.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos de idioma.
- Comportamiento abliterated: los rechazos por politica del modelo original han sido eliminados por OrcaRouter.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Servicio de chat autocontenido en workstation Windows con GPU Blackwell: el artefacto arranca con `ninfer-serve` y expone una API compatible con OpenAI en `127.0.0.1:8010`, lo que permite integrarlo en aplicaciones existentes sin adaptar el cliente mas alla del nombre de modelo.
- Analisis de imagenes en local: con la build de medios y `--vision`, el modelo acepta entrada imagen-texto y responde en texto, util para inspeccion de capturas, diagramas o documentacion escaneada sin salir del equipo.
- Evaluacion de decodificacion especulativa: el mismo artefacto permite comparar decodificacion ordinaria, MTP con 5 tokens de borrador y DFlash2 con 7, midiendo tasas de aceptacion por carga de trabajo sobre un unico fichero.
- Generacion de codigo y explicaciones tecnicas: el ejemplo de la model card consulta la interaccion entre `asyncio.Queue.task_done()` y `join()`, un caso representativo de asistencia a desarrolladores con contexto de 32.768 tokens.
- Procesamiento por lotes con concurrencia moderada: la configuracion de referencia fija `--max-concurrency 4`, `--prefill-chunk 2048` y `--kv-capacity auto`, adecuada para servir varias peticiones simultaneas en una sola GPU de 96 GB.
- Investigacion sobre alineacion y rechazo: al ser un derivado abliterated, sirve para estudiar como la eliminacion de rechazos afecta a las respuestas en dominios sensibles, siempre con las salvaguardas externas que exige su naturaleza.
- Despliegue de referencia en hardware Blackwell: util como banco de pruebas de cuantizacion NVFP4 nativa y de KV cache en FP8 sobre `sm_120a`, con reserva de escritorio configurable (`--desktop-reserve-gib 3`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta validacion funcional del artefacto (magic `NINFER\x00\x03` verificable con `python -m tools.artifact.inspect`, carga de pesos correcta en la estacion cualificada) y advierte que la tasa de aceptacion de la decodificacion especulativa no es una metrica de calidad de respuesta.

## Requisitos de hardware

- VRAM: el fichero ocupa 26,27 GB en disco, pero el autor advierte explicitamente que el tamano en disco no es el consumo total de VRAM; las funciones activadas, los CUDA graphs, la concurrencia y las caches de contexto requieren memoria adicional.
- GPU cualificada: RTX PRO 6000 Blackwell Workstation Edition con 96 GB, bajo Windows. No se han cualificado GPUs mas pequenas ni operacion a contexto maximo.
- Target CUDA: `sm_120a` (arquitectura Blackwell). No se documenta soporte para generaciones anteriores.
- Toolchain: Visual Studio 2026 y CUDA 13.3, en shell de desarrollador x64.
- Despliegue: exclusivamente mediante el fork NInfer de igorls, revision `6ad46d87fbeef4573e8ff7fcd59a534e5666fb0a`, con los binarios `ninfer-serve` y `ninfer-supervisor`. No hay soporte para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Ajuste de memoria: `--kv-capacity auto` dimensiona el pool a partir de la VRAM libre tras la reserva de escritorio; `--clamp-concurrency-to-pool` limita la concurrencia al pool disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4-NInfer (este) | 27B (aprox.) | 32.768 en configuracion de referencia; maximo no cualificado | `.ninfer` v3, solo fork NInfer | Apache 2.0 | Hugging Face, 78 descargas, 1 like |
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 | 27B (aprox.) | no disponible | Pesos NVFP4/FP8 de origen (checkpoint fuente) | no disponible en la informacion proporcionada | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 27B (aprox.) | no disponible | Companion de decodificacion especulativa | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparado (MMLU, HumanEval, GSM8K u otros) para ninguno de los tres, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Formato cerrado: el `.ninfer` no lo cargan Transformers, vLLM, Ollama ni llama.cpp; solo el fork NInfer en la revision indicada. Cualquier otro stack requiere reconvertir desde los pesos fuente.
- Version estricta: las builds actuales de workstation esperan NInfer v3; las subidas anteriores del repositorio eran v2. Hay que verificar el SHA-256 antes de servir.
- Cualificacion muy estrecha: solo se ha validado en una RTX PRO 6000 Blackwell de 96 GB con Windows. GPUs mas pequenas y contexto maximo no estan cualificados.
- Modelo abliterated: la eliminacion de rechazos implica ausencia de salvaguardas internas de contenido. En produccion exige filtros y moderacion externos, y evaluacion legal segun el caso de uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un derivado cuantizado y abliterated, no hay garantia de que el comportamiento coincida con el modelo Qwen3.8 original.
- Cobertura idiomatica limitada a ingles y chino; el castellano no figura entre los idiomas declarados.
- Decodificacion especulativa no determinista respecto a la decodificacion ordinaria: distintas anchuras de verificacion usan rutas de kernel distintas, y la aceptacion de DFlash2 depende de la carga de trabajo al haber sido entrenado para el Qwen3.8-27B canonico, no para este derivado.
- La licencia Apache 2.0 del artefacto no resuelve por si sola las obligaciones que pudieran derivarse de los pesos fuente de OrcaRouter, cuya licencia no consta en la informacion disponible.
- El autor no documento el dataset de entrenamiento ni el procedimiento de abliteration; la trazabilidad del comportamiento del modelo es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Modelo base (pesos NVFP4 abliterated): https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
- Companion de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Fork del motor NInfer: https://github.com/igorls/ninfer
- Fichero de sumas SHA-256: https://huggingface.co/igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer/blob/main/SHA256SUMS
- Manifiesto del artefacto: https://huggingface.co/igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer/blob/main/artifact-manifest.json
- Informe de conversion: https://huggingface.co/igorls/Qwen3.8-27B-Uncensored-NVFP4-NInfer/blob/main/qwen3_8_27b_orcarouter_nvfp4.ninfer.conversion.json
