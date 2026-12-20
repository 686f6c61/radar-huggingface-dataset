# ergaton/one-for-all

## Resumen

One For All (OFA) es un motor multimodal de tipo "System-One" desarrollado por el usuario ergaton y publicado bajo licencia Apache-2.0. Su rasgo diferencial es que opera con **cero tokens de salida** (`output_tokens = 0`): no emplea decodificación autorregresiva, sino que resuelve tareas de decisión, extracción, clasificación y clustering mediante cabezas especializadas sobre representaciones compartidas en un espacio de embeddings de 768 dimensiones. Cubre texto, imagen, vídeo y audio en un mismo pipeline.

El sistema se compone de tres bundles ONNX: `ofa-core-150m` (texto, basado en `jhu-clsp/ettin-encoder-150m`, 150 M de parámetros, con siete cabezas: `decide`, `extract`, `span_ops`, `align`, `delta`, `cluster` y `graph`), `ofa-vision` (imagen y vídeo, sobre `google/siglip-base-patch16-224` congelado más adaptadores y un pooler temporal) y `ofa-audio` (audio, sobre el encoder de `openai/whisper-tiny`). El repositorio ocupa 0,7 GB y se distribuye en formato ONNX FP16 para ejecución en CPU, navegador (WebGPU/WASM), Node y GPU.

Su relevancia radica en que evita la generación autoregresiva para tareas estructuradas (redacción de PII, detección de prompt injection, NER, alineación semántica, clasificación de imagen y vídeo), lo que reduce la latencia y elimina el riesgo de alucinación de texto libre. Sin embargo, el proyecto presenta señales de madurez temprana: cero descargas y cero likes en el momento de la consulta, y métricas de benchmark con resultados desiguales según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders congelados o entrenados (Ettin-encoder-150m, SigLIP-base-patch16-224, Whisper-tiny encoder) más cabezas System-One y adaptadores multimodales; sin decodificación autorregresiva |
| Parametros totales | No disponible de forma agregada; `ofa-core-150m` declara 150 M en el backbone; `ofa-vision` y `ofa-audio` no declaran totales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 ONNX (único formato documentado) |
| Idiomas soportados | No disponible (los datasets de audio incluyen `en-US`, `en-GB`, `en-AU`; el resto no se especifica) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | ONNX (`onnxruntime`, `onnxruntime-web`, `onnxruntime-node`) |

Tamaños declarados por bundle (FP16 ONNX):

| Bundle | Componentes | Tamano |
|---|---|---|
| `ofa-core-150m` | Backbone | 298,75 MB |
| `ofa-core-150m` | 7 cabezas System-One | 28,10 MB |
| `ofa-vision` | Encoder SigLIP | 180,72 MB |
| `ofa-vision` | `VideoTemporalPooler` | 20,36 MB |
| `ofa-vision` | `MultimodalBridge` | 26,66 MB |
| `ofa-audio` | Encoder Whisper-tiny | 17,60 MB |

## Arquitectura y entrenamiento

OFA no es un modelo generativo: es un conjunto de encoders que proyectan texto, imagen, vídeo y audio a un espacio común de 768 dimensiones, sobre el que actúan cabezas de tarea. `ofa-core-150m` entrena el encoder completo de Ettin más siete cabezas (`decide`, `extract`, `span_ops`, `align`, `delta`, `cluster`, `graph`). `ofa-vision` mantiene congelada la torre SigLIP y entrena un `VisionAdapter`, un `VideoTemporalPooler` para agregación temporal de fotogramas H.265 y un `MultimodalBridge` que alinea vision con el espacio de texto. `ofa-audio` congela el encoder de Whisper-tiny y entrena un `AudioAdapter` alineado contra el mismo `MultimodalBridge` congelado.

