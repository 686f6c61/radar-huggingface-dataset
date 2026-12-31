# ianro04/GeoParsePhi

## Resumen

GeoParsePhi es un modelo de lenguaje especializado en geoparsing, desarrollado por el usuario ianro04 y publicado en Hugging Face. Se trata de un fine-tuning de Phi-4-mini-instruct (3.836 millones de parametros) orientado a dos tareas concretas de procesamiento de entidades toponímicas: extraccion de nombres de lugar y resolucion de menciones a coordenadas geograficas.

El modelo aborda un problema clasico en procesamiento de lenguaje natural geografico: identificar lugares mencionados en texto libre (GPE, cuerpos de agua, islas, montanas, parques, carreteras) y desambiguar menciones ambiguas contra un conjunto de candidatos proporcionado por el usuario, devolviendo coordenadas en formato JSON. Su diseno esta pensado para integrarse en flujos de trabajo que combinen un gazetteer externo con un LLM ligero que seleccione la entidad correcta.

Es relevante por su enfoque practico y su ligereza: al estar basado en Phi-4-mini y distribuirse en formato GGUF cuantizado (Q4_K_M), puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama. La licencia MIT del modelo facilita su adopcion, aunque el dataset de entrenamiento emplea CC BY-SA 4.0. El proyecto incluye un Space dedicado y un Modelfile de Ollama para despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini-instruct, fine-tuning QLoRA) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (modelo); CC BY-SA 4.0 (datos de entrenamiento) |
| Formato de pesos | GGUF (artefacto principal); repo de 12,2 GB |

## Arquitectura y entrenamiento

GeoParsePhi parte de `unsloth/Phi-4-mini-instruct-unsloth-bnb-4bit`, un checkpoint cuantizado en 4 bits de Phi-4-mini-instruct. Sobre esa base se aplico un fine-tuning con QLoRA (rango 16) durante 400 pasos, con tamano de batch efectivo 16 y tasa de aprendizaje 2e-4. El conjunto de entrenamiento es `wiki-geoparse-sft`, con aproximadamente 10.000 ejemplos compilados a partir de Few-NERD, Wikipedia y Wikivoyage.

El modelo no introduce innovaciones arquitectonicas propias: hereda la arquitectura del transformer decoder-only de Phi-4-mini y la adapta mediante instrucciones especificas para las tareas `Extract` y `Resolve`. La tarea `Extract` realiza reconocimiento de entidades nombradas y clasificacion en categorias (GPE, body_of_water, island, mountain, park, road/railway/highway/transit). La tarea `Resolve` recibe una mencion y una lista de candidatos con campos `name`, `country`, `parent`, `population`, `lat` y `lon`, y devuelve el candidato elegido con sus coordenadas en JSON. El prompt de sistema se distribuye en `system_prompt.json` y el usuario indica la tarea en el mensaje.

Las perdidas reportadas por el autor son 0,0315 en entrenamiento y 0,0487 en validacion. No se documenta el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; el procedimiento descrito corresponde a SFT supervisado con QLoRA.

## Capacidades

