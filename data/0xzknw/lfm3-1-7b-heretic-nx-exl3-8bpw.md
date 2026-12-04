# 0xzknw/LFM3-1.7B-Heretic-NX-EXL3-8bpw

## Resumen

LFM3-1.7B-Heretic-NX-EXL3-8bpw es un checkpoint cuantizado en formato EXL3 (ExLlamaV3) a 8 bits por peso (8bpw) del modelo 0xzknw/LFM3-1.7B-Heretic-NX, que a su vez deriva del modelo LFM3 de Liquid AI. Lo publica el usuario 0xzknw, que ha realizado la conversion, la evaluacion de fidelidad y el empaquetado. No es un modelo entrenado desde cero, sino una distribucion de pesos cuantizados pensada para ejecutarse en runtimes que soporten EXL3 MCG, en particular la aplicacion MLXL3 para Apple Silicon.

El modelo base pertenece a la familia LFM3 (Liquid Foundation Models 3) de Liquid AI, con aproximadamente 1.259 millones de parametros reales segun los safetensors del repositorio, lo que corresponde a la variante comercializada como "1.7B". La variante "Heretic-NX" es una modificacion del autor orientada a reducir el comportamiento de rechazo (refusal), es decir, un ajuste que busca que el modelo responda a peticiones que el modelo original rechazaria. El checkpoint aqui descrito conserva el contenido del antiguo repositorio multi-variante, publicado ahora de forma independiente.

La relevancia de esta ficha es practica: se trata de una cuantizacion de 2,5 GB que cabe en equipos de consumo y que incluye informes de validacion de fidelidad respecto al modelo original. El autor declara una KL de primer token de 0,0436 en ExLlamaV3 y 0,0439 en MLXL3, por debajo del umbral de 0,05 fijado como criterio de aceptacion. Las variantes de 4bpw y 4,49bpw mixtas no se publicaron por superar ese presupuesto de KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); pesos en formato EXL3 (ExLlamaV3) |
| Parametros totales | 1.258.997.504 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8 bits por peso (8bpw); el autor descarta 4bpw y 4,49bpw mixtas por exceder el presupuesto de KL |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors con checkpoint EXL3 (no son pesos BF16 ordinarios); requiere runtime compatible con LFM3 y EXL3 MCG |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de la familia LFM3 de Liquid AI, un transformer de aproximadamente 1,26 mil millones de parametros. El repositorio no documenta la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Liquid AI, que no se incluye en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: conversion a EXL3 con las herramientas de ExLlamaV3, evaluacion de fidelidad mediante KL de primer token sobre muestras y una prueba de rechazo de 104 prompts.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion y validacion. El autor fija un umbral explicito de KL de 0,05 para aceptar una variante, mide el resultado en dos runtimes distintos (ExLlamaV3 y MLXL3) y archiva los informes de validacion, el manifiesto de origen y la model card original en el repositorio. La variante "Heretic-NX" del modelo base incorpora una modificacion orientada a reducir rechazos, aunque la model card no detalla la metodologia concreta empleada para lograrlo.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Reduccion del comportamiento de rechazo respecto al modelo original, por la modificacion Heretic-NX del modelo base.
- Ejecucion local en Apple Silicon mediante MLXL3, que incluye chat, un agente y un servidor compatible con la API de OpenAI.
- Compatibilidad con runtimes que implementen LFM3 y EXL3 MCG; no funciona con cargadores estandar de safetensors BF16.
- Capacidades de codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el checkpoint de 2,5 GB se carga en MLXL3 y permite usar el modelo en el chat de la aplicacion sin conexion a servicios externos, aprovechando Metal para la inferencia.
- Servidor compatible con OpenAI en local: MLXL3 expone un endpoint compatible con la API de OpenAI, de modo que herramientas y SDK existentes pueden apuntar a la instancia local sin cambios de codigo.
- Prototipado de agentes en estacion de trabajo: la aplicacion incluye un modo agente, adecuado para probar flujos de multiples pasos con un modelo pequeno antes de migrar a modelos mayores en produccion.
- Evaluacion de cuantizaciones: el repositorio sirve como referencia para estudiar el compromiso entre bits por peso y fidelidad, con KL medida y umbral documentado, util para quien disene su propio pipeline de cuantizacion.
- Experimentacion con modelos sin censura: la variante Heretic-NX esta pensada para escenarios de investigacion donde se necesita estudiar el comportamiento del modelo ante peticiones que el original rechazaria, siempre dentro de los limites legales aplicables.
- Generacion de texto conversacional de bajo coste: con 1,26 mil millones de parametros y 8bpw, el modelo es viable en equipos con poca memoria unificada para tareas de redaccion, resumen o asistencia sencilla en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la fidelidad respecto al modelo original:

