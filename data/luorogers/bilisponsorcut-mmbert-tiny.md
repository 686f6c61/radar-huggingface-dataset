# LuoRogers/bilisponsorcut-mmbert-tiny

## Resumen

BiliSponsorCut mmBERT-tiny (6L) es un modelo de clasificación de tokens (token classification) desarrollado por LuoRogers para detectar segmentos publicitarios puros ("sponsor") en subtítulos y transcripciones ASR de vídeos de Bilibili, excluyendo categorías como autopromoción, acceso exclusivo o llamadas a la interacción. Está pensado como un componente ultraligero y rápido para pipelines de procesado masivo de vídeos, con despliegue previsto en WebGPU, WASM, Android y CPU.

La arquitectura es una destilación de 6 capas de ModernBERT extraídas de `mmBERT-v7-distill` (capas [0, 4, 8, 12, 16, 21], con 3 capas de atención completa y 3 de atención deslizante), con una longitud máxima de 1024 tokens y stride de 128. El vocabulario se ha podado sin pérdida de 256.000 a 97.522 tokens (tokenizador de 4,68 MB), lo que reduce el peso del modelo y permite distribuciones ONNX de 98,35 MB en FP16 y 60,44 MB en INT8.

El modelo se distribuye exclusivamente en formato ONNX (FP16, INT8 y FP32) con soporte declarado para WebGPU, CUDA, CoreML, DirectML, WASM y Android LSPosed. Su relevancia radica en la combinación de tamaño reducido (repo de 0,7 GB), velocidad declarada 3,2 veces superior a la variante de 22 capas `mmBERT-small` (31 ms por vídeo en lotes sobre RTX 3060) y métricas de detección publicadas sobre 1.446 vídeos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT destilado, 6 capas (3 de atención completa y 3 de atención deslizante) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (stride 128) |
| Tipos de cuantización | FP32, FP16 (eager nativo), INT8 dinámico selectivo (25 nodos sensibles excluidos) |
| Idiomas soportados | zh, en, ja |
| Licencia | mitnc-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX (`model.fp32.onnx`, `model.fp16.onnx`, `model.int8.onnx`) |
| Tarea | Token classification (detección de segmentos sponsor) |
| Vocabulario | 97.522 tokens (BPE podado desde 256.000) |
| Tokens especiales | `cls=2`, `sep=1`, `pad=0` (según `bsc_config.json`) |
| Tamaño de artefactos | FP16: 98,35 MB; INT8: 60,44 MB; FP32: 196,6 MB; tokenizer: 4,68 MB |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es una destilación de conocimiento de 6 capas extraídas de `mmBERT-v7-distill`, seleccionando las capas [0, 4, 8, 12, 16, 21]. Mantiene 3 capas de atención completa y 3 de atención deslizante, con una ventana máxima de 1024 tokens y stride de 128 para el procesado de secuencias largas. El vocabulario se ha podado de forma sin pérdida de 256.000 a 97.522 tokens, generando un `tokenizer.json` de 4,68 MB.

La versión principal (`main` / `tiny-v7-pruned`) se entrenó con destilación de dos profesores y una configuración de pesos e hiperparámetros indicada como `0.85/0.40/18s` (sin más detalle en la información disponible). Existe una segunda revisión, `tiny-v8-pruned`, destilada con tres profesores (`bge-m3 + mmBERT + RoBERTa`) y configuración `0.85/0.50/18s`. Todas las métricas se midieron en FP16 eager nativo sobre RTX 3060, con una diferencia máxima entre FP32 y FP16 de 0,0075 a 0,0090, y con los parámetros de histéresis ajustados exclusivamente sobre el conjunto de validación y evaluados a ciegas sobre test.

## Capacidades

- Detección de segmentos publicitarios puros ("sponsor") en subtítulos y transcripciones ASR de Bilibili.
- Clasificación a nivel de token con etiquetado de secuencias mediante histéresis configurable.
- Exclusión explícita de categorías `selfpromo`, `exclusive_access` e `interaction`.
- Procesado multilingüe en chino, inglés y japonés.
- Inferencia en entornos web y móviles mediante ONNX Runtime: WebGPU, WASM, Android (LSPosed), CoreML y DirectML.
- Configuración automática mediante manifiesto `bsc_config.json` con hashes SHA-256 e identificadores de tokens especiales.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión.

## Casos de uso

- Procesado masivo de subtítulos y transcripciones de Bilibili: el modelo clasifica tokens con una ventana de 1024 tokens y stride de 128, procesando lotes completos con rendimiento declarado de 31 ms por vídeo en RTX 3060, adecuado para pipelines de miles de vídeos.
- Integración en reproductores web con WebGPU/WASM: los artefactos ONNX de 98,35 MB (FP16) y 60,44 MB (INT8) permiten ejecutar la detección directamente en navegador para marcar o saltar segmentos publicitarios.
- Aplicaciones Android de visualización de vídeo: la versión INT8 de 60,44 MB y el soporte de ONNX Runtime para Android LSPosed permiten detectar publicidad en dispositivo, sin servidor.
- Moderación y curaduría de contenido: uso de la salida token-classification para identificar y etiquetar segmentos sponsor en corpus de vídeo de forma automática antes de indexación.
- Sistemas de resumen o transcripción curada: eliminación de fragmentos publicitarios en transcripciones antes de alimentar modelos de resumen o búsqueda semántica.
- Investigación sobre destilación de modelos multilingües: el modelo sirve como referencia reproducible (revisiones `tiny-v7-pruned` y `tiny-v8-pruned`) con métricas VAL/TEST publicadas para comparar estrategias de destilación de 2 frente a 3 profesores.

