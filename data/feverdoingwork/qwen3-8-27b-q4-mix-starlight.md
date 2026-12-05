# feverdoingwork/Qwen3.8-27B-Q4-mix-Starlight

## Resumen

Qwen3.8-27B-Q4-mix-Starlight es una cuantizacion en formato propietario del modelo denso Qwen3.8-27B (27.000 millones de parametros) realizada por el usuario feverdoingwork para el motor de inferencia Starlight. No se trata de un checkpoint convencional en safetensors o GGUF, sino de un unico fichero contenedor `.starlight` (version 2) de 13,29 GiB que empaqueta el modelo de texto, el codificador de vision, la cabeza de borrador para prediccion multi-token (MTP) y el tokenizador con su plantilla de chat. El objetivo es permitir que un modelo multimodal de 27B quepa en una unica GPU de consumo de 24 GB.

La relevancia de esta publicacion es doble: por un lado demuestra que es viable ejecutar un modelo multimodal de 27B en una AMD Radeon RX 7900 XTX (gfx1100, Navi 31) con contextos de hasta 240k tokens; por otro, ilustra la consolidacion de formatos de cuantizacion especificos de motor, atados a un runtime concreto y no interoperables con el ecosistema habitual (llama.cpp, Ollama, vLLM, Transformers). La receta Q4-mix (linaje `mxfp4v2`) almacena el 93 % de los pesos en grupos de 4 bits y el resto en 5 bits.

