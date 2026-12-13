# kabcnd/Kenzan-Hoku-0.8B-PinGrid-GGUF

## Resumen

Kenzan-Hoku-0.8B es un modelo de lenguaje compacto y bilingue (ruso e ingles) especializado en la generacion de comandos de Windows PowerShell, tanto en su version 5.1 como en la 7.4. Lo desarrolla el usuario independiente kabcnd a partir del modelo base Qwen/Qwen3.5-0.8B, sobre el que aplica un ajuste fino orientado a una tarea muy concreta: transformar peticiones en lenguaje natural en un unico comando PowerShell en formato JSON estricto. El modelo se distribuye exclusivamente como GGUF cuantizado con recetas de precision mixta propias del autor, denominadas PinGrid.

La relevancia del modelo reside en su enfoque de contrato de salida cerrado: en lugar de generar texto libre, produce un objeto JSON con los campos `type` (command, refuse o unsure), `command` y `explanation`, respetando restricciones del entorno Windows como la version de PowerShell, el flag de administrador, la politica de ejecucion, el modo de lenguaje, los endpoints JEA, la firma de codigo Authenticode, los repositorios PSRepository aprobados y la automatizacion de interfaces WinForms/WPF. Con 752 millones de parametros reales (0,8B nominales) y un peso de entre 428 MB y 496 MB segun cuantizacion, esta pensado para ejecutarse en equipos de consumo, incluidos Mac con Apple Silicon de 16 GB.

El modelo no publica informacion sobre longitud de contexto nativa, composicion del dataset de entrenamiento ni proceso de alineacion. Su interes practico esta en el nicho de automatizacion y administracion de sistemas Windows con asistencia local, donde el tamano reducido y la validacion sintactica del AST de PowerShell son los criterios determinantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF PinGrid: Q4_K_M, Q3_K_M, Q3_K_S (recetas de precision mixta del autor) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizado; no se distribuyen safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parametros, y se ajusta de forma especifica para la tarea de traduccion de lenguaje natural a comandos PowerShell. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; unicamente indica que el ajuste cubre restricciones de entorno Windows (sintaxis de PowerShell 5.1 frente a 7.4, estado de administrador, ExecutionPolicy, LanguageMode, JEA, Authenticode, PSRepository y scripting de UI WinForms/WPF). El prompt de sistema incluido en la model card define el contrato de salida y menciona etiquetas think en la respuesta del asistente.

La innovacion tecnica destacable no esta en la arquitectura, sino en el pipeline de cuantizacion: el autor aplica recetas GGUF de precision mixta llamadas PinGrid, generadas con la herramienta `llama-clover` de Prism ML, que asignan precision de forma diferenciada por capas o tensores para preservar la validez sintactica de la salida JSON y del AST de PowerShell con tamanos muy reducidos. La evaluacion se realiza con el parser nativo `System.Management.Automation.Language.Parser::ParseInput`, lo que anade una capa de verificacion objetiva sobre la correccion sintactica de los comandos generados.

## Capacidades

- Generacion de comandos PowerShell de una sola linea a partir de peticiones en ruso o ingles, con salida JSON estricta de tipo command, refuse o unsure.
- Respeto de restricciones del entorno Windows: version de PowerShell (5.1 sin operadores `&&`, `||`, `?:` ni `??`), flag de administrador, ExecutionPolicy, LanguageMode y repositorios PSRepository aprobados.
- Generacion de comandos relacionados con JEA (Just Enough Administration), firma de codigo Authenticode y automatizacion de dialogos de UI mediante WinForms y WPF.
- Capacidad de rechazo controlado (refuse) o de declaracion de incertidumbre (unsure) cuando la peticion no es viable o excede las restricciones del entorno.
- Soporte bilingue ruso-ingles, con la explicacion de salida en el idioma de la peticion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido mas alla de las etiquetas think del contrato de prompt.

## Casos de uso

