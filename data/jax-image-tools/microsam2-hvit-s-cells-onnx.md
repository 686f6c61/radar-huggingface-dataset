# jax-image-tools/microsam2-hvit-s-cells-onnx

## Resumen

`jax-image-tools/microsam2-hvit-s-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_s_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_s` ajustado específicamente para segmentación de células en imágenes de microscopía. Lo publica el usuario `jax-image-tools` con el objetivo de ejecutar segmentación interactiva 2-D, propagación de prompts a través de pilas z y series temporales, y segmentación automática de instancias con el decodificador UniSAM2 de micro-sam directamente en el navegador mediante `onnxruntime-web` y WebGPU.

El repositorio no contiene un único modelo monolítico, sino un conjunto de grafos ONNX separados (vision encoder, mask decoder, memory encoder, memory attention y decodificador UniSAM2) en tres variantes de precisión: fp32, fp16 y fp16w (almacenamiento fp16 con aritmética fp32). El tamaño total del repo es de 0,5 GB y la licencia es MIT. Su relevancia radica en que permite desplegar un pipeline de segmentación celular de alta fidelidad sin servidor, con verificación numérica frente a PyTorch y micro-sam documentada en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera `hvit_s` (vision transformer jerárquico) + memory attention + decodificador UniSAM2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024x1024, memoria de hasta `num_maskmem` = 7 frames) |
| Tipos de cuantizacion | fp32, fp16 (aritmética fp16), fp16w (pesos fp16 con aritmética fp32) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por componente) |

## Arquitectura y entrenamiento

El modelo deriva de `facebook/sam2.1-hiera-small` y ha sido ajustado por el proyecto micro-sam (versión 2.0.2) para segmentación de células. La arquitectura sigue el esquema de SAM 2: un vision encoder jerárquico Hiera que produce tres mapas de características (`feats0` 1x32x256x256, `feats1` 1x64x128x128, `feats2` 1x256x64x64) más embeddings posicionales; un mask decoder que consume puntos, cajas y etiquetas para generar máscaras de baja y alta resolución (256x256 y 1024x1024), `iou_scores` y un `object_pointer`; un memory encoder y un memory attention que permiten propagar la segmentación a lo largo de frames o cortes z; y un decodificador UniSAM2 que produce predicciones de primer plano, distancias dirigidas (dz, dy, dx) y contorno para segmentación automática de instancias.

La exportación separa cada componente en grafos ONNX independientes. La lógica de banco de memoria, el bloqueo z de UniSAM2 (bloques de 4 cortes con halo de 2) y el postprocesado de instancias (modo "sparse" basado en flujo) se ejecutan en JavaScript, mientras que el preprocesado (normalización por percentiles 2/98, redimensionado del lado mayor a 1024, padding inferior/derecho y normalización ImageNet) está documentado en `constants.json`. La model card no detalla el número de tokens ni la composición del dataset de ajuste; únicamente indica que el ajuste proviene del registro de micro-sam 2.0.2.

## Capacidades

- Segmentación interactiva 2-D a partir de puntos positivos/negativos y cajas, con etiquetas 1 (positivo), 0 (negativo), 2/3 (esquinas de caja) y -1 (padding).
- Propagación de prompts a través de pilas z y series temporales mediante memory encoder y memory attention.
- Segmentación automática de instancias 2-D y 3-D con el decodificador UniSAM2 (foreground, distancias dirigidas y contorno).
- Postprocesado de instancias en modo "sparse" basado en flujo, con umbrales por defecto específicos para 2-D y 3-D.
- Ejecución en navegador con `onnxruntime-web` y WebGPU, sin dependencia de servidor.
- Tres variantes de precisión (fp32, fp16, fp16w) con fidelidad verificada frente a PyTorch y micro-sam.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Segmentación celular interactiva en el navegador: un investigador puede cargar una imagen de microscopía y anotar células con clics o cajas, obteniendo máscaras en tiempo real gracias a los grafos ONNX ejecutados con WebGPU y al mask decoder de 17 MB en fp32 (8,7 MB en fp16/fp16w).
- Anotación asistida de datasets de microscopía: el modo de segmentación automática con UniSAM2 y el postprocesado "sparse" permiten generar máscaras de instancias 2-D (por ejemplo, 106 objetos en la validación documentada) para acelerar la creación de ground truth.
- Propagación de máscaras en pilas z de volumen: el memory encoder y el memory attention permiten seguir un objeto a lo largo de cortes z; la model card documenta propagación 3-D de una caja sobre 3 objetos y 8 cortes con IoU medio 0,9992.
- Seguimiento en series temporales de microscopía: el banco de memoria con `num_maskmem` = 7 frames permite mantener la identidad de objetos entre frames consecutivos, útil para análisis de motilidad o división celular.
- Aplicaciones web de análisis de imagen sin backend: al ejecutarse con `onnxruntime-web`, el pipeline completo (preprocesado, memoria, bloqueo z y postprocesado) puede integrarse en una aplicación cliente que no envíe imágenes sensibles a un servidor.
- Validación reproducible de pipelines de segmentación: los grafos separados y los ficheros `constants.json` y `bank_constants.json` permiten reproducir exactamente el pipeline de micro-sam 2.0.2 en un entorno JavaScript, útil para comparar resultados entre implementaciones.
- Integración en flujos de control de calidad de imagen médica o biológica: la segmentación automática 3-D (6 objetos, IoU emparejado 0,9997 en la validación) puede alimentar métricas de conteo y morfología en pipelines de análisis.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, etc.) porque el modelo no es de lenguaje. Sí incluye una tabla de fidelidad frente a PyTorch y micro-sam 2.0.2:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 frames vs PyTorch | peor IoU por frame 1,000000; peor error absoluto de logit 1,44e-01 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 frames vs PyTorch | peor IoU por frame 1,000000; peor error absoluto de logit 1,93e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 frames vs PyTorch | peor IoU por frame 1,000000; peor error absoluto de logit 1,50e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (feats0 y feats1 1,000000) |
| fp32 | máscaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja medio 1,0000 (mín. 1,0000); punto medio 1,0000 (mín. 1,0000) |
| fp32 | automático 2-D (UniSAM2 + postprocesado JS) vs micro-sam AIS | 106 vs 106 objetos, IoU emparejado 1,0000, F1@0.5 1,0000; acuerdo de primer plano 0,999989 |
| fp32 | automático 3-D vs micro-sam AIS | 6 vs 6 objetos, IoU emparejado 0,9997, F1@0.5 1,0000; acuerdo de primer plano 0,999983 |
| fp32 | propagación 3-D de caja (3 objetos, 8 cortes) vs micro-sam | IoU medio 0,9992, mín. 0,9974 |
| fp16w | máscaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja medio 0,9999 (mín. 0,9994); punto medio 0,9998 (mín. 0,9993) |
| fp16w | automático 2-D vs micro-sam AIS | 106 vs 106 objetos, IoU emparejado 0,9999, F1@0.5 1,0000; acuerdo de primer plano 0,999984 |
| fp16w | propagación 3-D de caja (3 objetos, 8 cortes) vs micro-sam | IoU medio 0,9992, mín. 0,9974 |

