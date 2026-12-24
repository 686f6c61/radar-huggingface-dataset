# ergaton/one-for-all

## Resumen

One For All (OFA) es un motor multimodal unificado desarrollado por el usuario `ergaton`, publicado en Hugging Face bajo el identificador `ergaton/one-for-all` y con repositorio en GitHub. Su propuesta es singular: en lugar de generar texto token a token de forma autoregresiva, opera como un «System-One» con cero tokens de salida (`output_tokens = 0`), es decir, produce decisiones, extracciones y clasificaciones directamente a partir de representaciones vectoriales compartidas de 768 dimensiones.

El modelo combina tres componentes base de licencia permisiva: un encoder de texto ModernBERT (`jhu-clsp/ettin-encoder-150m`, 150M de parámetros), una torre de visión SigLIP congelada (`google/siglip-base-patch16-224`) y el encoder de audio de Whisper tiny (`openai/whisper-tiny`). Sobre ellos se añaden adaptadores entrenados específicamente que permiten procesar texto, imagen, vídeo y audio en un mismo espacio de embeddings.

Su relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutarse en navegador (ONNX Runtime Web + WebGPU/WASM), en Node y en CPU sin dependencias de `transformers`, lo que habilita despliegues ligeros y con baja latencia; por otro, su licencia Apache-2.0 sin restricciones para uso comercial, algo poco habitual en modelos multimodales de esta naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: encoder ModernBERT (texto) + torre SigLIP congelada (visión) + encoder Whisper-tiny (audio), unificados mediante adaptadores y un `MultimodalBridge` en espacio de 768 dimensiones |
| Parametros totales | No disponible de forma agregada; componentes: ~150M (texto base), ~180 MB FP16 SigLIP + ~20 MB pooler + ~27 MB bridge (visión), ~17,6 MB FP16 (audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP16 (tamanos indicados en la model card); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible (los datasets de audio cubren `en-US`, `en-GB`, `en-AU`; el modelo de texto base es entrenado principalmente en inglés) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | ONNX (concordante con `library_name: onnxruntime`) |

## Arquitectura y entrenamiento

OFA no es un modelo generativo convencional sino un motor de clasificación y extracción de «cero tokens de salida». Su núcleo de texto parte de `jhu-clsp/ettin-encoder-150m`, un encoder ModernBERT de 150M de parámetros, y le añade siete cabezales entrenados denominados `decide`, `extract`, `span_ops`, `align`, `delta`, `cluster` y `graph`. La parte visual congela la torre SigLIP `google/siglip-base-patch16-224` y le incorpora un `VisionAdapter`, un `VideoTemporalPooler` para agregación de fotogramas y un `MultimodalBridge` que proyecta al espacio 768-d compartido. Para audio se usa el encoder de `openai/whisper-tiny` con un `AudioAdapter` alineado al mismo bridge congelado. No hay bucle de decodificación autoregresiva: la salida es directamente una decisión, un span, un grafo o una etiqueta.

El entrenamiento se hizo desde cero sin warm-start en la etapa de texto, con datasets exclusivamente de licencia permisiva (Apache-2.0, CC-BY-4.0, CC-BY-SA): `jev-corpus-v3`, `nvidia/Nemotron-PII`, `gretelai/synthetic_pii_finance_multilingual`, `deepset/prompt-injections`, `jackhhao/jailbreak-classification`, `balanced-copa`, `glue/mnli`, `paws`, `squad_v2`, `few-nerd`, `wikitext-103` y generadores sintéticos internos. Para visión y vídeo usa `commoncatalog-cc-by`, `RekaDaily-10k` y `finedet/openimages`. Para audio recurre a `AudioSet` (top 40 clases), `PolyAI/minds14`, `speech-commands-v0.02` y `librispeech_asr`. La model card subraya la ausencia de `CC-BY-NC`, de Reuters/CoNLL-2003, de música con copyright y de datos privados. No se reportan detalles sobre RLHF o DPO, algo coherente con un modelo sin generación autoregresiva.

## Capacidades

- Clasificación y decisión (`decide`) con modos `noul`, `choice` y `score`, orientado a elegir opciones dado un estado descrito en texto.
- Extracción de spans (`span_ops`, `extract`) para PII, entidades y fragmentos de texto fundamentados, incluyendo salida «nullable» en tareas extractivas.
- Redacción de PII (`REDACT_PII`) y detección de prompt injection y jailbreak (`STRIP_INJECTION`), integradas como operaciones de spans.
- Alineación y comparación semántica (`align`, `delta`), orientadas a verificación entre textos o entre texto e imagen.
- Agrupamiento (`cluster`) y construcción de grafos de relaciones (`graph`, p. ej. causales o de orden temporal).
- Procesamiento de imagen: clasificación de objetos (457 clases activas en entrenamiento), actividades en primera persona (40 clases) y verificación imagen-caption.
- Procesamiento de vídeo: clasificación de acciones multi-fotograma, `graph` temporal y `delta` entre fotogramas.
- Procesamiento de audio: eventos acústicos, intenciones de banca hablada (14 clases) y comandos de voz (35 clases).
- Soporte MCP mediante `ofa-mcp`, y despliegue en navegador vía WebGPU/WASM o Node con `onnxruntime-node`.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno en el sentido clásico.

## Casos de uso

- Redacción de PII en pipelines de datos: `span_ops` con `REDACT_PII` puede aplicarse como etapa previa al envío de textos a LLM externos, sustituyendo datos sensibles con latencias de ~20 ms por llamada en CPU.
- Detección de prompt injection en pasarelas de entrada: `STRIP_INJECTION` permite filtrar instrucciones maliciosas antes de pasar el contenido a un modelo generativo, con una capa entrenada específicamente sobre `deepset/prompt-injections` y `jailbreak-classification`.
- Clasificación de tickets o correos con `decide`: dado un estado textual y un conjunto de opciones (p. ej. colas de soporte), el modelo devuelve la etiqueta elegida sin generar tokens, lo que reduce latencia y coste en sistemas de enrutamiento.
- Verificación de coherencia imagen-texto en CMS o marketplaces: los cabezales `align` y `delta` convierten el encoder SigLIP congelado en un verificador de que el pie de foto o la descripción coinciden con la imagen.
- Detección de acciones en vídeo de corta duración (p. ej. vigilancia doméstica o clips de redes sociales): `VideoTemporalPooler` + `decide` producen etiquetas de acción a partir de fotogramas H.265.
- Clasificación de eventos de audio en dispositivos edge: con el encoder de Whisper-tiny, `ofa-audio` puede clasificar sonidos ambientales, comandos de voz o intenciones de banca hablada en despliegues de bajo consumo.
- Extracción de entidades en artículos periodísticos o documentos legales: `extract` con `few-nerd` y `squad_v2` permite marcar entidades abiertas y respuestas fundamentadas sin necesidad de modelo generativo.
- Ejecución en navegador como capa de enrutamiento semántico: `onnxruntime-web` + WebGPU habilita clasificación de consultas del usuario dentro del propio cliente, sin llamadas a servidor y con la privacidad asociada.

## Benchmarks y rendimiento

Métricas declaradas en la model card sobre conjuntos de test no vistos (etapa 1, texto; macro de 7 cabezales 0,780 test / 0,813 validación):

| Tarea | Metrica | Test | p50 en CPU |
|---|---|---|---|
| `align` (n=400) | F1 | 0,972 (P=0,981, R=0,964) | 94,7 ms |
| `span_ops` (n=400) | F1 | 0,936 (P=0,955, R=0,919) | 19,8 ms |
| `decide` (n=5000) | Agreement | 0,915 (noul=0,925, choice=0,895, score=0,941, ECE=0,062) | 19,8 ms |
| `cluster` (n=400) | F1 | 0,801 (P=0,810, R=0,792) | 24,2 ms |
| `delta` (n=400) | F1 | 0,737 (P=0,731, R=0,743) | 59,2 ms |
| `graph` (n=400) | F1 | 0,689 (P=0,819, R=0,595) | 19,9 ms |
| `extract` (n=1300) | Score / Span Acc | El dato queda truncado en la model card | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona paridad entre PyTorch y ONNX en FP16 sin detallar cifras adicionales en el fragmento disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma global. El repo completo ocupa unos 0,7 GB; el bundle de texto ronda los 327 MB en FP16 ONNX, el de visión unos 228 MB y el de audio unos 18 MB.
- GPU recomendadas para servidor: no especificadas. Funciona en cualquier GPU compatible con ONNX Runtime (CUDA, ROCm o DirectML) y en CPU.
- GPU de consumo: cualquiera con soporte ONNX Runtime. El modelo está pensado para CPU de forma explícita: la model card reporta latencias p50 de ~20-95 ms por inferencia en CPU.
- Navegador: funciona con `onnxruntime-web` mediante WebGPU o WASM, sin requisitos específicos de GPU de escritorio.
- Opciones de despliegue: `ofa serve` (servidor propio), ejecución en proceso con `LocalOFA.from_bundles` sin `transformers`, `onnxruntime-node`, servidor MCP (`ofa-mcp`) y demo en `ofa.ergaton.com/demo`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (coherente con la ausencia de generación y la librería ONNX).
- Latencia y throughput: p50 de CPU entre 19,8 ms (`span_ops`, `decide`, `graph`) y 94,7 ms (`align`) según la model card. Sin cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Genera texto | Multimodal | Licencia | Despliegue lite |
|---|---|---|---|---|---|---|---|
| `ergaton/one-for-all` | Encoder + cabezales | ~150M texto + SigLIP base + Whisper-tiny | No disponible | No (0 tokens) | Texto, imagen, vídeo, audio | Apache-2.0 | ONNX CPU / navegador |
| `jhu-clsp/ettin-encoder-150m` | Encoder ModernBERT | 150M | No disponible | No | Solo texto | MIT | ONNX / PyTorch |
| `google/siglip-base-patch16-224` | Encoder visión-lenguaje | ~203M (base) | N/A | No | Imagen + texto | Apache-2.0 | ONNX / PyTorch |
| `openai/whisper-tiny` | Encoder-decoder ASR | 39M | 30 s audio | Sí (transcripción) | Solo audio | MIT | ONNX / PyTorch |

La comparación directa con soluciones multimodales generativas (p. ej. modelos tipo LLaVA) no está disponible porque OFA no compite en generación libre, sino en clasificación y extracción de baja latencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no mantiene conversaciones y no responde preguntas en formato natural. Solo emite etiquetas, spans, decisiones o estructuras.
- La longitud de contexto no está documentada. Se recomienda validar empíricamente antes de usarlo en documentos largos.
- Los idiomas soportados no se detallan; los datasets de audio y los benchmarks indican un foco claro en inglés. El soporte multilingüe en texto no está garantizado por la model card.
- Riesgo de alucinación en el sentido clásico reducido por no ser generativo, pero persiste riesgo de falsos positivos y falsos negativos en clasificación (especialmente en `graph`, F1=0,689, y `delta`, F1=0,737, los cabezales más débiles).
- El modelo está entrenado desde cero con datasets curados, lo que reduce sesgos heredados de checkpoints generalistas, pero los datasets subyacentes (AudioSet, GLUE, etc.) tienen sesgos de dominio conocidos.
- Licencia Apache-2.0: sin restricciones para uso comercial, modificación y redistribución, pero conviene revisar las licencias de los datasets (varias CC-BY-SA) si se redistribuyen derivados.
- Advertencia de producción: el proyecto está recién publicado (creado el 2026-12-20) y sin descargas ni likes todavía. Conviene someterlo a validación propia antes de integrarlo en sistemas críticos.
- El README usa la palabra clave «zero-output-tokens» y «system-one»; no se ha encontrado un paper asociado en la información disponible, por lo que la reproducibilidad de los resultados depende únicamente de las métricas declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ergaton/one-for-all
- GitHub: https://github.com/voidless-03/one-for-all
- Demo interactiva: https://ofa.ergaton.com/demo
- Documentación API (Swagger): https://ofa.ergaton.com/docs
- Modelos base en Hugging Face:
  - https://huggingface.co/jhu-clsp/ettin-encoder-150m
  - https://huggingface.co/google/siglip-base-patch16-224
  - https://huggingface.co/openai/whisper-tiny
