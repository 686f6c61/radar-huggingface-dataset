# abhi-0404/rihai-479-qwen3.5-4b

## Resumen

rihai-479-qwen3.5-4b es un adaptador LoRA (PEFT) publicado por el usuario abhi-0404 sobre el modelo base Qwen/Qwen3.5-4B, especializado en la extraccion de hechos y la clasificacion de decisiones de libertad bajo fianza para presos preventivos ("undertrial") en el marco de la Seccion 479 del BNSS (Bharatiya Nagarik Suraksha Sanhita) de India. El adaptador transforma las notas de caso en hechos estructurados que posteriormente se evaluan mediante un motor de reglas, de modo que la decision final no la toma el modelo de lenguaje sino un sistema deterministico.

El modelo esta disenado para un nicho muy concreto: el cribado juridico de causas de libertad condicional en India, con soporte para ingles, hindi y marati, incluyendo hindi romanizado. Su relevancia practica radica en que demuestra como un adaptador pequeno sobre un modelo de 4B puede elevar la precision de una tarea de extraccion de hechos de un 83,3 % (modelo base sin entrenar) a un 98,4 % en el conjunto de desarrollo de RihaiBench-479.

El repositorio ocupa 7,4 GB e incluye pesos en safetensors y GGUF, con libreria PEFT y licencia Apache 2.0. La informacion disponible no detalla la arquitectura interna del modelo base ni los datos exactos de entrenamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (recuento de parametros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr); incluye hindi romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen3.5-4B. La model card no describe la arquitectura del modelo base (transformer, MoE, hibrido, etc.) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan hiperparametros del adaptador como rango, alpha o modulos objetivo.

La innovacion principal es de diseno de sistema mas que de arquitectura: el adaptador se limita a extraer hechos de notas de caso y un motor de reglas independiente emite la decision final sobre la Seccion 479 del BNSS. Los tags del repositorio mencionan "adaption", "adaptive-data", "autoscientist" y "screening-aid", lo que sugiere un pipeline de adaptacion de datos orientado al cribado juridico, aunque no se aporta documentacion tecnica sobre estos componentes. El conjunto de evaluacion asociado es abhi-0404/rihaibench-479.

## Capacidades

- Extraccion de hechos estructurados a partir de notas de caso juridicas relacionadas con la Seccion 479 del BNSS.
- Generacion de texto conversacional en ingles, hindi y marati, con soporte de hindi romanizado.
- Clasificacion de decisiones de fianza mediante la combinacion del adaptador con un motor de reglas externo.
- Procesamiento de notas de caso en distintos niveles de calidad ("dev", "messy", "messy2", "messy3", "core" y "Track B").
- Soporte multilingue limitado a los tres idiomas declarados.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Cribado preliminar de causas de libertad condicional en India: el modelo extrae los hechos relevantes de notas de caso y el motor de reglas determina si procede aplicar la Seccion 479 del BNSS, reduciendo el tiempo de revision manual de expedientes.
- Asistencia a defensores y organizaciones de derechos civiles: el adaptador permite procesar lotes de notas de presos preventivos en hindi, marati o hindi romanizado y priorizar los casos con mayor probabilidad de cumplir los criterios de fianza.
- Normalizacion de notas de caso heterogeneas: los conjuntos "messy" y "messy2" muestran que el modelo tolera entradas ruidosas, util en registros penitenciarios con formatos inconsistentes.
- Analisis multilingue de expedientes: el rendimiento del 100 % en el conjunto de marati permite tratar documentacion en marati sin traduccion previa a ingles.
- Generacion de informes de cribado: el modelo puede producir resumenes estructurados de hechos que alimenten un sistema de gestion de casos o un panel de supervision.
- Integracion en pipelines de extraccion de informacion juridica: al ser un adaptador PEFT con version GGUF, puede desplegarse en entornos con recursos limitados para extraer campos concretos de notas de caso antes de pasarlos a un sistema de reglas.
- Evaluacion comparativa de modelos juridicos: el modelo sirve como referencia para medir la ganancia de un adaptador LoRA frente al modelo base en tareas de extraccion de hechos legales en idiomas indios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto abhi-0404/rihaibench-479, tarea "Section 479 BNSS fact extraction, decided by a rule engine". La metrica es el porcentaje de decisiones correctas.

| Conjunto de evaluacion | Notas | Rihai-479 run 1 (%) | Rihai-479 media de 3 runs (%) | Qwen3.5-4B sin entrenar (%) |
|---|---|---|---|---|
| dev | 300 | 98,3 | 98,4 | 83,3 |
| messy | 240 | 94,2 | 94,9 | 80,0 |
| messy2 | 240 | 93,3 | 93,9 | 85,8 |
| messy3 | 114 | 80,7 | 81,3 | 66,7 |
| core (frozen test) | 700 | 98,9 | 98,4 | 82,9 |
| Track B, all items (frozen test) | 200 | 93,0 | 94,3 | 86,5 |
| Track B, clean items (frozen test) | 163 | 91,4 | 93,0 | 86,5 |
| Marathi, all notes (frozen test) | 200 | 100,0 | 100,0 | 87,5 |
| Marathi, untagged notes (frozen test) | 177 | 100,0 | 100,0 | 87,6 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 4B y el repositorio ocupa 7,4 GB, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de esos datos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la disponibilidad de pesos GGUF sugiere que puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, pero no hay datos de rendimiento.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; vLLM, TGI o transformers con PEFT para el adaptador safetensors, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rihai-479-qwen3.5-4b | No disponible (base 4B) | No disponible | 98,4 % en dev; 98,4 % en core | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen3.5-4B sin entrenar | 4B (base) | No disponible | 83,3 % en dev; 82,9 % en core | No disponible | Hugging Face |
| Otros modelos legales para India | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria especializados en la Seccion 479 del BNSS o en cribado de fianza en India.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados; deben tratarse como indicativos.
- El modelo esta especializado en una unica tarea juridica y un unico marco legal (Seccion 479 del BNSS de India); no es un modelo de proposito general.
- El rendimiento cae notablemente en el conjunto messy3 (81,3 % de media), lo que indica sensibilidad a entradas muy ruidosas.
- La decision final la toma un motor de reglas externo; el modelo no debe usarse como unico criterio para decisiones legales sobre libertad de personas.
- No se documentan sesgos conocidos, pero el dominio juridico y los idiomas cubiertos son limitados.
- Riesgo de alucinacion en la extraccion de hechos no cuantificado; se recomienda validacion humana en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales no detalladas en la informacion disponible.
- No hay informacion sobre longitud de contexto, cuantizaciones concretas ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/abhi-0404/rihai-479-qwen3.5-4b
- Dataset de evaluacion: https://huggingface.co/datasets/abhi-0404/rihaibench-479
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
