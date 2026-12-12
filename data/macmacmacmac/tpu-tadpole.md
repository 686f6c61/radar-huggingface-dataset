# macmacmacmac/TPU-Tadpole

## Resumen

TPU-Tadpole es un repositorio de modelos precompilados para aceleradores neuronales de dispositivos moviles, publicado por el usuario macmacmacmac bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un zoo de 17 artefactos LiteRT (`.tflite`) y LiteRT-LM (`.litertlm`) compilados de forma anticipada (AOT) para dos plataformas de hardware concretas: el SoC MediaTek Dimensity MT6991 (con acelerador MDLA via NeuroPilot v8) y el Google Tensor G6 (con TPU DarwiNN). El repositorio ocupa 11,2 GB y agrupa tres pipelines de creacion de contenido en dispositivo: un LLM multimodal Gemma 4 E2B IT, un generador de avatares de video parlantes Ditto TalkingHead y un sistema de sintesis de voz con clonacion Ming-3.0-tts-0.5B.

El interes del proyecto reside en que cada artefacto esta compilado y particionado para ejecutarse integramente en la NPU del telefono, con metricas de carga y ejecucion medidas sobre dispositivos fisicos (Xiaomi 2506BPN68G con MT6991 y Google Pixel 11 Pro XL con Tensor G6). Esto lo convierte en una referencia practica para quien quiera desplegar IA generativa multimodal en movil sin depender de la nube, aunque su utilidad queda acotada a esas dos plataformas de silicio.

La informacion disponible no incluye detalles sobre el entrenamiento de los modelos subyacentes (Gemma 4, Ditto, Ming), solo sobre su compilacion y particionado. Los datos de arquitectura, parametros y contexto de los modelos base no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos LiteRT/LiteRT-LM compilados; modelos base: Gemma 4 E2B IT, Ditto TalkingHead, Ming-3.0-tts-0.5B) |
| Parametros totales | No disponible para los modelos base; el componente de voz se etiqueta como 0.5B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en fp16 en varios artefactos (`wfp16`); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM) |
| Tamano del repositorio | 11,2 GB (10,34 GB de pesos) |
| Hardware objetivo | MediaTek Dimensity MT6991 (NeuroPilot v8 MDLA), Google Tensor G6 (DarwiNN TPU) |
| Libreria | litert |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados por el autor, sino artefactos compilados de forma anticipada para NPU/TPU moviles. Cada `.tflite` o `.litertlm` corresponde a un subgrafo de uno de los tres pipelines, particionado para maximizar el offload de operaciones al acelerador. Por ejemplo, el `gemma-4-E2B-it_MediaTek_MT6991.litertlm` contiene cinco secciones NPU compiladas (prefill_decode, vision_encoder, vision_adapter, audio_encoder_hw y audio_adapter), mientras que el `lmdm_step` de Ditto reparte 2.222 de 2.289 operaciones (97,1%) en 58 particiones MDLA.

Los modelos base son Gemma 4 E2B IT (LLM multimodal con vision y audio), Ditto TalkingHead (avatar de video con difusion LMDM, warping volumetrico 3D y sintesis SPADE) y Ming-3.0-tts-0.5B (LM de voz con clonacion zero-shot, solver flow-matching de 10 pasos y vocoder causal a 44,1 kHz). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) de estos modelos base.

## Capacidades

