# Hiep3215/HiepOCR-Camera

## Resumen

HiepOCR-Camera es un sistema de visión por computador en tiempo real publicado por el desarrollador Hiep3215 que combina un detector de objetos YOLO26n exportado a ONNX (9,5 MB, 5,5 GFLOPs) con un modelo de visión-lenguaje de propósito general basado en Qwen2.5-VL-3B (3.085.938.688 parámetros en safetensors). El sistema procesa flujos de cámara USB, RTSP o carpetas vigiladas, filtra fotogramas borrosos o redundantes mediante una puerta en Rust (`StreamFrameGate`, con umbral de varianza laplaciana >= 35 y deduplicación dHash), aplica detección de objetos sobre las 80 clases COCO y superpone marcas visuales Set-of-Mark (`#1`, `#2`, ...) con coordenadas antes de pasar la imagen al VLM.

A diferencia de los modelos OCR puros, el modelo acepta indicaciones libres del usuario sobre el flujo en vivo: conteo de objetos, localización espacial, inspección de escena y OCR de carteles o matrículas. Está orientado explícitamente al vietnamita y al inglés, e incluye una implementación de referencia en Rust puro (sin dependencias de Python ni OpenCV) además de un script Python para inferencia en GPU.

El modelo es relevante por su enfoque de pipeline híbrido (detección clásica + VLM generalista) con latencias medidas en una RTX 5080: entre 15,6 y 24,2 ms por fotograma para YOLO26n y entre 0,45 y 1,85 s por fotograma para el VLM. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema y la documentación son todavía muy incipientes (385 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: detector YOLO26n (ONNX) + VLM transformer basado en Qwen2.5-VL-3B |
| Parametros totales | 3.085.938.688 (VLM); YOLO26n: 9,5 MB de pesos ONNX |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 para el VLM en GPU; ONNX para YOLO26n; se menciona GGUF en las etiquetas, sin detalle de variantes |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (VLM), ONNX (YOLO26n), GGUF (etiqueta del repo) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de cuatro etapas encadenadas. La primera es una puerta de filtrado implementada en Rust (`StreamFrameGate`) que descarta fotogramas borrosos (varianza laplaciana inferior a 35) o duplicados (hash dHash), evitando coste de inferencia en el VLM. La segunda es YOLO26n en formato ONNX, un detector de objetos de 9,5 MB y 5,5 GFLOPs que cubre las 80 clases COCO con supresión de no máximos (NMS). La tercera etapa dibuja cajas Set-of-Mark con identificadores numéricos y coordenadas sobre la imagen. La cuarta etapa es un VLM de propósito general con backbone Qwen2.5-VL-3B que recibe la imagen anotada y una indicación libre del usuario.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino específico sobre el backbone Qwen2.5-VL-3B. El autor describe el sistema como una integración de componentes (detector preentrenado + VLM preentrenado) más que como un modelo entrenado desde cero. La innovación técnica destacable es la puerta de filtrado en Rust puro con `ort` (sin Python ni OpenCV), que reduce el coste computacional descartando fotogramas no informativos antes de invocar el VLM, y el uso de Set-of-Mark como mecanismo de grounding visual para que el VLM pueda referirse a objetos concretos por identificador.

## Capacidades

- Detección de objetos en tiempo real sobre 80 clases COCO mediante YOLO26n ONNX.
- Generación de texto y razonamiento visual sobre imágenes anotadas con Set-of-Mark.
- OCR de carteles, señales y matrículas en escenas urbanas, con soporte específico para vietnamita e inglés.
- Respuesta a indicaciones libres del usuario: conteo de objetos, localización espacial, descripción de escena e inspección visual.
- Salida estructurada en JSON para tareas densas de OCR (mencionada en la tabla de latencias).
- Procesamiento de flujos de cámara USB, RTSP y carpetas vigiladas.
- Filtrado de fotogramas borrosos y deduplicación por hash perceptual.
- Implementación de referencia en Rust puro con CLI (`hiepocr_deblur_rs --camera-yolo`) y script Python (`camera_vlm_yolo.py`).
- Soporte de conversación multi-turno (etiqueta `conversational` en el repo).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Vigilancia urbana con conteo de personas y vehículos: el pipeline aplica YOLO26n sobre el flujo RTSP y el VLM responde a indicaciones como "cuenta las personas y describe la escena", aprovechando el filtrado de fotogramas para no procesar imágenes borrosas o estáticas.
- Lectura de señalización viaria y matrículas: el OCR integrado sobre Set-of-Mark permite extraer texto de carteles y vehículos en escenas diurnas y nocturnas, con soporte nativo de vietnamita.
- Control de aforo en interiores: la puerta Rust descarta fotogramas redundantes y el detector cuenta objetos por clase, lo que permite desplegar el sistema en dispositivos con recursos limitados sin invocar el VLM en cada fotograma.
- Asistencia a personas con discapacidad visual: el VLM puede describir la escena y localizar objetos por identificador (`#1`, `#2`) sobre la imagen anotada, con latencias de 0,45 a 1,85 s por fotograma en GPU.
- Inspección de escaparates o inventario visual: el detector localiza productos y el VLM lee etiquetas y precios mediante OCR, generando salidas JSON estructuradas.
- Monitorización de cámaras de tráfico: el sistema procesa flujos RTSP continuos, detecta vehículos y lee matrículas o señales, con la puerta de filtrado reduciendo el coste del VLM en escenas sin cambios.
- Despliegue en entornos Rust embebidos: la implementación `hiepocr_deblur_rs` con `ort` permite integrar el pipeline en servicios Rust sin dependencias de Python ni OpenCV.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados en la información disponible son latencias medidas en una RTX 5080, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Etapa | Latencia | Notas |
|---|---|---|
| YOLO26n ONNX (9,5 MB) | 15,6 – 24,2 ms/fotograma | 80 clases COCO + NMS + Set-of-Mark |
| VLM en GPU (bfloat16) | 0,45 – 1,85 s/fotograma | QA corta ~0,49 s; OCR/JSON denso ~1,85 s |
| Núcleo Rust (`--camera-yolo`) | 6/6 tests unitarios superados | Rust puro con `ort`, sin Python/OpenCV |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, OCRBench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el VLM de 3B en bfloat16: en torno a 6-8 GB, sin dato oficial confirmado en la información disponible.
- GPU recomendadas: RTX 5080 (mediciones oficiales del autor), RTX 4090, A100 o H100 para mayor throughput; el detector YOLO26n puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, el VLM de 3B en bfloat16 es viable en tarjetas con 8 GB o más; el detector ONNX de 9,5 MB es trivial.
- Opciones de despliegue: script Python `camera_vlm_yolo.py` con Hugging Face Transformers; CLI Rust `hiepocr_deblur_rs` con `ort`; se menciona GGUF en las etiquetas del repo, lo que sugiere compatibilidad con llama.cpp/Ollama, aunque no se detalla.
- Latencia y throughput: 15,6-24,2 ms por fotograma para YOLO26n y 0,45-1,85 s por fotograma para el VLM en RTX 5080; el throughput efectivo depende de la tasa de fotogramas que superen la puerta de filtrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiepOCR-Camera | 3,08 B (VLM) + YOLO26n | no disponible | Detección + Set-of-Mark + VLM sobre stream | Apache 2.0 | Hugging Face, código en GitHub |
| Qwen2.5-VL-3B-Instruct | 3 B | no disponible en la información | VLM generalista | Apache 2.0 (según el modelo base) | Hugging Face |
| HiepOCR-3B (mismo autor) | 3 B | no disponible | OCR sobre imágenes estáticas | Apache 2.0 | Hugging Face |
| HiepOCR-1B (mismo autor) | 1 B | no disponible | OCR ligero | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoría (pipelines de OCR en vídeo) no está disponible en la información proporcionada. Frente a Qwen2.5-VL-3B-Instruct, HiepOCR-Camera añade la capa de detección, el filtrado de fotogramas y el grounding Set-of-Mark, pero hereda las capacidades del backbone.

## Limitaciones y advertencias

- El modelo está orientado a vietnamita e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se han publicado evaluaciones de sesgo, robustez ni tasas de alucinación; el VLM puede generar descripciones incorrectas de objetos o texto mal transcrito en escenas complejas.
- La latencia del VLM (0,45-1,85 s por fotograma) limita el uso en aplicaciones que requieran respuesta por debajo de 500 ms.
- El detector YOLO26n cubre solo las 80 clases COCO; objetos fuera de ese vocabulario no se anotarán con Set-of-Mark.
- El repositorio tiene 385 descargas y 0 likes, con documentación escasa; no hay garantía de mantenimiento ni de soporte.
- Aunque la licencia es Apache 2.0, el modelo base Qwen2.5-VL-3B tiene sus propias condiciones que conviene verificar antes de uso comercial.
- No se documenta el comportamiento en flujos con muchas cámaras concurrentes ni el consumo de memoria del núcleo Rust en producción.
- La fecha de creación del repositorio (2026-12-03) y la falta de benchmarks estándar impiden validar las afirmaciones de rendimiento de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hiep3215/HiepOCR-Camera
- Código fuente y motor Rust: https://github.com/hieple241/HiepOCR1
- Modelo de la familia HiepOCR-3B: https://huggingface.co/Hiep3215/HiepOCR
- Modelo de la familia HiepOCR-1B: https://huggingface.co/Hiep3215/HiepOCR-1B
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