## Benchmarks y rendimiento

Métricas declaradas en la model card, medidas en FP16 eager sobre RTX 3060, con histéresis ajustada en VAL y evaluación ciega en TEST:

| Revisión | VAL (1.001 vídeos) | TEST @VAL (445 vídeos) | ALL (1.446 vídeos / 1.205 segs) | Falsos positivos en negativos limpios (ALL) |
|---|---:|---:|---:|---:|
| `main` / `tiny-v7-pruned` | 0,9559 | 0,9087 | 0,9470 | 5 / 269 |
| `tiny-v8-pruned` | 0,9523 | 0,9107 | 0,9444 (mejor 0,9458) | 6 / 269 (mejor 4 / 269) |

| Métrica | Valor |
|---|---|
| Velocidad frente a `mmBERT-small` (22 capas) | 3,2 veces más rápido |
| Tiempo por vídeo (RTX 3060, lotes) | 31 ms (44,8 s para 1.446 vídeos) |
| Diferencia máxima FP32 frente a FP16 | 0,0075 a 0,0090 |

No se han publicado resultados de benchmarks estandarizados como MMLU, HumanEval o GSM8K en la información disponible; las métricas publicadas son específicas de la tarea de detección de segmentos sponsor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de artefactos, la inferencia ONNX cabría en GPU con varios GB (FP16: 98,35 MB; INT8: 60,44 MB), aunque la model card no especifica el pico de memoria.
- GPU de referencia en las pruebas: RTX 3060 (medición de velocidad y precisión).
- Compatibilidad declarada con CUDA, WebGPU, DirectML, CoreML, WASM y Android LSPosed; el modelo está diseñado para ejecutarse en CPU, navegador y dispositivos móviles.
- Backends recomendados según fichero: FP16 para WebGPU/CUDA/CoreML/DirectML; INT8 para Android LSPosed/CPU/WASM; FP32 para benchmark y verificación.
- Opciones de despliegue: ONNX Runtime (único formato de pesos publicado); no se distribuyen pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp u Ollama no son aplicables sin conversión.
- Latencia/throughput: 31 ms por vídeo en lotes sobre RTX 3060 para 1.446 vídeos; no se reportan cifras para CPU, móvil o navegador.

## Comparativa con modelos similares

| Modelo | Parametros/capas | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| BiliSponsorCut mmBERT-tiny (6L) | 6 capas, ModernBERT destilado (parámetros totales no disponibles) | 1024 tokens, stride 128 | VAL 0,9559; TEST 0,9087; ALL 0,9470 | mitnc-1.0 | ONNX |
| BiliSponsorCut mmBERT-small (22L) | 22 capas, ModernBERT destilado (parámetros totales no disponibles) | no disponible | Referencia de velocidad: el tiny es 3,2 veces más rápido | mitnc-1.0 (repo hermano) | ONNX |
| mmBERT-v7-distill | Profesor de destilación (capas 0, 4, 8, 12, 16, 21 usadas) | no disponible | no disponible | no disponible | no disponible |

Los únicos comparables identificados son de la misma familia (BiliSponsorCut y mmBERT-distill); no se dispone de datos de parámetros totales ni de benchmarks estandarizados para compararlos con otros detectores de patrocinios de la literatura.

## Limitaciones y advertencias

- El modelo detecta únicamente segmentos "sponsor" puros; otras categorías (`selfpromo`, `exclusive_access`, `interaction`) quedan excluidas por diseño y pueden generar falsos negativos si se espera una clasificación más amplia.
- Entrenado específicamente para subtítulos y transcripciones ASR de Bilibili; su comportamiento en otros dominios de texto o plataformas no está verificado.
- Losuros de las métricas dependen de la configuración de histéresis, ajustada en VAL y no reoptimizada en TEST; hay una variación entre revisiones (0,9470 en v7 frente a 0,9444 en v8 sobre ALL).
- Uso obligatorio de la configuración de tokens especiales (`cls=2`, `sep=1`, `pad=0`) desde `bsc_config.json`; un mapeo incorrecto degrada la salida.
- Licencia `mitnc-1.0` (etiquetada como "other" en Hugging Face); deben revisarse los términos antes de uso comercial.
- No se publican datos de sesgos, robustez frente a ASR ruidoso ni tasas de error por idioma.
- No apto para tareas de generación, preguntas y respuestas ni razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-tiny
- Repositorio GitHub: https://github.com/LuoRogers/BiliSponsorCut
- Repositorio hermano (22L): https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-small
- Descarga directa, rama `main`: https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-tiny/resolve/main
- Revisión fijada `tiny-v7-pruned`: https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-tiny/resolve/tiny-v7-pruned
- Revisión fijada `tiny-v8-pruned`: https://huggingface.co/LuoRogers/bilisponsorcut-mmbert-tiny/resolve/tiny-v8-pruned