- Extraccion de entidades toponímicas en texto libre, clasificadas en GPE, cuerpos de agua, islas, montanas, parques y vias de transporte.
- Resolucion de menciones ambiguas frente a listas de candidatos con atributos geograficos y seleccion de coordenadas.
- Generacion de salidas estructuradas en JSON, tanto en formato lista para `Extract` como objeto por mencion para `Resolve`.
- Procesamiento de peticiones con multiples bloques `Mention:`/`Candidates:` en una misma consulta, devolviendo una lista ordenada de resultados.
- Generacion de texto conversacional (capacidad heredada de Phi-4-mini-instruct, no especializada por el fine-tuning).
- Soporte de tool calling / function calling: no disponible de forma especifica; el modelo sigue un protocolo de instrucciones propio basado en texto.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Geocodificacion asistida en pipelines de datos: el modelo procesa textos de Wikipedia o Wikivoyage, extrae menciones de lugares con `Extract` y despues consulta un gazetteer externo para que `Resolve` elija el candidato correcto.
- Enriquecimiento de articulos y noticias con metadatos geograficos: se extraen entidades de tipo GPE y se asignan coordenadas para construir mapas o indices geograficos a partir de corpus textuales.
- Analisis de menciones en redes de transporte: al reconocer categorias `road`, `railway`, `highway` y `transit`, permite extraer y desambiguar referencias a infraestructura vial en documentacion.
- Desambiguacion de toponimos homonimos en bases de datos historicas o enciclopedias: el modelo elige entre candidatos con distinto pais o division padre, tarea en la que los metodos basados solo en reglas fallan por falta de contexto.
- Preprocesamiento para sistemas de informacion geografica: convertir texto no estructurado en registros JSON con latitud y longitud listos para ingestion en un SIG o en un indice de busqueda geoespacial.
- Demo interactiva en entornos教育 o de investigacion: el Space del autor y el Modelfile de Ollama permiten probar geoparsing sin GPU dedicada gracias a la cuantizacion Q4_K_M.
- Etiquetado semi-automatico de datasets NER: el modelo sirve para preanotar menciones y tipos antes de revision humana, acelerando la construccion de corpus geograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta perdidas de entrenamiento (0,0315) y validacion (0,0487) sobre el dataset `wiki-geoparse-sft`, sin metricas comparativas (precisión, recall, F1) frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M de un modelo de aproximadamente 3,8 mil millones de parametros, la huella esperada se sitúa en el rango de 2,5 a 3,5 GB, mas el overhead de la ventana de contexto; el dato exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; el formato GGUF y la cuantizacion Q4_K_M estan orientados a ejecucion en CPU o en GPU de consumo.
- Cabe en GPU de consumo: si; el autor indica que se distribuye en GGUF para usar con llama.cpp u Ollama, lo que permite ejecutarlo en tarjetas de gama media y en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ianro04/GeoParsePhi --jinja`), Ollama (se incluye Modelfile), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoParsePhi | 3.836.021.856 | no disponible | Geoparsing especializado (Extract/Resolve) | MIT (modelo) | Hugging Face, GGUF |
| Phi-4-mini-instruct | no disponible en la informacion | no disponible | Instrucciones generales; base de este modelo | no disponible en la informacion | Hugging Face |
| Modelos NER genericos | no disponible | no disponible | Reconocimiento de entidades general | variable | variable |

No se dispone de datos comparativos de rendimiento frente a alternativas. La comparativa se limita a encuadrar GeoParsePhi como fine-tuning especializado de Phi-4-mini-instruct frente a su modelo base de proposito general.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre Few-NERD, Wikipedia y Wikivoyage, el comportamiento puede estar sesgado hacia la distribucion geografica y tematica de esas fuentes.
- Riesgo de alucinacion: la tarea `Resolve` exige que el modelo copie coordenadas de los candidatos proporcionados; cualquier desviacion del formato o seleccion fuera de la lista debe filtrarse en produccion. La tarea `Extract` puede omitir o clasificar incorrectamente entidades.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada y los ejemplos de la model card son breves.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento (`wiki-geoparse-sft`) usan CC BY-SA 4.0, lo que puede afectar a la redistribucion de derivados entrenados sobre esos datos.
- Requiere seguir estrictamente el protocolo de prompts: el prompt de sistema en `system_prompt.json` y el formato `Task: extract|resolve` con `Text:`, `Mention:` y `Candidates:`; desviarse de ese formato previsiblemente degrada el resultado.
- Es un modelo pequeno y especializado: no debe usarse como modelo generalista; su utilidad se limita a tareas de geoparsing en ingles.
- Despliegue: el unico archivo GGUF listado es Q4_K_M; no hay variantes de mayor precision publicadas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianro04/GeoParsePhi
- Space del proyecto: https://huggingface.co/spaces/ianro04/GeoParsePhi
- Dataset de entrenamiento: https://huggingface.co/datasets/ianro04/wiki-geoparse-sft
- Modelo base: https://huggingface.co/unsloth/Phi-4-mini-instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
