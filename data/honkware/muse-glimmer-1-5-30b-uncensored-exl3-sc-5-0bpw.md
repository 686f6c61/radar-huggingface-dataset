# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 5,0 bits por peso del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario Honkware. El repositorio ocupa 20,9 GB en disco y la model card indica un requisito estimado de 15,7 GiB de VRAM, lo que permite ejecutar un modelo de aproximadamente 30.000 millones de parametros nominales en GPUs de gama alta para consumo (24 GB o superiores) con perdida de calidad muy reducida respecto al original sin cuantizar.

La cuantizacion emplea un codebook `mul1` con tasas semi-enteras, fusion de atencion Q/K/V/G y un suelo de atencion completa NoPE de 4 bits o mas. Segun la evaluacion del autor sobre `wiki2, 10x2048`, el modelo cuantizado obtiene una perplejidad de 6,12 frente a 6,09 del original, un incremento del 0,34 %, con una KL media de 0,0082. El repositorio esta etiquetado para tareas de image-text-to-text, uso agentico, coding y tool use, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una via practica de desplegar localmente un modelo multimodal de 30B con soporte de decodificacion especulativa (DFlash-2) mediante TabbyAPI o ExLlamaV3, manteniendo una fidelidad numerica muy cercana al modelo base en un unico espacio de VRAM de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atencion no disponibles |
| Parametros totales | 10.446.117.248 segun metadatos del Hub; el nombre del modelo indica 30B nominales (discrepancia no aclarada en la informacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (SC), codebook `mul1`; en la coleccion existen variantes de 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente al proceso de cuantizacion, no al entrenamiento del modelo base. El modelo original es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo multimodal de tipo image-text-to-text con soporte declarado para agentic-coding y tool-use. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es el esquema de cuantizacion EXL3: codebook `mul1` con tasas semi-enteras, fusion de atencion Q/K/V/G y un suelo minimo de 4 bits para las capas de atencion completa NoPE. El autor documenta que la variante de 5,0 bpw mantiene una perplejidad de 6,12 frente a 6,09 del modelo sin cuantizar, con KL media de 0,0082 y KL p95 de 0,0316, lo que situa la degradacion por debajo del 0,5 % en perplejidad. Ademas, el repositorio es compatible con decodificacion especulativa DFlash-2 emparejando un drafter assistant de la misma familia (por ejemplo, el de 6,0 bpw de 2,4 GB, recomendado por el autor).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades orientadas a agentes y coding agentico (etiqueta agentic-coding).
- El modelo base se distribuye como variante "Uncensored", lo que implica un ajuste para reducir rechazos; no se detallan las tecnicas empleadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 15,7 GiB de VRAM y soporte de tool calling, puede integrarse en un IDE o CLI que invoque herramientas (lectura de ficheros, ejecucion de tests) mediante un servidor TabbyAPI compatible con OpenAI.
- Analisis de capturas y diagramas tecnicos: al ser un modelo image-text-to-text, permite describir imagenes, extraer texto de capturas o interpretar diagramas de arquitectura en un flujo de documentacion tecnica.
- Agente autonomo de tareas multi-paso: las etiquetas agentic-coding y tool-use sugieren uso en bucles de razonamiento con llamadas a herramientas; la decodificacion especulativa DFlash-2 reduce la latencia en generaciones largas.
- Chat de atencion al cliente autoalojado: el modelo puede servir conversaciones multi-turno mediante TabbyAPI con API compatible con OpenAI, evitando enviar datos a terceros.
- Generacion aumentada por recuperacion (RAG) sobre documentacion interna: combinando el modelo con un recuperador, puede responder preguntas sobre manuales y ficheros tecnicos; la longitud de contexto real debe verificarse en el modelo base, ya que no esta documentada aqui.
- Evaluacion de modelos y experimentacion en investigacion: las variantes de 2,0 a 6,0 bpw de la coleccion permiten estudiar la relacion entre bits por peso y calidad (KL y perplejidad) en un mismo modelo, util para calibrar recetas de cuantizacion.
- Despliegue en GPUs de 16 GB con el drafter de 3,0 bpw (1,4 GB): combinacion pensada por el autor para GPUs ajustadas de 12 a 16 GB, util en prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar, evaluadas sobre `wiki2, 10x2048`:

| Variante | Tamano | VRAM | KL mediana | KL media | KL p95 | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 bpw (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38 % |
| 2,5 bpw (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72 % |
| 3,0 bpw (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90 % |
| 3,5 bpw (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79 % |
| 4,0 bpw (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49 % |
| 5,0 bpw (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34 % |
| 6,0 bpw (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00 % |

Referencia sin cuantizar: PPL 6,09.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,7 GiB segun la model card para la variante de 5,0 bpw; el repositorio ocupa 20,9 GB en disco.
- GPU recomendadas: GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090, RTX 5090, A5000, A6000, L40S, A100, H100). Con 16 GB solo cabria usando variantes de menor bpw (por ejemplo, 3,5 bpw con 11,4 GiB) o el drafter compacto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con margen para contexto; en GPUs de 16 GB es ajustado y requiere bajar a 3,5 bpw o menos.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python directa de ExLlamaV3 (version >= 1.7.5). No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Decodificacion especulativa: compatible con drafters DFlash-2 de la familia (1,4 GB a 3,0 GB segun bpw), lo que anade VRAM adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw (este) | 30B nominales (10,4B en metadatos) | no disponible | EXL3 5,0 bpw | Apache 2.0 | 15,7 GiB VRAM, multimodal |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 30B nominales | no disponible | EXL3 4,0 bpw | Apache 2.0 | 12,7 GiB VRAM, +0,49 % PPL |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw | 30B nominales | no disponible | EXL3 6,0 bpw | Apache 2.0 | 18,6 GiB VRAM, -1,00 % PPL |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B nominales | no disponible | safetensors sin cuantizar | Apache 2.0 | Referencia de calidad, PPL 6,09 |

No se dispone de datos de modelos de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" del modelo base ha sido ajustada para reducir rechazos; esto puede aumentar el riesgo de generar contenido danino o inapropiado en produccion sin filtros adicionales.
- El formato EXL3 solo funciona con ExLlamaV3 >= 1.7.5 y TabbyAPI; no es portable a llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue.
- Existe una discrepancia entre el nombre del modelo (30B) y los parametros reportados en los metadatos del Hub (10.446.117.248); conviene verificar el modelo base antes de planificar recursos.
- La longitud de contexto no esta documentada en esta ficha; debe consultarse en el modelo base.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion: no hay datos especificos del autor; como cualquier LLM, requiere validacion en tareas factuales.
- La cuantizacion introduce una degradacion minima (+0,34 % de perplejidad a 5,0 bpw), pero las variantes de 2,0 bpw presentan un +23,38 % de perplejidad, por lo que no son recomendables para tareas sensibles a la calidad.
- El repositorio tiene muy pocas descargas (6) y 0 likes en el momento de la consulta; no hay validacion comunitaria extensa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas aqui; conviene revisar la ficha del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9040
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