Nota de la model card: el backend CPU de onnxruntime calcula los grafos fp16 en fp32, por lo que las filas `fp16` certifican la conversión, no los kernels de WebGPU; `fp16w` no tiene esa brecha.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo mayor es `vision_encoder.onnx` (131,7 MB en fp32, 66,5 MB en fp16, 66,3 MB en fp16w); el conjunto completo en fp32 ronda los 226 MB de pesos y en fp16w unos 113 MB. La memoria de activaciones depende de la resolución de entrada (1024x1024) y del tamaño de la pila z o serie temporal.
- GPU recomendadas: al estar orientado a `onnxruntime-web` con WebGPU, el objetivo principal son GPUs integradas o dedicadas en el navegador; en servidor puede ejecutarse con onnxruntime en CPU o GPU, pero la model card no documenta requisitos específicos de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 250 MB en fp32), aunque el rendimiento real en WebGPU no está cuantificado en la model card.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal), `onnxruntime` en CPU o GPU para servidor, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jax-image-tools/microsam2-hvit-s-cells-onnx` | no disponible (repo 0,5 GB, encoder 131,7 MB fp32) | imagen 1024x1024; memoria de 7 frames | fidelidad documentada frente a micro-sam 2.0.2 (IoU ≥ 0,9992 en los casos probados) | MIT | Hugging Face, ONNX |
| `facebook/sam2.1-hiera-small` | no disponible | imagen 1024x1024; memoria de vídeo | modelo base generalista, sin ajuste a células | no disponible en la información proporcionada | Hugging Face |
| micro-sam 2.0.2 (`hvit_s_cells`) | no disponible | imagen 1024x1024; pilas z y series temporales | referencia frente a la que se valida esta exportación | no disponible en la información proporcionada | registro de micro-sam |

No se dispone de datos de benchmarks comparativos con otros modelos de segmentación celular en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en microscopía celular: no es un modelo de propósito general y su rendimiento fuera de ese dominio no está documentado.
- No soporta texto, tool calling, agentes ni capacidades multilingües; cualquier uso fuera de segmentación de imagen no aplica.
- La fidelidad de la variante `fp16` solo está certificada en CPU (onnxruntime calcula fp16 en fp32); el comportamiento de los kernels fp16 en WebGPU no está verificado en la model card. Para WebGPU se recomienda `fp16w`.
- El pipeline requiere implementar en JavaScript el banco de memoria, el bloqueo z de UniSAM2 y el postprocesado "sparse"; errores en esa lógica pueden degradar los resultados aunque los grafos ONNX sean correctos.
- La propagación hacia atrás desde el frame semilla exige descartar las memorias dentro de `num_maskmem` (7) frames y pasar `is_mask_from_pts = false` en todos los frames para reproducir el comportamiento de micro-sam.
- Los umbrales de postprocesado por defecto son específicos para este modelo (2-D: foreground_threshold 0,6, density_threshold 20,0, min_size 25; 3-D: foreground_threshold 0,5, density_threshold 100,0, min_size 200) y no deben reutilizarse sin revisión en otros dominios.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar las licencias del modelo base `facebook/sam2.1-hiera-small` y de micro-sam 2.0.2, no detalladas en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan sesgos, tasas de alucinación ni límites de idioma porque el modelo no genera texto; el riesgo principal es la segmentación incorrecta en imágenes fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Proyecto micro-sam: no disponible en la información proporcionada
- Paper de SAM 2: no disponible en la información proporcionada
- Repositorio de onnxruntime-web: no disponible en la información proporcionada
