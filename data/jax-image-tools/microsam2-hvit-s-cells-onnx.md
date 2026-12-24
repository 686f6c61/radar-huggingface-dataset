# jax-image-tools/microsam2-hvit-s-cells-onnx

## Resumen
microsam2-hvit-s-cells-onnx es una exportación a ONNX del modelo µSAM2 `hvit_s_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_s` ajustado para segmentación de células en imágenes de microscopía. El modelo original procede de Facebook (Meta) y ha sido refinado por el proyecto micro-sam; esta versión la publica el usuario jax-image-tools.

Su propósito es ejecutarse íntegramente en el navegador mediante `onnxruntime-web` (WebGPU y WASM), permitiendo segmentación interactiva 2-D, propagación de indicaciones a través de pilas z y series temporales, y segmentación automática de instancias con el decodificador UniSAM2 de micro-sam. Resuelve el problema de llevar un modelo de segmentación de imágenes médicas de alta calidad a un entorno cliente sin servidor, lo que resulta relevante para aplicaciones de análisis de imágenes en web y para flujos de trabajo donde los datos no deben salir del dispositivo.

El repositorio ocupa 0,6 GB e incluye grafos separados para el codificador de visión, el decodificador de máscaras, la atención de memoria, el codificador de memoria y el decodificador UniSAM2, en varias precisiones (fp32, fp16, fp16w e int8 solo para el codificador de visión).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera (`hvit_s`) con decodificador UniSAM2 (micro-sam) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024x1024) |
| Tipos de cuantizacion | fp32, fp16, fp16w (pesos fp16 con aritmética fp32), int8 solo para `vision_encoder` (pesos uint8 con escalas por canal, atención y normalización en fp32) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados: `vision_encoder`, `mask_decoder`, `mask_decoder_single`, `memory_attention`, `memory_encoder`, `unisam2_decoder`) |

## Arquitectura y entrenamiento
El modelo se basa en SAM 2.1 Hiera `hvit_s`, un codificador de visión jerárquico tipo ViT con atención por ventanas, y le añade el decodificador UniSAM2 de micro-sam para segmentación automática de instancias en 2-D y 3-D. La exportación divide el pipeline en grafos independientes que se encadenan en el cliente: el codificador de visión produce características multiescala (`feats0..2` y `pos0..2`), el decodificador de máscaras consume esas características junto con puntos y etiquetas de indicación, y los módulos de memoria (`memory_encoder`, `memory_attention`) gestionan la propagación a lo largo de fotogramas o cortes.

El ajuste fino (`hvit_s_cells`) se realizó sobre el conjunto de datos LIVECell y núcleos 3-D para segmentación celular, según los datos de fidelidad del autor. No se dispone de información sobre el número de tokens o composición exacta de los datos de entrenamiento originales, ni sobre el uso de RLHF/DPO, que no aplica a este tipo de modelo. La innovación destacable de esta exportación es la fidelidad numérica: el autor reporta IoU 1.000000 frente a PyTorch en los grafos de vídeo encadenados sobre 8 fotogramas (error máximo absoluto de logit de 1,50e-02 en fp32) y coincidencia exacta en segmentación automática 2-D (106 frente a 106 objetos, F1@0.5 de 1.0000).

## Capacidades
- Segmentación interactiva 2-D con indicaciones por puntos y cajas (etiquetas: 1 positivo, 0 negativo, 2/3 esquinas de caja, -1 relleno).
- Propagación de máscaras a través de pilas z y series temporales mediante banco de memoria (ventana `num_maskmem` de 7 fotogramas).
- Segmentación automática de instancias con el decodificador UniSAM2 (canales de salida: foreground, dz, dy, dx y boundary).
- Procesamiento de bloques z con solapamiento (bloques de 4 cortes con halo de 2, gestión en JavaScript).
- Post-procesado basado en flujo («sparse mode» de micro-sam) con umbrales configurables para 2-D y 3-D.
- Ejecución en navegador con `onnxruntime-web` sobre WebGPU y WASM.
- Preprocesado integrado en las constantes del repositorio: normalización por percentiles 2/98, redimensionado del lado mayor a 1024, relleno inferior/derecho con ceros y normalización ImageNet.

