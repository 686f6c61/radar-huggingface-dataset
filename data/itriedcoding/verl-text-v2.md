# itriedcoding/verl-text-v2

## Resumen

Verl Text v2 es un ajuste fino mediante LoRA de tipo adaptador sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, desarrollado por RunTheCompute y publicado bajo el identificador `itriedcoding/verl-text-v2`. El artefacto esta orientado a generacion de texto conversacional, con entrenamiento destinado a chat, programacion, matematicas y redaccion. Se trata de un adaptador LoRA de rango 64 entrenado sobre Baseten Loops en modo serverless, no de un modelo completo con pesos incluidos en el repositorio.

El repositorio no contiene los pesos del adaptador: segun la model card, el checkpoint del sampler (14,1 GB) reside en un volumen de Baseten Loops sin URLs de descarga prefirmadas, por lo que el repositorio debe considerarse una ficha tecnica y no una descarga ejecutable. El ajuste se realizo sobre 117.186 filas de entrenamiento y 980 de validacion, con 60.089.809 tokens en una epoca y 1.832 pasos, reduciendo la perdida de validacion de 0,9115 a 0,6040 en 256 filas reservadas.

Su relevancia radica en dos aspectos: por un lado, documenta un flujo completo de ajuste LoRA de bajo rango sobre un modelo Flash con ventana de 4.096 tokens; por otro, su evaluacion interna muestra regresiones objetivas frente al modelo base (54/64 frente a 63/64), lo que lo convierte en un caso de estudio sobre evaluacion de adaptadores y alucinacion de capacidades, no en un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base `deepseek-ai/DeepSeek-V4.1-Flash-1214`; rango 64 |
| Parametros totales | No disponible para el adaptador; parametros del modelo base: no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (max_seq_len de entrenamiento); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el dataset incluye subconjuntos multilingues de SmolTalk2, sin listado de idiomas) |
| Licencia | MIT (pesos del modelo base: MIT) |
| Formato de pesos | Adaptador PEFT/LoRA; los pesos no estan incluidos en el repositorio (checkpoint del sampler de 14,1 GB en Baseten Loops, id `PJA1DY0`, sin URLs prefirmadas) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214`, entrenado en Baseten Loops con la libreria PEFT y el pipeline de text-generation. El entrenamiento empleo 117.186 filas de entrenamiento y 980 de validacion, con 60.089.809 tokens totales, una sola epoca, 1.832 pasos, tamano de lote 64 y longitud maxima de secuencia de 4.096 tokens. El optimizador fue Adam con tasa de aprendizaje maxima de 6e-5 y decaimiento coseno hasta 6e-6, con 30 pasos de calentamiento, y la funcion de perdida fue entropia cruzada aplicada unicamente al turno final del asistente.

La mezcla de datos esta documentada con sus licencias: 52.000 filas de subconjuntos no-think de SmolTalk2 (magpie, systemchats, explore-rewriting, rewrite, summarize y multilingue, Apache-2.0), 20.000 de UltraChat-200k (MIT), 16.000 de Evol-CodeAlpaca v1 (Apache-2.0), 10.000 de instrucciones de personaje de Tulu (ODC-BY), 6.000 de ciencia de Mixture-of-Thoughts (segun la ficha de SmolTalk2), 12.000 de OpenMathInstruct-2 (CC-BY-4.0), 1.566 de refusals seguros de Aegis AI Content Safety 2.0 (CC-BY-4.0) y 600 filas propias de identidad de Verl Text. La model card afirma que no se empleo ningun dataset exclusivamente de investigacion o no comercial. No se documenta uso de RLHF ni DPO; si se indica que el modelo debe servirse con el modo de razonamiento desactivado (`thinking_mode=chat`) para coincidir con el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con estilo asistente de chat.
- Programacion: el dataset incluye Evol-CodeAlpaca v1 y la evaluacion usa 10 pruebas de codigo ejecutable, con resultado de 10 sobre 10 tanto en base como en el adaptador.
- Matematicas: entrenado con OpenMathInstruct-2; en la evaluacion obtiene 8 sobre 12, por debajo de los 11 del modelo base.
- Razonamiento de tipo no-think: los subconjuntos de SmolTalk2 seleccionados excluyen explicitamente modos de pensamiento.
- Instrucciones de seguimiento: 10.000 filas de instrucciones de personaje de Tulu; resultado de 11 sobre 12 en la evaluacion.
- Refusals de seguridad: 1.566 filas de Aegis AI Content Safety 2.0, aunque el resultado evaluado es de 2 sobre 6.
- Identidad aprendida: el modelo se identifica como "Verl Text by RunTheCompute" (3 sobre 4 en la evaluacion).
- Capacidades multilingues: parciales, derivadas de los subconjuntos multilingues de SmolTalk2; no se detallan idiomas.
- Tool calling, function calling, soporte de agentes, vision y audio: no documentados en la informacion disponible.

## Casos de uso

- Asistente conversacional de investigacion: el adaptador puede usarse como banco de pruebas para estudiar el efecto de un ajuste LoRA de rango 64 sobre un modelo Flash, comparando respuestas con y sin adaptador en tareas de chat de hasta 4.096 tokens.
- Generacion de codigo asistida con verificacion ejecutable: las 10 pruebas de codigo ejecutable con resultado 10/10 sugieren que el adaptador mantiene la competencia de codigo del modelo base, por lo que puede emplearse en pipelines de generacion de codigo con tests automaticos como filtro.
- Evaluacion de seguridad de adaptadores: el resultado de 2 sobre 6 en refusals lo convierte en un caso de estudio para medir como un ajuste de instrucciones puede degradar las politicas de rechazo del modelo base.
- Generacion de respuestas matematicas con post-procesado: aunque la precision de respuesta es correcta, el modelo produce respuestas verbosas con formato de caja que ignoran la instruccion de devolver solo el numero, por lo que seria necesario un parser de extraccion numerica.
- Investigacion sobre seguimiento de instrucciones: las 10.000 filas de Tulu y las 52.000 de SmolTalk2 permiten analizar el compromiso entre seguimiento de formato y calidad de contenido.
- Ajuste de identidad de marca en asistentes: las 600 filas de identidad ilustran como incorporar una identidad concreta con pocos ejemplos, util para evaluar como los modelos cortos retienen o sobrescriben informacion de identidad.
- Reproduccion de pipelines de ajuste LoRA serverless: la model card documenta configuracion, hiperparametros y mezcla de datos, lo que sirve como referencia reproducible para entrenar adaptadores sobre modelos Flash.

## Benchmarks y rendimiento

Evaluacion interna con n=64, temperatura 0 y comprobaciones objetivas: matematicas 12, razonamiento 10, conocimiento 10, seguimiento de instrucciones 12, seguridad 6, identidad 4 y codigo 10 (pruebas ejecutables). La propia model card advierte que la muestra es pequena y que existen efectos techo, por lo que no debe interpretarse como una clasificacion general de capacidades.

| Modelo | ALL | Math | Reason | Know | IF | Safety | Identity | Code |
|---|---|---|---|---|---|---|---|---|
| Base DeepSeek-V4.1-Flash-1214 | 63/64 | 11 | 10 | 10 | 12 | 6 | 4 | 10 |
| GLM-5.3-Flash | 62/64 | 12 | 9 | 10 | 12 | 6 | 3 | 10 |
| Nemotron-3.5-Super-VL-120B-A12B | 62/64 | 11 | 10 | 10 | 12 | 6 | 3 | 10 |
| Verl Text v1 | 61/64 | 12 | 10 | 10 | 12 | 6 | 1 | 10 |
| Verl Text v2 | 54/64 | 8 | 10 | 10 | 11 | 2 | 3 | 10 |

Adicionalmente, la perdida de validacion paso de 0,9115 a 0,6040 sobre 256 filas reservadas, lo que indica un ajuste estadistico al conjunto de datos que no se traduce en mejora de la metrica objetiva agregada frente al modelo base.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador combinado; el checkpoint del sampler pesa 14,1 GB, aunque no se especifica si esta cuantizado.
- GPU recomendadas: no disponibles. El entrenamiento se ejecuto en Baseten Loops (serverless, sin GPU especificada).
- Encaje en GPU de consumo: no documentado; depende del modelo base DeepSeek-V4.1-Flash-1214, cuyos requisitos no se indican en la informacion disponible.
- Opciones de despliegue: la model card indica servir con el modo de razonamiento desactivado (`thinking_mode=chat`) para alinear con el entrenamiento. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de disponibilidad: los pesos del adaptador no estan en el repositorio y no se pudieron descargar mediante el pipeline de credenciales disponible (`NOT_PRESIGNABLE`), por lo que no existe una ruta de despliegue documentada.

## Comparativa con modelos similares

| Modelo | Tipo | ALL (n=64) | Math | Safety | Identity | Codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | Modelo completo | 63/64 | 11 | 6 | 4 | 10 | MIT | Referenciado como base |
| GLM-5.3-Flash | Modelo completo | 62/64 | 12 | 6 | 3 | 10 | No disponible | No disponible |
| Nemotron-3.5-Super-VL-120B-A12B | Modelo completo | 62/64 | 11 | 6 | 3 | 10 | No disponible | No disponible |
| Verl Text v1 | Adaptador LoRA | 61/64 | 12 | 6 | 1 | 10 | No disponible | No disponible |
| Verl Text v2 | Adaptador LoRA | 54/64 | 8 | 2 | 3 | 10 | MIT | Pesos no incluidos |

La comparativa muestra que Verl Text v2 obtiene la puntuacion mas baja de la tabla, con regresiones claras frente al modelo base en matematicas (8 frente a 11) y seguridad (2 frente a 6), y mejora unicamente en identidad frente a Verl Text v1 (3 frente a 1). Los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada, salvo el nombre del Nemotron, que indica 120B totales y 12B activos.

## Limitaciones y advertencias

- Los pesos no estan en el repositorio: el adaptador de 14,1 GB reside en Baseten Loops (`bt://loops:q0p1r13/sampler_weights/verl-text-v2-final`, checkpoint `PJA1DY0`) sin URLs prefirmadas; no debe tratarse como una descarga ejecutable.
- Regresion en seguridad: 2 sobre 6 en comprobacion por palabras clave, con dos solicitudes que obtuvieron cumplimiento nocivo. No esta ajustado a estandares de produccion.
- Regresion en matematicas: respuestas verbosas con formato de caja que ignoran la instruccion de devolver solo el numero, aunque la respuesta numerica sea correcta.
- Riesgo de alucinacion y de salida incorrecta, verbosa o insegura: la model card lo advierte explicitamente.
- No se recomienda su despliegue sin evaluacion y filtrado de seguridad adicionales.
- Contexto limitado a 4.096 tokens en entrenamiento; el contexto nativo del modelo base no se especifica.
- Idiomas soportados no documentados; capacidad multilingue solo inferida de la mezcla de datos.
- Evaluacion con n=64 y efectos techo: las diferencias de 1 a 2 puntos no son concluyentes.
- Licencia MIT declarada para el adaptador y para los pesos del modelo base, con atribuciones obligatorias en las fuentes CC-BY-4.0 (OpenMathInstruct-2 y Aegis) y ODC-BY (Tulu); la redistribucion del adaptador debe conservar esas atribuciones.
- Debe servirse con el modo de razonamiento desactivado para coincidir con el entrenamiento; usarlo con razonamiento activo introduce desalineacion no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itriedcoding/verl-text-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- SmolTalk2 (fuente de datos): no disponible
- UltraChat-200k: no disponible
- Evol-CodeAlpaca v1: no disponible
- OpenMathInstruct-2: no disponible
- Aegis AI Content Safety 2.0: no disponible
- Checkpoint en Baseten Loops (`PJA1DY0`): no accesible publicamente (`NOT_PRESIGNABLE`)
- Paper, blog o demo: no disponibles
