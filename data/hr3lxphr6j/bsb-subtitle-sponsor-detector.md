# hr3lxphr6j/BSB-Subtitle-Sponsor-Detector

## Resumen

BSB Subtitle Sponsor Detector es un modelo de clasificación de tokens (token classification) especializado en detectar segmentos patrocinados embebidos en subtítulos de vídeos de Bilibili. Lo desarrolla hr3lxphr6j como un fine-tuning de jhu-clsp/mmBERT-base, un encoder bidireccional ModernBERT de 0,31 mil millones de parámetros, y se distribuye exclusivamente en formato ONNX para inferencia en navegador mediante transformers.js y WebGPU.

El problema que resuelve es concreto: identificar de forma automática los tramos de un vídeo en los que el creador inserta publicidad o menciones patrocinadas, a partir únicamente del texto de los subtítulos. Esto permite al consumidor final (la extensión BilibiliSponsorBlock) saltar esos fragmentos sin depender de anotaciones manuales de la comunidad, y hacerlo en el propio dispositivo sin enviar transcripciones a un servidor.

Es relevante por su enfoque de despliegue: en lugar de ser un modelo de chat generalista, es un componente de producción empaquetado en cuatro variantes ONNX (desde 232 MB en q4f16 hasta 1,23 GB en fp32) con contrato de postprocesado incluido (ventana deslizante de 1024 tokens, solapamiento de 128, umbral recomendado de 0,90). Su ventana de contexto efectiva de 1024 tokens por ventana, con stitching bidireccional, está pensada para secuencias largas de subtítulos concatenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder transformer), fine-tuning para token classification |
| Parametros totales | 0,31 mil millones (modelo base mmBERT-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens por ventana, con solapamiento de 128 y stitching bidireccional; contexto efectivo extensible por ventanas |
| Tipos de cuantizacion | q4f16 (híbrida 4-bit embeddings + 8-bit backbone + fp16 head), fp16, int8 dinámica, fp32 |
| Idiomas soportados | zh, en (entrenado principalmente sobre subtítulos en chino de Bilibili) |
| Licencia | MIT (pesos); datos de etiquetas bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX exclusivamente (model_q4f16.onnx, model_fp16.onnx, model_int8.onnx, model.onnx); sin safetensors PyTorch |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT de 0,31B parámetros con atención bidireccional, y se ajusta como clasificador de tokens con dos etiquetas (`non_sponsor` y `sponsor`). La innovación de ingeniería no está en la arquitectura sino en el pipeline de inferencia: los subtítulos se concatenan con saltos de línea, se procesan en ventanas de 1024 tokens con 128 de solapamiento, y las probabilidades por token se cosen con la política `bidirectional_max_margin`. Después se promedian por cue (unidad de subtítulo), se aplica un umbral de 0,90 (o 0,95 para reducir falsos positivos en vídeos limpios) y se fusionan huecos de hasta 2 segundos, descartando tramos de menos de 5 segundos.

Los datos de entrenamiento provienen de las bases de segmentos de BilibiliSponsorBlock y SponsorBlock, con subtítulos obtenidos de Bilibili (pistas oficiales/AI `bili_cc` y transcripciones `whisper-base`). El texto de los subtítulos no se redistribuye. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si hubo una fase de RLHF/DPO; al tratarse de un encoder de clasificación, lo habitual es entrenamiento supervisado con cross-entropy, pero este dato no se confirma en la model card.

## Capacidades

- Clasificación binaria a nivel de token de segmentos patrocinados en subtítulos (etiquetas `sponsor` / `non_sponsor`).
- Procesamiento de secuencias largas mediante ventana deslizante de 1024 tokens con solapamiento y stitching bidireccional.
- Inferencia en navegador con WebGPU (transformers.js) y en WASM/CPU con ONNX Runtime.
- Soporte bilingüe chino-inglés, con entrenamiento centrado en chino de Bilibili.
- Integración como componente on-device en una extensión Chromium MV3 (offscreen worker) sin backend.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito: es un clasificador, no un modelo generativo.

## Casos de uso

- **Saltar patrocinios en el reproductor de Bilibili**: la extensión BilibiliSponsorBlock consume las predicciones por cue y genera marcas de tiempo para saltar automáticamente los tramos publicitarios, sin depender de la base de datos colaborativa.
- **Detección on-device sin privacidad comprometida**: al ejecutarse en WebGPU/WASM dentro del navegador, las transcripciones no salen del dispositivo; adecuado para usuarios que no quieren subir contenido a servicios externos.
- **Análisis de corpus de subtítulos a escala**: procesar lotes de transcripciones con ONNX Runtime en servidor para etiquetar segmentos patrocinados en estudios de contenido o investigación sobre publicidad nativa.
- **Prellenado de la base de datos comunitaria**: usar las predicciones como sugerencia para revisores humanos de SponsorBlock, reduciendo el trabajo de anotación manual con un F1 de cue de 0,9365.
- **Filtrado de datasets de entrenamiento**: limpiar corpus de subtítulos eliminando tramos publicitarios antes de usarlos para entrenar otros modelos de ASR o NLP.
- **Prototipado rápido de clasificadores de texto en navegador**: sirve como ejemplo de referencia de un pipeline ONNX + transformers.js con cuantización híbrida y postprocesado por ventanas, reutilizable para otras tareas de token classification.

## Benchmarks y rendimiento

Evaluación sobre 1.363 vídeos con umbral 0,90:

| Metrica | Valor |
|---|---|
| Cue F1 | 0,9365 |
| Cue Precision | 0,9743 |
| Cue Recall | 0,9015 |
| Span F1 (IoU >= 0,50) | 0,8073 |
| Span F1 (IoU >= 0,50), `bili_cc` | 0,8607 |
| Span F1 (IoU >= 0,50), `whisper` | 0,6555 |
| Span F1 (IoU >= 0,75) | 0,7142 |
| Span F1 (IoU >= 0,75), `bili_cc` | 0,8019 |
| Boundary MAE | 2,882 s |
| Falsos positivos en vídeos limpios | 1,27 % (4/314); 0,96 % con umbral 0,95 |
| Latencia WebGPU (RTX 5070 Ti, q4f16) | 43,9 ms p50 / 45,9 ms p95 por ventana de 1024 tokens |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: aproximadamente 232 MB en q4f16, 368 MB en int8, 616 MB en fp16 y 1,23 GB en fp32, más overhead del runtime.
- **GPU recomendadas**: cualquier GPU con soporte WebGPU (probado en RTX 5070 Ti); en servidor, GPU consumer tipo RTX 3060/4060 en adelante son suficientes por el reducido tamaño.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU consumer moderna e incluso en iGPU con WebGPU; también funciona en CPU vía WASM.
- **Opciones de despliegue**: transformers.js (`@huggingface/transformers`) con `device: 'webgpu'` o WASM, y ONNX Runtime en servidor. No es cargable con `transformers` + `torch` `from_pretrained` porque no hay pesos PyTorch.
- **Latencia y throughput**: 43,9 ms p50 por ventana de 1024 tokens en WebGPU (RTX 5070 Ti, q4f16); el throughput exacto en servidor no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| BSB Subtitle Sponsor Detector | 0,31B | 1024 tokens/ventana | Detección de patrocinios en subtítulos | MIT (pesos) | ONNX |
| jhu-clsp/mmBERT-base | 0,31B | no disponible | Encoder multilingüe base | MIT | safetensors |
| Classifiers NER genéricos (p. ej. BERT-base) | ~0,11B | 512 tokens | NER general | variable | safetensors/ONNX |

No se dispone de comparaciones directas con otros detectores de patrocinios en la información proporcionada. Frente a un BERT-base NER genérico, este modelo ofrece el doble de parámetros, ventana de 1024 tokens y un postprocesado específico para stitching de subtítulos, pero está limitado al dominio de Bilibili.

## Limitaciones y advertencias

- Entrenado sobre subtítulos en chino de Bilibili; la precisión cae notablemente con transcripciones Whisper (Span F1@0,5 de 0,6555 frente a 0,8607 en `bili_cc`).
- Hereda el ruido y la definición de "patrocinio" de las anotaciones colaborativas de SponsorBlock.
- No es una herramienta de moderación ni de cumplimiento legal; no debe usarse para emitir juicios sobre creadores individuales.
- Licencia de pesos MIT, pero las etiquetas de entrenamiento son CC BY-NC-SA 4.0 (no comercial, compartir igual, atribución); para uso comercial es necesario obtener permiso de los proyectos upstream.
- El texto de los subtítulos no se redistribuye y sigue siendo propiedad de sus subidores.
- Riesgo de alucinación bajo en un clasificador, pero puede producir falsos positivos (1,27 % en vídeos limpios) y errores de frontera (MAE de 2,882 s).
- Solo se distribuyen pesos ONNX; no hay safetensors, lo que limita su uso con el ecosistema PyTorch estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hr3lxphr6j/BSB-Subtitle-Sponsor-Detector
- Código, entrenamiento y evaluación: https://github.com/hr3lxphr6j/BSB-Subtitle-Sponsor-Detector
- Dataset de etiquetas: https://huggingface.co/datasets/hr3lxphr6j/BSB-Subtitle-Sponsor-Detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Extensión consumidora: https://github.com/hr3lxphr6j/BilibiliSponsorBlock
- Informes de métricas: https://github.com/hr3lxphr6j/BSB-Subtitle-Sponsor-Detector/tree/main/docs