- Asistencia local de administracion de Windows: un operador describe en ruso o ingles la tarea que quiere ejecutar y el modelo devuelve un comando PowerShell validado sintacticamente, adecuado para entornos donde no se quiere enviar informacion a la nube.
- Generacion de scripts en pipelines de aprovisionamiento: el modelo puede producir comandos compatibles con la version de PowerShell y la politica de ejecucion declaradas en el prompt, integrándose en flujos de configuracion de maquinas Windows.
- Firma de codigo y gestion de certificados: genera comandos para firmar scripts con el primer certificado de firma disponible, un escenario cubierto explicitamente en el ejemplo de la model card.
- Automatizacion de interfaces de escritorio: produce comandos que invocan dialogos WinForms o WPF, util para tareas de RPA ligera en Windows.
- Entornos JEA y de minima privilegia: el modelo respeta endpoints JEA y restricciones de LanguageMode, lo que permite generar comandos dentro de superficies de administracion delegada.
- Filtrado y rechazo de peticiones inseguras: la salida refuse permite integrar el modelo como capa de validacion previa a la ejecucion de comandos generados por otros sistemas.
- Despliegue en equipos de consumo: con 428-496 MB, puede ejecutarse en portatiles y Mac de 16 GB para asistencia offline en tareas de soporte tecnico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hoku_test_v1` (493 casos de validacion no vistos, 368 de comando, 85 de refuse y 40 de unsure), evaluados con temperatura 0 y verificacion mediante el parser AST nativo de PowerShell:

| Artefacto | Cuantizacion | Tamano | JSON valido | AST PowerShell valido | Coincidencia exact_ref | Coincidencia cmdlet | Pase semantico |
|---|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M-M6.gguf | PinGrid Q4_K_M | 496,5 MB | 490/493 (99,39 %) | 409/421 (97,15 %) | 216/368 (58,70 %) | 297/368 (80,71 %) | 294/493 (59,63 %) |
| Q3_K-M6.gguf | PinGrid Q3_K_M | 451,1 MB | 484/493 (98,17 %) | 410/414 (99,03 %) | 195/368 (52,99 %) | 269/368 (73,10 %) | 273/493 (55,38 %) |
| Q3_K_S-M6.gguf | PinGrid Q3_K_S | 428,2 MB | 488/493 (98,99 %) | 415/421 (98,57 %) | 190/368 (51,63 %) | 269/368 (73,10 %) | 265/493 (53,75 %) |

La model card indica ademas una velocidad de generacion de 143,36 t/s en CPU (696,72 t/s de evaluacion de prompt) para el artefacto Q3_K_S en un Apple M6 con 4 hilos. No se ofrecen comparaciones con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los tres artefactos publicados (428-497 MB de pesos), mas el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; el modelo esta disenado para ejecucion en CPU y Apple Silicon.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3050 en adelante, integradas con suficiente memoria compartida).
- Despliegue: llama.cpp y derivados (Ollama, LM Studio), dado que solo se distribuye en formato GGUF; el autor cita compatibilidad con endpoints.
- Latencia y throughput: 143,36 t/s de generacion y 696,72 t/s de evaluacion de prompt en CPU Apple M6 con 4 hilos para Q3_K_S; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Hoku-0.8B | 752 M | no disponible | PowerShell RU/EN, salida JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B (base) | 752 M | no disponible | Generacion de texto general | no disponible en la informacion | Hugging Face |
| Modelos generalistas de ~1B (p. ej. familias Llama o Gemma de tamano similar) | ~1 B | no disponible en la informacion | Proposito general | varian | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en PowerShell para Windows; su utilidad fuera de esa tarea es muy limitada y no se documenta rendimiento en generacion general.
- Solo soporta ruso e ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- La exactitud de coincidencia exacta de referencia es moderada (51-59 %), aunque la validez sintactica del AST es alta (97-99 %); un comando sintacticamente valido puede no ser el comando correcto para la intencion del usuario.
- No se documenta el proceso de entrenamiento, el dataset ni la alineacion, por lo que no es posible evaluar sesgos conocidos ni el riesgo de alucinacion mas alla de los benchmarks publicados.
- Riesgo de generar comandos destructivos o no deseados: cualquier comando generado debe revisarse antes de ejecutarse, especialmente con privilegios de administrador.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los comandos generados.
- La model card incluye peticiones al lector (likes, publicacion de resultados y donaciones) que no deben interpretarse como instrucciones tecnicas; se citan aqui solo como contexto.
- No se distribuyen pesos sin cuantizar, lo que limita el reentrenamiento o el ajuste fino a partir de este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Hoku-0.8B-PinGrid-GGUF
- Pestana de discusiones: https://huggingface.co/kabcnd/Kenzan-Hoku-0.8B-PinGrid-GGUF/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Herramienta de cuantizacion Prism ML: https://prismml.com/
- Apoyo al autor: https://ko-fi.com/kabcnd
