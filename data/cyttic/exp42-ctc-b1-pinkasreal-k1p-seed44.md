# cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44

## Resumen

`cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44` es un modelo de reconocimiento de escritura manuscrita histórica basado en ViT con cabeza CTC, desarrollado por el usuario `cyttic` en el marco del piloto «Pinkas» (experimento exp42). Concretamente se trata de la ejecución `b1_k1_s44`, un ajuste fino desde cero con semilla 44 sobre 12 líneas reales del conjunto Pinkas (un corpus de manuscritos hebreos históricos con estructura de páginas de «adaptación»).

El modelo resuelve el problema de transcripción automática de líneas manuscritas del corpus Pinkas mediante un lector CTC (Connectionist Temporal Classification) con arquitectura ViT, sin necesidad de segmentación previa a nivel de carácter. Su relevancia es limitada y experimental: se trata de un piloto con muy pocos datos de entrenamiento (12 líneas reales), lo que se refleja en las métricas publicadas por el autor en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy): CER 0,7692 y WER 1,0352.

El repositorio ocupa 0,3 GB, pesa 87.279.756 parámetros y se publica bajo licencia CC-BY-NC-SA-4.0, por lo que su uso comercial está restringido. No es un modelo de propósito general: es un artefacto de investigación para transcripción de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lector ViT + CTC: un backbone de tipo Vision Transformer procesa la imagen de la línea manuscrita y una cabeza CTC produce la secuencia de etiquetas, permitiendo alineamiento implícito sin segmentación previa. El autor lo describe como «vit CTC reader» y el ajuste se realizó «from scratch» con semilla 44.

El entrenamiento se llevó a cabo sobre 12 líneas reales del conjunto Pinkas, correspondientes a 1 página de adaptación. La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,7692 y WER 1,0352. No se indica en la información disponible el número de tokens de entrenamiento textual, la composición completa del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del esquema ViT + CTC.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) a nivel de línea mediante decodificación CTC.
- Lectura de manuscritos hebreos del corpus Pinkas.
- Alineamiento implícito sin segmentación por carácter gracias a la cabeza CTC.
- Decodificación greedy; no se documenta decodificación con modelo de lenguaje externo.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni thinking mode.
- Capacidades multilingües no disponibles: el entrenamiento se limita a líneas del corpus Pinkas.

## Casos de uso

- Transcripción de líneas manuscritas históricas del corpus Pinkas: el modelo recibe una imagen de línea y devuelve la secuencia de caracteres mediante CTC, útil como línea base en proyectos de digitalización de archivos históricos.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida experimental (semilla 44, 12 líneas) para comparar configuraciones de backbone ViT y cabezas CTC en corpus de bajo recurso.
- Prototipado de pipelines HTR (Handwritten Text Recognition) en archivos con manuscritos hebreos: puede integrarse como módulo de lectura de líneas tras un paso de detección de líneas.
- Evaluación reproducible de métricas CER/WER: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar la evaluación sobre las 3 páginas de desarrollo.
- Docencia y demostraciones de CTC aplicado a OCR manuscrito: el tamaño (87M parámetros, 0,3 GB) facilita su carga en entornos de laboratorio para ilustrar el flujo imagen-línea-etiqueta.
- Análisis de degradación con bajo número de muestras: el piloto permite estudiar el efecto de entrenar con solo 12 líneas reales y medir la brecha entre entrenamiento y desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (páginas de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,7692 |
| WER | 1,0352 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87.279.756 parámetros, en precisión completa (fp32) rondaría 0,35 GB de pesos, y en fp16/bf16 aproximadamente 0,17 GB, más el coste de activaciones de la imagen de entrada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo podría ejecutarse en GPUs consumer de gama media, si bien no hay datos de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, pero no confirmado por el autor.
- Opciones de despliegue: no documentadas; los pesos están en `safetensors`, por lo que sería necesario un script de inferencia propio (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El autor no publica comparativas frente a otros lectores HTR (por ejemplo, modelos basados en CRNN o TrOCR) ni frente a otras ejecuciones del propio piloto exp42.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k1p-seed44 | 87.279.756 | no disponible | CER 0,7692 / WER 1,0352 (dev, 108 lineas) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 12 líneas reales (1 página de adaptación): el modelo es un piloto y su generalización es muy limitada, como reflejan CER 0,7692 y WER 1,0352.
- Riesgo elevado de errores de transcripción y de alucinación de caracteres en decodificación CTC, especialmente con WER superior a 1.
- Sesgos conocidos: no documentados, pero el corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) condiciona el dominio a manuscritos hebreos históricos concretos.
- Limitaciones de idioma: solo se ha entrenado sobre manuscritos del corpus Pinkas; no hay soporte multilingüe documentado.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir igual; además, el corpus Pinkas se distribuye bajo CC-BY-4.0, por lo que hay que respetar la atribución.
- Para producción: no hay pipeline declarado en el Hub, no hay cuantizaciones publicadas y no se documentan requisitos de hardware ni latencias; se recomienda tratar el modelo como artefacto de investigación, no como servicio listo para desplegar.
- El contraste estirado aplicado en la evaluación de desarrollo implica que el rendimiento puede degradarse con imágenes sin ese preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
