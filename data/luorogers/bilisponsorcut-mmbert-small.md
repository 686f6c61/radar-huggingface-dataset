# LuoRogers/bilisponsorcut-mmbert-small

## Resumen

BiliSponsorCut-mmBERT-small (`mmbert-small-v5-pruned`) es un modelo compacto de clasificación de tokens (token classification) orientado a la detección de segmentos publicitarios integrados (`sponsor`) en subtítulos de vídeos de Bilibili. Lo desarrolla el autor LuoRogers como componente local-first de su extensión de navegador BiliSponsorCut (Chrome MV3), con despliegue pensado para WebGPU/WASM en navegador y para Android on-device.

El modelo parte de la arquitectura ModernBERT de `jhu-clsp/mmBERT-small` (aproximadamente 140M de parámetros en su variante v4, según la model card) y se ha especializado mediante destilación de conocimiento con dos profesores (`roberta-large-v4` de 330M y `mmbert-small-v4` de 140M con contexto de 1024) sobre un conjunto de 35.594 ejemplos de entrenamiento, 1.001 de validación aislados por creador (UP-`mid`) y 445 de test congelado.

Su relevancia práctica reside en la combinación de tres decisiones de ingeniería: limpieza estricta de datos para detectar solo `sponsor` (excluyendo `selfpromo`, `exclusive_access` e `interaction`), poda sin pérdida del vocabulario BPE (de 256.000 a 97.522 tokens, reduciendo `tokenizer.json` 7,3×) y exportaciones ONNX listas para producción (FP16 nativo `eager` de 152,6 MiB e INT8 selectivo de 114,5 MiB). El paquete completo para WebGPU ocupa 157,1 MiB y el de WASM/móvil 119,0 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | No disponible de forma explícita para este checkpoint; el profesor `mmbert-small-v4` citado tiene 140M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ventana de inferencia: `window_size=1024`, `window_overlap=128`) |
| Tipos de cuantizacion | FP32 (referencia), FP16 nativo `eager`, INT8 dinámico selectivo (excluye 57 nodos `Wo`/`head`) |
| Idiomas soportados | zh, en, ja |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.fp16.onnx`, `model.int8.onnx`, `model.fp32.onnx`) + `tokenizer.json` (BPE podado, 97.522 tokens) |

Datos adicionales del paquete:

| Fichero | Variante | Runtime recomendado | Tamano |
|---|---|---|---:|
| `onnx/model.fp16.onnx` | FP16 `eager` nativo | WebGPU (`shader-f16`) / CUDA | 152,6 MiB |
| `onnx/model.int8.onnx` | INT8 selectivo | WASM / Android / CPU | 114,5 MiB |
| `onnx/model.fp32.onnx` | FP32 de referencia | Depuración / verificación | 304,9 MiB |
| `tokenizer.json` | BPE podado (97.522) | Compartido | 4,46 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de la familia `mmBERT-small` adaptado a clasificación de tokens con dos clases (sponsor / no sponsor). La salida es `logits` de forma `[batch, seq, 2]`, sobre los que se aplica softmax numéricamente estable para obtener `P(sponsor)` por token. La inferencia se realiza por ventanas de 1024 tokens con solapamiento de 128, con un prefijo de título (`"标题:" + title`, máximo 64 tokens) delimitado por `<bos>` (id 2) y `<eos>` (id 1), y separación entre cues de subtítulo mediante `<eos>` (id 1). El emparejamiento de ventanas solapadas usa `bidirectional_max_margin` (se conserva la ventana en la que el cue está más lejos de ambos bordes).

El entrenamiento combina destilación de dos profesores: `roberta-large-v4` (especialista en chino, 330M, peso 0,60, `max_len=512`) y `mmbert-small-v4` (multilingüe, 140M, contexto 1024, peso 0,40). La función de pérdida es `0,35 × HardCE + 0,65 × SoftBCE(T=1.5)`. Los datos se depuraron para retener únicamente la categoría `sponsor`, filtrando subtítulos con kana japonés mal traducidos y resolviendo segmentos disputados mediante verificación con LLM (DeepSeek y GLM). La validación y el test congelado aplican aislamiento estricto por `mid` de creador (UP) para evitar fuga de datos.

La poda de vocabulario BPE reduce el vocabulario de 256.000 a 97.522 tokens (−61,9 %), conservando tokens especiales (`pad=0`, `eos=1`, `bos=2`), fallbacks de byte, caracteres CJK/kana/ASCII, todos los tokens observados en 10,7M de líneas de subtítulo y el cierre completo de merges BPE (580.604 → 204.908 merges). Según la model card, la poda no produce pérdida de métricas en el test congelado. La exportación FP16 nativa `eager` elimina 522 nodos SDPA redundantes y alcanza 16,77 vídeos/s (59,6 ms/vídeo) en una RTX 3060. La cuantización INT8 excluye 57 nodos sensibles `Wo`/`head` para evitar el colapso de valores atípicos en GeGLU.

## Capacidades

- Detección de segmentos publicitarios integrados (`sponsor`) en subtítulos de vídeos de Bilibili, a nivel de cue de subtítulo.
- Clasificación de tokens binaria con probabilidad calibrada por token (`P(sponsor)`), agregada por cue y cosida entre ventanas solapadas.
- Procesamiento multilingüe de subtítulos en chino, inglés y japonés.
- Segmentación temporal mediante post-procesado configurable: umbral de probabilidad, fusión de cues contiguos (`merge_gap`) y descarte de tramos cortos (`min_duration`).
- Ejecución local-first en navegador (WebGPU con `shader-f16` o WASM) y en Android on-device, sin dependencia de servidor.
- Integración con ASR local opcional (`SenseVoiceSmall`) en la extensión complementaria BiliSponsorCut.
- No soporta tool calling, function calling, agentes, visión, audio nativo ni modo de razonamiento explícito.

## Casos de uso

- Extensión de navegador para saltar anuncios en Bilibili: el modelo clasifica cada cue de subtítulo y el post-procesado genera tramos `[inicio, fin]` que la extensión Chrome MV3 usa para omitir automáticamente el segmento publicitario durante la reproducción.
- Despliegue en Android on-device: con la variante INT8 (114,5 MiB) y runtime ONNX en CPU/NNAPI, se puede ejecutar la detección en el propio dispositivo sin enviar subtítulos a la nube, útil para aplicaciones de terceros o clientes móviles de Bilibili.
- Moderación y analítica de contenido para creadores: procesar el catálogo de subtítulos de un canal para identificar en qué vídeos y en qué marcas temporales aparecen lecturas publicitarias, con umbral estricto (`0.93`) para minimizar falsos positivos.
- Indexación y búsqueda de patrocinios: generar metadatos de marcas y tramos publicitarios sobre un corpus de subtítulos para construir un índice consultable (por ejemplo, qué creadores promocionan una marca concreta).
- Investigación sobre detección de publicidad en vídeo: el modelo sirve como línea base reproducible (test congelado de 445 vídeos con aislamiento por UP) para comparar enfoques de destilación, poda de vocabulario o cuantización.
- Pipeline de curación de datasets: usar el modelo como filtro previo para etiquetar automáticamente subtítulos candidatos a `sponsor` antes de la revisión humana, reduciendo el coste de anotación en corpus multilingües zh/en/ja.
- Integración en reproductores web propios: al exportarse a ONNX con ventanas fijas (`[256, 512, 768, 1024]`) y evitar recompilación de shaders, encaja en reproductores web que ya usan WebGPU para otras tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test congelado de 445 vídeos no vistos (212 positivos / 233 limpios, 230 tramos `sponsor`), con `onnxruntime-gpu`, `batch_size=16` y GPU RTX 3060. La información disponible se corta antes de la tabla de resultados por variante, por lo que solo se dispone de las métricas de los presets de post-procesado:

| Preset | `threshold` | `merge_gap` | `min_dur` | sF1 | sP | sR | Nota |
|---|---:|---:|---:|---:|---:|---:|---|
| Balanced (por defecto) | 0,75 | 8,0 s | 8,0 s | 0,8943 | 90,62 % | 88,26 % | Mejor resultado global |
| Standard | 0,85 | 8,0 s | 8,0 s | No disponible | No disponible | No disponible | Equilibrio precisión/recall |
| Strict | 0,93 | 8,0 s | 8,0 s | No disponible | 92,38 % | No disponible | 0,074 % de cortes en vídeos no publicitarios |

Rendimiento de inferencia declarado: 16,77 vídeos/s (59,6 ms/vídeo) con la variante FP16 `eager` en RTX 3060.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): el modelo es un clasificador de tokens de dominio específico, no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,15 GB para FP16 (152,6 MiB de pesos) y 0,11 GB para INT8 (114,5 MiB), más activaciones y buffers de ventana (secuencia máxima 1024, `batch_size` típico 16).
- GPU recomendadas: RTX 3060 es la referencia medida por el autor (16,77 vídeos/s en FP16); cualquier GPU con soporte CUDA y al menos 2 GB de VRAM es suficiente. Para WebGPU se requiere soporte de `shader-f16` en el navegador.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en iGPU con WebGPU.
- Opciones de despliegue: `onnxruntime` (CPU, CUDA, WebGPU), `onnxruntime-web` con WASM o WebGPU, Android on-device con runtime ONNX, y la extensión Chrome MV3 BiliSponsorCut. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput: 59,6 ms por vídeo (16,77 vídeos/s) en RTX 3060 con FP16 y `batch_size=16`. No se proporcionan cifras para INT8 en CPU/WASM ni para móvil.
- Contrato de inferencia: ventanas de 1024 con solapamiento de 128; en WebGPU se recomienda rellenar a buckets fijos `[256, 512, 768, 1024]` para evitar recompilación de shaders.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros detectores de publicidad en subtítulos. Como referencia estructural, se compara con el modelo base y con los profesores citados en la model card:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiliSponsorCut-mmBERT-small (este) | No disponible (base de 140M) | 1024 | Deteccion de `sponsor` en subtitulos zh/en/ja | No disponible | ONNX FP16/INT8/FP32 en Hugging Face |
| `jhu-clsp/mmBERT-small` (base) | ~140M (segun model card) | No disponible | Encoder multilingue general | No disponible | Hugging Face |
| `roberta-large-v4` (profesor 1) | 330M | 512 | Especialista en chino, destilacion | No disponible | Uso interno del autor |
| `mmbert-small-v4` (profesor 2) | 140M | 1024 | Multilingue, destilacion | No disponible | Uso interno del autor |

No se han encontrado en la información disponible alternativas públicas directamente comparables (detectores de patrocinio en subtítulos de Bilibili).

## Limitaciones y advertencias

- Alcance restringido: detecta únicamente `sponsor` (lecturas publicitarias integradas). Excluye explícitamente `selfpromo` (CTA de like/suscripción/autopromoción), `exclusive_access` e `interaction`; no debe usarse como detector genérico de publicidad o promoción.
- Dominio específico: entrenado sobre subtítulos de Bilibili en zh/en/ja; el rendimiento fuera de esa plataforma, formato de subtítulos o idiomas no está validado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es un riesgo relevante antes de integrarlo en producto.
- Contrato de inferencia frágil: requiere usar `<bos>=2` (no el `cls_token_id=1` de `config.json`), insertar `<eos>=1` entre cues, aplicar ventanas de 1024 con solapamiento 128 y el cosido `bidirectional_max_margin`; desviarse de este contrato degrada las métricas.
- Dependencia del post-procesado: las métricas reportadas (sF1 0,8943 en Balanced) incluyen umbral, `merge_gap` y `min_duration`; sin ellos el modelo solo produce probabilidades por token.
- Riesgo de falsos positivos y negativos: el preset Strict reduce los cortes en vídeos no publicitarios al 0,074 %, pero el recall correspondiente no se ha publicado; el preset Balanced tiene una precisión del 90,62 % y un recall del 88,26 %, lo que implica errores residuales en ambos sentidos.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de clasificar erróneamente menciones comerciales orgánicas o patrocinios no verbalizados en el subtítulo (solo se analiza texto de subtítulos, no audio ni vídeo).
- Dependencia de la calidad del subtítulo: subtítulos mal traducidos o con errores de ASR pueden degradar la detección; la model card menciona el filtrado de subtítulos con kana japonés mal traducidos durante el entrenamiento.
- Cuantización INT8: excluye 57 nodos `Wo`/`head` para evitar el colapso de valores atípicos en GeGLU; modificar el proceso de cuantización puede degradar la precisión.
- Datos incompletos: no se publican parámetros exactos del checkpoint final, licencia, métricas por variante ONNX ni resultados en CPU/WASM/móvil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-small
- Extensión complementaria (repositorio GitHub): https://github.com/LuoRogers/BiliSponsorCut
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
