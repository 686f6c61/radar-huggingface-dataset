# Abhishek77779/niyamai-qwen3-4b-qlora-gguf

## Resumen

NiyamAI Qwen3-4B QLoRA (GGUF q4_k_m) es un modelo derivado de Qwen3-4B-Instruct-2507, publicado por el usuario Abhishek77779, especializado en extracción de obligaciones regulatorias a partir de cláusulas de circulares del RBI (Reserve Bank of India) y del SEBI (Securities and Exchange Board of India). El modelo recibe un fragmento de texto regulatorio en inglés y devuelve una lista JSON estructurada de obligaciones extraídas de dicho fragmento.

Se trata de un ajuste LoRA de rango 16 fusionado sobre el modelo base y cuantizado a GGUF q4_k_m, con un tamaño de repositorio de 2,5 GB. El entrenamiento se realizó con QLoRA (base en 4 bits, Unsloth + TRL), con la pérdida calculada únicamente sobre la respuesta, durante 2 épocas y sobre 2.929 ejemplos etiquetados por un profesor de 14B. El modelo está pensado como apoyo a la decisión en flujos de cumplimiento normativo, no como asesoramiento legal.

Su relevancia radica en que demuestra un caso de uso muy concreto de ajuste eficiente (QLoRA en una sola GPU T4 de Kaggle) para una tarea de extracción de información estructurada en un dominio regulado, con un formato de salida JSON verificable y métricas de ablación de rango publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA de rango 16 fusionado |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere tamaño a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q4_k_m (cuantización publicada); el adaptador LoRA original se entrenó con QLoRA de 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q4_k_m); adaptador LoRA separado en el repositorio `Abhishek77779/niyamai-qwen3-4b-qlora` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante instruct. Sobre él se aplicó un ajuste LoRA de rango 16 que posteriormente se fusionó en los pesos base y se cuantizó a GGUF q4_k_m. El entrenamiento empleó QLoRA con la base cuantizada a 4 bits, usando Unsloth y TRL, con la función de pérdida aplicada solo sobre la respuesta (loss on the answer only), durante 2 épocas y sobre 2.929 ejemplos etiquetados por un profesor de 14B, todo ello en una única GPU T4 de Kaggle.

El autor publica una ablación de rango evaluada sobre 60 pasajes de validación y comparada contra las etiquetas del profesor (no anotación humana): el rango 16 obtiene un Field F1 de 0,835, un 98,3 % de JSON válido y una pérdida de evaluación de 0,1425, por delante del rango 8 (F1 0,822, 98,3 % JSON válido, pérdida 0,1429) y del rango 32 (F1 0,814, 96,7 % JSON válido, pérdida 0,1429). Los tiempos de entrenamiento fueron de 150, 162 y 163 minutos respectivamente, con 8,8, 9,3 y 9,3 segundos por pasaje en la T4. No se detalla la composición completa del dataset de entrenamiento más allá de su origen en el conjunto `Abhishek77779/niyamai-obligations` y de su etiquetado sintético por un profesor de 14B.

## Capacidades

- Extracción de información estructurada: convierte una cláusula de una circular del RBI o del SEBI en una lista JSON de obligaciones.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Salida en formato JSON verificable, con una tasa del 98,3 % de JSON válido en la validación publicada por el autor.
- Procesamiento de texto en inglés (único idioma declarado).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Extracción de obligaciones en cumplimiento normativo: dado un fragmento de circular del RBI o del SEBI, el modelo devuelve una lista JSON de obligaciones que puede alimentar un registro de requisitos o un sistema de seguimiento de cumplimiento. Es adecuado porque la tarea está exactamente alineada con los datos de entrenamiento.
- Automatización de revisiones documentales: integrado en un pipeline que fragmenta circulares en cláusulas y pasa cada una por el modelo para obtener obligaciones estructuradas, reduciendo el trabajo manual de lectura y clasificación.
- Generación de checklists de auditoría: las obligaciones extraídas en JSON pueden transformarse en listas de verificación para equipos de compliance de entidades financieras.
- Enriquecimiento de bases de conocimiento regulatorias: el JSON de salida permite indexar obligaciones por entidad, tipo de requisito o fecha, facilitando búsquedas posteriores.
- Prototipado en entornos con recursos limitados: al ser un GGUF q4_k_m de 2,5 GB, puede ejecutarse con `llama-server` en hardware modesto, lo que facilita pruebas de concepto en equipos de desarrollo sin GPU de gran capacidad.
- Apoyo a la decisión en análisis regulatorio: como herramienta de primera pasada para analistas que revisan circulares, con revisión humana posterior dado que el autor lo declara apoyo a la decisión y no asesoramiento legal.
- Clasificación y normalización de cláusulas: el formato JSON de salida permite normalizar obligaciones dispersas en un esquema común para comparar requisitos entre distintas circulares.

