# muscgab/manga-ocr-charspot-nano

## Resumen

`manga-ocr-charspot-nano` es un modelo de OCR especializado en bocadillos de texto de manga japonés, desarrollado por el usuario muscgab. Con solo 1,7 millones de parámetros, es la variante más pequeña de la familia CharSpot (junto a `small`, de 11,0 M, y `base`, de 44,2 M). El modelo resuelve la detección, clasificación y ordenación de lectura de cada carácter dentro de un recorte de bocadillo, devolviendo el texto junto con una caja y una puntuación por carácter.

Su rasgo distintivo es que prescinde de decodificador de texto: en lugar de generar secuencias autoregresivamente, clasifica cada carácter en una rejilla de 196 celdas y predice el orden de lectura. Esto lo hace extremadamente rápido (6,29 ms por imagen en una CPU Xeon 6148 con 8 hilos y 5,2 ms en GPU RTX 2080 Ti con PyTorch) y con un peso de apenas 6,9 MB en ONNX FP32, lo que facilita el despliegue en entornos con recursos limitados.

Es relevante ahora porque ofrece una alternativa de muy bajo coste computacional para pipelines de digitalización de manga a gran escala, donde el coste por página domina el presupuesto de inferencia. Está pensado principalmente para texto impreso, no manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector y clasificador de caracteres sin decodificador de texto, sobre rejilla de 196 celdas |
| Parametros totales | 1,7 M (1.703.269 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; presupuesto de entrada de 196 celdas |
| Tipos de cuantizacion | FP32 (ONNX y PyTorch) y 8 bits `MatMulNBits` (`model_q8.onnx`) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_gpu.onnx`, `model_q8.onnx`, `model.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un CharSpot, una arquitectura de reconocimiento de caracteres que trabaja sobre una rejilla de 196 celdas: detecta cada carácter del recorte, lo clasifica contra un vocabulario de 6.817 caracteres y predice su orden de lectura, sin recurrir a un decodificador de texto autoregresivo. El umbral de decodificación configurado es `heat > 0.30`, según `config.json`. La salida incluye, por cada carácter, el propio carácter, su caja delimitadora y una puntuación de confianza.

El entrenamiento utiliza el conjunto de datos `JustANormalTinkerer/animetext-ocr`. Los detalles completos de entrenamiento se remiten al informe técnico del repositorio (`nano/TECHNICAL_REPORT.md`) y al README de `nano/` en GitHub. No se dispone de información sobre composición exacta del dataset, número de tokens o técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento de texto japonés en bocadillos de manga recortados, incluyendo detección de cada carácter.
- Clasificación de caracteres contra un vocabulario de 6.817 caracteres con política de normalización.
- Predicción del orden de lectura de los caracteres detectados.
- Salida estructurada con carácter, caja delimitadora y puntuación por carácter (`ocr.read()`).
- Inferencia rápida en CPU y GPU mediante múltiples formatos (ONNX FP32, ONNX 8 bits, PyTorch).
- Soporte de integración como paquete Python (`manga_ocr_charspot`) y como CLI (`manga-ocr-charspot`).
- No dispone de soporte de tool calling, agentes, visión general ni audio; su ámbito es exclusivamente image-to-text para texto impreso en japonés.

## Casos de uso

- Digitalización masiva de bibliotecas de manga: el modelo procesa cada bocadillo recortado en unos 6 ms en CPU, lo que permite transcribir miles de páginas en horas con hardware modesto.
- Pipelines de publicación de catálogos manga: para obtener el texto de los bocadillos de ediciones impresas escaneadas y almacenarlo como texto indexable junto con las coordenadas de cada carácter.
- Indexación y búsqueda de contenido: los índices generados con `ocr.read()` permiten búsquedas textuales y resaltado a nivel de carácter sobre las páginas originales.
- Herramientas de accesibilidad para lectores: extracción de texto para lectores de pantalla o para generar versiones en texto de obras en japonés, aprovechando la salida por carácter y su posición.
- Prerrequisito para traducción automática: como detector/clasificador previo que produce el texto y las cajas de caracteres, integrándose con una etapa de traducción y re-composición de bocadillos.
- Procesamiento en dispositivos de borde: el peso de 2,2 MB en `model_q8.onnx` (ARM64) permite ejecutar OCR en portátiles Apple Silicon o dispositivos ARM sin GPU dedicada.
- Análisis de corpus literarios japoneses: extracción de diálogo para estudios de frecuencia de personajes, kanji y vocabulario en obras de manga.

## Benchmarks y rendimiento

Datos publicados por el autor (JMangaBench_Read v1.3.3, 7.789 bocadillos, y JMangaBench_Hard v1.1, 2.980 bocadillos; ONNX FP32 por defecto):

| Metrica | `base` (44,2M) | `small` (11,0M) | `nano` (1,7M) |
|---|---|---|---|
| Parametros | 44,2 M | 11,0 M | 1,7 M |
| ONNX FP32 por defecto | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.3 Composite ↑ | 98,42 | 97,17 | 95,75 |
| Read v1.3.3 CER % ↓ | 0,95 | 1,37 | 2,14 |
| Read v1.3.3 EM % ↑ | 94,84 | 92,37 | 89,40 |
| EM impreso / no impreso % ↑ | 96,97 / 88,28 | 96,49 / 79,71 | 95,59 / 70,35 |
| EM horizontal % ↑ (439 bocadillos) | 87,70 | 75,40 | 65,83 |
| JMB-Hard v1.1 Score ↑ | 96,23 | 90,30 | 85,33 |
| JMB-Hard v1.1 CER % ↓ | 4,36 | 11,01 | 17,47 |
| JMB-Hard v1.1 EM % ↑ | 89,56 | 75,17 | 66,04 |
| CPU M1 Pro (fp32, 8T / 4T) ↓ | 75,4 / — ms | 24,7 / 26,4 ms | 6,96 / 6,54 ms |
| CPU Xeon 6148 (fp32, 8T) ↓ | 68,1 ms | 21,9 ms | 6,29 ms |
| GPU RTX 2080 Ti (PyTorch) ↓ | 3,70 ms | 7,2 ms | 5,2 ms |
| GPU RTX 2080 Ti (ONNX CUDA EP) ↓ | 15,2 ms | 10,7 ms | 9,3 ms |

Rendimiento por variante de fichero (nano): `model_fp32.onnx` 6,54 ms (M1 Pro, 4T) / 6,29 ms (Xeon 6148) / 26,4 ms (2080 Ti CUDA EP), EM 89,40 % / Hard 66,04 %; `model_gpu.onnx` 6,28 ms / 8,39 ms / 9,3 ms, mismos EM; `model_q8.onnx` 5,74 ms (M1 Pro, 4T) / 12,9 ms (Xeon), EM 89,27 % / Hard 65,94 %; `model.safetensors` 5,2 ms en PyTorch GPU, EM 89,40 % / Hard 66,04 %.

## Requisitos de hardware

- VRAM estimada: mínima. El modelo pesa 6,9 MB en FP32 y 2,2 MB en 8 bits; requiere solo unos pocos cientos de MB en ejecución incluyendo activaciones y runtime.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch o CUDA EP de ONNX Runtime (el autor mide con RTX 2080 Ti). En entorno Apple Silicon se recomienda `model_q8.onnx` en ARM64.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, e incluso en CPU y dispositivos ARM sin GPU.
- Opciones de despliegue: paquete Python `manga-ocr-charspot` (con extra `[cpu]`), ONNX Runtime (CPU, CUDA EP), PyTorch (`model.safetensors`) y CLI `manga-ocr-charspot`.
- Latencia estimada: 6–7 ms por imagen en CPU (M1 Pro y Xeon 6148 con 4–8 hilos); 5,2 ms en RTX 2080 Ti con PyTorch y 9,3 ms con ONNX CUDA EP.
- Throughput estimado: alrededor de 150–160 imágenes por segundo en CPU Xeon 6148 a 6,29 ms por imagen; con GPU NVIDIA PyTorch, en torno a 190 imágenes por segundo a 5,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Peso FP32 | EM Read v1.3.3 | EM JMB-Hard | CPU (Xeon 6148) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `manga-ocr-charspot-nano` | 1,7 M | 6,9 MB | 89,40 % | 66,04 % | 6,29 ms | Apache-2.0 | Hugging Face |
| `manga-ocr-charspot-small` | 11,0 M | 44,0 MB | 92,37 % | 75,17 % | 21,9 ms | Apache-2.0 | Hugging Face |
| `manga-ocr-charspot-base` | 44,2 M | 176,9 MB | 94,84 % | 89,56 % | 68,1 ms | Apache-2.0 | Hugging Face |

Los tres modelos pertenecen al mismo repositorio y usan la misma metodología de evaluación (JMangaBench_Read v1.3.3 y JMangaBench_Hard v1.1). No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión inferior en texto no impreso: EM de 70,35 % frente a 95,59 % en impreso en el conjunto Read v1.3.3, y EM de 65,83 % en orientación horizontal. Poco adecuado para manuscrito.
- Rendimiento notablemente inferior en el conjunto difícil: 66,04 % EM y 17,47 % CER en JMB-Hard v1.1, frente al 89,56 % EM del modelo `base`.
- Solo japonés: el modelo no soporta otros idiomas (tag `ja`).
- Vocabulario cerrado de 6.817 caracteres con política de normalización: los caracteres fuera de ese vocabulario no podrán reconocerse correctamente.
- `model_q8.onnx` no debe usarse en CPU x86 sin VNNI por su menor velocidad; requiere `onnxruntime>=1.18`.
- Licencia Apache-2.0: permite uso comercial, pero la procedencia de los datos se documenta en `NOTICE.md`, que conviene revisar antes de distribuir derivados.
- No se dispone de información sobre sesgos o tasas de alucinación específicas más allá de las métricas de error de carácter y coincidencia exacta publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Repositorio GitHub (código y documentación): https://github.com/muscgab/manga-ocr-charspot
- Informe técnico (`nano` / v1): https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- README de `nano` en GitHub: https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/README.md
- Sección de benchmarks en GitHub: https://github.com/muscgab/manga-ocr-charspot#benchmarks
- JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Colección de la familia CharSpot: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Variante `base`: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Variante `small`: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
