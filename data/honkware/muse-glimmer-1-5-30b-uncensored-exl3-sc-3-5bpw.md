# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw es una cuantización EXL3 de 3,5 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware el 20 de diciembre de 2026 y actualizada el 25 de diciembre del mismo año. El modelo base procede de OpenUncensored y, segun los metadatos del Hub, maneja la tarea image-text-to-text con soporte declarado de tool-use y agentic-coding.

La relevancia de esta variante es practica: comprime el modelo original en el formato EXL3 de ExLlamaV3 (codebook `mul1`, attention Q/K/V/G fusionada con tying y un minimo de 4 bits en las capas de atencion completa sin RoPE), con un tamaño de repositorio de 16,2 GB y una VRAM estimada por el autor de 11,4 GiB. Segun la tabla de la model card, el modelo cuantizado obtiene una perplejidad de 6,20 frente a 6,09 de la referencia sin cuantizar, es decir, un incremento del 1,79 %.

Los metadatos del Hub indican 8.103.950.720 parametros en los pesos (el nombre comercial habla de 30B), 160 descargas y 1 like. La licencia declarada es Apache 2.0 y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | 8.103.950.720 segun metadatos del Hub; las etiquetas del modelo indican "30B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,5 (SC) bpw, codebook `mul1`; variantes hermanas a 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
La arquitectura interna del modelo base no se detalla en la informacion proporcionada. Lo que si documenta el autor de la cuantizacion es el esquema de compresion EXL3: codebook `mul1` con tasas semi-enteras, fusion de atencion Q/K/V/G con tying y un umbral de `>= 4` bits para las capas de atencion completa sin posicional (NoPE). La cuantizacion se evaluo sobre `wiki2, 10x2048` frente a una referencia sin cuantizar con PPL 6,09.

En este punto de 3,5 bpw, las metricas de divergencia reportadas son mediana KL de 0,0101, KL media de 0,0350 y p95 KL de 0,1347, con una PPL de 6,20 (+1,79 % respecto a la referencia). La progresion de la coleccion muestra la relacion entre bits y calidad: a 2,0 bpw la PPL sube a 7,52 (+23,38 %) y a 4,0 bpw baja a 6,12 (+0,49 %). El autor declara que el modelo soporta decodificacion especulativa DFlash-2 emparejandolo con un drafter `Muse-Glimmer-1.5-30B-assistant`. No se tiene informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en formato multimodal image-text-to-text (pipeline declarado en el Hub).
- Procesamiento de imagen y texto como entrada, con salida de texto.
- Soporte de tool calling / function calling segun las etiquetas del modelo.
- Flujos agenticos y tareas de agentic-coding declaradas por el autor.
- Modelo etiquetado como "uncensored", es decir, sin las restricciones de seguridad tipicas del modelo original.
- Decodificacion especulativa compatible mediante drafters DFlash-2 de la misma familia.
- Idiomas concretos: no disponible.

## Casos de uso
- Servidor local compatible con OpenAI: mediante TabbyAPI, el modelo puede exponerse como endpoint HTTP y sustituir llamadas a la API de OpenAI en aplicaciones existentes sin reescribir clientes.
- Chat multimodal con imagen en escritorio: usando text-generation-webui con el loader ExLlamaV3, sirve para asistentes locales que reciben capturas o imagenes y responden en texto.
- Programacion agentica en local: gracias a las etiquetas de tool-use y agentic-coding, puede integrarse en bucles de edicion de codigo con herramientas externas en entornos donde no se quiere enviar codigo a la nube.
- Evaluacion de calidad de cuantizacion: la tabla KL/PPL de la coleccion permite comparar el impacto de distintos bpw en una tarea real antes de desplegar, algo util para decidir entre 3,5 y 4,0 bpw.
- Despliegue en GPU de 12-16 GB: con 11,4 GiB de VRAM estimados para los pesos, es candidato para estaciones con RTX 4070 Ti Super, RTX 4080 o similares, y el drafter de 1,4 GB permite anadir decodificacion especulativa en 16 GB.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos con filtrado eliminado en tareas de red teaming o analisis de sesgos, siempre con las advertencias legales y eticas pertinentes.
- Herramientas de vision por lotes en local: pipelines que clasifican o describen imagenes con un modelo ejecutado en un unico equipo, sin coste por token de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta metricas de cuantizacion respecto a la referencia sin cuantizar:

| Metrica | Valor |
|---|---|
| Perplejidad (referencia sin cuantizar) | 6,09 |
| Perplejidad (este repo, 3,5 bpw) | 6,20 |
| Incremento de PPL | +1,79 % |
| Mediana KL | 0,0101 |
| KL media | 0,0350 |
| p95 KL | 0,1347 |
| Metodo de evaluacion | wiki2, 10x2048 |

## Requisitos de hardware
- VRAM estimada por el autor para este repo: 11,4 GiB (pesos de 16,2 GB en disco).
- Para decodificacion especulativa, sumar el drafter: 1,4 GB a 3,0 bpw segun la variante elegida (hasta 3,0 GB el de 8,0 bpw).
- Cabe en GPU de consumo con 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) y con holgura en 24 GB (RTX 4090, RTX 3090).
- En 12 GB puede entrar justo con la variante de 2,5 bpw (8,3 GiB) o 3,0 bpw (9,8 GiB); este repo de 3,5 bpw queda muy justo.
- Requiere ExLlamaV3: no funciona con llama.cpp, Ollama ni TGI, que no soportan el formato EXL3.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui con loader ExLlamaV3, o la API Python directa de exllamav3 (`>= 1.7.6`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
El autor mantiene la misma familia en distintos bpw; no se dispone de comparativas con modelos de otros fabricantes.

| Variante | BPW | Tamaño | VRAM | PPL | ΔPPL vs base |
|---|---|---|---|---|---|
| EXL3 2,0 (SC) | 2,0 | 11,4 GB | 6,8 GiB | 7,52 | +23,38 % |
| EXL3 2,5 (SC) | 2,5 | 13,1 GB | 8,3 GiB | 6,63 | +8,72 % |
| EXL3 3,0 (SC) | 3,0 | 14,6 GB | 9,8 GiB | 6,33 | +3,90 % |
| EXL3 3,5 (SC) (este repo) | 3,5 | 16,2 GB | 11,4 GiB | 6,20 | +1,79 % |
| EXL3 4,0 (SC) | 4,0 | 17,8 GB | 12,7 GiB | 6,12 | +0,49 % |
| EXL3 5,0 (SC) | 5,0 | 20,9 GB | 15,7 GiB | 6,12 | +0,34 % |
| EXL3 6,0 (SC) | 6,0 | 24,1 GB | 18,6 GiB | 6,03 | -1,00 % |

## Limitaciones y advertencias
- El modelo es "uncensored": no tiene los filtros de seguridad tipicos, por lo que puede generar contenido inapropiado y su uso en produccion exige moderacion externa.
- Riesgo de alucinacion inherente a un modelo de lenguaje; no hay datos de benchmarks que permitan cuantificarlo aqui.
- La cuantizacion a 3,5 bpw introduce una perdida del 1,79 % en perplejidad; para tareas sensibles a precision (codigo, razonamiento) conviene valorar 4,0 bpw o superior.
- No hay informacion sobre sesgos ni sobre la composicion de los datos de entrenamiento del modelo base.
- La discrepancia entre el nombre comercial (30B) y los parametros declarados (8.103.950.720) debe tenerse en cuenta al dimensionar hardware.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el modelo base "uncensored" puede arrastrar obligaciones o avisos propios del autor original que no se detallan aqui.
- Formato EXL3 restringe el despliegue a ExLlamaV3 y TabbyAPI; no hay GGUF ni otras conversiones disponibles en la informacion proporcionada.
- Idiomas y longitud de contexto desconocidos: no es posible planificar despliegues multilingues o con ventanas largas sin verificar el modelo base.
- Repositorio con 160 descargas y 1 like: comunidad pequeña, menor probabilidad de soporte o correcciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
