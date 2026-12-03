# joseveda/Inkling-2-Mini-REAP-E112-MTPLX

## Resumen

Inkling-2-Mini-REAP-E112-MTPLX es un empaquetado listo para ejecutar del modelo multimodal Inkling 2 Mini de Thinking Machines, optimizado específicamente para Apple Silicon mediante la librería MTPLX. El autor, joseveda, parte del checkpoint oficial y aplica una poda de expertos (REAP, Lasby et al. 2025) que elimina 16 de los 128 expertos enrutados de cada capa MoE, conservando 112 y manteniendo 8 activos por token. El resultado es un modelo de 23.379 millones de parámetros totales con torre de visión y cabeza de decodificación especulativa DSpark intactas.

La motivación principal es de índole práctica: el modelo sin podar apenas cabe en un Mac de 24 GB, dejando espacio para unos 25-30k tokens de contexto. Con la poda del 12,5% de expertos, el mismo hardware planifica 94.208 tokens de contexto y ejecuta prompts de 50k tokens, manteniendo una concordancia top-1 del 91,8-95,2% con el modelo original. El pack usa cuantización NVFP4 en expertos enrutados y 4 bits con grupo de 64 en proyecciones de atención, cabeza de vocabulario y embeddings de entrada, lo que reduce la lectura de pesos por token de ~5,5 GB a ~3 GB.

Este repositorio concreto es un artefacto de despliegue para MTPLX en macOS; no es compatible con transformers, vLLM ni SGLang. Para esos entornos existe el repositorio en formato oficial `joseveda/Inkling-2-Mini-REAP-E112`. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión y cabeza MTP DSpark |
| Parámetros totales | 23.379.189.168 |
| Parámetros activos | 8 expertos enrutados por token (de 112 tras poda) |
| Longitud de contexto | 94.208 tokens planificados (50k+ ejecutables en 24 GB) |
| Tipos de cuantización | NVFP4 (expertos enrutados), 4-bit grupo 64 (atención, vocabulario, embeddings), precisión publicada (router, normas), MXFP8 recodificado a NVFP4 en capas 20-23 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack MTPLX, 14,27 GB de pesos) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, un transformer con mezcla de expertos (MoE) que incorpora una torre de visión para entrada de imagen y texto, y una cabeza de decodificación especulativa DSpark (MTP, multi-token prediction). La variante REAP-E112 no entrena desde cero: aplica poda de expertos por saliencia REAP, eliminando 16 de 128 expertos enrutados por capa según su importancia. Los códigos y escalas NVFP4/MXFP8 de cada experto conservado son copias bit-exactas del checkpoint original; solo se recortan las filas y sesgos del router para ajustarlos a los 112 expertos.

El pack MTPLX se genera con la herramienta forge propia de MTPLX, con la comprobación de hash del publicador desactivada, y registra la revisión y los hashes de origen en `mtplx-pack.json`. La recuantización afecta a las capas 20-23 (de MXFP8 a NVFP4) y a las proyecciones de atención, cabeza de vocabulario y embeddings de entrada (4 bits, grupo 64). El router, los controladores de bucle, las normas y las convoluciones mantienen la precisión publicada. La torre de visión y la cabeza DSpark no se modifican. La decodificación especulativa se configura con `--depth 1` (un token borrador DSpark por paso), que resultó ser la opción más rápida en un M4.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 94k tokens planificados).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Decodificación especulativa mediante cabeza DSpark MTP para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo lo permiten.
- Compatibilidad con clientes de agentes (pi, Cline) mediante API compatible con OpenAI servida por MTPLX.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede servir como copiloto o agente de refactorización en un MacBook Air M4 de 24 GB, con 50k+ tokens de contexto para cargar repositorios medianos y mantener conversaciones multi-turno sin salir del dispositivo.
- Análisis de documentos largos con imágenes: al ser image-text-to-text, permite procesar informes, capturas o diagramas junto con texto extenso, aprovechando la ventana de 94k tokens para resumir o extraer información.
- Agente conversacional con cliente compatible con OpenAI: MTPLX expone un endpoint `/v1` que permite conectar clientes como Cline o pi, útil para tareas de edición guiada y automatización de flujos en escritorio.
- Procesamiento por lotes en local con privacidad: al ejecutarse íntegramente en Apple Silicon sin llamadas a la nube, es adecuado para clasificar o resumir datos sensibles que no deben salir del equipo.
- Prototipado de aplicaciones multimodales: investigadores pueden validar pipelines de visión-lenguaje en hardware de consumo antes de escalar a GPUs, usando la misma arquitectura que el modelo oficial.
- Evaluación de técnicas de poda y cuantización: el pack sirve como referencia reproducible para estudiar el impacto de REAP y NVFP4 en concordancia top-1 y KL frente al modelo sin podar, con scripts y metadatos incluidos.
- Servicio de chat con contexto largo en 24 GB: gracias a la reducción de lectura de pesos (~3 GB por token), permite servir conversaciones con prompts de decenas de miles de tokens en un equipo de sobremesa con Apple Silicon.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de fidelidad frente al modelo sin podar, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

