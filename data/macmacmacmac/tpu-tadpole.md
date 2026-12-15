# macmacmacmac/TPU-Tadpole

## Resumen

TPU-Tadpole es un repositorio de pesos compilados de forma anticipada (AOT) para aceleradores neuronales de dispositivos móviles, publicado por el usuario macmacmacmac. Contiene 17 modelos en formato LiteRT (`.tflite`) y LiteRT-LM (`.litertlm`) que suman 11,19 GB, dirigidos a dos plataformas de hardware concretas: el MediaTek Dimensity MT6991 (con NeuroPilot v8 MDLA) y el Google Tensor G6.

El repositorio agrupa tres pipelines de IA generativa en dispositivo: un LLM multimodal Gemma 4 E2B IT para generación de guion y reescritura de tono, un sistema de avatar de vídeo Ditto TalkingHead (extracción de apariencia y movimiento, difusión LMDM, warping volumétrico 3D y síntesis SPADE) y un sistema de síntesis de voz y clonación zero-shot Ming-3.0-tts-0.5B (LM de voz de 0,5B, agregador latente, solver de flow-matching en 10 pasos, vocoder causal a 44,1 kHz y extractor de embeddings de hablante CAM++).

Su relevancia radica en que documenta verificaciones en hardware físico real: los 11 modelos para MediaTek MT6991 fueron probados en un Xiaomi 2506BPN68G con Neuron SDK 8.2.31, mientras que en Tensor G6 solo se ha ejecutado en hardware el `.litertlm` de Gemma 4 (en un Pixel 11 Pro XL); los cinco `.tflite` restantes están compilados pero no probados en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: LLM multimodal (Gemma 4 E2B IT), modelos de difusión y warping 3D (Ditto TalkingHead), LM de voz + flow-matching + vocoder (Ming-3.0-tts-0.5B); todos compilados a LiteRT/LiteRT-LM para NPU/TPU |
| Parametros totales | No disponible de forma agregada; componentes individuales: Gemma 4 E2B IT (tamaño E2B), Ming-3.0-tts-0.5B (0,5B en el LM de voz), resto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en fp16 (`wfp16`) en los modelos Ming-TTS; cuantización del resto no disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (contenedores AOT de 12 secciones) y `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos base, sino su compilación y despliegue. Los artefactos son contenedores LiteRT y LiteRT-LM compilados AOT para dos backends de aceleración: NeuroPilot v8 MDLA sobre MediaTek Dimensity MT6991 y el NPU/TPU de Google Tensor G6. El pipeline de Gemma 4 E2B IT se divide en cinco secciones NPU (prefill_decode, vision_encoder, vision_adapter, audio_encoder_hw y audio_adapter), con ratios de offload detallados por sección (por ejemplo, 1304/1304 ops en prefill_128 y 2418/2422 en decode).

El pipeline Ditto TalkingHead se compone de cuatro `.tflite` (appearance_extractor, motion_extractor, lmdm_step y decoder_stitch) con offload del 97,1% al 100% de las operaciones a particiones MDLA. El pipeline Ming-3.0-tts-0.5B se compone de cinco `.tflite` en fp16 (lm2, agg_r4b, flow_r4b_s10, dec_c16 y el extractor de hablante CAM++), con offload del 99,96% al 100%. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto y guion con Gemma 4 E2B IT, incluyendo reescritura de tono.
- Procesamiento multimodal en Gemma 4 E2B IT: codificadores de visión y audio compilados como secciones NPU independientes.
- Generación de avatar de vídeo talking-head a partir de un retrato y audio (Ditto TalkingHead): extracción de apariencia y movimiento, difusión LMDM, warping volumétrico 3D y síntesis SPADE con stitching.
- Síntesis de voz neuronal a 44,1 kHz con vocoder causal (Ming-3.0-tts-0.5B).
- Clonación de voz zero-shot mediante encoder de audio de referencia variacional y extractor de embeddings de hablante CAM++.
- Ejecución en aceleradores NPU/TPU de dispositivos móviles con LiteRT y LiteRT-LM.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de guiones en dispositivo: el `.litertlm` de Gemma 4 E2B IT permite generar y reescribir guiones directamente en el móvil sin conexión, con prefill y decode ejecutados en NPU (medido en 1.175 ms de generación tras 3.703 ms de inicialización en MT6991).
- Creación de avatares talking-head en tiempo real: el pipeline Ditto TalkingHead convierte un retrato y una pista de audio en vídeo animado; el paso de difusión LMDM tarda 679 ms y el decoder/stitch 559 ms en MT6991, lo que permite animación interactiva en dispositivo.
- Clonación de voz para asistentes personales: Ming-3.0-tts-0.5B clona una voz a partir de audio de referencia y sintetiza a 44,1 kHz; el LM de voz tarda 155 ms en prefill+step y el vocoder 56 ms en MT6991.
- Pipelines de creadores de contenido móviles: combinación de guion (Gemma 4), avatar (Ditto) y voz (Ming-TTS) en un mismo dispositivo para producción de vídeo sin subir datos a la nube.
- Prototipado de inferencia en NPU: los `.tflite` con offload del 97-100% sirven como referencia para desarrolladores que quieran medir particiones MDLA y latencias en MediaTek MT6991.
- Evaluación de portabilidad entre SoCs: el repositorio ofrece artefactos equivalentes para MT6991 y Tensor G6, útil para comparar compilación AOT entre NeuroPilot y el NPU de Google.
- Integración en aplicaciones Android con LiteRT-LM: el formato `.litertlm` de 12 secciones facilita el despliegue de LLM multimodal en apps móviles con backend NPU.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de hardware en un Xiaomi 2506BPN68G (MediaTek Dimensity MT6991, Neuron SDK 8.2.31), no benchmarks de calidad de modelo:

| Modelo | Carga | Ejecución | Notas |
|---|---|---|---|
| gemma-4-E2B-it_MediaTek_MT6991.litertlm | 3.703 ms (init Backend.NPU) | 1.175 ms (generación) | 5 secciones NPU |
| appearance_extractor | 267 ms | 124 ms | 2.097.152 floats finitos |
| motion_extractor | 167 ms | 65 ms | 265 floats finitos |
| lmdm_step | 933 ms | 679 ms | 21.200 floats finitos |
| decoder_stitch | 180 ms | 559 ms | 196.608 floats RGB finitos |
| lm2_wfp16 | 2.265 ms | 155 ms (prefill+step) | 57.344 y 896 floats finitos |
| agg_r4b_wfp16 | 297 ms | 9 ms | 896 floats finitos |
| flow_r4b_s10_wfp16 | 323 ms | 87 ms | 64 floats finitos |
| dec_c16_wfp16 | 1.085 ms | 56 ms | 225.920 floats finitos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. En Tensor G6, solo el `.litertlm` de Gemma 4 se ejecutó en hardware (Pixel 11 Pro XL); los cinco `.tflite` están compilados pero no probados.

## Requisitos de hardware

- Hardware objetivo: MediaTek Dimensity MT6991 (NeuroPilot v8 MDLA) y Google Tensor G6 (NPU/TPU).
- VRAM/RAM estimada: no disponible; el repositorio completo ocupa 11,19 GB y el mayor artefacto individual es `gemma-4-E2B-it_MediaTek_MT6991.litertlm` con 3,37 GB, seguido de `lm2_wfp16` con 1,43 GB.
- GPU de escritorio: no aplica; los artefactos están compilados para NPU/TPU móviles, no para CUDA.
- Consumer GPU: no disponible; el despliegue previsto es en dispositivo móvil con LiteRT.
- Opciones de despliegue: LiteRT y LiteRT-LM (librería declarada `litert`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediciones puntuales en MT6991 recogidas en la tabla de benchmarks; no se reporta throughput sostenido.

## Comparativa con modelos similares

| Modelo | Plataforma | Formato | Licencia | Estado de verificación |
|---|---|---|---|---|
| TPU-Tadpole (este repo) | MediaTek MT6991 y Tensor G6 | `.litertlm` y `.tflite` | Apache 2.0 | 11/11 en MT6991; 1/6 en Tensor G6 |
| Gemma 4 E2B IT (litert-community) | Tensor G6 | `.litertlm` | No disponible en la información | Ejecutado en Pixel 11 Pro XL |
| Gemma 4 E2B IT (MediaTek MT6991) | MediaTek MT6991 | `.litertlm` | Apache 2.0 (según repo) | Verificado en Xiaomi 2506BPN68G |

No se dispone de comparativas con otros repositorios de modelos compilados para NPU móvil en la información proporcionada.

## Limitaciones y advertencias

- Los cinco `.tflite` para Google Tensor G6 están compilados pero no probados en hardware; su funcionamiento en dispositivo no está verificado.
- El repositorio es un zoo de artefactos compilados, no un modelo único; no hay datos de entrenamiento, idiomas ni contexto de los modelos base.
- Los benchmarks publicados son latencias de ejecución en un dispositivo concreto (Xiaomi 2506BPN68G), no métricas de calidad; no permiten evaluar precisión o alucinación.
- La licencia Apache 2.0 se declara a nivel de repositorio, pero no se detallan las licencias de los modelos base subyacentes (Gemma 4, Ditto TalkingHead, Ming-3.0-tts); conviene verificar cada componente antes de uso comercial.
- El pipeline de voz y el de avatar dependen de pesos en fp16 y de particiones MDLA específicas; la portabilidad a otros SoCs no está garantizada.
- No se documentan sesgos, idiomas soportados ni límites de contexto; cualquier uso en producción requiere evaluación propia.
- El tamaño total de 11,19 GB implica requisitos de almacenamiento considerables para un despliegue móvil completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/macmacmacmac/TPU-Tadpole
- Space interactivo: https://huggingface.co/spaces/macmacmacmac/TPU-Tadpole
- Descarga directa de Gemma 4 E2B IT para MT6991: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/gemma-4-E2B-it_MediaTek_MT6991.litertlm?download=true
- Descarga directa de appearance_extractor: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/appearance_extractor_MediaTek_MT6991.tflite?download=true
- Descarga directa de motion_extractor: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/motion_extractor_MediaTek_MT6991.tflite?download=true
- Descarga directa de lmdm_step: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/lmdm_step_MediaTek_MT6991.tflite?download=true
- Descarga directa de decoder_stitch: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/decoder_stitch_MediaTek_MT6991.tflite?download=true
- Descarga directa de lm2_wfp16: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/lm2_wfp16_MediaTek_MT6991.tflite?download=true
- Descarga directa de agg_r4b_wfp16: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/agg_r4b_wfp16_MediaTek_MT6991.tflite?download=true
- Descarga directa de flow_r4b_s10_wfp16: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/flow_r4b_s10_wfp16_MediaTek_MT6991.tflite?download=true
- Descarga directa de dec_c16_wfp16: https://huggingface.co/macmacmacmac/TPU-Tadpole/resolve/main/models/mediatek-mt6991/dec_c16_wfp16_MediaTek_MT6991.tflite?download=true
