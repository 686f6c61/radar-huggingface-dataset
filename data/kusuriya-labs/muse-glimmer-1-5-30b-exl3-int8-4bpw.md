# kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw es una cuantización de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por kusuriya-labs. El modelo base es un transformer causal denso de aproximadamente 29.600 millones de parámetros con 52 capas y un codificador de percepción visual ViT-G/14 de 1.800 millones de parámetros, lo que le permite procesar entradas de imagen y texto y generar respuestas conversacionales.

Esta versión emplea el formato EXL3-INT8, una adaptación del formato trellis EXL3 de ExLlamaV3 que mapea cada peso decodificado a una rejilla INT8 fija mediante un multiplicador de 24 bits (0x00DCD12D, almacenado en el tensor `.mul1` de cada módulo cuantizado). El resultado es un checkpoint de 17,07 GiB con una tasa media de 4,9170 bpw en 720 tensores EXL3, pensado para ejecutarse en GPU AMD RDNA4 (Radeon AI PRO R9700, gfx1201) con el runtime `kusuriya-labs/shelf`.

La relevancia de esta publicación radica en que demuestra una ruta de cuantización específica para hardware AMD con calidad verificada (SQNR medio de 34,40 dB en las 52 capas de texto) y decodificación especulativa mediante un drafter DFlash2 complementario, que eleva el throughput de 32,40 tok/s en decodificación autorregresiva a 85,93 tok/s con prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atención sliding-window/global NoPE en proporción 3:1 y codificador visual ViT-G/14 |
| Parametros totales | ~29,6B en el modelo base (9.150.486.912 parámetros de pesos completos en los metadatos del Hub para este checkpoint) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se menciona un escenario de inferencia con 128K de contexto, sin confirmar el máximo) |
| Tipos de cuantizacion | EXL3-INT8: 5 bpw en atención de texto (260 módulos), 4 bpw en MLP de texto (156 módulos), 6 bpw en LM head y en el tower de visión (303 módulos); embeddings y normas en BF16/FP16 (368 módulos). Media de 4,9170 bpw |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0, con Meta Muse Glimmer Usage Policy adicional |
| Formato de pesos | safetensors (5 shards, 17,0445 GiB / 18.301.410.615 bytes); formato EXL3-INT8 no compatible con Transformers, vLLM ni ExLlamaV3 upstream |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de ~29,6B parámetros con 52 capas que combina atención de ventana deslizante y atención global NoPE en una proporción 3:1. Incorpora un codificador de percepción ViT-G/14 de 1,8B parámetros para el procesamiento de imágenes, lo que lo sitúa en la categoría image-text-to-text. La cuantización EXL3-INT8 adapta el formato trellis EXL3 de ExLlamaV3 para que los pesos decodificados alimenten directamente instrucciones de producto escalar `iu8` y WMMA con activaciones INT8.

La calibración se realizó con 250 secuencias de 2.048 tokens, con `out_scales=always` y el codebook `mul1` (0x00DCD12D). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la integración con un drafter DFlash2 para decodificación especulativa, que multiplica por más de 2,6 el throughput de decodificación en prompts cortos.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el codificador ViT-G/14.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a inglés y japonés.
- Decodificación especulativa con el drafter DFlash2 complementario (hasta 3,984 tokens aceptados de media en prompts cortos).
- Caché KV cuantizada `rotg4:k5v4` seleccionada automáticamente con `--kv-cache-dtype auto`.

## Casos de uso

