# Lucasgitguy-co/Xiaomi-OCR-0-Mirage

## Resumen

Xiaomi-OCR-0-Mirage es un empaquetado del modelo Xiaomi-OCR-0 (desarrollado por Xiaomi Research) publicado por el usuario Lucasgitguy-co en Hugging Face. No se trata de un reentrenamiento: los pesos del modelo base se mantienen byte a byte idénticos a la revisión `bbd8cf8`, y el aporte del autor consiste en un script (`mirage_ocr.py`) que añade detección de cajas de texto mediante Mirage, un detector de 54 millones de parámetros de Cactus Compute, junto con un conjunto de variantes cuantizadas (MLX y GGUF) evaluadas de forma sistemática.

El modelo es un sistema de OCR y parsing de documentos de tipo image-text-to-text, con arquitectura Qwen3.5 y 873 millones de parámetros totales. Resuelve tareas de extracción de texto en imágenes (markdown con tablas en formato OTSL y fórmulas en LaTeX, texto plano, extracción de información clave como JSON y respuesta a preguntas sobre la imagen). Es relevante porque ofrece una receta reproducible de cuantización con métricas publicadas por variante, algo poco habitual en modelos OCR de este tamaño.

La ficha se centra en el checkpoint BF16 de referencia (1.75 GB), que sirve como base de comparación para las versiones MLX y GGUF del mismo autor. El modelo base original es de Xiaomi Research y la licencia del conjunto es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text, familia qwen3_5 |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia), MLX 6-bit, MLX 4-bit, GGUF Q8_0, Q6_K, Q4_K_M, con y sin imatrix de texto; mmproj F16/Q8_0 |
| Idiomas soportados | no disponible (Mirage lee solo escritura latina; el modelo base no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo base Xiaomi-OCR-0 emplea una arquitectura transformer multimodal de la familia qwen3_5, con 873 millones de parámetros, orientada a la lectura de imágenes y la generación de texto estructurado. El checkpoint publicado aquí no modifica los pesos: el `model.safetensors` tiene sha256 `d4551e9f6127ac9e35cff7b4f7a72a90410e03e6c8676a36f0e2b7eaeb5d5348` e idéntico a la revisión `bbd8cf8` del modelo original. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación del empaquetado es externa al modelo: Mirage (Cactus Compute, Apache-2.0) es un detector y lector de texto de 54 millones de parámetros cuyo forward pass y código de entrenamiento no son públicos, por lo que no puede fusionarse ni destilarse dentro de Xiaomi-OCR-0. Se ejecuta en paralelo dentro de `mirage_ocr.py`: con `--json`, cada línea de salida recibe la caja de Mirage cuyo texto coincide mejor (ratio difuso ≥ 70) en coordenadas 0–1000, mientras que el texto siempre proviene de Xiaomi-OCR-0. La opción `--zoom` (recorte y reescalado de la región con texto, solo en fotos) se probó sobre las 1000 preguntas de OCRBench y empeoró el resultado global (843 → 802) y el de Scene Text-centric VQA (167 → 162 de 200), por lo que está desactivada por defecto. Además, Mirage solo lee escritura latina y no detectó texto en 163 de 1000 imágenes de OCRBench que sí lo contienen, así que nunca se usa para decidir que una imagen está vacía.

## Capacidades

- OCR de documentos: conversión de páginas a markdown, con tablas en formato OTSL y fórmulas en LaTeX (`--task doc`).
- Extracción de texto plano de imágenes (`--task text`).
- Extracción de información clave estructurada como JSON a partir de un esquema (`--task kie --schema schema.json`).
- Respuesta a preguntas sobre el contenido de una imagen (`--task ask --question`).
- Generación de cajas de texto por línea en coordenadas 0–1000 cuando se usa `--json` con Mirage.
- Ejecución en Apple Silicon (MPS), CUDA y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, audio ni visión general más allá del OCR.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos estructurados con `--task kie` y un esquema JSON; los resultados publicados en CORD v2 (F1 de 78,18 en BF16) permiten estimar la calidad antes de integrarlo en un pipeline contable.
- Conversión de PDFs escaneados a markdown: `--task doc` genera tablas en OTSL y fórmulas en LaTeX, adecuado para ingestión de documentación técnica en sistemas de recuperación.
- Indexación de archivos históricos: con 873 millones de parámetros y 1,75 GB en BF16, se puede desplegar en una sola GPU consumer o en CPU para procesar lotes nocturnos sin infraestructura dedicada.
- Extracción de datos de formularios: `--task kie` con un esquema propio permite mapear campos de formularios administrativos a JSON para su validación automática.
- Asistencia en atención al cliente sobre capturas: `--task ask` responde preguntas concretas sobre una imagen enviada por el usuario (por ejemplo, el importe de una factura) sin necesidad de un pipeline OCR separado.
- Anotación de documentos con coordenadas: `--json` añade cajas por línea (coordenadas 0–1000) útiles para resaltar regiones en visores o para tareas de verificación humana, con la salvedad de que Mirage solo cubre escritura latina.
- Despliegue en Mac: la variante MLX 6-bit (833 MB) puntúa 846 en OCRBench, tres puntos por encima del BF16 de referencia, lo que la hace adecuada para prototipado local en Apple Silicon.
- Procesamiento en entornos con poca memoria: la variante GGUF Q4_K_M (747 MB) mantiene 841 en OCRBench, aunque su CORD F1 cae a 75,63, por lo que conviene reservarla a tareas de texto y no a extracción de campos.

## Benchmarks y rendimiento

Resultados publicados por el autor. OCRBench sobre las 1000 preguntas con la regla oficial de subcadena; NED de documentos sobre 100 páginas de OmniDocBench (50 inglés, 50 chino), aproximación no oficial; CORD v2 sobre 100 recibos con F1 de campo. Misma imagen preparada (redimensionado de Xiaomi a 2048 en el lado largo, rejilla de 32 px), prompt sin thinking, decodificación greedy y sin penalización de repetición.

| Versión | Bytes | OCRBench (/1000) | NED docs ↓ | CORD F1 | Igual que BF16 (OCRBench / docs / CORD) |
|---|---:|---:|---:|---:|---|
| MLX BF16 (referencia) | 1.726.071.379 | 843 | 0,0829 | 77,55 | referencia |
| transformers BF16 (pesos originales) | 1.766.940.039 | 843 (+0) | 0,0823 (-0,0006) | 78,18 (+0,63) | 96% / 80% / 87% |
| MLX 6-bit plain | 833.276.908 | 846 (+3) | 0,0844 (+0,0015) | 77,67 (+0,12) | 93% / 75% / 65% |
| MLX 4-bit DWQ | 645.299.748 | 831 (-12) | 0,0888 (+0,0059) | 78,58 (+1,03) | 84% / 50% / 26% |
| MLX 4-bit plain | 645.303.148 | 836 (-7) | 0,0877 (+0,0048) | 77,23 (-0,32) | 84% / 50% / 22% |
| GGUF BF16 + mmproj F16 | 1.762.648.800 | 843 (+0) | 0,0831 (+0,0002) | 78,07 (+0,52) | 94% / 71% / 89% |
| GGUF Q8_0 + mmproj Q8_0 | 949.514.976 | 847 (+4) | 0,0836 (+0,0007) | 78,10 (+0,55) | 94% / 70% / 83% |
| GGUF Q6_K + mmproj F16 | 851.526.880 | 842 (-1) | 0,0823 (-0,0006) | 77,70 (+0,15) | 92% / 69% / 77% |
| GGUF Q4_K_M + mmproj F16 | 746.889.952 | 841 (-2) | 0,0912 (+0,0083) | 75,63 (-1,92) | 88% / 63% / 25% |
| GGUF Q6_K (text imatrix) + mmproj F16 | 851.527.104 | 844 (+1) | 0,0834 (+0,0005) | 77,55 (+0,00) | 93% / 70% / 73% |
| GGUF Q4_K_M (text imatrix) + mmproj F16 | 746.890.176 | 841 (-2) | 0,0908 (+0,0079) | 77,18 (-0,37) | 88% / 59% / 33% |
| MLX BF16 + Mirage zoom | 1.726.071.379 | 802 (-41) | 0,0829 (+0,0000) | 77,55 (+0,00) | 90% / 100% / 100% |

El autor advierte que, con n = 1000, el error estándar de OCRBench es de aproximadamente ±1,2 puntos (12 preguntas), por lo que diferencias de pocas preguntas son ruido. La regla de aceptación, fijada antes de puntuar candidatos, exigía OCRBench a 10 preguntas del BF16, NED de documentos como máximo 0,010 peor, CORD F1 como máximo 1,0 punto peor y que cada fichero necesario para ejecutar ocupase como máximo 10^9 bytes. El intento de destilación tipo DWQ no funcionó: superó a la cuantización 4-bit simple en solo 1 de 3 benchmarks y la ejecución de 6 bits divergió; todas las cuantizaciones publicadas son simples.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en BF16 (pesos de 1,75 GB más overhead de activaciones), en torno a 1 GB para Q8_0, 850 MB para Q6_K y 750 MB para Q4_K_M.
- GPU recomendadas: cualquier GPU con 2 GB o más de memoria para BF16; A100 y H100 funcionan pero están sobredimensionadas para 873 millones de parámetros. Una RTX 4090 o RTX 3060 de 12 GB es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más; el modelo puede ejecutarse incluso en CPU.
- Opciones de despliegue: transformers 5.17.0 con torch 2.14.0 y torchvision 0.29.0 (backend de referencia), llama.cpp mediante los GGUF publicados, MLX en Apple Silicon (MPS) y CPU. El script requiere `cactus-compute==4.2.0`, `rapidfuzz`, `pillow` y `huggingface_hub`.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad, solo de calidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos OCR en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo y a su base.

| Modelo | Parámetros | Contexto | OCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0-Mirage (BF16) | 873 M | no disponible | 843 | Apache-2.0 | Hugging Face |
| Xiaomi-OCR-0 (base) | 873 M | no disponible | no disponible (el autor cita 84,6 reportado por Xiaomi) | Apache-2.0 | Hugging Face |
| Xiaomi-OCR-0-Mirage-MLX | 873 M | no disponible | 843–846 según cuantización | Apache-2.0 | Hugging Face |
| Xiaomi-OCR-0-Mirage-GGUF | 873 M | no disponible | 841–847 según cuantización | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Mirage solo lee escritura latina y no detectó texto en 163 de 1000 imágenes de OCRBench que sí lo contienen; nunca debe usarse para concluir que una imagen está vacía.
- La opción `--zoom` degrada el rendimiento global (843 → 802 en OCRBench) y está desactivada por defecto; no debe activarse sin validación propia.
- El forward pass y el código de entrenamiento de Mirage no son públicos, por lo que no puede auditarse, fusionarse ni destilarse dentro del modelo; se ejecuta como componente externo.
- El paquete `cactus-compute` envía contadores de uso anónimos salvo que se defina `CACTUS_TELEMETRY=0`; el script lo desactiva, pero conviene verificarlo en entornos corporativos.
- Las cuantizaciones 4-bit pierden fidelidad en extracción de campos: CORD F1 cae a 75,63 (Q4_K_M) y la coincidencia carácter a carácter con BF16 baja al 22–25% en CORD.
- La evaluación de documentos es una aproximación (NED sobre 100 páginas), no la puntuación oficial de OmniDocBench.
- No se declaran idiomas soportados en la model card; el rendimiento en idiomas distintos del inglés y el chino no está documentado.
- Riesgo de alucinación en campos no presentes en la imagen: el modelo puede generar valores plausibles al usar `--task kie`; conviene validar la salida contra el esquema.
- La licencia Apache-2.0 cubre los pesos de Xiaomi-OCR-0 y el script, pero Mirage se descarga por separado desde `Cactus-Compute/mirage` bajo su propia licencia (Apache-2.0) y revisión fijada.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros, no una publicación oficial de Xiaomi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Mirage (Cactus Compute): https://huggingface.co/Cactus-Compute/mirage
