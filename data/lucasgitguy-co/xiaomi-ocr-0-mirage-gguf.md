# Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF

## Resumen

Xiaomi-OCR-0-Mirage-GGUF es una conversión a formato GGUF del modelo Xiaomi-OCR-0 de Xiaomi Research, un modelo de visión-lenguaje especializado en OCR y parseo de documentos. El repositorio lo publica Lucasgitguy-co, un tercero que no pertenece a Xiaomi, y combina los pesos cuantizados del modelo base con un pipeline externo llamado Mirage (desarrollado por Cactus Compute) para la detección de cajas de texto. El modelo resuelve el problema de extraer texto e información estructurada de imágenes de documentos, recibos y capturas, y su relevancia actual radica en que ofrece capacidades de OCR de alta calidad en menos de 1 GB, ejecutable en llama.cpp sobre hardware de consumo.

La arquitectura subyacente es la del modelo original de Xiaomi (no se detalla en la información disponible), con 949.514.976 parámetros totales según los safetensors. El contexto de inferencia recomendado en la configuración de llama-server es de 16.384 tokens. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repo ocupa 5,6 GB e incluye varias cuantizaciones (Q8_0, Q6_K, Q4_K_M) más el archivo de proyección multimodal (mmproj).

La propuesta diferencial del repositorio es la evaluación rigurosa: el autor documenta OCRBench, distancia de edición en documentos y F1 en CORD para cada cuantización, comparando contra la referencia BF16. La cuantización Q8_0 recomendada alcanza un OCRBench de 847 frente a los 843 del BF16, lo que indica que la cuantización no degrada el rendimiento de forma apreciable. Mirage se usa únicamente para asignar coordenadas de cajas a las líneas de texto, nunca para decidir si una imagen contiene texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Xiaomi-OCR-0; visión-lenguaje para OCR) |
| Parámetros totales | 949.514.976 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en llama-server) |
| Tipos de cuantización | Q8_0, Q6_K, Q6_K-imat, Q4_K_M-imat; mmproj en Q8_0 y F16 |
| Idiomas soportados | No disponible (Mirage lee solo escritura latina; el modelo base no especifica idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Xiaomi-OCR-0 ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta el repositorio es el proceso de conversión: los pesos originales en la revisión `bbd8cf8` se convirtieron con el conversor de llama.cpp (commit `1b6935b`) y se cuantizaron con la build 12359 de llama.cpp. Las cuantizaciones con sufijo `-imat` usan una imatrix calibrada solo con texto (llama-imatrix no acepta entrada de imagen), generada a partir de las propias respuestas del modelo BF16.

Una innovación destacable documentada es el intento de destilación DWQ (entrenamiento de las escalas de cuantización de 4 bits contra el modelo BF16), que el autor reporta que no funcionó: superó al cuantizado plano de 4 bits en solo 1 de 3 benchmarks y la variante de 6 bits divergió. Por ello, todas las cuantizaciones publicadas son planas. El pipeline Mirage añade detección de cajas de texto mediante un modelo de 54M parámetros que corre junto al modelo principal en `mirage_ocr.py`, sin fusionarse ni destilarse (su código de entrenamiento y forward pass no son públicos).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, recibos y capturas.
- Parseo de documentos con salida de texto estructurado y coordenadas de cajas (0–1000) cuando se usa `--json`.
- Extracción de campos con esquema, validada en CORD v2 (recibos) con F1 de campo.
- Procesamiento de imágenes con redimensionado propio de Xiaomi (lado largo 2048, rejilla de 32 px).
- Modo thinking desactivable mediante `chat_template_kwargs` con `enable_thinking: false` (etiquetas think en la model card).
- API compatible con OpenAI a través de `llama-server`.
- Tareas de documento (`--task doc`) y de imagen general mediante el pipeline Mirage.
- No se documentan capacidades de tool calling, agentes, audio ni visión general más allá del OCR.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos estructurados con un esquema tipo CORD (F1 de 78,10 en Q8_0), adecuado para pipelines contables que necesitan datos tabulares a partir de imágenes.
- Procesamiento de documentos escaneados en lote: con 16.384 tokens de contexto y salida de texto normalizado (distancia de edición 0,0836), sirve para convertir páginas de PDF a texto plano con calidad cercana al BF16.
- Extracción de texto con coordenadas para reconstrucción de layout: la opción `--json` asigna a cada línea la caja de Mirage con mayor similitud (ratio difuso ≥ 70), útil para reflow de documentos o para anotar regiones en visores.
- OCR en dispositivos de borde: con archivos por debajo de 1 GB (Q8_0: 949.514.976 bytes), cabe en equipos con poca VRAM o incluso en CPU vía llama.cpp, lo que permite desplegarlo en portátiles o servidores modestos.
- Automatización de atención al cliente con capturas: el modelo puede leer capturas de pantalla o imágenes enviadas por usuarios y devolver el texto extraído a través de una API compatible con OpenAI, integrándose en flujos de ticketing.
- Verificación de documentos en procesos KYC: la combinación de OCR y cajas permite localizar y leer campos concretos de documentos de identidad o contratos, con la salvedad de que Mirage solo detecta escritura latina.
- Preprocesado para pipelines RAG: convertir documentos escaneados a texto limpio antes de indexarlos en un sistema de recuperación, usando la cuantización Q6_K como compromiso entre tamaño (851 MB) y calidad (OCRBench 842).

## Benchmarks y rendimiento

| Versión | Bytes | OCRBench (/1000) | Dist. edición doc ↓ | CORD F1 |
|---|---:|---:|---:|---:|
| MLX BF16 (referencia) | 1.726.071.379 | 843 | 0,0829 | 77,55 |
| transformers BF16 (pesos upstream) | 1.766.940.039 | 843 | 0,0823 | 78,18 |
| GGUF Q8_0 + mmproj Q8_0 | 949.514.976 | 847 | 0,0836 | 78,10 |
| GGUF Q6_K-imat + mmproj F16 | 851.527.104 | 844 | 0,0834 | 77,55 |
| GGUF Q6_K + mmproj F16 | 851.526.880 | 842 | 0,0823 | 77,70 |
| GGUF Q4_K_M-imat + mmproj F16 | 746.890.176 | 841 | 0,0908 | 77,18 |

El autor advierte que OCRBench con n = 1000 tiene un error estándar de aproximadamente ±1,2 puntos, por lo que diferencias de pocas preguntas son ruido. La regla de aceptación pre-registrada exigía OCRBench dentro de 10 preguntas del BF16, distancia de edición de documento como máximo 0,010 peor, CORD F1 como máximo 1,0 punto peor y archivos de como máximo 10^9 bytes. La opción de zoom de Mirage se probó en las 1000 preguntas de OCRBench: el rendimiento global bajó de 843 a 802 y el Scene Text-centric VQA de 167 a 162 sobre 200, por lo que está desactivada por defecto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos del modelo en Q8_0 (949.514.976 bytes) más el mmproj; en la práctica, unos 2–4 GB contando el contexto de 16.384 tokens y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor midió con `llama-server` sobre Apple Silicon con Metal. Funciona también en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en equipos Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`), con API compatible con OpenAI; el pipeline Mirage requiere `cactus-compute==4.2.0`, `rapidfuzz`, `pillow` y `huggingface_hub`.
- Latencia y throughput: no disponibles; el autor no publica medidas de latencia ni tokens por segundo.
- El bundle `Xiaomi-OCR-0-Mirage-bundle.gguf` no se puede ejecutar directamente en llama.cpp; debe desempaquetarse con `gguf_bundle.py unpack`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0-Mirage-GGUF (Q8_0) | 949.514.976 | 16.384 | 847 | Apache-2.0 | GGUF en HF |
| Xiaomi-OCR-0 (BF16 original) | 949.514.976 | No disponible | 843 | Apache-2.0 | Safetensors en HF |
| Mirage (Cactus Compute) | 54M | No disponible | No disponible | Apache-2.0 | Solo dentro de cactus-compute |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo y al componente Mirage.

## Limitaciones y advertencias

- Mirage lee solo escritura latina y no encontró texto en 163 de 1000 imágenes de OCRBench que sí contenían texto; por ello nunca se usa para decidir que una imagen está vacía.
- El zoom de Mirage degrada el rendimiento global (843 → 802 en OCRBench) y está desactivado por defecto.
- La destilación DWQ no funcionó; las cuantizaciones publicadas son planas y la de 4 bits pierde calidad apreciable (OCRBench 841 frente a 843 del BF16, distancia de edición 0,0908 frente a 0,0829).
- El pipeline Mirage depende del motor `cactus-compute`, cuyo forward pass y código de entrenamiento no son públicos; no se puede fusionar ni convertir con el modelo.
- `cactus-compute` envía conteos de uso anónimos salvo que se defina `CACTUS_TELEMETRY=0`; `mirage_ocr.py` lo desactiva por defecto.
- No se documentan idiomas soportados por el modelo base; la evaluación de documentos incluye 50 páginas en inglés y 50 en chino, pero no se confirma cobertura multilingüe general.
- Riesgo de alucinación inherente a los modelos generativos: el texto extraído puede contener errores no detectables sin verificación posterior.
- El repositorio es de un tercero (Lucasgitguy-co), no de Xiaomi Research; la conversión y cuantización no están avaladas oficialmente por el autor del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de las dependencias (Mirage, cactus-compute).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Versión BF16 (transformers): https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Mirage (Cactus Compute): https://huggingface.co/Cactus-Compute/mirage
