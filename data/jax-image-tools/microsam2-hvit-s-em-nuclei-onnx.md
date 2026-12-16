# jax-image-tools/microsam2-hvit-s-em-nuclei-onnx

## Resumen

`microsam2-hvit-s-em-nuclei-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_s_em_nuclei` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_s` afinado para segmentación de núcleos en microscopía electrónica (EM). Lo publica el usuario `jax-image-tools` con licencia MIT y está pensado para su uso en navegador mediante `onnxruntime-web` con WebGPU, cubriendo segmentación interactiva 2-D, propagación de prompts a través de z-stacks y series temporales, y segmentación automática de instancias con el decodificador UniSAM2 de micro-sam.

El repositorio (0,5 GB) incluye los grafos separados del pipeline SAM 2.1 (vision encoder, mask decoder, memory encoder, memory attention y el decodificador UniSAM2), cada uno en tres variantes de precisión: fp32, fp16 y fp16w (almacenamiento fp16 con aritmética fp32). La relevancia principal es que permite ejecutar un modelo de segmentación de microscopía de alta fidelidad íntegramente en cliente, sin servidor, con verificaciones de fidelidad frente a PyTorch que reportan IoU de 1,0000 en la mayoría de comprobaciones en fp32.

Al estar basado en `facebook/sam2.1-hiera-small`, hereda la arquitectura Hiera de SAM 2.1 con un encoder de visión de tamaño small y un pipeline de memoria para propagación temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con encoder Hiera (variante `hvit_s`), mask decoder y módulos de memoria; decodificador adicional UniSAM2 para segmentación automática de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024x1024) |
| Tipos de cuantizacion | fp32, fp16 (aritmética fp16), fp16w (pesos fp16 con aritmética fp32) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por componente) |

## Arquitectura y entrenamiento

El modelo es un SAM 2.1 con backbone Hiera `hvit_s`, afinado por el proyecto micro-sam (versión 2.0.2) para segmentación de núcleos en microscopía electrónica. La exportación divide el pipeline en grafos independientes: `vision_encoder` (entrada `pixel_values` de forma (1,3,1024,1024), salida de features multiescala `feats0` (1,32,256,256), `feats1` (1,64,128,128), `feats2` (1,256,64,64) y embeddings posicionales), `mask_decoder` y `mask_decoder_single` (prompts de puntos y cajas, salida de máscaras de baja y alta resolución, IoU scores y object pointer), `memory_encoder` y `memory_attention` para propagación temporal, y `unisam2_decoder` para segmentación automática que predice cinco canales (foreground, distancias dirigidas dz/dy/dx y boundary) sobre bloques de z.

El entrenamiento original corresponde al de micro-sam 2.0.2 sobre datos de microscopía (el volumen EM de hipocampo de EPFL para los modelos EM, según la model card). No se dispone de detalles sobre número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje. La innovación técnica destacable de esta exportación es la separación de grafos con variantes fp16/fp16w para WebGPU, junto con la especificación explícita en `constants.json` del preprocesado (normalización por percentiles 2/98, resize del lado mayor a 1024, padding inferior/derecho con ceros y normalización ImageNet) y del postprocesado (modo "sparse" basado en flujo de micro-sam). El banco de memoria, el z-blocking de UniSAM2 (bloques de 4 cortes con halo de 2) y el postprocesado de instancias se ejecutan en JavaScript.

## Capacidades

- Segmentación interactiva 2-D a partir de prompts de puntos (positivos/negativos) y cajas.
- Propagación de máscaras a través de z-stacks (volúmenes 3-D) y series temporales mediante los módulos de memoria.
- Segmentación automática de instancias (AIS) con el decodificador UniSAM2, con predicción de distancias dirigidas y boundary.
- Ejecución en navegador con `onnxruntime-web` y WebGPU, con grafos optimizados en fp16/fp16w.
- Preprocesado y postprocesado documentados y reproducibles (parámetros por defecto para 2-D y 3-D en la model card).
- Soporte de prompt propagation con control de `num_maskmem` (7 frames) para propagación hacia atrás.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de visión.

## Casos de uso

- Anotación interactiva de núcleos en imágenes de microscopía electrónica desde el navegador: el usuario aporta puntos o cajas y el modelo devuelve máscaras de alta resolución (1024x1024) sin necesidad de instalar software ni enviar datos a un servidor, gracias a la exportación ONNX con WebGPU.
- Segmentación automática de instancias en 2-D: con el decodificador UniSAM2 y el postprocesado "sparse" documentado (foreground_threshold 0.4, min_size 200 en 2-D), se obtienen instancias de núcleos sin intervención manual, adecuado para conteo y morfometría.
- Propagación en volúmenes 3-D (z-stacks): a partir de una máscara semilla en un corte, el pipeline de memoria propaga la segmentación a lo largo del eje z con z-blocking de bloques de 4 cortes y halo de 2, útil para reconstrucción de núcleos en volúmenes EM.
- Seguimiento en series temporales: los grafos `memory_encoder` y `memory_attention` permiten propagar máscaras entre frames, aplicable a datos de microscopía time-lapse.
- Herramientas web de análisis de imágenes científicas: integración en aplicaciones cliente (JavaScript) que procesan imágenes localmente, con privacidad de datos y sin coste de servidor, usando los grafos fp16w para WebGPU.
- Validación y control de calidad en pipelines de imagen médica o biológica: la fidelidad documentada frente a micro-sam 2.0.2 (IoU 1,0000 en fp32 en la mayoría de comprobaciones) permite usar la versión ONNX como referencia reproducible en CPU o navegador.
- Docencia y prototipado de segmentación: el desglose en grafos y la especificación de pre/postprocesado en `constants.json` facilitan entender y modificar el pipeline SAM 2.1 sin depender de PyTorch.

## Benchmarks y rendimiento

La model card no incluye benchmarks académicos (MMLU, HumanEval, etc.), pero sí una tabla de fidelidad frente a PyTorch/micro-sam 2.0.2:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 frames vs HF PyTorch | peor IoU por frame 1,000000; peor error absoluto máximo de logit 8,76e-02 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 frames vs HF PyTorch | peor IoU por frame 1,000000; peor error absoluto máximo de logit 5,10e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 frames vs HF PyTorch | peor IoU por frame 1,000000; peor error absoluto máximo de logit 4,14e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (feats0 1,000000, feats1 1,000000) |
| fp32 | máscaras 2-D por caja/punto vs micro-sam (5 objetos) | IoU caja media 1,0000 (mín. 1,0000); punto media 1,0000 (mín. 1,0000) |
| fp32 | automático 2-D (UniSAM2 + postprocesado equivalente JS) vs micro-sam AIS | 5 vs 5 objetos, IoU emparejado 1,0000, F1@0.5 1,0000; acuerdo de foreground 0,999989 |
| fp32 | automático 2-D con postprocesado propio de micro-sam sobre predicción ONNX | IoU emparejado 1,0000, F1@0.5 1,0000 |
| fp32 | automático 3-D (UniSAM2 + postprocesado equivalente JS) vs micro-sam AIS | 0 vs 0 objetos, IoU emparejado 1,0000, F1@0.5 1,0000; acuerdo de foreground 0,999985 |
| fp32 | propagación 3-D de una caja (2 objetos, 8 cortes) vs micro-sam | IoU media 0,9999, mín. 0,9995 |
| fp16w | máscaras 2-D por caja/punto vs micro-sam (5 objetos) | IoU caja media 0,9999 (mín. 0,9997); punto media 0,9999 (mín. 0,9997) |
| fp16w | automático 2-D (UniSAM2 + postprocesado equivalente JS) vs micro-sam AIS | 5 vs 5 objetos, IoU emparejado 0,9988, F1@0.5 1,0000; acuerdo de foreground 0,999920 |
| fp16w | propagación 3-D de una caja (2 objetos, 8 cortes) vs micro-sam | IoU media 0,9998, mín. 0,9991 |

Nota de la model card: el backend CPU de onnxruntime calcula los grafos fp16 en fp32, por lo que las filas fp16 certifican la conversión, no los kernels de WebGPU; fp16w no tiene esa brecha.

## Requisitos de hardware

- VRAM estimada: el grafo mayor es `vision_encoder` (131,7 MB en fp32; 66,5 MB en fp16; 66,3 MB en fp16w). El conjunto completo de grafos suma aproximadamente 232 MB en fp32 y unos 118 MB en fp16/fp16w, por lo que cabe holgadamente en cualquier GPU con 1-2 GB de VRAM disponible.
- GPU recomendadas: no hay requisitos específicos documentados; al ejecutarse en navegador con WebGPU, funciona en GPUs integradas y dedicadas modernas. En servidor, cualquier GPU con soporte ONNX Runtime sirve; no se requiere A100/H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con WebGPU o con ONNX Runtime (incluidas GPUs integradas), dado el tamaño reducido de los grafos.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal), ONNX Runtime en CPU/GPU, y cualquier runtime compatible con ONNX (por ejemplo, Python con onnxruntime para referencia).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-s-em-nuclei-onnx (este) | no disponible (backbone Hiera `hvit_s`) | imagen 1024x1024 | Fidelidad vs micro-sam: IoU ~1,0000 en fp32; 0,9988-0,9999 en fp16w | MIT | Hugging Face, ONNX |
| facebook/sam2.1-hiera-small | no disponible | imagen 1024x1024 | Modelo base generalista de SAM 2.1, no afinado para EM | Apache 2.0 (según el modelo base de Meta) | Hugging Face |
| micro-sam 2.0.2 (PyTorch) | no disponible | imagen 1024x1024 | Referencia de fidelidad; incluye pipeline completo en Python | MIT | GitHub / PyPI |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en núcleos de microscopía electrónica: su rendimiento fuera de ese dominio (otras modalidades, otros objetos) no está documentado y probablemente sea inferior al de SAM 2.1 generalista.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni multilingüismo.
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede producir segmentaciones plausibles pero incorrectas en imágenes de baja calidad o con objetos ambiguos; se recomienda validación humana en flujos críticos.
- La variante fp16 en CPU de onnxruntime no certifica los kernels de WebGPU; para WebGPU se recomienda fp16w, que la model card describe como la opción segura.
- El pipeline requiere implementar en JavaScript el banco de memoria, el z-blocking y el postprocesado; errores en esa implementación degradan los resultados aunque los grafos ONNX sean correctos.
- La propagación hacia atrás desde la semilla requiere descartar las memorias rastreadas dentro de `num_maskmem` (7) frames, y usar `is_mask_from_pts = false` en cada frame para replicar el comportamiento de micro-sam.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del modelo base (`facebook/sam2.1-hiera-small`) y de micro-sam si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-em-nuclei-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Proyecto micro-sam (referencia citada en la model card): no disponible como enlace en la información proporcionada
- Repositorio de micro-sam: no disponible como enlace en la información proporcionada
- Paper de SAM 2: no disponible como enlace en la información proporcionada
