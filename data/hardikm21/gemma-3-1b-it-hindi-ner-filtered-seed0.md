# hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0

## Resumen

`hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0` es un adaptador LoRA sobre el modelo base `google/gemma-3-1b-it` de Google, especializado en reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. Lo desarrolla el usuario `hardikm21` y su funcion es transformar una frase en hindi en una estructura `{"entities": [{"text": "...", "type": "PER"}]}` con las entidades de tipo PER, ORG y LOC detectadas.

El adaptador se entrena sobre 40.000 filas del dataset `hardikm21/naamapadam-hi-ner-json` (derivado de `ai4bharat/naamapadam`) con LoRA de rango 16 sobre todas las proyecciones de atencion y MLP, optimizando solo la perdida sobre los tokens de respuesta. Es relevante porque demuestra un caso de ajuste fino ligero (71,3 minutos en una Tesla T4, pico de 9,1 GB) que convierte un modelo generativo pequeno de 1B en un extractor de entidades estructurado para un idioma de bajos recursos como el hindi.

El checkpoint seleccionado (`checkpoint-1250`) alcanza un F1 de entidades de 0,716 sobre 300 filas de validacion. El repositorio ocupa 0,1 GB y se publica bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 1B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 1B; el adaptador LoRA r=16 anade una fraccion no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max length 256 tokens) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en float32 segun la model card) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0) aplicado sobre todas las proyecciones de atencion y MLP de `google/gemma-3-1b-it`. La perdida se calcula unicamente sobre los tokens de respuesta, de modo que el adaptador aprende a emitir el JSON de entidades sin alterar la distribucion del prompt. El entrenamiento usa 40.000 filas del dataset `hardikm21/naamapadam-hi-ner-json` (config `default`) con longitud maxima de 256 tokens, 1 epoca, tasa de aprendizaje 0,0002 con scheduler coseno y warmup del 3 %, batch 16x2, AdamW de 8 bits y semilla 0.

La precision fue float32 (Unsloth fuerza fp32 para Gemma 3 en GPUs sin bf16), con inferencia tambien en fp32. El entrenamiento se ejecuto en una Tesla T4 durante 71,3 minutos con un pico de 9,1 GB de memoria. La seleccion de checkpoint se hizo por mejor F1 de entidades sobre 300 filas de validacion sin usar el conjunto de test, eligiendo `checkpoint-1250` con F1 0,716. El proyecto usa Unsloth y TRL.

## Capacidades

- Extraccion de entidades nombradas en hindi con tipos PER (persona), ORG (organizacion) y LOC (localizacion).
- Salida estructurada en JSON con el esquema `{"entities": [{"text": "...", "type": "..."}]}`.
- Generacion de texto conversacional heredada del modelo base Gemma 3 1B-it.
- Uso mediante `transformers` + `peft` con el prompt exacto de `src/infer.py` y decodificacion greedy.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador devuelve directamente un JSON con personas, organizaciones y lugares, listo para indexar en una base de datos o un motor de busqueda sin postprocesado adicional.
- Anonimizacion de datos personales: al detectar entidades PER en texto hindi, se pueden enmascarar nombres antes de almacenar o compartir documentos, usando la salida JSON como lista de spans a sustituir.
- Construccion de grafos de conocimiento: las entidades ORG y LOC extraidas de forma estructurada permiten poblar relaciones organizacion-ubicacion en pipelines de analisis documental.
- Enriquecimiento de registros en back-office: procesar formularios o transcripciones en hindi y extraer automaticamente nombres de personas y organizaciones para completar campos estructurados.
- Etiquetado asistido para anotadores humanos: el modelo preanota entidades en hindi y los anotadores solo revisan, reduciendo el coste de crear corpus NER.
- Clasificacion y enrutado de consultas: extraer entidades LOC u ORG de mensajes de usuarios en hindi para dirigirlos al departamento o servicio correspondiente.
- Investigacion en NLP para idiomas de bajos recursos: servir como linea base reproducible (semilla 0, dataset publico, hiperparametros documentados) para comparar estrategias de ajuste fino en hindi.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 de entidades (validacion, 300 filas) | 0,716 (checkpoint-1250) |
| F1 de entidades en test | No disponible en la informacion proporcionada (remite al README del repositorio del proyecto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzo un pico de 9,1 GB en float32 sobre una Tesla T4; la inferencia en fp32 del modelo base de 1B mas el adaptador deberia situarse en un rango similar o inferior (no se documenta una cifra exacta de inferencia).
- GPU recomendadas: cualquier GPU con al menos ~10 GB de VRAM para fp32; Tesla T4 validada en entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070) en fp32; no se documentan pesos cuantizados.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0` | Base 1B + LoRA r=16 | No disponible | NER hindi a JSON | Gemma | Hugging Face (0 descargas) |
| `google/gemma-3-1b-it` | 1B | No disponible | Modelo generativo generalista | Gemma | Hugging Face |
| Modelos NER de `ai4bharat/naamapadam` | No disponible | No disponible | Etiquetado de entidades sobre Naamapadam | No disponible | Hugging Face / proyecto AI4Bharat |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El adaptador solo cubre hindi (`hi`) y las etiquetas PER, ORG y LOC; no se documentan otras categorias de entidades.
- La evaluacion publicada se limita a 300 filas de validacion (F1 0,716); el rendimiento en test no se incluye en la informacion disponible.
- Requiere el prompt exacto de `src/infer.py` y decodificacion greedy; desviarse de ese formato puede degradar la salida JSON.
- Riesgo de alucinacion inherente al modelo base generativo: puede emitir entidades no presentes en el texto o JSON mal formado en entradas fuera de distribucion.
- Licencia Gemma: existen restricciones y obligaciones especificas para uso comercial que deben revisarse antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- Entrenado con longitud maxima de 256 tokens, por lo que frases largas pueden truncarse.
- Precision float32 en inferencia: mayor consumo de memoria que alternativas en bf16 o cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hardikm21/naamapadam-hi-ner-json
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