## Benchmarks y rendimiento

El autor publica una ablación de rango LoRA sobre 60 pasajes de validación, evaluada contra etiquetas sintéticas de un profesor de 14B (no anotación humana):

| Rango | Field F1 | JSON válido | Eval loss | Tiempo de entrenamiento (min) | Seg/pasaje (T4) |
|---|---|---|---|---|---|
| 8 | 0,822 | 98,3 % | 0,1429 | 150 | 8,8 |
| 16 | 0,835 | 98,3 % | 0,1425 | 162 | 9,3 |
| 32 | 0,814 | 96,7 % | 0,1429 | 163 | 9,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF q4_k_m ocupa 2,5 GB, por lo que la inferencia en esa cuantización requiere del orden de 3 a 4 GB de VRAM o memoria unificada, más el espacio para el contexto (no disponible el detalle exacto).
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento se realizó en una única GPU T4 de Kaggle, lo que indica que el ajuste cabe en GPUs de gama media con 16 GB.
- Compatibilidad con GPU de consumo: el tamaño de 2,5 GB en q4_k_m sugiere que puede ejecutarse en GPUs de consumo con 4 GB o más de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `llama-server` con el comando `llama-server -hf Abhishek77779/niyamai-qwen3-4b-qlora-gguf:Q4_K_M --jinja`; al ser GGUF, es compatible con el ecosistema llama.cpp y, previsiblemente, con Ollama y otros runners GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles; el autor solo publica tiempos de entrenamiento y evaluación en T4 (8,8 a 9,3 segundos por pasaje durante el entrenamiento), no latencia de inferencia en producción.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación cualitativa más directa es con su modelo base y su adaptador:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NiyamAI Qwen3-4B QLoRA (GGUF q4_k_m) | No disponible | No disponible | Field F1 0,835 en validación propia (60 pasajes, etiquetas sintéticas) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-4B-Instruct-2507 (base) | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face (vía unsloth) |
| NiyamAI Qwen3-4B QLoRA (adaptador) | No disponible | No disponible | Mismo ajuste, sin cuantizar | Apache 2.0 | Hugging Face |

No se identifican en la información disponible otros modelos comparables de extracción de obligaciones regulatorias.

## Limitaciones y advertencias

- Las métricas publicadas se calculan contra etiquetas sintéticas generadas por un profesor de 14B, no contra anotación humana, por lo que pueden sobreestimar el rendimiento real en circulares nuevas.
- El autor declara explícitamente que el modelo es apoyo a la decisión y no asesoramiento legal; no debe usarse como única fuente para decisiones de cumplimiento.
- Solo soporta inglés; no se documenta cobertura de otros idiomas.
- La longitud de contexto no está disponible, lo que limita la planificación de pipelines que procesen cláusulas largas.
- El modelo está especializado en circulares del RBI y del SEBI; su rendimiento fuera de ese dominio regulatorio no está documentado.
- Riesgo de alucinación en la extracción de obligaciones no presente en el texto de entrada, inherente a los modelos generativos ajustados con datos sintéticos.
- La cuantización q4_k_m introduce pérdida de precisión respecto al adaptador sin cuantizar; no se publican métricas comparativas entre ambas versiones.
- El repositorio no tiene descargas ni likes en el momento de la consulta, y el recuento de parámetros no está verificado; conviene validar el modelo en el caso de uso concreto antes de adoptarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhishek77779/niyamai-qwen3-4b-qlora-gguf
- Adaptador LoRA: https://huggingface.co/Abhishek77779/niyamai-qwen3-4b-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhishek77779/niyamai-obligations
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
