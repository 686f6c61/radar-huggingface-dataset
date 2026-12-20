# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw es una cuantizacion EXL3 de 2,0 bits por peso (variante SC, con codebook `mul1` y tasas semi-enteras) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware para el motor de inferencia ExLlamaV3. El objetivo de esta version es comprimir un modelo de 30.000 millones de parametros hasta 11,4 GB en disco y unos 6,8 GiB de VRAM, de modo que pueda ejecutarse en GPU de consumo de gama alta (12-16 GB) con un coste de calidad medido y acotado frente al modelo sin cuantizar.

El modelo base es un modelo de vision-lenguaje (pipeline `image-text-to-text`) orientado a generacion conversacional, uso de herramientas y programacion agentica. La cuantizacion emplea un codebook `mul1` con tasas semi-enteras, fusion de atencion Q/K/V/G y un suelo de 4 bits para las capas de atencion completa NoPE, ademas de 4 bits en cabezas y 6 bits en el modulo de vision. Segun la model card, la evaluacion en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,05) arroja una perplejidad de 7,42, es decir, un incremento del 22,79 %, con KL media de 0,2662.

Su relevancia practica es doble: permite servir un modelo multimodal de 30B en hardware modesto y ofrece una coleccion completa de cuantizaciones hermanas (2,5 a 6,0 bpw) y drafters para decodificacion especulativa DFlash-2, lo que facilita ajustar el compromiso entre VRAM y calidad. Es un artefacto de inferencia, no un modelo entrenado desde cero: todo el conocimiento y las capacidades provienen del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base; cuantizacion EXL3 con atencion fusionada Q/K/V/G |
| Parametros totales | 30B en el modelo base; 5.683.296.640 parametros reportados en los metadatos del Hub para este repo |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,0 bpw (SC), codebook `mul1` con `k_step=0.5`; cabezas a 4 bits, vision a 6 bits, suelo de 4 bits en atencion completa NoPE; out-scales en modo `auto`; 250 filas de calibracion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con configuracion EXL3 (`quantization_config.json`); libreria `exllamav3` |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. El modelo base es un transformer multimodal de 30B de parametros que acepta entradas de imagen y texto y genera texto; la model card no detalla la arquitectura interna del base (numero de capas, dimensiones, tipo de atencion o modulo de vision). La receta de cuantizacion aplicada por Honkware usa el formato EXL3 de ExLlamaV3 con 2,0 bits por peso en modo SC, un codebook `mul1` con tasas semi-enteras (`k_step=0.5`), fusion de las proyecciones Q/K/V/G, cabezas a 4 bits, modulo de vision a 6 bits y un suelo minimo de 4 bits para las capas de atencion completa NoPE. La calibracion se realizo con 250 filas y out-scales automaticos.

La model card no proporciona datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias. Tampoco detalla innovaciones de entrenamiento. La unica tecnica destacable documentada en el repo es el soporte de decodificacion especulativa mediante drafters DFlash-2 compatibles con `exllamav3 >= 1.7.5` y con TabbyAPI a traves del parametro `draft_model`.

## Capacidades

- Generacion de texto conversacional en modo multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto a texto.
- Programacion agentica: el repo etiqueta el modelo como `agentic-coding`, lo que indica orientacion a tareas de codigo con agentes.
- Uso de herramientas: la etiqueta `tool-use` confirma soporte de tool calling / function calling en el modelo base.
- Razonamiento multi-paso: implicito en el uso agentico declarado; no se documentan modos de pensamiento ni etiquetas think en la informacion disponible.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Capacidad de vision: si, con cuantizacion dedicada de 6 bits para el modulo de vision.
- Decodificacion especulativa: soportada mediante drafters DFlash-2 de la coleccion del autor, con tamanos de 1,4 a 3,0 GB en EXL3 y 5,5 GB en BF16.

## Casos de uso

- Asistente de programacion con agentes en local: el modelo puede integrarse en un bucle de tool calling (lectura de ficheros, ejecucion de comandos, edicion de codigo) sobre una GPU de 12-16 GB gracias a los 6,8 GiB de VRAM del quant a 2,0 bpw, con la etiqueta `agentic-coding` como indicador de idoneidad.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones en las que el usuario envia capturas de pantalla, facturas o fotografias de producto; la ventana de contexto real debe validarse porque no esta publicada.
- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, capturas de errores o esquemas pueden adjuntarse a la consulta y el modelo responde en texto, con el modulo de vision cuantizado a 6 bits para preservar calidad.
- Servidor compatible con OpenAI en infraestructura propia: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a la nube en flujos internos sin reescribir el codigo cliente.
- Prototipado e investigacion en equipos con VRAM limitada: la coleccion de quants de 2,0 a 6,0 bpw permite medir el impacto de la cuantizacion (de +22,79 % a +0,29 % de delta de perplejidad) y elegir el punto de operacion segun la GPU disponible.
- Generacion asistida en entornos sin conexion: al ejecutarse con ExLlamaV3 en local, es adecuado para entornos con requisitos de confidencialidad donde no se pueden enviar imagenes ni codigo a servicios externos.
- Aceleracion de inferencia con drafters: en GPUs de 24-32 GB se puede emparejar con un drafter de 6,0 u 8,0 bpw para reducir la latencia de generacion manteniendo la calidad del modelo principal.

