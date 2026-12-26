# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x es un ajuste fino (finetune) del modelo base del mismo nombre de DavidAU, en una variante "abliterated" y sin censura orientada a escritura creativa, rol y razonamiento. Sobre ese modelo, mradermacher publica esta version en cuantizacion GGUF con calibracion imatrix (i1), lo que permite ejecutar el modelo en hardware de consumidor mediante llama.cpp y derivados.

El modelo declara 27.854.794.240 parametros segun los metadatos del Hub (etiquetado comercialmente como "30B"), con soporte de modo razonamiento ("thinking"), 54 modos de instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra-alto segun la propia model card, ademas de constructos predefinidos para agentes, programacion, docencia y brainstorming. La licencia declarada es Apache 2.0 y el unico idioma oficialmente soportado es el ingles.

Su relevancia practica radica en que concentra un modelo de ~28B en un unico repositorio GGUF con 25 variantes de cuantizacion (desde IQ1_S de 6,6 GB hasta Q6_K), lo que hace viable desplegarlo localmente en GPUs de 12 a 24 GB de VRAM y en CPUs con suficiente RAM, algo que el modelo original en bfloat16 no permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como dense en los tags; los tags tambien mencionan Mixture of Experts/MOE, dato contradictorio no aclarado en la model card) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, y el resto de la serie hasta Q6_K (25 variantes listadas en la model card). Tambien existen cuantizaciones estaticas en un repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original esta en bfloat16 segun los tags |

## Arquitectura y entrenamiento

Los metadatos del Hub describen el modelo como un transformer "dense" de aproximadamente 27,85 mil millones de parametros, aunque los tags incluyen simultaneamente "Mixture of Experts" y "MOE"; la informacion disponible no permite resolver esa contradiccion, por lo que no se puede confirmar si existe capa MoE ni el numero de parametros activos. El autor declara una arquitectura con modos de razonamiento por niveles (low, high, Xhigh) y un sistema de "constructos" preconfigurados para distintos dominios (agente, programador, profesor universal, brainstorming de negocio), lo que sugiere un ajuste fino orientado a instrucciones y personalidad mas que una innovacion arquitectonica.

El modelo base es un finetune de DavidAU etiquetado como "abliterated" y "uncensored", termino que en la practica indica que se ha eliminado o reducido la direccion de rechazo en la representacion interna para disminuir las negativas del modelo. Esta version concreta es una cuantizacion GGUF generada por mradermacher con calibracion imatrix (metodo i1, el recomendado actualmente por llama.cpp), no un reentrenamiento. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona soporte de "thinking" mediante etiquetas think, pero no detalla el mecanismo de entrenamiento asociado.

## Capacidades