| Métrica | Sin podar (MTPLX Bare Speed) | E112 (este) | E96 |
|---|---|---|---|
| Tamaño del checkpoint (este formato) | 19,5 GB | 17,6 GB | 15,6 GB |
| Pesos del pack MTPLX | 16,0 GB | 14,27 GB | 12,55 GB |
| Contexto ejecutable en 24 GB | ~25-30k | 50k+ (94k planificado) | 50k+ (135k planificado) |
| KL vs sin podar (código / prosa) | 0 | 0,032 / 0,022 | 0,092 / 0,058 |
| Concordancia top-1 (código / prosa) | 100% | 91,8% / 95,2% | 86,9% / 92,3% |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~14,27 GB de pesos; en la práctica se recomienda limitar el presupuesto a 19,5 GB en un Mac de 24 GB.
- GPU recomendadas: Apple Silicon (M4 probado en MacBook Air de 24 GB). Para el formato oficial en GPU, se requiere transformers, vLLM o SGLang con el checkpoint `joseveda/Inkling-2-Mini-REAP-E112`.
- Cabe en GPU de consumo: sí, en Apple Silicon de 24 GB o más. Macs de 16 GB no lo soportan. Macs de 32 GB+ pueden ejecutar el modelo sin podar, pero esta variante ofrece más contexto.
- Opciones de despliegue: MTPLX 2.13.2 (recomendado, con `mtplx serve`), oMLX 0.8.4 (prefill más rápido, requiere poda propia con `prune_omlx.py`). No compatible con transformers en este pack.
- Ajustes críticos: `sudo sysctl iogpu.wired_limit_mb=20480`, `--memory-limit 19.5G`, `MTPLX_SYSTEM_MEMORY_ABORT_FLOOR_BYTES=402653184` (opcional), `--depth 1` para decodificación especulativa.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; la model card indica que la receta de 4 bits es más rápida porque lee ~3 GB por token frente a ~5,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Concordancia top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-REAP-E112-MTPLX (este) | 23,38B | 94k planificado | 91,8% / 95,2% | Apache 2.0 | HF, MTPLX |
| Inkling-2-Mini-REAP-E112 (formato oficial) | 23,38B | no disponible | 91,8% / 95,2% | Apache 2.0 | HF, transformers/vLLM/SGLang |
| Inkling 2 Mini sin podar | no disponible | ~25-30k en 24 GB | 100% (referencia) | no disponible | HF (thinkingmachines) |
| Inkling-2-Mini-REAP-E96 | no disponible | 135k planificado | 86,9% / 92,3% | no disponible | HF |

## Limitaciones y advertencias

- La poda introduce divergencia respecto al modelo original: KL de 0,032 en código y 0,022 en prosa, con concordancia top-1 del 91,8% y 95,2% respectivamente. No es equivalente al modelo sin podar.
- Este pack concreto solo funciona con MTPLX en Apple Silicon; no es compatible con transformers, vLLM ni SGLang. Para esos entornos debe usarse el repositorio en formato oficial.
- Requiere ajustes manuales de memoria (`iogpu.wired_limit_mb`, `--memory-limit`, variable de abort-floor) que, si se omiten, reducen drásticamente el contexto disponible o impiden cargar el modelo.
- No puede convivir con otros servidores de modelos en 24 GB; es necesario detener procesos como Ollama antes de arrancar.
- El modo thinking está activado por defecto, lo que incrementa latencia y consumo de tokens en llamadas rápidas si no se desactiva.
- Los clientes deben configurarse con una ventana de contexto igual o inferior a 94.208 tokens; de lo contrario, el servidor rechaza prompts largos.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Thinking Machines y conviene revisar sus términos originales.
- El repositorio tiene 67 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E112-MTPLX
- Hugging Face (formato oficial): https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E112
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio MTPLX: https://github.com/youssofal/mtplx
- Modelo oMLX de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
