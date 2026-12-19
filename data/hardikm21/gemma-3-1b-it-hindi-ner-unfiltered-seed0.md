# hardikm21/gemma-3-1b-it-hindi-ner-unfiltered-seed0

## Resumen

`hardikm21/gemma-3-1b-it-hindi-ner-unfiltered-seed0` es un adaptador LoRA para el modelo base `google/gemma-3-1b-it` de Google, entrenado por el usuario hardikm21 para realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado en formato JSON con las etiquetas PER, ORG y LOC. El adaptador se ha entrenado sobre 40.000 filas del conjunto de datos `hardikm21/naamapadam-hi-ner-json` (configuracion `unfiltered`), derivado a su vez de `ai4bharat/naamapadam`, un corpus NER para lenguas indoarias.

Se trata de un modelo muy pequeno (el base tiene 1.000 millones de parametros y el adaptador LoRA ocupa unos 0,1 GB en el repositorio), lo que permite entrenar e inferir en GPUs de consumo como una Tesla T4. Su relevancia es practica: demuestra que un ajuste fino ligero con LoRA r=16 sobre un modelo instructivo de 1B puede especializarse en una tarea estructurada de extraccion de informacion en hindi con un F1 de entidad de 0,727 en el mejor checkpoint de validacion, sin necesidad de reentrenar el modelo completo.

El modelo esta pensado exclusivamente para la tarea de NER en hindi con salida JSON determinista (decodificacion greedy), no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 1B-it) + adaptador LoRA (PEFT) |
| Parametros totales | 1.000 millones en el modelo base (no disponible el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso una longitud maxima de 256 tokens |
| Tipos de cuantizacion | no disponible (el entrenamiento y la inferencia se realizaron en float32) |
| Idiomas soportados | hindi (hi) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parametros. El adaptador se aplica a todas las proyecciones de atencion y MLP con r=16, alpha=32 y dropout 0, y la perdida se calcula unicamente sobre los tokens de la respuesta (answer tokens), de modo que el modelo aprende a producir el JSON de entidades sin penalizar la reproduccion del prompt.

El entrenamiento se realizo durante 1 epoca sobre 40.000 filas del split `unfiltered` de `hardikm21/naamapadam-hi-ner-json`, con longitud maxima de 256 tokens, tasa de aprendizaje 0,0002 con scheduler coseno y warmup del 3 %, batch efectivo de 16x2, optimizador AdamW de 8 bits y semilla 0. Se uso Unsloth, que forzo precision float32 en GPUs sin bf16 (Tesla T4); el entrenamiento duro 82,3 minutos con un pico de 9,3 GB de memoria. El checkpoint final se selecciono por mejor F1 de entidad en 300 filas de validacion (sin usar el conjunto de test), resultando `checkpoint-1250` con F1 = 0,727. La inferencia debe hacerse con decodificacion greedy y con el prompt exacto que aparece en `src/infer.py` del repositorio del proyecto.

## Capacidades

- Extraccion de entidades nombradas en hindi con las etiquetas PER (persona), ORG (organizacion) y LOC (ubicacion).
- Salida estructurada en JSON con el esquema `{"entities": [{"text": "...", "type": "PER"}]}`.
- Generacion de texto conversacional heredada del modelo base Gemma 3 1B-it (aunque el adaptador esta especializado en NER).
- Capacidad multilingue limitada: el adaptador esta entrenado solo para hindi; el modelo base soporta mas idiomas, pero el adaptador no esta evaluado en ellos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento (etiquetas think), vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de entidades en articulos de noticias en hindi: el modelo recibe una frase o parrafo (hasta 256 tokens) y devuelve las personas, organizaciones y lugares mencionados en JSON, listo para indexar en una base de datos o alimentar un grafo de conocimiento.
- Anonimizacion y redaccion de documentos: antes de publicar o compartir textos en hindi, se ejecuta el adaptador para detectar nombres de personas y organizaciones y sustituirlos por marcadores.
- Enriquecimiento de registros en pipelines de datos: integrado como paso de un ETL, el adaptador convierte texto libre en hindi en entidades estructuradas que se cargan en tablas relacionales.
- Busqueda y recuperacion aumentada (RAG) sobre corpus en hindi: las entidades extraidas permiten construir filtros por persona, organizacion o lugar en el indice de busqueda.
- Analisis de opinion y seguimiento de medios: procesar titulares y cuerpo de noticias en hindi para contar menciones de organizaciones y figuras publicas a lo largo del tiempo.
- Prototipado rapido en entornos con recursos limitados: al pesar 0,1 GB el adaptador y poder ejecutarse en una GPU de consumo o incluso en CPU con el modelo base cuantizado, sirve para validar flujos de NER en hindi antes de invertir en modelos mayores.
- Generacion de datos etiquetados para entrenar otros modelos: el adaptador puede preetiquetar corpus en hindi y servir como anotador debil para un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 de entidad (mejor checkpoint, `checkpoint-1250`) | 0,727 | 300 filas de validacion (test-free) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite al README del repositorio del proyecto para resultados de test, varianza y analisis de errores, que no estan incluidos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.000 millones de parametros; en float32 ocupa aproximadamente 4 GB de pesos, mas el adaptador LoRA (unos 0,1 GB en disco) y el overhead de activaciones. En cuantizacion de 8 bits o 4 bits el modelo base puede bajar a 1-2 GB, aunque el autor no ha publicado cifras de inferencia cuantizada.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 con un pico de 9,3 GB, por lo que cualquier GPU con 10 GB o mas (T4, RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) es suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM en float32 o menos en cuantizacion; en CPU es viable con llama.cpp u Ollama si se convierte el modelo base a GGUF y se aplica el adaptador, aunque no hay documentacion del autor al respecto.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` (`AutoTokenizer`, `AutoModelForCausalLM`, `PeftModel`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor solo reporta 82,3 minutos de entrenamiento en T4 para 40.000 filas y 1 epoca.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hardikm21/gemma-3-1b-it-hindi-ner-unfiltered-seed0` | 1B (base) + LoRA | no disponible (entrenado a 256 tokens) | NER en hindi a JSON | Gemma | Hugging Face (adaptador PEFT) |
| `google/gemma-3-1b-it` | 1B | no disponible en la informacion proporcionada | Generacion de texto general | Gemma | Hugging Face |
| Modelos NER hindi de ai4bharat (p. ej. basados en `naamapadam`) | no disponible | no disponible | NER en hindi | no disponible | Hugging Face / ai4bharat |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para hindi y para las etiquetas PER, ORG y LOC; no debe esperarse un buen rendimiento en otros idiomas ni en otras categorias de entidades.
- La salida es JSON generado por un modelo de lenguaje, por lo que puede contener errores de formato o alucinaciones de entidades; se recomienda validar el JSON con un parser y aplicar decodificacion greedy con el prompt exacto de `src/infer.py`.
- El F1 de entidad reportado (0,727) corresponde a 300 filas de validacion; no se han publicado resultados de test en la model card, por lo que el rendimiento real en produccion es incierto.
- La longitud maxima de entrenamiento es de 256 tokens; textos mas largos requieren troceado previo y pueden degradar la calidad de la extraccion.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Gemma antes de desplegar el modelo en produccion.
- El modelo se entreno en float32 porque Unsloth lo forzo en GPUs sin bf16; no hay documentacion sobre el comportamiento en bf16 o en cuantizacion, lo que puede afectar a la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardikm21/gemma-3-1b-it-hindi-ner-unfiltered-seed0
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hardikm21/naamapadam-hi-ner-json
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio del proyecto (referenciado en la model card, sin URL directa en la informacion proporcionada): no disponible
