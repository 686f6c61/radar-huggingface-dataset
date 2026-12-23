# Lucasgitguy-co/Ultimate-OCR-4

## Resumen

Ultimate-OCR-4 es un modelo de reconocimiento óptico de caracteres (OCR) y transcripción de escritura manuscrita (HTR) desarrollado por Lucasgitguy-co, especializado en lectura de líneas manuscritas en inglés y campos de formularios impresos. Se construye como un ajuste fino (fine-tuning) de Ultimate-OCR-v3, que a su vez deriva de la familia Qwen 3.5, y se distribuye como un modelo multimodal de tipo image-text-to-text con 852.985.920 parámetros.

El modelo resuelve un problema concreto: la transcripción fiable de escritura manual real, incluyendo notas fotografiadas en condiciones no controladas (GNHK) y formularios escaneados (FUNSD), manteniendo la ortografía original del autor (incluidos errores). Su relevancia radica en que mejora de forma sustancial a su predecesor y a alternativas como TrOCR-large-handwritten o GLM-OCR en las métricas publicadas por el autor (CER de 2,63 % en IAM, 6,07 % en GNHK y 3,49 % en FUNSD).

Se publica bajo licencia Apache 2.0, con variantes en GGUF, MLX y OpenVINO, y una versión paralela (Ultimate-OCR-4-Autocorrect) que devuelve el texto con ortografía y gramática corregidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5, tag `qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones dinámicas calibradas (`calibration/`); también MLX y OpenVINO |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo original), GGUF, MLX, OpenVINO |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-v3 y se ajusta con LoRA de rango 16 aplicado a las capas de lenguaje, fusionado posteriormente en los pesos. El entrenamiento se realizó en una única pasada sobre 16.130 ejemplos: 6.430 líneas del conjunto de entrenamiento de IAM (escritura manuscrita inglesa), 5.918 líneas de las páginas de entrenamiento de GNHK (notas manuscritas fotografiadas en entornos reales) y 3.782 campos de formulario impreso de FUNSD heredados de v3 para preservar la capacidad de lectura de formularios. El ajuste se ejecutó en una GPU Modal A10G.

El objetivo del ajuste es doble: reducir el error de transcripción en escritura manuscrita y conservar la ortografía original del autor, incluidas las faltas. Existe una puerta de liberación (release gate) definida antes del entrenamiento que exigía menor CER que v3 en IAM y GNHK y un CER en FUNSD como máximo 0,30 puntos por encima de v3; las tres condiciones se cumplieron. No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Transcripción de líneas de escritura manuscrita en inglés, incluyendo notas fotografiadas en condiciones reales (GNHK) y escritura de laboratorio (IAM).
- Lectura de campos de formularios impresos (FUNSD).
- Preservación de la ortografía original del autor, incluidas faltas de ortografía y errores gramaticales.
- Detección de cajas de línea en página completa mediante la herramienta Mirage (`--json` con rapidfuzz, huggingface_hub y cactus-compute 4.2.0).
- Modo conversacional (`conversational` en los tags del Hub).
- Variante Ultimate-OCR-4-Autocorrect que devuelve el texto con ortografía y gramática corregidas.
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think), visión general, audio: no disponible.

## Casos de uso

- Digitalización de notas manuscritas: el modelo transcribe líneas de notas fotografiadas con el móvil (GNHK) manteniendo la ortografía original, adecuado para archivar apuntes sin alterar el contenido del autor.
- Procesamiento de formularios escaneados: lectura de campos de formulario impreso (FUNSD) con un CER declarado del 3,49 %, útil en pipelines de extracción de datos administrativos.
- Archivado de manuscritos históricos o de investigación: transcripción de líneas de IAM con CER del 2,63 %, orientado a proyectos de humanidades digitales que necesitan fidelidad al original.
- Generación de datasets etiquetados de HTR: uso del modelo para preanotar líneas manuscritas antes de revisión humana, aprovechando su bajo CER en escritura de laboratorio.
- Corrección posterior en pipelines de digitalización: combinación con Ultimate-OCR-4-Autocorrect para obtener una segunda salida con ortografía y gramática normalizadas y comparar ambas versiones.
- Extracción de texto en aplicaciones de accesibilidad: transcripción de notas manuscritas para convertir contenido en texto legible por lectores de pantalla, con despliegue en GGUF o MLX para entornos locales.
- Detección y transcripción de líneas en página completa: uso de la integración con Mirage (`--json`) para obtener cajas de línea y texto en documentos completos antes de un OCR estructural posterior.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (CER, sensible a mayúsculas, tras normalización de espacios, decodificación greedy, Transformers 5.25.0). Menor es mejor.

| Modelo | IAM test (1.000 líneas) | GNHK test (600 líneas) | FUNSD test (200 campos) |
|---|---:|---:|---:|
| TrOCR-large-handwritten | 5,87 % | 19,84 % | — |
| GLM-OCR | 4,24 % | 9,02 % | 4,37 % |
| Ultimate-OCR-v2 | — | — | 3,79 % |
| Ultimate-OCR-v3 | 3,89 % | 7,69 % | 3,71 % |
| **Ultimate-OCR-4** | **2,63 %** | **6,07 %** | **3,49 %** |

Coincidencia exacta de línea: pasa de 46,9 % a 63,2 % en IAM y de 40,8 % a 49,5 % en GNHK. Comparación línea a línea frente a v3: mejor en 311 líneas de IAM y peor en 67; mejor en 171 líneas de GNHK y peor en 63; mejor en 18 campos de FUNSD y peor en 9.

Nota del autor: los conjuntos de test se construyeron con criterios propios (IAM con semilla 7231 y referencias unidas a forma escrita; GNHK con rotación EXIF, filtrado de líneas impresas/ilegibles/tachadas/matemáticas y enmascarado del fondo; FUNSD con los mismos 200 campos que v2 y v3), por lo que los números de IAM no son comparables con benchmarks publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 852.985.920 parámetros, en fp16 rondaría ~1,7 GB de pesos, y en cuantizaciones GGUF de 4-8 bits sería menor, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una Modal A10G, lo que sugiere que la inferencia cabe en GPUs de gama media.
- Cabe en GPU de consumo: no confirmado en la información; el tamaño del repo (1,7 GB) y el número de parámetros lo hacen plausible en GPUs de consumo con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: Transformers (script `mirage_ocr.py`), GGUF (Ultimate-OCR-4-GGUF), MLX (Ultimate-OCR-4-MLX) y OpenVINO (Ultimate-OCR-4-OpenVINO).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER IAM | CER GNHK | CER FUNSD | Licencia |
|---|---|---:|---:|---:|---:|---|
| Ultimate-OCR-4 | 852.985.920 | No disponible | 2,63 % | 6,07 % | 3,49 % | Apache 2.0 |
| Ultimate-OCR-v3 | No disponible | No disponible | 3,89 % | 7,69 % | 3,71 % | Apache 2.0 |
| GLM-OCR | No disponible | No disponible | 4,24 % | 9,02 % | 4,37 % | No disponible |
| TrOCR-large-handwritten | No disponible | No disponible | 5,87 % | 19,84 % | — | MIT (según el autor) |

Ultimate-OCR-4 supera a su predecesor v3 en las tres métricas y a GLM-OCR y TrOCR-large-handwritten en IAM y GNHK según los datos declarados por el autor. No se dispone de comparación con otros modelos OCR multimodales de la familia Qwen 3.5 ni de cifras de contexto o parámetros de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo solo cubre inglés y conjuntos de escritura occidentales.
- Riesgo de alucinación: el autor reconoce errores de lectura en escrituras difíciles (ejemplo citado: "2 find e-book ever & read" en lugar de "I find e-books easier to read"). No hay datos cuantitativos de alucinación.
- Limitaciones de contexto o idioma: solo inglés; no se han medido páginas completas, orden de lectura, tablas ni otros idiomas.
- Restricciones de licencia para uso comercial: el modelo es Apache 2.0, pero el conjunto IAM se usó para entrenamiento bajo términos de uso no comercial (FKI); el autor indica que no se redistribuye ningún dato de IAM. El uso comercial del modelo entrenado con IAM debe evaluarse con cautela.
- Caveat para producción: los benchmarks son declarados por el autor (`verified: false` en el model-index) y los conjuntos de test no son comparables con los benchmarks publicados de IAM; las cifras deben interpretarse como comparación interna entre versiones del propio modelo.
- El modelo copia la ortografía del autor; si se necesita texto normalizado, debe usarse Ultimate-OCR-4-Autocorrect o un postprocesado.
- No se han publicado datos de latencia, throughput, VRAM ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- TrOCR-large-handwritten (referencia): https://huggingface.co/microsoft/trocr-large-handwritten
- GLM-OCR (referencia): https://huggingface.co/zai-org/GLM-OCR