- Generacion de texto en ingles con estilos de escritura creativa: ficcion, generacion de generos variados, guiones, narrativa y roleplaying.
- Modos de razonamiento configurables por prompts: la model card declara 54 modos de instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra-alto, seleccionables mediante instrucciones.
- Constructos predefinidos: 15 "AI Constructs", 5 "Super AI Constructs", 21 "AGI Constructs", mas constructos especificos de brainstorming y de negocio, profesor universal, agente y programador.
- Soporte de tool calling y function calling y de flujos de agentes, segun los tags "tools", "agents" y "harness".
- Capacidades de programacion y generacion de codigo, segun los tags "coder" y los constructos declarados (no cuantificadas).
- Etiquetas think para razonamiento explicito antes de responder.
- Capacidad de vision: la model card de mradermacher indica que es un modelo de vision y remite a los ficheros mmproj del repositorio de cuantizaciones estaticas, aunque esta rama i1 no incluye mmproj.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Escritura creativa y generacion narrativa: el finetune esta orientado explicitamente a ficcion, generos variados y novelas; el modelo puede usarse como asistente de redaccion en ingles, generando capitulos, dialogos y sinopsis con control de estilo mediante los modos de instruct.
- Roleplaying y personajes: los constructos y el ajuste sin censura permiten mantener personajes con personalidad persistente en conversaciones largas, util en prototipos de videojuegos narrativos y demos de chat.
- Agentes autonomos y automatizacion con herramientas: el soporte declarado de tool calling y los constructos de agente permiten integrar el modelo en un harness propio (por ejemplo, un agente que consulta APIs externas y compone resultados) siempre que se ejecute con plantillas de prompt compatible con el esquema de herramientas.
- Asistente de programacion: el constructo "Coder" y los modos de razonamiento alto permiten generar y revisar codigo en tareas de desarrollo, aunque no se publican benchmarks que respalden su calidad frente a modelos especificos de codigo.
- Generacion de ideas y planificacion de negocio: los constructos "Brainstorm Business AI Construct" y similares permiten usar el modelo como generador de estrategias, nombres de producto o planes de contenido en ingles.
- Tutorizacion y generacion de material didactico: el "Universal Teacher AI Construct" permite configurar el modelo como explicador de conceptos en distintos niveles de profundidad, aprovechando los modos de razonamiento low/high/Xhigh.
- Prototipos locales con privacidad total: gracias a las cuantizaciones de 10-18 GB, se puede desplegar en una estacion de trabajo con GPU de 24 GB y procesar textos que no salen del equipo, usando llama.cpp, Ollama o LM Studio.
- Investigacion sobre especificacion de cuantizaciones: el repositorio sirve como material para evaluar el impacto de i1 imatrix frente a cuantizaciones estaticas en un modelo de ~28B, dado que se ofrecen ambos conjuntos de ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S 6,6 GB; IQ1_M 7,2 GB; IQ2_XXS 8,1 GB; IQ2_XS 8,8 GB; IQ2_S 9,2 GB; IQ2_M 9,9 GB; Q2_K_S 10,1 GB; Q2_K 10,8 GB; IQ3_XXS 11,2 GB; IQ3_XS 12,1 GB; Q3_K_S/IQ3_S 12,6 GB; y el resto de variantes hasta Q6_K (mas de 18 GB), segun los tamanos publicados por mradermacher.
- Calidad esperada: las cuantizaciones por debajo de Q3 suelen degradar notablemente la coherencia; el autor marca Q2_K_S como "very low quality" y IQ3_XXS como "lower quality". Para uso serio se recomienda IQ4_XS o superior.
- GPU recomendadas: para cuantizaciones de 4 bits (15-18 GB), una RTX 3090/4090 (24 GB) o A6000/H100; para cuantizaciones de 6-8 bits, A100/H100 con 40-80 GB. En consumer GPU de 12 GB solo caben cuantizaciones Q2/Q3 con perdida de calidad evidente.
- Compatible con consumer GPU: si en RTX 3090, 4090, 4070 Ti Super y similares con 16-24 GB, usando variantes IQ4 y Q5.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF como text-generation-server. Para el modelo original en bfloat16 se puede usar transformers con vLLM o TGI, aunque requiere ~56 GB de VRAM.
- Latencia y throughput: no disponibles; dependen de cuantizacion y hardware y no se publican mediciones.
- Fichero imatrix incluido (0,1 GB) para generar cuantizaciones propias si se dispone de hardware y corpus de calibracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia... i1-GGUF (este modelo) | 27,85 B | no disponible | apache-2.0 | Hugging Face, GGUF i1 | Finetune sin censura, centrado en ingles, 54 modos por nivel de razonamiento |
| Modelo base DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x | 27,85 B | no disponible | apache-2.0 | Hugging Face, bfloat16 | Referencia sin cuantizar; requiere ~56 GB VRAM |
| mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF | 27,85 B | no disponible | apache-2.0 | Hugging Face, GGUF estatico | Cuantizaciones sin imatrix; incluye mmproj para vision |

No se dispone de comparativa con modelos de otras familias (Llama, Qwen, Mistral) porque no hay brechas de rendimiento publicadas para este finetune en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo habla ingles; cualquier uso en castellano u otros idiomas degrada la calidad.
- La condicion "uncensored" y "abliterated" implica que el modelo puede generar contenido sensible o inapropiado; no es apto para aplicaciones de cara al publico sin filtros adicionales y revision de politicas.
- Los tags presentan una contradiccion en la arquitectura (dense y MoE a la vez), lo que impide afirmar con seguridad si hay parametros activos o si el rendimiento por token sera el de un modelo denso de ~28B.
- Riesgo de alucinacion: no hay benchmarks publicados para calibrar la fiabilidad en tareas factuales; en un modelo sin censura y orientado a creatividad el riesgo de confabulacion en tareas tecnicas es alto.
- Calidad de las cuantizaciones bajas: IQ1/IQ2 son experimentalmente poco utiles para aplicaciones reales, tal y como advierte el propio autor.
- No se puede asumir capacidad de vision en esta rama: los ficheros mmproj se encuentran en el repositorio de cuantizaciones estaticas, no en esta.
- La licencia Apache 2.0 aplica al peso cuantizado, pero el autor del modelo base puede imponer condiciones adicionales no visibles; conviene revisar el repositorio original antes de un despliegue comercial.
- La fecha de creacion es diciembre de 2026; el ecosistema puede evolucionar y los ficheros no estan garantizados a largo plazo (no hay datos de mantenimiento activo).
- El modelo no esta en un repositorio con pipeline declarado, por lo que la integracion con Hugging Face transformers puede requerir inicializacion manual desde GGUF.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Listado de ficheros del modelo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Guia de uso de GGUF (referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Paper, blog o demo oficiales: no disponible.
