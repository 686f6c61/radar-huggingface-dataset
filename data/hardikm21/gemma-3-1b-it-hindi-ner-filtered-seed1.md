# hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed1

## Resumen

`hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed1` es un adaptador LoRA sobre el modelo base `google/gemma-3-1b-it` de Google, entrenado por el usuario hardikm21 para realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado en formato JSON estructurado con las categorías PER (persona), ORG (organización) y LOC (localización). El adaptador se ha entrenado sobre 40.000 filas del conjunto de datos `hardikm21/naamapadam-hi-ner-json`, derivado de `ai4bharat/naamapadam`, y se distribuye como pesos PEFT (safetensors) con licencia Gemma.

El modelo resuelve un problema muy concreto: convertir texto libre en hindi en una salida JSON parseable con entidades etiquetadas, algo útil para pipelines de extracción de información, indexación de documentos o preprocesado de datos. Al estar construido sobre un modelo de 1.000 millones de parámetros, el adaptador es ligero (el repositorio ocupa aproximadamente 0,1 GB) y puede ejecutarse en hardware modesto, incluyendo GPUs de consumo.

Es relevante porque demuestra un patrón de especialización de sub-2B parámetros mediante LoRA para tareas de extracción estructurada en un idioma de bajos recursos como el hindi, con un coste de entrenamiento muy bajo (70,9 minutos en una Tesla T4, pico de 9,3 GB de VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | 1B (modelo base); adaptador LoRA r=16, alpha=32 sobre todas las proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max_length 256 tokens) |
| Tipos de cuantizacion | no disponible (inferencia documentada en fp32; el modelo base admite cuantizacion estándar de Gemma 3) |
| Idiomas soportados | hindi (hi) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parámetros. El entrenamiento se realizó con LoRA de rango 16, alpha 32, dropout 0, aplicado a todas las proyecciones de atención y MLP, con la pérdida calculada únicamente sobre los tokens de la respuesta (loss on answer tokens only). Los datos consisten en 40.000 filas del dataset `hardikm21/naamapadam-hi-ner-json` (configuración `default`), con una longitud máxima de 256 tokens por ejemplo.

La optimización se llevó a cabo durante 1 época con tasa de aprendizaje 0,0002, scheduler coseno, warmup del 3 %, batch efectivo de 16×2, AdamW de 8 bits y semilla 1. Se entrenó en precisión float32 (Unsloth fuerza fp32 para Gemma 3 en GPUs sin bf16) en una Tesla T4 durante 70,9 minutos, con un pico de 9,3 GB de VRAM. El checkpoint seleccionado fue `checkpoint-1250`, elegido por mejor F1 de entidades sobre 300 filas de validación (F1 0,741), sin usar el conjunto de test para la selección. La inferencia documentada también se realiza en fp32.

## Capacidades

- Generación de texto en hindi con salida estructurada en JSON con el formato `{"entities": [{"text": "...", "type": "PER"}]}`.
- Reconocimiento de entidades nombradas en tres categorías: PER (persona), ORG (organización) y LOC (localización).
- Extracción de información a partir de frases en hindi, pensada para ser integrada en pipelines de procesado de lenguaje.
- Conversacional: el modelo base es instruction-tuned (`-it`), aunque el adaptador está especializado en la tarea NER.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información proporcionada.
- Capacidades multilingües: únicamente hindi según la model card.

## Casos de uso

- Extracción de entidades para indexación de noticias en hindi: el modelo devuelve un JSON con personas, organizaciones y localizaciones que puede alimentar un motor de búsqueda o una base de datos documental, evitando el desarrollo de un NER clásico específico.
- Preprocesado de corpus para entrenamiento de modelos: usar el adaptador para anotar automáticamente entidades en grandes volúmenes de texto hindi y generar datasets etiquetados de forma semiautomática.
- Análisis de documentos legales o administrativos en hindi: extraer nombres de personas, instituciones y lugares de contratos, sentencias o formularios para su posterior revisión.
- Enriquecimiento de bases de conocimiento: poblar grafos de conocimiento con entidades extraídas de fuentes hindi, aprovechando la salida JSON directamente parseable.
- Monitorización de medios y redes sociales: detectar menciones a organizaciones y personas en publicaciones en hindi para análisis de reputación o alertas.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 1B, puede desplegarse en una GPU de consumo para validar flujos de extracción de información antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Entity F1 (validación) | 0,741 | 300 filas de validación, checkpoint-1250 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite al README del repositorio del proyecto para resultados de test, varianza y análisis de errores.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 9,3 GB en una Tesla T4; la inferencia en fp32 sobre un modelo de 1B con adaptador LoRA requiere del orden de 4-6 GB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Tesla T4 (usada en entrenamiento); cualquier GPU con al menos 8-10 GB de VRAM para entrenamiento y 6 GB para inferencia en fp32.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) en fp32 o con cuantización del modelo base.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, aunque el modelo base Gemma 3 1B es compatible con dichos ecosistemas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed1` | 1B (base) + LoRA | no disponible | NER hindi a JSON | gemma | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-3-1b-it` | 1B | no disponible | Generación de texto general | gemma | Hugging Face (modelo base oficial) |
| Modelos NER hindi clásicos (p. ej. basados en Naamapadam) | no disponible | no disponible | NER hindi | variable | Hugging Face / ai4bharat |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base `google/gemma-3-1b-it` y aplicar el adaptador con PEFT.
- La model card indica que debe usarse el prompt exacto de `src/infer.py` del repositorio del proyecto y decodificación greedy; desviarse de ese formato puede degradar la salida.
- Solo cubre hindi y tres tipos de entidad (PER, ORG, LOC); no reconoce otras categorías NER habituales (MISC, fechas, cantidades, etc.).
- El F1 de validación es 0,741, lo que implica una tasa de error no trivial en la extracción de entidades; debe validarse en el dominio de aplicación concreto.
- Riesgo de alucinación inherente a modelos generativos: la salida JSON puede contener entidades inventadas o mal etiquetadas, por lo que se recomienda validación y parseo defensivo.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que deben revisarse antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El entrenamiento se realizó en fp32 con una sola semilla (seed 1); no se documenta varianza entre semillas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed1
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hardikm21/naamapadam-hi-ner-json
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
