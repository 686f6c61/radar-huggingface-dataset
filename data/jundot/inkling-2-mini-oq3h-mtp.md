# Jundot/Inkling-2-Mini-oQ3h-mtp

## Resumen

Inkling-2-Mini-oQ3h-mtp es una cuantizacion de precision mixta en formato oQh trellis del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Jundot. El modelo base es un transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token, disenado para entrada de texto e imagen con una ventana de contexto de hasta 1 millon de tokens. La particularidad arquitectonica mas destacable es su naturaleza "looped": las 12 capas centrales se ejecutan tres veces por cada token, lo que incrementa la profundidad efectiva de computo sin aumentar el numero de parametros.

Esta version concreta emplea la cuantizacion oQh de oQ, que almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, consiguiendo una relacion calidad/bit superior al formato oQe estandar de MLX. El checkpoint resultante ocupa 13,6 GB en disco con una media efectiva de 4,076 bits por peso, e incluye el codificador de vision y un borrador DSpark empaquetado en `mtp.safetensors` para decodificacion especulativa mediante oMLX Lightning MTP.

El modelo es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan desplegar un modelo multimodal de gran contexto en hardware local con requisitos de memoria moderados. La licencia Apache 2.0 heredada del modelo fuente facilita su uso comercial, aunque la dependencia del runtime oMLX 0.8.6rc2 o superior limita la portabilidad a otros motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas centrales repetidas (looped), multimodal texto-imagen |
| Parametros totales | 26.707B (26.400M en el modelo base; 26.388B en el LM, 0.318B en vision) |
| Parametros activos | 3.400M (3.4B) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQh trellis de 3, 3.5 y 4 bits; affine 6 y 8 bits; BF16 y FP32 en capas criticas (media efectiva 4,076 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 26.400 millones de parametros totales y 3.400 millones activos por token. Su rasgo distintivo es el bucle de capas: las 12 capas intermedias se ejecutan tres veces para cada token, lo que proporciona una profundidad computacional efectiva de mayor orden sin incrementar el recuento de parametros. Incorpora un codificador de vision que anade 318 millones de parametros, lo que habilita la entrada conjunta de texto e imagen bajo el pipeline `image-text-to-text`. La ventana de contexto alcanza 1 millon de tokens.

La cuantizacion aplicada por Jundot distribuye la precision de forma no uniforme segun la sensibilidad de cada tensor: el 26,7 % de los pesos logicos se almacena en trellis de 3 bits, el 45,8 % en trellis de 3,5 bits y el 19,1 % en trellis de 4 bits, mientras que un 4,2 % usa affine de 8 bits, un 1,7 % affine de 6 bits y un 2,4 % permanece en BF16, con un 0,13 % en FP32. El checkpoint incluye ademas un borrador DSpark en `mtp.safetensors` que oMLX Lightning MTP utiliza para decodificacion especulativa, lo que acelera la generacion al proponer varios tokens candidatos que el modelo principal verifica en paralelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Comprension de imagenes combinada con texto (pipeline image-text-to-text).
- Razonamiento de multiples pasos gracias a la profundidad efectiva del bucle de capas.
- Decodificacion especulativa mediante el borrador DSpark incluido, que acelera la inferencia en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Modo thinking: la model card menciona que las metricas de calidad se midieron con thinking desactivado, lo que implica soporte de etiquetas think, aunque no se detallan sus caracteristicas.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: la ventana de 1M tokens permite procesar informes completos, contratos o manuales tecnicos que combinan texto y figuras en una sola pasada, sin necesidad de trocear el contenido.
- Asistencia sobre capturas de pantalla y diagramas: al ser un modelo image-text-to-text, puede interpretar interfaces de usuario, graficos o esquemas y responder preguntas sobre ellos, util para herramientas de soporte tecnico.
- Procesamiento por lotes en Mac con Apple Silicon: el formato MLX y la cuantizacion de 4 bits permiten ejecutar el modelo en estaciones de trabajo con memoria unificada, sin GPU dedicada, para tareas de generacion y clasificacion de contenido.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para comparar la calidad de oQh frente a oQe a igual tamano, con metricas de divergencia KL publicadas sobre Aya y codigo Python.
- Generacion de codigo asistida: el modelo base esta orientado a tareas de codigo (la model card reporta KL sobre 64 documentos Python), por lo que puede integrarse en asistentes de programacion que se ejecuten localmente en oMLX.
- Evaluacion de decodificacion especulativa: el borrador DSpark empaquetado permite medir el impacto del MTP de oMLX en latencia y throughput sobre hardware Apple, util para equipos que optimizan pipelines de inferencia.
- Prototipado de agentes multimodales en local: la combinacion de contexto largo, vision y ejecucion en memoria unificada facilita experimentar con flujos de agente sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de divergencia KL respecto al modelo BF16 en oMLX, con valores mas bajos indicando mejor calidad:

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 9,46 GB / 9,39 GB | 0,24 -> 0,0543 (-77 %) | 0,0201 -> 0,00511 (-75 %) |
| oQ3 | 12,40 GB / 12,33 GB | 0,0413 -> 0,0158 (-62 %) | 0,00415 -> 0,00172 (-59 %) |
| oQ4 | 15,58 GB / 15,46 GB | 0,00486 -> 0,00371 (-24 %) | 0,00065 -> 0,00058 (-11 %) |

Las metricas Aya corresponden a 304 documentos en 7 idiomas y las de codigo a 64 documentos Python, con thinking desactivado. Los tamanos excluyen el codificador de vision y el borrador DSpark.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 13,6 GB para cargar el checkpoint completo (12,67 GiB de pesos mas overhead del runtime). En la practica conviene reservar 16 GB o mas para el contexto KV y el borrador DSpark.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No es compatible de forma nativa con CUDA ni con GPUs NVIDIA como A100 o H100 sin conversion previa a otro formato.
- Compatibilidad con GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; en equipos de 24 GB o 32 GB se dispone de margen para contextos largos.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior, segun indica la model card. Las versiones anteriores de oMLX no pueden cargar el formato oQh trellis v2. No se garantiza compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card senala que la decodificacion es unos pocos por ciento mas lenta que oQe a igual nivel, compensado por la decodificacion especulativa del borrador DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ3h-mtp (este) | 26,7B totales / 3,4B activos | 1M tokens | Texto + imagen | Apache 2.0 | MLX (oMLX) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | 1M tokens | Texto + imagen | Apache 2.0 | Multiples runtimes |
| Inkling-2-Mini en formato oQe oQ3 | 26,7B totales / 3,4B activos | 1M tokens | Texto + imagen | Apache 2.0 | MLX estandar |

La comparacion con modelos de otros fabricantes de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no cargan el formato oQh trellis v2, y otros motores MLX o runtimes alternativos no estan soportados.
- La cuantizacion a 4,076 bits medios introduce perdida de calidad respecto al modelo BF16, cuantificada en divergencia KL de 0,0158 en Aya y 0,00172 en codigo para el nivel oQ3.
- La decodificacion es unos pocos por ciento mas lenta que el formato oQe equivalente.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- El modelo base tiene 3,4B parametros activos, por lo que su capacidad de razonamiento complejo es inferior a la de modelos densos de mayor tamano.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No se detallan los idiomas soportados, lo que dificulta planificar despliegues multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Inkling-2-Mini-oQ3h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
