# 1of2/Muse-Glimmer-1.5-30B-INT4-slip

## Resumen

Muse Glimmer 1.5 30B INT4-slip es un paquete unificado en formato `.slip` v2 (SLIP-T346 v1) pensado para ejecutar en Apple Silicon (Metal y Neural Engine) el modelo multimodal Muse Glimmer 1.5 30B de Meta, del que deriva como finetune/cuantización. Incluye, en un mismo paquete, el checkpoint BF16 original cuantizado con atención en BF16 nativo, el codificador visual ViT-G/14 y un asistente especulativo DFlash2 en BF16. El pipeline declarado es `image-text-to-text`, por lo que cubre generación de texto a partir de imagen y texto.

El modelo resuelve un problema muy concreto: ejecutar localmente un modelo multimodal de 30B parámetros, con decodificación especulativa, en Macs de 24 a 48 GiB de RAM unificada, algo que la versión BF16 completa no permite. El autor publica tres cuantizaciones (q3, q4, q6) con distintos presupuestos de memoria y tamaños en disco de 14,37 GiB, 17,94 GiB y 23,16 GiB, respectivamente. La licencia es Apache 2.0.

Es relevante ahora porque el ejemplo usa un formato propio (Slipstream) con verificación SHA-256, pesos empaquetados y inferencia optimizada para Metal/ANE, alternativa a GGUF/llama.cpp en el ecosistema macOS. No obstante, el repositorio tiene 0 descargas y 0 likes, y no se han publicado resultados de evaluación ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador visual ViT-G/14; asistente especulativo DFlash2; empaquetado SLIP-T346 v1 |
| Parametros totales | 30B (según nombre del modelo; el número exacto de parámetros no se detalla en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `t346-q3` (14,37 GiB en disco), `t346-q4` (17,94 GiB), `t346-q6` (23,16 GiB); bpw variables según componente (ver notas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.slip` v2 (Slipstream, Apple Silicon); no safetensors ni GGUF |

Notas de cuantización declaradas:

| Cuant | Disco | Memoria GPU fija | Experts enroutados | PLE en streaming | Sidecars | RAM recomendada |
|---|---:|---:|---:|---:|---|---:|
| `t346-q3` | 14,37 GiB | 11,97 GiB | 0,00 GiB | 0,00 GiB | ninguno | >= 24 GiB |
| `t346-q4` | 17,94 GiB | 15,28 GiB | 0,00 GiB | 0,00 GiB | ninguno | >= 32 GiB |
| `t346-q6` | 23,16 GiB | 19,88 GiB | 0,00 GiB | 0,00 GiB | ninguno | >= 48 GiB |

## Arquitectura y entrenamiento

El paquete se construye a partir del checkpoint completo en BF16 de Muse Glimmer 1.5 30B de Meta, al que se añade el codificador visual ViT-G/14 y el asistente especulativo DFlash2 en BF16. Las cuantizaciones conservan las proyecciones K/V de atención en BF16 nativo y aplican cuantización ponderada por importancia (importance-weighted tiles). En concreto: `t346-q3` usa 5,5 bpw en la cabeza LM, 4,5 bpw en atención y embeddings, y 3,25 bpw en FFN con permutación SwiGLU; `t346-q4` emplea embeddings y cabeza LM puros T6, 5,5 bpw en atención, 4,25 bpw en FFN SwiGLU permutado, y mantiene visión y DFlash2 en BF16; `t346-q6` usa atención, embeddings y cabeza LM puros T6 con 6,0 bpw en FFN SwiGLU permutado.

La decodificación especulativa se apoya en el asistente DFlash2 incluido en el paquete. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla si el backbone emplea atención lineal o alguna variante híbrida. El paquete se instala y verifica mediante `manifest.json`, que fija tamaño exacto en bytes, SHA-256, `content_id` y sidecars por cada cuantización.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline `image-text-to-text`): descripción de imágenes, preguntas y respuestas visuales y transcripción de contenido visual.
- Comprensión multimodal mediante el codificador ViT-G/14 incluido en el paquete.
- Generación de texto de propósito general (inferida del modelo base, sin benchmarks publicados que lo constaten).
- Decodificación especulativa integrada con el asistente DFlash2, orientada a reducir la latencia de generación en Apple Silicon.
- Ejecución optimizada para Apple Silicon con backend Metal y uso declarado de ANE.
- Soporte de cuantizaciones con distintos presupuestos de memoria (q3, q4, q6) y verificación de integridad por SHA-256.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Preguntas y respuestas visuales locales en Mac: usar `t346-q4` en un Mac de 32-36 GiB para responder sobre imágenes sin enviar datos a la nube, aprovechando que el codificador ViT-G/14 y el asistente DFlash2 se conservan en BF16.
- Descripción automática de imágenes en flujos de trabajo personales: etiquetar carpetas de fotos o capturas con `t346-q3` en Macs de 24 GiB, límite mínimo declarado por el autor.
- Prototipado de aplicaciones multimodales: integrar el paquete con `slipstream >= 0.2.0` para entornos de desarrollo en macOS con backend Metal, sin depender de GPUs NVIDIA.
- Evaluación de cuantizaciones en producción macOS: comparar `t346-q3`, `t346-q4` y `t346-q6` en el mismo hardware para medir el compromiso entre 11,97, 15,28 y 19,88 GiB de memoria GPU fija.
- Acceso a asistentes visuales en equipos con poca memoria: `t346-q3` reduce la huella a 14,37 GiB en disco y 11,97 GiB de GPU fija, útil en Macs de 24 GiB que no pueden cargar BF16.
- Investigación sobre decodificación especulativa: el paquete incluye DFlash2 en BF16, lo que permite estudiar el efecto del asistente especulativo junto con distintas cuantizaciones del modelo principal.
- Procesamiento de documentación con imágenes en local: extraer texto y responder sobre diagramas o capturas usando el pipeline `image-text-to-text` sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM unificada mínima según el autor: 24 GiB para `t346-q3`, 32 GiB para `t346-q4` y 48 GiB para `t346-q6`.
- Memoria GPU fija declarada: 11,97 GiB (`t346-q3`), 15,28 GiB (`t346-q4`) y 19,88 GiB (`t346-q6`).
- Tamaño en disco: 14,37 GiB, 17,94 GiB y 23,16 GiB; el repositorio completo ocupa 77,2 GB porque empaqueta las tres cuantizaciones.
- Hardware objetivo: Apple Silicon con Metal y ANE; no se mencionan GPUs NVIDIA (A100, H100, RTX 4090) ni CUDA.
- Cabe en Apple Silicon de consumo: sí, en Macs de 24 GiB o más, siempre que se elija la cuantización adecuada.
- Opciones de despliegue: Slipstream `>= 0.2.0` (`slipstream pull 1of2/Muse-Glimmer-1.5-30B-INT4-slip`) o descarga con el CLI de Hugging Face (`hf download`); no se soportan vLLM, llama.cpp, Ollama ni TGI para el formato `.slip`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B INT4-slip (`t346-q4`) | 30B | No disponible | `.slip` v2 | Apache 2.0 | Paquete Apple Silicon con cuantización, ViT-G/14 y DFlash2; 17,94 GiB |
| Muse Glimmer 1.5 30B (base de Meta) | 30B | No disponible | BF16 | No disponible | Checkpoint de referencia; el paquete `t346-q4` se deriva de él |
| Otros modelos multimodales de 30B en cuantización INT4 | No disponible | No disponible | No disponible | No disponible | No hay datos proporcionados para comparar |

No se dispone de información sobre modelos equivalentes con resultados comparables; la comparativa se limita al propio modelo base.

## Limitaciones y advertencias

- Dependencia exclusiva de Apple Silicon y de Slipstream `>= 0.2.0`: no es ejecutable en CUDA ni en otras plataformas con ese formato.
- No se han publicado benchmarks, evaluaciones de calidad ni información sobre el dataset de entrenamiento; el rendimiento real es desconocido.
- El modelo base no está descrito en detalle: no se conocen la longitud de contexto, los idiomas soportados ni el número exacto de parámetros.
- Riesgo de alucinación no evaluado; como modelo multimodal de 30B, cabe esperar errores en contenido visual ambiguo o textos largos.
- Sesgos conocidos: no disponible en la información proporcionada.
- La segunda generación de `t346-q3` (3,25 bpw en FFN) implica una pérdida de precisión mayor que `t346-q6`; la propia model card recomienda q3 solo para Macs de 24 GiB.
- Licencia Apache 2.0, pero la model card remite también a una política de uso (`USAGE_POLICY.md`) de Muse Glimmer que conviene revisar antes de uso comercial.
- El repositorio presenta 0 descargas y 0 likes; no hay validación externa de la comunidad sobre la calidad del paquete.
- El repositorio completo ocupa 77,2 GB; descargarlo con `hf download` baja las tres cuantizaciones y sus sidecars.

## Enlaces

- Hugging Face: https://huggingface.co/1of2/Muse-Glimmer-1.5-30B-INT4-slip
- Modelo base (referenciado en metadatos): meta-models/Muse-Glimmer-1.5-30B (no hay URL directa en la información proporcionada)
- Licencia: https://huggingface.co/1of2/Muse-Glimmer-1.5-30B-INT4-slip/blob/main/LICENSE
- Política de uso: https://huggingface.co/1of2/Muse-Glimmer-1.5-30B-INT4-slip/blob/main/USAGE_POLICY.md
- Manifiesto de integridad: https://huggingface.co/1of2/Muse-Glimmer-1.5-30B-INT4-slip/blob/main/manifest.json