El modelo base es Qwen3.8-27B, de la familia Qwen, con licencia Apache-2.0. Esta ficha describe tanto las caracteristicas heredadas del modelo base como las particularidades de esta cuantizacion, advirtiendo en cada caso cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) con codificador de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 27B (modelo base); fichero cuantizado de 13,29 GiB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 240k tokens medidos (239.832); contexto maximo nativo del modelo base: no disponible |
| Tipos de cuantizacion | Q4-mix (linaje `mxfp4v2`): Q4G64 en 315 tensores (93,1 % de los bytes), Q5G64 en 55 tensores (4,1 %), Q3G64 en 1 tensor (2,1 %), mas BF16, FP32, W8G32 y un tensor Q6G64 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.starlight` v2 (fichero unico, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en la informacion disponible. La cuantizacion conserva la arquitectura original e incorpora el codificador de vision dentro del mismo fichero, lo que habilita la modalidad image-text-to-text sin dependencias externas.

La innovacion tecnica destacable de este empaquetado es la inclusion de la cabeza de borrador MTP (multi-token prediction) en el propio fichero, lo que permite decodificacion especulativa sin un drafter separado. Segun las mediciones del autor, MTP alcanza tasas de aceptacion de entre el 58,3 % y el 73,6 % (2,75 a 3,21 tokens por ronda) con 3 tokens de borrador. El autor menciona ademas DFlash2 como alternativa mas rapida, pero requiere un fichero drafter externo que no forma parte de este repositorio. La receta de cuantizacion Q4-mix combina grupos de 4 bits con 5 bits para preservar precision en las capas mas sensibles.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-27B (capacidades heredadas; el detalle completo no esta en la informacion proporcionada).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con el codificador de vision integrado en el mismo fichero.
- Decodificacion especulativa mediante cabeza MTP interna, con aceptacion medida de 2,75 a 3,21 tokens por ronda.
- Soporte de contextos largos: hasta 239.832 tokens medidos en la tabla de rendimiento.
- Modo de razonamiento (thinking) mencionado en la tabla de muestreo recomendado del autor, aunque la escalera de resultados con thinking activado no esta publicada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 240k tokens de contexto, lo que permite introducir informes, contratos o expedientes completos junto con sus figuras y tablas, y hacer preguntas sobre el conjunto sin fragmentar el material.
- Asistencia sobre capturas y diagramas tecnicos: al incluir el codificador de vision en el mismo fichero, se pueden enviar diagramas de arquitectura, graficos de monitorizacion o capturas de pantalla y pedir explicaciones o diagnosticos en una sola pasada.
- Prototipado local en estaciones de trabajo con GPU AMD: desarrolladores con una RX 7900 XTX pueden desplegar un modelo multimodal de 27B en su propia maquina sin depender de servicios en la nube, util para entornos con requisitos de privacidad.
- Generacion y revision de codigo en local: el modelo base Qwen3.8-27B esta orientado a tareas de codigo; esta cuantizacion permite integrarlo en un flujo de trabajo de escritorio con el motor Starlight para autocompletado y revision de parches.
- Investigacion sobre cuantizacion y motores de inferencia: el fichero sirve como referencia reproducible para estudiar el impacto de la receta Q4-mix y de MTP en un hardware concreto, con mediciones publicadas de TPS, TTFT y aceptacion.
- Evaluacion de decodificacion especulativa en produccion: equipos que trabajen con el motor Starlight pueden comparar MTP interno frente a DFlash2 con drafter externo usando la misma GPU y el mismo modelo base.
- Despliegue de chat multimodal con contexto largo en una unica tarjeta: para aplicaciones de asistencia tecnica donde el usuario adjunta manuales e imagenes, el modelo mantiene velocidades de decodificacion de 28 a 44 tokens por segundo segun el contexto.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una RX 7900 XTX con evaluacion greedy (`temp=0.0`, MTP con 3 tokens de borrador, prefill chunk 2048):

| Contexto | Decode TPS | Prefill TPS | Aceptacion MTP | TTFT |
|---|---|---|---|---|
| 10k (10.008) | 42,3 | 559,8 | 61,5 % (2,84 tok/ronda) | 17,88 s |
| 40k (39.984) | 43,7 | 444,8 | 73,6 % (3,21 tok/ronda) | 89,89 s |
| 80k (79.956) | 34,2 | 347,9 | 58,3 % (2,75 tok/ronda) | 229,82 s |
| 160k (159.900) | 31,6 | 241,4 | 68,6 % (3,06 tok/ronda) | 662,39 s |
| 240k (239.832) | 28,4 | 185,1 | 71,4 % (3,14 tok/ronda) | 1295,69 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no hay puntuacion de calidad de este fichero frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: 13,29 GiB para los pesos; con cache KV para contexto largo, el autor confirma que cabe en 24 GB con margen para contextos de hasta 240k tokens.
- GPU objetivo: AMD Radeon RX 7900 XTX (gfx1100, Navi 31, 24 GB). El autor no ofrece soporte ni mediciones para ninguna otra tarjeta.
- GPU consumer compatibles: unicamente la RX 7900 XTX segun la informacion del autor; no se mencionan otras GPU consumer ni NVIDIA.
- GPU de datacenter: no disponible; el fichero no esta pensado para A100, H100 ni similares.
- Motor de despliegue: exclusivamente Starlight (con su Launcher). No es compatible con llama.cpp, Ollama, LM Studio, vLLM, TGI ni Transformers.
- Latencia y throughput medidos: TTFT de 17,88 s a 10k tokens y 1295,69 s a 240k tokens; decodificacion de 28,4 a 43,7 TPS; prefill de 185,1 a 559,8 TPS.
- Requisito de descarga: `hf download` con el fichero `Q4-mix_bd65689b.starlight`; el Launcher lo reconoce por su MD5 `bd65689b34fe048adcb25d9eb6ac9123`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar directamente con alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Q4-mix-Starlight | 27B (denso) | 240k medidos | `.starlight` v2 | RX 7900 XTX 24 GB | Apache-2.0 |
| Qwen3.8-27B (BF16) | 27B (denso) | No disponible | safetensors (presumiblemente) | GPU de datacenter | Apache-2.0 |
| Cuantizaciones GGUF Q4 de modelos de ~27B | ~27B | Depende del motor | GGUF | Multiples GPU y CPU | Segun modelo base |

No se dispone de informacion sobre alternativas cuantizadas equivalentes para el motor Starlight ni sobre el rendimiento relativo frente al modelo base en BF16.

## Limitaciones y advertencias

- Exclusivo del motor Starlight: no funciona en llama.cpp, Ollama, LM Studio, vLLM, TGI ni Transformers; no es un checkpoint de proposito general.
- Exclusivo de la RX 7900 XTX: el autor no ofrece soporte ni mediciones para otras tarjetas, incluidas otras AMD o NVIDIA.
- Sin evaluacion de calidad publicada frente al modelo BF16: la cuantizacion Q4-mix introduce perdida de calidad no cuantificada en la model card.
- Riesgo de alucinacion: el autor advierte que, como todo modelo de lenguaje, puede afirmar cosas erroneas con seguridad.
- Sesgos conocidos: no disponible en la informacion proporcionada (dependen del modelo base Qwen3.8-27B).
- Limitaciones de idioma: no disponible; la model card no lista idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato propietario y la dependencia del motor Starlight condicionan la explotabilidad practica.
- Procedencia: el fichero se publico como export dividido en siete partes, reensamblado y verificado contra un manifiesto SHA-256; se recomienda verificar el hash antes de usarlo.
- Las mediciones de velocidad corresponden a una unica ejecucion con una build concreta del motor; los resultados variaran con la version del motor y la maquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feverdoingwork/Qwen3.8-27B-Q4-mix-Starlight
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor Starlight: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
