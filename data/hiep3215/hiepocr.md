# Hiep3215/HiepOCR

## Resumen

HiepOCR-3B es un modelo de visión-lenguaje (VLM) especializado en reconocimiento óptico de caracteres (OCR) de extremo a extremo para documentos vietnamitas. Lo desarrolla el autor independiente Hiep3215 y resuelve un problema concreto: la transcripción fiable de escritura manuscrita a página completa, tablas estructuradas en Markdown y extracción JSON con esquema estricto en documentos administrativos de Vietnam (tamaño A4, albaranes postales, tarjetas de identidad ciudadana). Es relevante porque reduce drásticamente el error de carácter (CER) frente a modelos generalistas del mismo rango de parámetros en este dominio específico.

El modelo parte de una arquitectura InternVL de tipo transformer multimodal, con aproximadamente 3.700 millones de parámetros totales según los pesos safetensors publicados. Se distribuye con licencia Apache 2.0 y soporta vietnamita e inglés. La longitud de contexto no está especificada en la información disponible.

El ecosistema se completa con una familia de modelos (una variante de 1B para edge y una variante de cámara basada en YOLO26n) y con un motor de pre/post-procesado escrito en Rust puro que incluye detección de desenfoque, deblurring adaptativo con NAFNet v2 y un corrector ortográfico basado en un diccionario de 63 provincias vietnamitas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | InternVL (transformer multimodal, visión-lenguaje) |
| Parámetros totales | 3.712.637.952 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye GGUF y ONNX) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

HiepOCR-3B se construye sobre la arquitectura InternVL, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto. El modelo base declarado es `Vintern-3B-R-beta`, sobre el que se ha realizado un ajuste específico para OCR vietnamita, escritura manuscrita y comprensión de documentos. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacable no está en el modelo en sí, sino en el pipeline que lo acompaña: el motor `HiepOCR1` en Rust implementa una compuerta de desenfoque basada en varianza laplaciana y Tenengrad (umbral `lap_var < 120.0`), un módulo de deblurring adaptativo NAFNet v2 exportado a ONNX con mezcla `alpha = 0.65 / 0.35`, y un corrector `VnPostalCorrector` que combina distancia de Levenshtein ponderada (`0.35`) con un diccionario de 63 provincias. Este enfoque híbrido modelo + preprocesado es lo que explica las métricas de error tan bajas en tablas y JSON.

## Capacidades

- Reconocimiento de escritura manuscrita vietnamita a página completa, con reducción de CER del 72,33 % al 10,78 % frente al modelo base.
- Extracción de tablas estructuradas en formato Markdown con CER del 0,00 % en el conjunto de evaluación de tablas no vistas.
- Extracción JSON con esquema estricto (100 % de validez de esquema, 20/20) en albaranes postales.
- Extracción de líneas completas en tarjetas de identidad ciudadana (CCCD), preservando 13/13 líneas sin descartes.
- Comprensión de documentos (DocVQA, InfoVQA) y gráficos (ChartQA).
- Respuesta a preguntas sobre imágenes de texto (TextVQA, ViTextVQA, vi-MTVQA).
- Capacidad conversacional multi-turno en tareas de imagen-a-texto.
- Soporte de prompts en vietnamita e inglés.
- Integración con el pipeline Rust para captura desde cámara, con detección YOLO26n en la variante Camera.

## Casos de uso

- Digitalización de formularios manuscritos: el modelo transcribe páginas completas de escritura vietnamita con un CER del 10,78 %, adecuado para archivos administrativos y registros históricos donde el OCR tradicional falla.
- Extracción de datos de albaranes postales: genera JSON con esquema estricto (remitente, destinatario, dirección, teléfono, código de seguimiento) con validez del 100 %, integrable directamente en sistemas de logística.
- Procesamiento de tarjetas de identidad ciudadana: extrae las 13 líneas de una CCCD sin descartes, útil para onboarding digital y verificación KYC en servicios financieros vietnamitas.
- Conversión de tablas a Markdown: transforma tablas escaneadas o fotografiadas en Markdown estructurado con error cero en el conjunto de prueba, para migración de documentación a wikis o bases de conocimiento.
- Captura móvil con preprocesado: la compuerta de desenfoque y el deblurring NAFNet permiten usar el modelo con fotos de cámara de móvil en campo, rechazando imágenes borrosas antes de la inferencia.
- Atención al cliente sobre documentos: responder preguntas sobre facturas, contratos o formularios escaneados en vietnamita, con soporte de DocVQA (67,6) y ChartQA (67,7).
- Despliegue en edge: la variante de 1B permite ejecutar OCR en dispositivos con recursos limitados, mientras la de 3B se reserva para servidores.

## Benchmarks y rendimiento

