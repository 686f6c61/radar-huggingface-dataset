# atse-ai/qwen3.6-35b-a3b-atse

## Resumen

`atse-ai/qwen3.6-35b-a3b-atse` es una conversión al formato ATSE del modelo `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos (MoE) con 36.000 millones de parámetros totales y 3.000 millones activos por token. La conversión la firma el proyecto atse-ai y su objetivo es ejecutar el modelo en un PC doméstico con una GPU de 16 GB, o incluso de 6 GB, apoyándose en la RAM del sistema para los expertos que no caben en VRAM.

El artefacto principal pesa 21,7 GB en disco (frente a los 72 GB del original en bf16) y usa una cuantización mixta de 5,1 bits por peso de media: expertos de 5 bits para los más usados y todas las matrices down, expertos de 4 bits calibrados con matriz de importancia para el resto, y 8 bits en atención, expertos compartidos y cabeza. El repo incluye además una versión completa en bf16 sin pérdida (71,9 GB) para verificación, con los 1.045 tensores comprobados byte a byte contra los ficheros safetensors originales de Qwen.

Su relevancia práctica es que permite servir un MoE de 36B en hardware de consumo con velocidades de decodificación de 160-175 tok/s en una RTX 5070 Ti de 16 GB y 35-46 tok/s en una GTX 1660 Ti de 6 GB, manteniendo una divergencia KL de 0,022 frente al bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 8 de 256 expertos por capa; cabeza MTP incluida |
| Parametros totales | 36B (36.000 millones) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 5 bits (expertos más usados y matrices down), 4 bits calibrada con matriz de importancia (resto de expertos), 8 bits (atención, expertos compartidos y cabeza); media de 5,1 bits por peso. Existe también versión bf16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ATSE (`.atse` + `.route.json`); la versión completa se distribuye en shards `.atse` con índice JSON, verificada contra los safetensors originales de Qwen |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 36.000 millones de parámetros totales y 3.000 millones activos por token, enrutando 8 de 256 expertos por capa. La conversión al formato ATSE no reentrena pesos: reorganiza y cuantiza el modelo original de Qwen manteniendo las matrices de atención, expertos compartidos y cabeza en 8 bits, y aplicando cuantización de 4 y 5 bits a los expertos según su frecuencia de uso en un texto de calibración (registrada en el fichero `.route.json`).

La innovación técnica destacable es el diseño de ejecución híbrida GPU+CPU: los expertos más usados residen en VRAM y el resto se ejecuta desde RAM en la CPU, de modo que el modelo no necesita caber completo en la GPU. El motor ATSE añade además decodificación especulativa con la cabeza MTP del propio modelo cuando resulta rentable. La versión completa en bf16 (71,9 GB, 20 shards) se ofrece como referencia de fidelidad: la verificación con `atse compare` confirma 1.045 tensores y 71,90 GB idénticos byte a byte respecto a los safetensors publicados por Qwen (revisión `345d467`). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código, según la documentación del modelo base Qwen3.6-35B-A3B (no se detallan capacidades específicas en la model card de esta conversión).
- Decodificación especulativa mediante la cabeza MTP incluida en el artefacto.
- Ejecución híbrida GPU+CPU con reparto automático de expertos según el perfil de uso calibrado.
- Servidor con API compatible con OpenAI (`atse serve`, endpoint `http://127.0.0.1:8080/v1`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un PC de sobremesa: con una GPU de 16 GB y 32 GB de RAM se obtienen 160-175 tok/s de decodificación y 0,2 s hasta el primer token, suficiente para chat interactivo fluido sin depender de la nube.
- Despliegue en equipos con GPU modesta: en una GTX 1660 Ti de 6 GB con 32 GB de RAM el modelo rinde 35-46 tok/s, lo que permite usar un MoE de 36B en hardware de gama baja donde no cabría en VRAM.
- Servicio de API compatible con OpenAI en red local: `atse serve` expone el modelo en `/v1`, de modo que aplicaciones existentes escritas contra la API de OpenAI pueden apuntar a `127.0.0.1:8080` sin cambios de código.
- Atención a varios usuarios concurrentes en un mismo equipo: con una RTX 5070 Ti de 16 GB el rendimiento agregado medido es de 125-137 tok/s con 4 usuarios y 114-126 tok/s con 8, adecuado para un pequeño grupo de trabajo interno.
- Procesamiento de prompts largos: la lectura de prompts de 4K y 16K tokens se realiza a ~1.500 y ~1.600 tok/s respectivamente, lo que permite alimentar documentos extensos en tareas de resumen o extracción.
- Evaluación y verificación de cuantizaciones: el repo incluye la versión bf16 sin pérdida con SHA-256 publicados, útil para validar pipelines de cuantización o comparar fidelidad frente al original de Qwen.
- Prototipado de aplicaciones de IA en investigación: al ser Apache 2.0 y ejecutarse en hardware de consumo, sirve para experimentar con un MoE de 36B sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta métricas de fidelidad y velocidad medidas por el autor:

| Metrica | Valor |
|---|---|
| Divergencia KL frente al bf16 original | 0,022 (96 ventanas de texto: prosa, código, chat) |
| Mismo token top que el bf16 | 96,1% |
| Decodificación, RTX 5070 Ti 16 GB, 1 usuario, borradores MTP | 160-175 tok/s |
| Primer token, RTX 5070 Ti 16 GB | 0,2 s |
| Rendimiento agregado, 4 / 8 usuarios | 125-137 / 114-126 tok/s |
| Decodificación, GTX 1660 Ti 6 GB + 32 GB RAM | 35-46 tok/s |
| Lectura de prompt, 4K / 16K tokens | ~1.500 / ~1.600 tok/s |
| Memoria necesaria | ~21,7 GB entre VRAM y RAM libre; GPU ≥ 6 GB |

## Requisitos de hardware

- VRAM + RAM libre: al menos ~22 GB en conjunto; la GPU debe tener 6 GB o más. El contexto largo requiere algo más de memoria.
- GPU de 24 GB o más: el modelo cabe casi por completo en GPU (velocidad no medida).
- GPU de 16 GB + 16 GB de RAM: ejecución con reparto GPU/CPU; 160-175 tok/s medidos en RTX 5070 Ti con 32 GB de RAM.
- GPU de 8-12 GB + 16-32 GB de RAM: ejecución con reparto; velocidad no medida.
- GPU de 6 GB + 32 GB de RAM: ejecución con reparto; 35-46 tok/s en GTX 1660 Ti.
- GPU de 6 GB con solo 16 GB de RAM: no cabe (~12 GB de RAM libre, por debajo del umbral de ~22 GB).
- Requisitos de software: ATSE 0.1.4 o superior para la versión cuantizada; ATSE 0.1.6 (no publicada en el momento de escribir la model card) para la versión bf16 completa. Windows y Linux con GPU NVIDIA y driver 580 o superior.
- Despliegue: motor ATSE (`atse pull`, `atse run`, `atse serve` con API compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 0,2 s y 160-175 tok/s de decodificación en RTX 5070 Ti 16 GB con un usuario; 35-46 tok/s en GTX 1660 Ti 6 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| atse-ai/qwen3.6-35b-a3b-atse | 36B / 3B | no disponible | ATSE, 21,7 GB (5,1 bits/peso) | Apache 2.0 | Ejecución híbrida GPU+CPU, KL 0,022 frente a bf16 |
| Qwen/Qwen3.6-35B-A3B | 36B / 3B | no disponible | safetensors bf16, 72 GB | Apache 2.0 | Modelo base; requiere ~72 GB de memoria |
| Versión bf16 en ATSE del mismo modelo | 36B / 3B | no disponible | ATSE shards, 71,9 GB | Apache 2.0 | Idéntica byte a byte al original; requiere ATSE 0.1.6 |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida: divergencia KL de 0,022 y coincidencia del token top del 96,1% frente al bf16, por lo que en tareas sensibles a la precisión puede degradarse la calidad.
- El artefacto depende de un motor propietario del proyecto (ATSE) y de su formato `.atse`; no es directamente cargable en ecosistemas estándar como transformers, vLLM o llama.cpp.
- La versión bf16 completa requiere ATSE 0.1.6, que no estaba publicada en el momento de escribir la model card; hasta entonces solo sirve para verificación.
- Requiere GPU NVIDIA con driver 580 o superior; no se menciona soporte para AMD, Apple Silicon ni CPU pura.
- La ejecución con reparto GPU/CPU depende de un umbral de ~22 GB entre VRAM y RAM libre; en equipos con 16 GB de RAM y GPU de 6 GB no arranca.
- Los idiomas soportados no están documentados en la ficha; la model card solo indica inglés en la etiqueta de conversación.
- La longitud de contexto del modelo no está indicada; las mediciones de prompt llegan a 16K tokens, pero no se especifica el máximo soportado.
- Las velocidades publicadas provienen de mediciones de un solo equipo (Ryzen 9 7900) y pueden variar según CPU, RAM y GPU.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Qwen y del motor ATSE por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atse-ai/qwen3.6-35b-a3b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revisión del modelo base usada para la verificación: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Motor ATSE (repositorio): https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