| Metrica | Runtime | Valor | Umbral |
|---|---|---|---|
| KL de primer token (muestreada) | ExLlamaV3 | 0,04362488 | 0,05 |
| KL de primer token (muestreada) | MLXL3 | 0,04389918 | 0,05 |

El autor advierte que la prueba de rechazo de 104 prompts se uso durante la seleccion de la fuente y no constituye un conjunto de validacion independiente.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,5 GB, por lo que la inferencia a 8bpw requiere del orden de 2,5 a 3,5 GB contando pesos y cache de contexto; el valor exacto no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. El runtime documentado es MLXL3 sobre Apple Silicon (Metal), no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en terminos de memoria, pero solo a traves de un runtime compatible con EXL3 MCG; MLXL3 esta orientado a Apple Silicon.
- Opciones de despliegue: MLXL3 (Rust, MLX y Metal) con chat, agente y servidor compatible con OpenAI; ExLlamaV3 aparece como runtime de referencia para la medicion de KL. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Heretic-NX-EXL3-8bpw | 1,26 B | no disponible | EXL3 8bpw | LFM Open License v1.0 | Requiere runtime EXL3; validacion de KL publicada |
| LFM3-1.7B-Heretic-NX (base) | no disponible | no disponible | pesos del modelo base | LFM Open License v1.0 | Modelo de origen sin cuantizar; sin datos de tamano en la informacion |
| Variantes 4bpw y 4,49bpw de Heretic NX | 1,26 B | no disponible | EXL3 | LFM Open License v1.0 | No publicadas: superaron el presupuesto de KL de 0,05 |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los pesos son un checkpoint EXL3, no safetensors BF16 ordinarios; cargarlos con un runtime generico fallara o producira resultados incorrectos.
- La validacion de fidelidad se hizo con KL de primer token muestreada, una metrica parcial que no cubre la calidad en generaciones largas ni en tareas especificas.
- La prueba de rechazo de 104 prompts no es un holdout independiente, por lo que sus resultados pueden estar sesgados por la seleccion.
- La modificacion Heretic-NX reduce los rechazos, lo que implica un mayor riesgo de generar contenido inapropiado o danino; requiere filtros y supervision en cualquier despliegue real.
- Riesgo de alucinacion: inherente a un modelo de este tamano; no se han publicado evaluaciones de veracidad.
- Idiomas soportados y longitud de contexto no documentados; no se debe asumir cobertura multilingue ni ventanas largas.
- La licencia LFM Open License v1.0 impone condiciones adicionales al uso comercial; hay que revisar LICENSE y NOTICE antes de integrar el modelo en un producto.
- El modelo base es una modificacion no oficial de un modelo de Liquid AI; los creditos y la responsabilidad sobre el ajuste recaen en el autor de la variante.
- No hay resultados de benchmarks publicados para esta cuantizacion, y las afirmaciones de benchmark del modelo original no validan por si mismas la version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-Heretic-NX-EXL3-8bpw
- Modelo base: https://huggingface.co/0xzknw/LFM3-1.7B-Heretic-NX
- Aplicacion MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Perfil del autor: https://huggingface.co/0xzknw