| Modelo | Tabla Markdown (20) | JSON estricto (20) | Handwriting página completa (20) | ViTextVQA (20) |
|---|---|---|---|---|
| HiepOCR-3B (v5) | 0,0000 (0,00 %) · 20/20 | 0,0000 (0,00 %) · 20/20 | 0,1078 (10,78 %) | 1,0869 |
| HiepOCR-1B (v2) | 0,0007 (0,07 %) · 20/20 | 0,0467 (4,67 %) · 20/20 | 0,8116 | 1,0686 |
| Vintern-3B-R-beta | 0,1166 (11,66 %) · 20/20 | 0,0000 · 20/20 | 0,7233 (72,33 %) | 0,7761 |
| Qwen2.5-VL-3B-Instruct | 0,3701 (37,01 %) · 20/20 | 0,0746 (7,46 %) · 20/20 | 0,3934 (39,34 %) | 1,1603 |
| Qwen2-VL-2B-Instruct | 0,0623 (6,23 %) · 20/20 | 0,1138 (11,38 %) · 20/20 | 2,1068 | 1,9354 |

| Benchmark | Split | HiepOCR-1B (v2) | Vintern-3B-R-beta | HiepOCR-3B (v4) | HiepOCR-3B (v5) |
|---|---|---|---|---|---|
| vi-MTVQA | 250 | 44,1 | 48,4 | 47,7 | 49,6 |
| DocVQAval | 300 | 56,6 | 65,1 | 64,4 | 67,6 |
| InfoVQAval | 300 | 40,2 | 50,4 | 49,8 | 49,3 |
| TextVQAval | 300 | 55,9 | 63,8 | 63,0 | 63,2 |
| ChartQAtest | 300 | 52,0 | 65,0 | 63,3 | 67,7 |
| OCRBench | 1000 | 635 | 709 | 693 | 703 |

Evaluado en NVIDIA RTX 5080 (16 GB), `bfloat16`, decodificación greedy determinista (`do_sample=False`, `max_new_tokens=1024`).

## Requisitos de hardware

- VRAM estimada para inferencia: en `bfloat16` el modelo de 3,7B requiere aproximadamente 8 GB solo para pesos, más el codificador visual y el KV cache; una RTX 5080 de 16 GB se usó para la evaluación oficial.
- GPU recomendadas: RTX 4090, RTX 5080, A100, H100 para despliegue en producción; RTX 3090 o 4080 para desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en `bfloat16`; con cuantización GGUF (Q4/Q8) podría caber en 8-12 GB, aunque la información disponible no detalla los niveles de cuantización publicados.
- Opciones de despliegue: transformers (librería declarada), ONNX Runtime (pesos ONNX incluidos), llama.cpp u Ollama para los pesos GGUF, y el pipeline Rust `HiepOCR1` para pre/post-procesado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Handwriting CER | Tabla Markdown CER | Licencia |
|---|---|---|---|---|---|
| HiepOCR-3B | 3,7B | no disponible | 10,78 % | 0,00 % | Apache 2.0 |
| Vintern-3B-R-beta | 3B | no disponible | 72,33 % | 11,66 % | no disponible |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | 39,34 % | 37,01 % | Apache 2.0 |
| Qwen2-VL-2B-Instruct | 2B | no disponible | 210,68 % | 6,23 % | Apache 2.0 |

HiepOCR-3B supera claramente a los modelos generalistas en escritura manuscrita vietnamita y tablas, aunque queda por detrás de Vintern-3B-R-beta en InfoVQA, TextVQA y OCRBench global, y por detrás de Qwen2.5-VL-3B en ViTextVQA.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para vietnamita y documentos administrativos; su rendimiento en otros idiomas o dominios no está documentado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: como todo VLM generativo, puede producir contenido plausible pero incorrecto en documentos degradados o con tablas complejas; la validación de esquema JSON mitiga parte del riesgo.
- Dependencia del pipeline: muchas de las métricas destacadas (CER 0,00 % en tablas, 13/13 líneas en CCCD) se obtienen con el preprocesado Rust (blur gate, NAFNet, corrector postal); sin ese pipeline el rendimiento puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Vintern-3B-R-beta`, que no está indicada en la información disponible.
- Contexto e idioma: la longitud de contexto no está publicada; el soporte se limita a vi y en.
- Tamaño del repo: 152,5 GB, lo que implica una descarga considerable si se incluyen todos los formatos (safetensors, ONNX, GGUF).
- Métricas con muestras pequeñas: varios benchmarks usan 20 muestras, por lo que la significación estadística es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Hiep3215/HiepOCR
- Repositorio GitHub (Rust core + NAFNet v2 + pipeline de cámara): https://github.com/hieple241/HiepOCR1
- Modelo 1B edge: https://huggingface.co/Hiep3215/HiepOCR-1B
- Modelo Camera (YOLO26n + VLM general): https://huggingface.co/Hiep3215/HiepOCR-Camera