## Benchmarks y rendimiento

La model card publica unicamente metricas de cuantizacion (KL y perplejidad en `wiki2, 10x2048` frente a la referencia sin cuantizar con PPL 6,05), no benchmarks de tareas como MMLU o HumanEval.

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,0953 | 0,2662 | 1,0564 | 7,42 | +22,79 % |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0369 | 0,1163 | 0,4392 | 6,58 | +8,76 % |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0194 | 0,0703 | 0,2826 | 6,23 | +3,05 % |
| 3,5 (SC) | 16,2 GB | 11,3 GiB | 0,0098 | 0,0381 | 0,1558 | 6,14 | +1,61 % |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0054 | 0,0288 | 0,1141 | 6,07 | +0,33 % |
| 5,0 (SC) | 20,9 GB | 15,6 GiB | 0,0019 | 0,0223 | 0,0676 | 6,01 | -0,60 % |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0017 | 0,0063 | 6,06 | +0,29 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,8 GiB segun la model card para el quant de 2,0 bpw, mas el overhead de contexto KV y del modulo de vision; con ventanas de contexto largas el consumo real sera mayor (longitud de contexto no disponible).
- GPU recomendadas: el repo apunta a GPUs de 12-16 GB como objetivo para este quant; los drafters DFlash-2 se describen para GPUs de 12-16 GB (3,0 bpw), 16 GB (4,0 bpw) y 24-32 GB (6,0 y 8,0 bpw).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores; en 8 GB el margen es muy ajustado una vez anadido el contexto KV.
- Opciones de despliegue: ExLlamaV3 (`>= 1.7.5`) como API Python directa, TabbyAPI como servidor HTTP compatible con OpenAI y text-generation-webui con el loader ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, que no soportan el formato EXL3.
- Latencia y throughput: no disponibles; la decodificacion especulativa con drafters DFlash-2 esta soportada y puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw (este) | 30B (base) | no disponible | EXL3 2,0 bpw, 11,4 GB | apache-2.0 | Delta PPL +22,79 %; 6,8 GiB VRAM |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 30B (base) | no disponible | EXL3 4,0 bpw, 17,8 GB | apache-2.0 | Delta PPL +0,33 %; 12,7 GiB VRAM |
| Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw | 30B (base) | no disponible | EXL3 6,0 bpw, 24,1 GB | apache-2.0 | Delta PPL +0,29 %; 18,6 GiB VRAM |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | safetensors sin cuantizar | apache-2.0 | Referencia de calidad, PPL 6,05 |

No hay datos en la informacion proporcionada para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Perdida de calidad medible: a 2,0 bpw el delta de perplejidad es del +22,79 % y la KL media de 0,2662; para tareas sensibles a precision (codigo, matematicas, uso de herramientas) conviene validar con evaluaciones propias o subir a 3,0-4,0 bpw.
- Dependencia de ExLlamaV3: el formato EXL3 solo se carga con `exllamav3 >= 1.7.5`, TabbyAPI o text-generation-webui; no hay soporte en llama.cpp, Ollama, vLLM ni TGI.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se declaran restricciones adicionales en la informacion disponible.
- Sesgos conocidos: no disponibles; al ser una cuantizacion, hereda los sesgos del modelo base, que no se documentan en la ficha.
- Riesgo de alucinacion: no cuantificado; la cuantizacion agresiva a 2,0 bpw puede incrementar errores en generacion factual y de codigo.
- Idiomas: no declarados en el Hub; no se puede asumir soporte multilingue sin evaluacion previa.
- Longitud de contexto: no disponible, lo que impide planificar el consumo de VRAM del cache KV en produccion.
- Metadatos inconsistentes: el nombre del repo indica 30B, pero los metadatos del Hub reportan 5.683.296.640 parametros; conviene verificar la configuracion real antes de dimensionar el despliegue.
- Adopcion muy baja: 7 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria de la calidad del quant.
- El modulo de vision se cuantiza a 6 bits y las capas de atencion completa NoPE tienen un suelo de 4 bits; el resto de capas puede degradarse mas que esas secciones.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de quants SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion de quants EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Quant hermano 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Quant hermano 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Quant hermano 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Quant hermano 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Quant hermano 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Quant hermano 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