- Asistente conversacional multimodal en japonés e inglés: el modelo procesa imágenes junto con texto y mantiene conversaciones multi-turno, adecuado para atención al cliente con soporte de capturas o documentos escaneados.
- Descripción y análisis de imágenes en producción: el codificador ViT-G/14 de 1,8B parámetros permite generar descripciones detalladas o extraer información de imágenes en pipelines automatizados.
- Despliegue en hardware AMD RDNA4: es una de las pocas rutas de cuantización verificadas para Radeon AI PRO R9700 (32 GiB), lo que permite servir un modelo de ~30B en una sola GPU de consumo profesional.
- Servicio de inferencia de baja latencia con decodificación especulativa: combinado con el drafter DFlash2 alcanza 85,93 tok/s en prompts cortos y 63,19 tok/s con 128K de contexto, adecuado para aplicaciones interactivas.
- Procesamiento de documentos largos con caché KV cuantizada: la configuración `rotg4:k5v4` reduce el coste de memoria del contexto largo con una degradación de perplejidad del -0,552% y una concordancia top-1 del 96,48% frente a BF16.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de EXL3-INT8 en calidad (SQNR de 34,40 dB) y throughput en GPUs AMD.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SQNR de cuantización (52 capas de texto) | 34,40 dB de media (720/720 tensores EXL3 PASS) |
| Delta de perplejidad (KV `rotg4:k5v4` vs BF16) | -0,552% |
| Divergencia KL media | 0,0068 |
| Concordancia top-1 | 96,48% |
| Prefill (pp2048) | 2.891 tok/s |
| Decodificación autorregresiva (c=1) | 32,40 tok/s |
| Decodificación especulativa DFlash2 (prompt corto) | 85,93 tok/s, 3,984 tokens aceptados de media |
| Decodificación especulativa DFlash2 (contexto 128K) | 63,19 tok/s, 3,542 tokens aceptados de media |

Todas las mediciones se realizaron en 1× Radeon AI PRO R9700 de 32 GiB con el runtime `kusuriya-labs/shelf` (commit accd1db6 o posterior) y caché KV `rotg4:k5v4`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 17,07 GiB en disco; con caché KV `rotg4:k5v4` y overhead del runtime, cabe holgadamente en 32 GiB.
- GPU recomendadas: Radeon AI PRO R9700 (32 GiB, gfx1201) es el hardware de referencia validado. No se ha confirmado compatibilidad con GPUs NVIDIA.
- GPU de consumo: no hay datos sobre ejecución en GPUs de consumo; el formato EXL3-INT8 está orientado a instrucciones `iu8`/WMMA de AMD RDNA4.
- Opciones de despliegue: exclusivamente `kusuriya-labs/shelf` (servidor `shelf-server`). No es compatible con Transformers, vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3 upstream.
- Latencia y throughput: 2.891 tok/s en prefill, 32,40 tok/s en decodificación autorregresiva y hasta 85,93 tok/s con decodificación especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw | ~29,6B (9,15B en metadatos del checkpoint) | No disponible | EXL3-INT8 4,9170 bpw | Apache 2.0 | Hugging Face, runtime shelf |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B | No disponible | BF16/FP16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw (drafter) | No disponible | No disponible | EXL3-INT8 4 bpw | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos no son compatibles con Transformers, vLLM ni ExLlamaV3 upstream; requieren el runtime `kusuriya-labs/shelf` en su versión accd1db6 o posterior.
- El formato EXL3-INT8 usa un multiplicador distinto al de ExLlamaV3 upstream, por lo que no puede decodificarse con herramientas estándar.
- Soporte lingüístico limitado a inglés y japonés; el rendimiento en otros idiomas no está documentado.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 se acompaña de la Meta Muse Glimmer Usage Policy, que puede imponer restricciones adicionales de uso comercial que deben revisarse antes de desplegar en producción.
- El checkpoint tiene solo 18 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La cuantización introduce una degradación medible (delta de perplejidad del -0,552% con KV cuantizada), aceptable para muchas aplicaciones pero no despreciable en tareas sensibles.
- No se ha confirmado el máximo de longitud de contexto real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Muse-Glimmer-1.5-30B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/kusuriya-labs/Muse-Glimmer-1.5-30B-DFlash2-EXL3-INT8-4bpw
- Runtime y cuantizador shelf: https://github.com/kusuriya-labs/shelf
