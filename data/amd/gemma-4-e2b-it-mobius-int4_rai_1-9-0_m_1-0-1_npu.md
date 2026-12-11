# amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu

## Resumen

El modelo `amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu` es una distribucion optimizada de Gemma 4 E2B IT publicada por AMD para su plataforma Ryzen AI. Se trata de una version cuantizada a int4 y exportada a formato ONNX, empaquetada con el runtime RAI (Ryzen AI) en su version 1.9.0 y el perfil de modelo `m_1.0.1_npu`, disenada para ejecutarse sobre la NPU integrada en los procesadores AMD Ryzen AI. El modelo base es la variante instruct de Gemma 4 E2B, un modelo de lenguaje de Google orientado a generacion de texto y conversacion.

La relevancia de esta publicacion es fundamentalmente de despliegue: no se trata de un modelo nuevo, sino de un artefacto listo para produccion en hardware de PC con aceleracion NPU. Esto permite ejecutar inferencia de un modelo Gemma 4 en equipos de consumo sin depender de GPU dedicada, algo poco habitual en el ecosistema open source, donde la mayoria de distribuciones optimizadas apuntan a CUDA o ROCm.

La informacion disponible en la model card es limitada: se confirman el pipeline de text-generation, el soporte exclusivo de ingles, la licencia Apache 2.0 y un tamano de repositorio de 14 GB. No se publican detalles sobre arquitectura interna, numero de parametros, longitud de contexto ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 4 E2B IT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (cuantizacion del artefacto publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (runtime Ryzen AI, perfil m_1.0.1_npu) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Gemma 4 E2B IT en la documentacion proporcionada. Por el nombre del artefacto se deduce que el modelo original ha sido cuantizado a int4 y convertido a ONNX para su ejecucion en la NPU de AMD mediante el stack Ryzen AI (RAI 1.9.0). El sufijo `m_1.0.1_npu` identifica el perfil de modelo y el backend de ejecucion (NPU) empleados por el runtime.

Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF o DPO. Al ser una distribucion derivada de un modelo de Google, esas decisiones corresponden al modelo base y no se reproducen en esta ficha. La innovacion tecnica destacable aqui es el propio pipeline de despliegue: conversion a ONNX, cuantizacion int4 y empaquetado para NPU con un runtime especifico de AMD.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (pipeline declarado: text-generation y conversational).
- Formato instruct, adecuado para seguir instrucciones y mantener dialogos.
- Ejecucion acelerada en NPU de procesadores AMD Ryzen AI mediante el runtime RAI.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision ni audio.
- Multilingue: no, solo ingles segun los tags del repositorio.
- No se documenta un modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes locales en portatiles y mini-PC con Ryzen AI: el modelo se ejecuta en la NPU integrada, lo que permite ofrecer un asistente conversacional sin GPU dedicada y con menor consumo energetico que una ejecucion en CPU.
- Procesamiento de texto en el puesto de trabajo con requisitos de privacidad: al correr en local sobre la NPU, los datos no salen del equipo, lo que encaja en entornos con politicas estrictas de confidencialidad.
- Resumen y reescritura de documentos en ingles: tareas de generacion de texto de un solo turno o pocos turnos donde el formato instruct del modelo aporta valor directo.
- Prototipado de aplicaciones de IA en hardware AMD: sirve como referencia para validar el stack Ryzen AI (RAI 1.9.0) antes de escalar a otros modelos o perfiles.
- Generacion de respuestas en herramientas ofimaticas o de correo integradas en el sistema operativo, aprovechando la baja latencia de la NPU para sugerencias en tiempo real.
- Filtrado y clasificacion de texto mediante generacion controlada en pipelines de ingesta de datos en ingles, siempre que el caso tolere la ausencia de tool calling documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada; el artefacto esta empaquetado para el perfil `m_1.0.1_npu` del runtime RAI 1.9.0.
- VRAM estimada: no disponible; al ejecutarse en NPU, el recurso relevante es la memoria compartida del sistema y la capacidad de la NPU, no la VRAM de una GPU.
- GPU recomendadas: no aplica para este artefacto; esta orientado a NPU de AMD.
- Compatibilidad con GPU de consumo: no documentada para este formato ONNX/NPU.
- Opciones de despliegue: runtime Ryzen AI (RAI) 1.9.0 con backend NPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 14 GB, lo que condiciona el espacio en disco necesario para el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu | no disponible | no disponible | ONNX (NPU) | apache-2.0 | gated en Hugging Face |
| Modelo base Gemma 4 E2B IT | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras distribuciones ONNX de Gemma | no disponible | no disponible | ONNX | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ausencia de benchmarks: no hay datos publicados de calidad, lo que impide estimar el riesgo de alucinacion o la robustez frente a alternativas.
- Dependencia de hardware y runtime: el artefacto solo es utilizable con el stack Ryzen AI y una NPU compatible; no es portable a GPU o CPU convencionales sin conversion adicional.
- Cuantizacion int4: puede degradar la calidad respecto al modelo original en tareas sensibles a precision, como matematicas o codigo.
- Sin documentacion de tool calling ni agentes: no debe asumirse su uso en pipelines que requieran function calling.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma y las del acceso gated antes de desplegar en produccion.
- Tamano de 14 GB en disco: requiere planificar almacenamiento y actualizaciones del runtime RAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_m_1.0.1_npu