- Generacion de texto y guiones con Gemma 4 E2B IT, incluyendo streaming y reescritura de tono.
- Procesamiento multimodal: el contenedor de Gemma 4 incluye codificador de vision y de audio compilados para NPU.
- Generacion de avatares de video parlantes a partir de un retrato y audio (Ditto TalkingHead), con enrollment de apariencia y movimiento en una sola toma.
- Sintesis de voz neuronal y clonacion de voz zero-shot (Ming-3.0-tts-0.5B) con vocoder a 44,1 kHz.
- Extraccion de embeddings de hablante (CAM++).
- Ejecucion integra en NPU/TPU del dispositivo, sin dependencia de nube.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Creacion de contenido en movil sin conexion: el pipeline Gemma 4 permite generar guiones y reescribir tono directamente en el telefono, con la NPU gestionando prefill y decode.
- Avatares para redes sociales: Ditto TalkingHead genera video parlante desde un unico retrato, util para creadores que quieran producir clips sin subir material a servidores externos.
- Doblaje y clonacion de voz personal: Ming-3.0-tts-0.5B permite sintetizar voz con un timbre concreto a partir de una referencia de audio, en dispositivo.
- Prototipado de apps de accesibilidad: sintesis de voz y lectura multimodal (vision + audio) para usuarios con discapacidad visual, ejecutandose localmente.
- Investigacion en despliegue edge: el repositorio sirve como referencia de particionado y offload para quienes compilan modelos LiteRT en MT6991 o Tensor G6.
- Evaluacion de rendimiento en hardware movil: las metricas de carga y ejecucion publicadas permiten comparar latencias reales entre los dos SoC objetivo.
- Demos interactivas: existe un Space de Hugging Face que permite probar los pipelines sin hardware propio.

## Benchmarks y rendimiento

La model card incluye metricas de ejecucion medidas en hardware fisico (tiempos de carga y ejecucion por artefacto), no benchmarks de calidad de modelo (MMLU, HumanEval, etc.). Se reproducen a continuacion las del lado MediaTek:

| Artefacto | Carga (ms) | Ejecucion (ms) | Offload NPU |
|---|---|---|---|
| gemma-4-E2B-it (NPU init / generacion) | 3.703 | 1.175 | 5 secciones |
| appearance_extractor | 267 | 124 | 174/174 ops |
| motion_extractor | 167 | 65 | 717/723 ops |
| lmdm_step | 933 | 679 | 2.222/2.289 ops |
| decoder_stitch | 180 | 559 | 349/349 ops |
| lm2_wfp16 | 2.265 | 155 | 3.901/3.901 ops |
| agg_r4b_wfp16 | 297 | 9 | 319/319 ops |
| flow_r4b_s10_wfp16 | 323 | 87 | 2.833/2.834 ops |
| dec_c16_wfp16 | 1.085 | 56 | 2.054/2.054 ops |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: MediaTek Dimensity MT6991 (NeuroPilot v8, Neuron SDK 8.2.31) y Google Tensor G6 (DarwiNN TPU).
- No esta pensado para GPU de escritorio ni para inferencia en x86; los artefactos son especificos de NPU movil.
- Despliegue mediante la libreria LiteRT / LiteRT-LM en el dispositivo.
- Almacenamiento: 10,34 GB de pesos, mas margen para el runtime.
- VRAM/GPU recomendadas: no aplica; no disponible para plataformas de escritorio.
- Latencia: ver tabla de benchmarks (por ejemplo, generacion de Gemma 4 en 1.175 ms tras inicializacion de NPU de 3.703 ms).
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de zoos precompilados para MT6991 y Tensor G6. Como referencia de categoria, los modelos base (Gemma 4 E2B IT, Ditto TalkingHead, Ming-3.0-tts-0.5B) tienen sus propios repositorios y fichas, pero no se ofrecen datos comparativos en esta model card.

## Limitaciones y advertencias

- Dependencia total del hardware: los artefactos solo funcionan en MT6991 y Tensor G6; no son portables a otras NPU ni a GPU.
- Sin datos de entrenamiento ni de alineacion de los modelos base; no se puede evaluar sesgo ni calidad mas alla de las metricas de ejecucion.
- Riesgo de alucinacion inherente a los LLM (Gemma 4) no cuantificado en la informacion disponible.
- Idiomas soportados no documentados.
- Ausencia de benchmarks de calidad: no hay evidencia publicada de MMLU, HumanEval u otras metricas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Licencia Apache 2.0 declarada, pero conviene revisar las licencias de los modelos base (Gemma, Ditto, Ming) antes de uso comercial, ya que pueden imponer terminos adicionales.
- El pipeline de clonacion de voz plantea riesgos de suplantacion; requiere consentimiento explicito y controles de uso responsable.
- Fechas de creacion y actualizacion del repositorio (diciembre de 2026) posteriores a la fecha de esta ficha; verificar vigencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/macmacmacmac/TPU-Tadpole
- Space interactivo: https://huggingface.co/spaces/macmacmacmac/TPU-Tadpole
