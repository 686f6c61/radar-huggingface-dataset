# AtomicChat/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B GGUF es la version cuantizada en formato GGUF de los pesos BF16 originales de meta-models/Muse-Glimmer-1.5-30B, una familia multimodal de tipo image-text-to-text publicada por meta-models y redistribuida por AtomicChat para su uso local con llama.cpp y la aplicacion Atomic Chat. Con 27.854.794.240 parametros en los pesos completos y un pipeline declarado de image-text-to-text, el modelo cubre generacion de texto conversacional y comprension de imagenes.

La aportacion principal de esta publicacion no es el modelo base, sino el trabajo de cuantizacion: mezcla de precisiones guiada por imatrix, tecnicas propietarias denominadas GSQ y RCO, y un conjunto de variantes de 2 y 3 bits que reducen un modelo de cerca de 28.000 millones de parametros a ficheros de entre 7,21 GB y 10,65 GB en disco, aptos para GPU de consumo. AtomicChat publica ademas metricas de acuerdo de siguiente token frente a BF16 y divergencia KL, lo que permite elegir el fichero segun el presupuesto de VRAM.

Es relevante ahora porque la licencia Apache 2.0 y la disponibilidad de GGUF con decodificacion especulativa (dflash2) habilitan despliegues locales de un modelo multimodal de casi 28.000 millones de parametros en hardware modesto, con 366.213 descargas acumuladas y actualizacion el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones: IQ2_XXS, IQ3_S, variantes GSQ-RCO y RCO (imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16); repo de 296,0 GB con multiples variantes |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la publicacion cuantizada y no describe la arquitectura interna del modelo base: no se detalla si es transformer denso, MoE o hibrida, ni el numero de capas, cabezas o dimension de embeddings. El pipeline del Hub (image-text-to-text) confirma que el modelo procesa imagen y texto para generar texto, y los pesos completos suman 27.854.794.240 parametros, lo que encaja con la denominacion comercial de 30B.

El proceso de cuantizacion si esta documentado: se parte de los pesos BF16 originales de la revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa, se aplica imatrix para asignar precision por capa/tensor y se generan ficheros de precision mixta con esquemas GSQ (redondeo) y RCO (asignacion de precision) propios de AtomicChat. Los tags indican soporte para llama.cpp y para decodificacion especulativa mediante dflash2. No se informa de datos de entrenamiento, numero de tokens, composicion del dataset ni de fases de RLHF/DPO o ajuste por preferencias.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Comprension de imagenes y generacion de texto a partir de texto e imagen (pipeline image-text-to-text).
- Generacion de codigo, con metricas propias de acuerdo con BF16 sobre muestras de codigo.
- Inferencia local en llama.cpp y en Atomic Chat; compatible con endpoints del Hub.
- Decodificacion especulativa mediante dflash2, orientada a reducir latencia en decodificacion autoregresiva.
- Reasoning con etiquetas think: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no documentadas para esta publicacion; existe una publicacion separada orientada a Hermes Agent con LoRA.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede mantener dialogo multi-turno con el historial en el proprio servidor sin envio de datos a terceros, gracias a la licencia Apache 2.0 y al despliegue con llama.cpp.
- Analisis de imagenes en escritorio: con una variante de 7,95 GB (GSQ-RCO IQ2_XXS_S) se puede describir, resumir o extraer informacion de capturas e imagenes desde una GPU de consumo, manteniendo el 81,50% de acuerdo de siguiente token con BF16 en texto.
- Generacion de codigo asistida en estaciones de trabajo: la variante RCO IQ3_S de 10,65 GB supera el 90% de acuerdo top-1 con BF16 en texto y codigo (90,451% y 90,634%), suficiente para autocompletado e integracion en editores sin salida a la nube.
- Prototipado de pipelines multimodales: investigadores pueden evaluar un modelo image-text-to-text de casi 28.000 millones de parametros en una sola GPU consumer antes de mover la carga a un modelo mayor o a un servicio gestionado.
- Despliegue en equipos con 8 GB de VRAM: los ficheros de 7,21 a 7,46 GB permiten ejecutar el modelo con offload parcial o total en GPU de gama media, algo inviable con los pesos BF16.
- Evaluacion de tecnicas de cuantizacion: los pares GSQ-RCO y RCO del mismo tamano (por ejemplo 8,70 GB, 9,80 GB y 10,65 GB) permiten medir el efecto del esquema de redondeo sobre KL y acuerdo top-1 en un modelo real.
- Uso comercial sin restricciones copyleft: al ser Apache 2.0, el modelo cuantizado puede integrarse en productos cerrados y fine-tunearse, algo relevante frente a cuantizaciones con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos de calidad publicados son metricas de fidelidad de la cuantizacion frente a BF16, medidas por AtomicChat en una prueba sobre H100 con muestras de texto y de codigo:

| Descarga | GB en disco | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO IQ2_XXS_XS | 7,46 | 77,511% | 0,452002 | 79,955% | 0,420337 |
| GSQ-RCO IQ2_XXS_S | 7,95 | 81,500% | 0,313409 | 82,252% | 0,319388 |
| RCO IQ2_XXS_RM | 8,70 | 84,983% | 0,193622 | 85,630% | 0,209463 |
| RCO IQ2_XXS_RL | 9,80 | 88,795% | 0,115503 | 88,924% | 0,131727 |
| RCO IQ3_S_RCO | 10,65 | 90,451% | 0,081397 | 90,634% | 0,092646 |

| Descarga (comparativa) | GB en disco | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 | 77,444% | 0,449702 | 79,741% | 0,417685 |
| GSQ-RCO IQ2_XXS_M | 8,70 | 85,099% | 0,194208 | 85,533% | 0,213148 |
| GSQ-RCO IQ2_XXS_L | 9,80 | 88,661% | 0,120785 | 88,844% | 0,133902 |
| GSQ-RCO IQ3_S_GSQ | 10,65 | 90,365% | 0,086210 | 90,408% | 0,093855 |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan entre 7,21 y 10,65 GB en disco en las variantes ligeras citadas, por lo que la VRAM necesaria para pesos es al menos ese tamano mas el espacio para el KV cache; el contexto y el prompt de vision anaden memoria adicional no cuantificada en la informacion disponible.
- GPU de consumo: las variantes de 7,46 y 7,95 GB caben en GPU de 8 GB con contexto corto o con offload parcial; las de 9,80 y 10,65 GB encajan en GPU de 12 GB o superiores.
- GPU de datacenter y estaciones de trabajo: los pesos BF16 completos (unos 55,7 GB) requieren A100/H100 de 80 GB o varias GPU; el repo completo pesa 296,0 GB, por lo que conviene descargar solo el fichero elegido.
- Opciones de despliegue: llama.cpp y Atomic Chat (soporte principal declarado); el Hub marca compatibilidad con endpoints. vLLM, Ollama y TGI no figuran como soportados en la informacion disponible, aunque algunos pueden consumir GGUF de forma experimental.
- Aceleracion: decodificacion especulativa dflash2 mediante los tags de la publicacion; no se publican cifras de latencia ni de throughput en tokens por segundo, solo el hardware de prueba (H100) de las mediciones de fidelidad.

## Comparativa con modelos similares

No hay en la informacion disponible datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (multimodales image-text-to-text de ~28-30B en GGUF). La unica comparativa documentada es interna, entre variantes de cuantizacion del propio modelo y frente al original BF16:

| Alternativa | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 27,85B | no disponible | referencia | Apache 2.0 | repo base en el Hub |
| GSQ-RCO IQ2_XXS_S (7,95 GB) | 27,85B | no disponible | 81,50% top-1 texto vs BF16 | Apache 2.0 | GGUF en esta publicacion |
| RCO IQ2_XXS_RL (9,80 GB) | 27,85B | no disponible | 88,795% top-1 texto vs BF16 | Apache 2.0 | GGUF en esta publicacion |
| RCO IQ3_S_RCO (10,65 GB) | 27,85B | no disponible | 90,451% top-1 texto vs BF16 | Apache 2.0 | GGUF en esta publicacion |

## Limitaciones y advertencias

- No hay evaluaciones estandar publicadas: el rendimiento real en razonamiento, matemáticas o codigo fuera de las muestras internas de AtomicChat no esta verificado.
- Las metricas de fidelidad se midieron sobre muestras concretas de texto y codigo en H100; las cifras de acuerdo top-1 no son una garantia de calidad general y pueden variar con el dominio y el idioma.
- Las variantes de 2 bits (IQ2_XXS) degradan la distribucion de probabilidades: los valores de KL aumentan notablemente al bajar de 9,80 a 7,46 GB, lo que afecta a tareas sensibles a la calibracion.
- El contexto maximo, los idiomas soportados y el comportamiento con prompts de imagen largos no estan documentados.
- Riesgo de alucinacion inherente a un modelo de este tamano en tareas de conocimiento factual; no se documenta entrenamiento de alineacion en esta publicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion; deben conservarse los avisos de copyright y la atribucion al modelo base de meta-models.
- La publicacion tambien enlaza variantes "uncensored" y un LoRA para Hermes Agent en paginas separadas; su comportamiento y licencia deben verificarse antes de usarlas en produccion.
- El repo agrega 296,0 GB por la suma de variantes; descargar un unico fichero es imprescindible en entornos con disco limitado.

## Enlaces

- Publicacion en Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- LoRA para Hermes Agent: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA
- Variante sin censura: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Comunidad Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API: https://aimlapi.com/uncensored-ai-api
- Fichero recomendado por debajo de 8 GB: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Glimmer-1.5-30B-GSQ-RCO-7950M-IQ2_XXS_S.gguf
- Fichero recomendado por debajo de 10 GB: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Glimmer-1.5-30B-RCO-9800M-IQ2_XXS_RL.gguf
- Fichero mas preciso de la seleccion: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Glimmer-1.5-30B-RCO-10650M-IQ3_S_RCO.gguf