El entrenamiento de la etapa 1 se realizó **desde cero**, sin warm-start de checkpoints previos, y con datasets de licencia comercialmente permisiva: `jev-corpus-v3` (Apache-2.0) para `decide`, `nvidia/Nemotron-PII` (CC-BY-4.0) y `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0) para `span_ops`, `deepset/prompt-injections` y `jackhhao/jailbreak-classification` (Apache-2.0) para detección de inyección, `pkavumba/balanced-copa` (CC-BY-4.0) para aristas causales, `nyu-mll/glue` (MNLI) y `google-research-datasets/paws` para NLI y paráfrasis, `rajpurkar/squad_v2` y `DFKI-SLT/few-nerd` para extracción, y `Salesforce/wikitext` para orden temporal. El autor declara explícitamente la ausencia de `CC-BY-NC`, de CoNLL-2003/Reuters, de clips musicales con copyright y de datos privados. Las etapas 2 y 2.1 usan `commoncatalog-cc-by`, `RekaDaily-10k-processed`, `finedet/openimages`, `AudioSet`, `PolyAI/minds14`, `speech-commands-v0.02` y `librispeech_asr`, todas con licencias CC-BY-4.0 o Apache-2.0.

La innovación técnica principal es la eliminación de la decodificación autoregresiva: todas las salidas son etiquetas, spans, scores o particiones producidas por cabezas sobre embeddings, con `output_tokens = 0`. El autor reporta paridad numérica entre PyTorch y ONNX FP16 (`backbone_cosine_sim = 1.0`, `decide_agreement = 1.0`, `decide_max_prob_diff = 0.0`; en visión, `max_abs_diff_all = 7.63e-06`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación y decisión (`decide`) con tres modos declarados: `noul` (sin etiqueta), `choice` (elección entre opciones) y `score` (puntuación calibrada con ECE reportado de 0,062).
- Extracción de spans (`extract`, `span_ops`), incluyendo NER de dominio abierto y redacción de PII (`REDACT_PII`).
- Detección de prompt injection y jailbreak (`STRIP_INJECTION`).
- Alineación semántica y verificación de pares (`align`), detección de paráfrasis y contradicción (`delta`).
- Clustering de entradas (`cluster`) y construcción de grafos de relaciones, incluidas aristas causales y orden temporal (`graph`).
- Comprensión de imagen: clasificación sobre 457 clases activas de OpenImages más 40 clases de actividad en primera persona de RekaDaily, y alineación imagen-caption.
- Comprensión de vídeo: decisión de acción sobre múltiples fotogramas H.265, `delta` entre fotogramas y grafo temporal.
- Comprensión de audio: sonidos ambientales (top 40 de AudioSet), 14 intenciones bancarias habladas de minds14, 35 comandos de voz y verificación discurso-transcripción sobre LibriSpeech.
- Ejecución en CPU, navegador (WebGPU/WASM), Node y GPU mediante ONNX Runtime; integración con MCP vía `ofa-mcp`.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso generativo ni modo de pensamiento.

## Casos de uso

- Redacción de PII en pipelines de datos: usar `span_ops` con el modelo `REDACT_PII` sobre lotes de texto para enmascarar entidades personales antes de almacenar o enviar datos a terceros. La latencia de 19,8 ms en CPU y la ausencia de tokens de salida lo hacen apto para procesamiento en línea.
- Filtrado de seguridad de prompts en gateways de LLM: aplicar `STRIP_INJECTION` (entrenado con `deepset/prompt-injections` y `jackhhao/jailbreak-classification`) como capa previa a un modelo generativo, con la ventaja de que el clasificador no puede ser inducido a generar contenido dañino porque no genera texto.
- Deduplicación y agrupación de documentos: emplear `cluster` (F1 de 0,801 en test no visto) y `align` (F1 de 0,972) para agrupar tickets, noticias o registros duplicados sin necesidad de embeddings externos ni base vectorial adicional.
- Extracción estructurada de entidades en documentos: `extract` con NER de dominio abierto y QA sobre SQuAD v2 para poblar campos de formularios, con la advertencia de que el score de extracción es bajo (0,407) y requiere validación posterior.
- Moderación y clasificación de imágenes en el borde: `ofa-vision` sobre 457 clases de OpenImages ejecutado vía `onnxruntime-web` en el navegador del usuario, sin enviar la imagen al servidor.
- Análisis de vídeo de vigilancia o deporte: `video_delta_acc` de 0,9722 en test permite detectar cambios entre fotogramas y clasificar acciones (`video_decide_choice` de 0,8056) sobre clips H.265.
- Enrutado de llamadas de atención al cliente: `ofa-audio` clasifica 14 intenciones bancarias habladas de minds14 y 35 comandos de voz, útil para triaje previo a un sistema de voz completo.
- Verificación de transcripciones: comparar audio de LibriSpeech con su transcripción mediante `align` para control de calidad de pipelines ASR.

## Benchmarks y rendimiento

Etapa 1, `ofa-core-150m` (macro de 7 cabezas: 0,780 en test / 0,813 en validación):

| Tarea | Metrica | Test no visto | CPU p50 (PyTorch/ONNX) |
|---|---|---|---|
| `align` (n=400) | F1 | 0,972 (P=0,981, R=0,964) | 94,7 ms |
| `span_ops` (n=400) | F1 | 0,936 (P=0,955, R=0,919) | 19,8 ms |
| `decide` (n=5000) | Agreement | 0,915 (noul=0,925, choice=0,895, score=0,941, ECE=0,062) | 19,8 ms |
| `cluster` (n=400) | F1 | 0,801 (P=0,810, R=0,792) | 24,2 ms |
| `delta` (n=400) | F1 | 0,737 (P=0,731, R=0,743) | 59,2 ms |
| `graph` (n=400) | F1 | 0,689 (P=0,819, R=0,595) | 19,9 ms |
| `extract` (n=1300) | Score / Span Acc | 0,407 (span_acc=0,637, est_mae=0,936, p10_90=0,196) | 77,2 ms |
| `/v1/pipe` E2E | Latencia / Tokens | 175,2 ms, `output_tokens = 0` | — |

Etapa 2, `ofa-vision` (macro_score: 0,6662 en test / 0,7353 en validación):

| Metrica | Validacion | Test no visto |
|---|---|---|
| `image_decide_noul` | 0,9300 | 0,8975 |
| `image_decide_choice` (457 OpenImages + 40 RekaDaily + CC-BY) | 0,8125 | 0,7725 |
| `image_cluster_f1` | 0,7774 | 0,7675 |
| `image_align_f1` | 0,2494 | 0,2016 |
| `video_delta_acc` | 1,0000 | 0,9722 |
| `video_decide_choice` | 0,9286 | 0,8056 |
| `video_graph_f1` | 0,4489 | 0,2463 |

Etapa 2.1, `ofa-audio`: macro_score de 0,6521 en test / 0,6639 en validación. El desglose por tarea no está completo en la información disponible.

Paridad FP16 ONNX: en texto, `backbone_cosine_sim = 1.0`, `decide_agreement = 1.0`, `decide_max_prob_diff = 0.0`; en visión, `cosine_sim = 1.0`, `cpu_p50_ms = 155,35`, `onnx_bridge max_abs_diff_all = 7,63e-06`.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,7 GB en FP16 ONNX, de modo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más; en CPU el consumo de memoria no está documentado.
- GPU recomendadas: no hay requisitos específicos documentados. El diseño está orientado a CPU y a ejecución en navegador, por lo que no necesita A100 ni H100; cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: sí, en cualquier modelo actual con 2 GB de VRAM o más.
- Opciones de despliegue: `onnxruntime` (CPU/GPU), `onnxruntime-web` con WebGPU o WASM en navegador, `onnxruntime-node` en Node.js, servidor MCP `ofa-mcp` y endpoint alojado en `https://ofa.ergaton.com`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con la ausencia de decodificación autoregresiva.
- Latencia y throughput: `/v1/pipe` extremo a extremo en 175,2 ms con `output_tokens = 0`; por cabeza, entre 19,8 ms (`decide`, `span_ops`, `graph`) y 94,7 ms (`align`) en CPU. Visión: `cpu_p50_ms = 155,35`. No se publica throughput en peticiones por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. OFA no tiene equivalentes directos claros porque combina encoders multimodales con cabezas de tarea sin generación; los modelos comparables habituales (clasificadores de PII, detectores de prompt injection, encoders de embeddings) cubren solo una fracción de sus capacidades.

