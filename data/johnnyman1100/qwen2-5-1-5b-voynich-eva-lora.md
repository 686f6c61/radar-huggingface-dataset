# Johnnyman1100/qwen2.5-1.5b-voynich-eva-lora

## Resumen

Qwen2.5-1.5B Voynich EVA LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para la continuación de texto en notación EVA, el sistema de transliteración con caracteres latinos empleado para transcribir el manuscrito Voynich. Lo desarrolla el usuario Johnnyman1100 y se publica bajo licencia MIT. El adaptador aprende a predecir patrones de la transcripción EVA, no a traducirla: no se entrenó con pares EVA-inglés y su autor advierte explícitamente de que los resultados no constituyen evidencia de desciframiento.

El problema que aborda es acotado y experimental: modelar la distribución de tokens de una transcripción histórica concreta (ZL 3b IVTFF de Zandbergen-Landini) para reducir la perplejidad de continuación respecto al modelo base. Sobre 45 folios reservados, el adaptador seleccionado (época 5) obtiene una perplejidad de 21,29 frente a 133,42 del modelo base, medido en tokens del tokenizador de Qwen sobre 18.569 tokens de predicción.

Es relevante ahora como ejemplo reproducible de ajuste fino con PEFT sobre un modelo pequeño (1.500 millones de parámetros) en hardware de consumo (una RTX 3070), y como caso de estudio metodológico: incluye control de épocas con early stopping, registro de métricas por época y una discusión explícita sobre los límites de interpretar la perplejidad como comprensión. El repositorio pesa 0,2 GB y contiene únicamente los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 1.500 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; entrenamiento en BF16) |
| Idiomas soportados | no disponible (el objetivo es notacion EVA, no un idioma natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del transformer decoder-only Qwen2.5-1.5B-Instruct. El entrenamiento usa AdamW con tasa de aprendizaje constante de 5e-5, weight decay de 0,01 y precisión BF16 sobre una RTX 3070. La etapa de entrenamiento es de una sola vista de palabras, con secuencias empaquetadas a 256 tokens, tamaño de lote 1 y 4 pasos de acumulación de gradiente, semilla 42.

Los datos proceden de la transcripción IVTFF ZL 3b de Zandbergen-Landini (ZL3b-n.txt), con 181 folios de entrenamiento y 45 de validación, división con semilla 42. Un script de limpieza elimina el marcado estructural, aunque permanecen algunos códigos de transcripción y marcadores de incertidumbre que pueden aparecer en el texto generado. El entrenamiento permitió hasta ocho épocas de next-token prediction causal, con evaluación por época sobre los mismos 18.569 tokens de validación. La perplejidad se calcula como exp de la pérdida media ponderada por token, sobre tokens del tokenizador de Qwen y no sobre palabras EVA completas. Se aplicó early stopping (paciencia 2, mejora mínima de 0,0005) que restauró los pesos de la época 5, la mejor observada para esta receta, semilla y partición.

## Capacidades

- Continuación de texto en notación EVA: dado un prefijo EVA, genera una continuación plausible según los patrones de la transcripción de entrenamiento.
- Modelado de lenguaje de dominio específico: reduce la perplejidad de continuación sobre la transcripción ZL 3b de forma medible (de 133,42 a 21,29 en validación).
- Generación creativa en inglés: el autor documenta que el modelo produce pasajes en inglés cuando se le pide inventarlos, usados para componer la obra de ficción *The Scattered Leaves*; no es traducción del EVA.
- Conversación y text-generation: hereda la interfaz conversational del modelo base Qwen2.5-1.5B-Instruct.
- No soporta de forma verificada tool calling, function calling ni razonamiento multi-paso específicos del adaptador; estas capacidades dependerían del modelo base y no se documentan en la información disponible.
- Capacidades multilingües: no documentadas para el adaptador; el modelo base Qwen2.5 soporta varios idiomas, pero el ajuste se orienta a EVA.

## Casos de uso

- Investigación sobre el manuscrito Voynich: generar continuaciones EVA para estudiar regularidades estadísticas de la transcripción (frecuencias de bigramas, patrones de palabras) sin pretender traducir; el adaptador es adecuado porque modela directamente la distribución de la notación EVA.
- Reproducción de experimentos de ajuste fino con PEFT: servir como caso de referencia reproducible (semilla, configuración, registro de métricas y evaluación de recarga) para quien quiera replicar un LoRA de dominio sobre un modelo de 1.500 millones en una GPU de consumo.
- Estudio metodológico de perplejidad: usar el adaptador y sus controles (entradas barajadas y emparejadas por frecuencia) para analizar cuándo una mejora de perplejidad no implica comprensión semántica.
- Generación de material creativo de ficción: el autor emplea las respuestas en inglés para componer *The Scattered Leaves*; el adaptador puede usarse como generador de texto especulativo a partir de etiquetas de folio, siempre que se trate como ficción y no como traducción.
- Docencia en procesamiento de lenguaje histórico: ilustrar el pipeline completo de limpieza de una transcripción IVTFF, tokenización con un tokenizador moderno y ajuste LoRA sobre datos escasos y ruidosos.
- Pruebas de infraestructura de despliegue ligero: al ser un adaptador pequeño (0,2 GB) sobre un modelo de 1.500 millones, sirve para validar cargas con PEFT, Transformers y Accelerate en entornos con una sola GPU.

## Benchmarks y rendimiento

| Epoca | Pasos del optimizador | Perplejidad de validacion |
|---:|---:|---:|
| 0 (base) | 0 | 133,42 |
| 1 | 79 | 28,27 |
| 2 | 158 | 23,68 |
| 3 | 237 | 22,40 |
| 4 | 316 | 21,92 |
| 5 (publicada) | 395 | 21,29 |
| 6 | 474 | 21,61 |
| 7 | 553 | 22,54 |

La perplejidad se mide sobre 18.569 tokens de predicción en 45 folios de validación, con exp de la pérdida media ponderada por token sobre tokens del tokenizador de Qwen. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; sumado al modelo base Qwen2.5-1.5B-Instruct en BF16 (aproximadamente 3 GB) requiere alrededor de 4 GB de VRAM, cifra estimada a partir del tamaño del modelo base y no publicada en la model card.
- GPU recomendadas: una RTX 3070 fue suficiente para el entrenamiento en BF16; para inferencia bastan GPU consumer con 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM en BF16 o menos si se cuantiza el modelo base.
- Opciones de despliegue: Transformers con PEFT (procedimiento documentado en la model card); el adaptador no incluye pesos fusionados, por lo que hay que cargar el modelo base por separado. Otras opciones como vLLM, llama.cpp, Ollama o TGI no se documentan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B Voynich EVA LoRA (este) | 1.500 M (base) + LoRA rango 16 | no disponible | Perplejidad EVA de validación 21,29 (base 133,42) | MIT | Hugging Face, 61 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | no disponible en la informacion proporcionada | Perplejidad EVA de validación 133,42 sin ajuste | no disponible en la informacion proporcionada | Hugging Face |
| Versión anterior de 3 épocas del mismo adaptador | 1.500 M (base) + LoRA rango 16 | no disponible | Perplejidad EVA de validación 22,40 | MIT | Hugging Face (rama histórica) |

No se dispone de otros adaptadores comparables de notación EVA en la información proporcionada.

## Limitaciones y advertencias

- El adaptador predice patrones de transcripción EVA; no traduce ni descifra el manuscrito. El autor advierte de que no debe usarse para inferir significado, idioma, autoría ni procedencia del manuscrito.
- La perplejidad de 21,29 es un resultado de predicción en validación, no una prueba de calidad de traducción ni literaria.
- Los 45 folios de validación se usaron para seleccionar el checkpoint, por lo que no constituyen un conjunto de test final independiente.
- Los controles con entradas barajadas y emparejadas por frecuencia, que mostraron tasas de temas similares a los pasajes reales, son experimentos históricos y no mediciones nuevas del adaptador de cinco épocas.
- El texto generado puede contener códigos de transcripción y marcadores de incertidumbre residuales del proceso de limpieza.
- El repositorio contiene solo los pesos del adaptador; es necesario descargar el modelo base por separado y disponer de la transcripción ZL3b-n.txt de forma autorizada para reproducir el entrenamiento.
- Riesgo de alucinación: alto en cualquier tarea interpretativa, dado que el modelo no tiene conocimiento semántico del EVA y genera continuaciones plausibles estadísticamente.
- Sesgos conocidos: no documentados en la información disponible; al derivar del modelo base Qwen2.5-1.5B-Instruct, podría heredar sesgos de este, no evaluados aquí.
- Licencia MIT permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base Qwen2.5-1.5B-Instruct antes de un despliegue en producción.
- El inglés generado por el modelo es material inventado y no una traducción validada; no debe presentarse como resultado científico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johnnyman1100/qwen2.5-1.5b-voynich-eva-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Resumen del experimento: results/run_summary.json (en el repositorio del modelo)
- Registro de métricas por época: results/metrics.jsonl (en el repositorio del modelo)
- Configuración y partición: results/config.json (en el repositorio del modelo)
- Evaluación de recarga: results/reload_eval.json (en el repositorio del modelo)
- Obra de ficción *The Scattered Leaves*: The_Scattered_Leaves.md y The_Scattered_Leaves.docx (en el repositorio del modelo)
- Edición de lectura del corpus: story_epoch5/full_corpus_english_story_reading_edition.md (en el repositorio del modelo)
- Fragmentos preseleccionados: story_epoch5/mined_fragments.md (en el repositorio del modelo)
- Registro de fuentes: story_epoch5/sources.json (en el repositorio del modelo)
- Script de limpieza IVTFF: scripts/strip_ivtff.py (en el repositorio del modelo)
- Estudio de control anterior: https://huggingface.co/Johnnyman1100/qwen2.5-1.5b-voynich-eva-lora/tree/dd4586672ffbc776f75a751d2429c0d5756034aa/results