## Casos de uso
- Análisis de células en el navegador: el modelo permite segmentar células en imágenes de microscopía directamente en el cliente con WebGPU, sin enviar datos sensibles a un servidor; adecuado para laboratorios con requisitos de privacidad.
- Segmentación interactiva en herramientas web: un usuario puede dibujar puntos o cajas sobre una imagen y obtener máscaras de instancia en tiempo real, lo que facilita la anotación asistida en plataformas de etiquetado.
- Propagación en series temporales de microscopía: el banco de memoria con ventana de 7 fotogramas permite seguir células a lo largo del tiempo, útil para estudios de motilidad o división celular.
- Segmentación 3-D de volúmenes z: el decodificador UniSAM2 con bloques de cortes y distancias dirigidas (dz, dy, dx) permite reconstruir instancias celulares en volúmenes, aplicable a imágenes de núcleos 3-D.
- Segmentación automática de instancias en pipelines de análisis: el post-procesado configurable (por ejemplo, `foreground_threshold` 0,6 en 2-D y 0,5 en 3-D) permite integrar el modelo en flujos de cuantificación celular sin intervención manual.
- Prototipado de aplicaciones de imagen médica en web: al no requerir backend, el modelo sirve para demos y validaciones de concepto en navegador con descarga reducida (el codificador int8 ocupa 34,4 MB).
- Integración en cuadernos o scripts con ONNX Runtime: aunque el destino principal es web, los grafos ONNX pueden ejecutarse en Python con `onnxruntime` para pruebas de fidelidad o procesamiento por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta comprobaciones de fidelidad frente a PyTorch y micro-sam 2.0.2, que no son benchmarks de precisión del modelo sino de equivalencia numérica de la exportación:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 fotogramas frente a PyTorch | IoU por fotograma 1.000000; error máximo de logit 1,44e-01 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas frente a PyTorch | IoU por fotograma 1.000000; error máximo de logit 1,93e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas frente a PyTorch | IoU por fotograma 1.000000; error máximo de logit 1,50e-02 |
| fp32 | Embedding de imagen frente a micro-sam | Coseno 1.000000 (feats0 y feats1 1.000000) |
| fp32 | Máscaras 2-D por caja y punto frente a micro-sam (8 objetos) | IoU medio 1.0000 (mínimo 1.0000) |
| fp32 | Automático 2-D (UniSAM2 + post-procesado) frente a AIS de micro-sam | 106 frente a 106 objetos, IoU emparejado 1.0000, F1@0.5 1.0000, acuerdo de foreground 0,999989 |

## Requisitos de hardware
- VRAM estimada: no hay cifras publicadas, pero el tamaño de los grafos orienta la demanda. El codificador de visión va de 131,7 MB (fp32) a 34,4 MB (int8); el decodificador de máscaras, 17,0 MB (fp32) o 8,7 MB (fp16/fp16w); la atención de memoria, 30,9 MB en fp32; y el decodificador UniSAM2, 24,6 MB en fp32 o 12,4 MB en fp16w.
- El decodificador UniSAM2 genera el tensor más grande, de 1,25 GiB para un bloque de 8 cortes, y debe ejecutarse en WebGPU; en WASM un bloque de 8 cortes agota la memoria.
- El codificador `vision_encoder.int8.onnx` solo funciona en el backend WASM (CPU), porque el EP de WebGPU de onnxruntime-web no tiene matmul int8; no es más rápido que fp32 en WASM.
- GPU recomendadas: no disponibles. Para WebGPU se recomienda usar fp16w, que el autor señala como la opción segura y coincidente con fp32.
- Cabe en GPU de consumo: no hay datos específicos; el tamaño reducido de los grafos sugiere que sí, pero no se aporta medición.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) es el destino declarado; los grafos ONNX también son compatibles con ONNX Runtime en otros entornos.
- Nota de compatibilidad: en onnxruntime-web 1.26, las sesiones del `vision_encoder` deben crearse con `graphOptimizationLevel: 'disabled'`, porque en `'basic'` o superior el optimizador falla con un error de inferencia de formas (`Inferred=4 Declared=5`). El resto de grafos carga en `'all'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-s-cells-onnx (este) | no disponible | 1024x1024 | Fidelidad 1.000000 frente al original; sin benchmarks de precisión publicados | MIT | ONNX en Hugging Face |
| facebook/sam2.1-hiera-small | no disponible | 1024x1024 | Base del ajuste; sin datos en la información disponible | no disponible | Hugging Face / PyTorch |
| micro-sam 2.0.2 µSAM2 `hvit_s_cells` (PyTorch) | no disponible | 1024x1024 | Referencia de fidelidad; sin benchmarks publicados aquí | no disponible | Paquete micro-sam |

No se dispone de datos de benchmarks comparativos ni de alternativas adicionales en la información proporcionada.

## Limitaciones y advertencias
- El modelo está especializado en células y núcleos (LIVECell, núcleos 3-D); su rendimiento fuera de microscopía no está documentado.
- Riesgo de alucinación inherente a los modelos de segmentación: las máscaras pueden ser incorrectas en imágenes fuera de distribución o con bajo contraste.
- No es un modelo de lenguaje: no maneja contexto textual ni idiomas.
- Restricción técnica importante: en onnxruntime-web 1.26 el `vision_encoder` exige `graphOptimizationLevel: 'disabled'` para cargar.
- El codificador int8 solo funciona en WASM y no acelera la ejecución; además, el EP WebGPU no soporta matmul int8.
- El decodificador UniSAM2 requiere WebGPU por el tamaño de sus tensores (1,25 GiB para 8 cortes); en WASM agota la memoria.
- La propagación debe replicar el comportamiento de micro-sam: `is_mask_from_pts = false` en todos los fotogramas y descartar las memorias dentro de `num_maskmem` (7) fotogramas al propagar hacia atrás desde la semilla.
- Las etiquetas de indicación deben seguir exactamente el convenio (1 positivo, 0 negativo, 2/3 esquinas de caja, -1 relleno).
- Licencia MIT: permite uso comercial con atribución, pero no se documentan condiciones adicionales del modelo base `facebook/sam2.1-hiera-small` en la información disponible.
- No hay descargas ni valoraciones registradas (0 descargas, 0 likes) y el repositorio es reciente; no existe validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Repositorio ONNX Runtime Web: https://github.com/microsoft/onnxruntime
- Proyecto micro-sam: no disponible en la información proporcionada.
- Artículo de SAM 2: no disponible en la información proporcionada.
- Demos: no disponibles.