| Aspecto | OFA (`ofa-core-150m` + visión + audio) | Encoder de embeddings tipo Ettin-150m | Clasificador de PII dedicado |
|---|---|---|---|
| Parametros | 150 M en backbone de texto; visión y audio sin total declarado | 150 M | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Salida | Etiquetas, spans, scores, clusters, grafos (`output_tokens = 0`) | Embeddings | Etiquetas de span |
| Multimodalidad | Texto, imagen, vídeo, audio | Solo texto | Solo texto |
| Licencia | Apache-2.0 | MIT (modelo base) | Variable |
| Disponibilidad | Repositorio HF propio, 0 descargas | Ampliamente usado | Variable |

## Limitaciones y advertencias

- El rendimiento es muy desigual: `extract` obtiene un score de 0,407 y `image_align_f1` cae a 0,2016 en test no visto; `video_graph_f1` baja de 0,4489 en validación a 0,2463 en test, lo que sugiere sobreajuste en tareas de grafo.
- No hay generación de texto: el modelo no puede redactar respuestas, resúmenes ni código. Cualquier caso de uso que requiera texto libre necesita un LLM adicional.
- La longitud de contexto no está documentada, lo que impide planificar arquitecturas con documentos largos sin pruebas previas.
- Los idiomas soportados no están especificados; los datasets de audio cubren únicamente variantes del inglés (`en-US`, `en-GB`, `en-AU`), por lo que el soporte multilingüe es dudoso.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero los scores calibrados (`ECE=0,062`) y las extracciones pueden ser incorrectos sin aviso; el `est_mae=0,936` en `extract` indica estimaciones numéricas poco fiables.
- Licencia Apache-2.0 permite uso comercial, modificación, autoalojamiento y redistribución, pero los modelos base tienen licencias propias (MIT para Ettin, Apache-2.0 para SigLIP y Whisper-tiny) que conviene verificar en la redistribución.
- El proyecto tiene cero descargas y cero likes en Hugging Face; no hay evidencia de adopción ni de mantenimiento continuado. La fecha de creación del repositorio es 2026-12-20, lo que indica un artefacto muy reciente.
- El endpoint alojado `ofa.ergaton.com` es un servicio de terceros sin garantías de disponibilidad ni de privacidad de los datos enviados; en producción conviene autoalojar.
- No se documenta ningún proceso de evaluación independiente ni auditoría de sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ergaton/one-for-all
- Endpoint alojado: https://ofa.ergaton.com
- Playground interactivo: https://ofa.ergaton.com/demo
- Modelo base de texto: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Modelo base de visión: https://huggingface.co/google/siglip-base-patch16-224
- Modelo base de audio: https://huggingface.co/openai/whisper-tiny
- Dataset PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset de prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset de jailbreak: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset de audio ambiental: https://huggingface.co/datasets/agkphysics/AudioSet
- Dataset de intenciones bancarias: https://huggingface.co/datasets/PolyAI/minds14
