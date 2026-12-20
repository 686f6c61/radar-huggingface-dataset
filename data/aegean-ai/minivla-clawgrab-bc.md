# aegean-ai/minivla-clawgrab-bc

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) entrenado por aegean-ai mediante clonacion de comportamiento (behavioral cloning) sobre las demostraciones expertas del conjunto ClawGrab, con condicionamiento FiLM activado. Se enmarca dentro de la familia de modelos PicoVLA, orientada a politicas de control robotico de bajo coste computacional, y se distribuye bajo licencia Apache 2.0 en formato safetensors.

El modelo resuelve el problema de mapear observaciones (percepcion visual y, presumiblemente, instrucciones en lenguaje) a acciones de control en la tarea ClawGrab. Su relevancia radica en que ofrece una politica VLA ligera y reproducible: la model card documenta de forma explicita la configuracion de entrenamiento (batch 512, 8000 pasos, semilla 0, dataset `aegean-ai/clawgrab-operator-demos@v5`), lo que facilita la replicacion y el analisis comparativo.

Los metadatos del Hub indican 915.853 parametros de pesos completos, un tamano de repositorio de 0,0 GB y 251 descargas. No se dispone de informacion sobre arquitectura interna, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA de la familia PicoVLA; detalles internos no publicados) |
| Parametros totales | 915.853 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como "PicoVLA-D", entrenado por clonacion de comportamiento sobre las demostraciones expertas de ClawGrab con FiLM activado (`use_film: True`). FiLM (Feature-wise Linear Modulation) es una tecnica de condicionamiento que modula las activaciones de la red mediante transformaciones afines condicionadas por una senal externa (por ejemplo, la instruccion o el estado de la tarea), lo que en el contexto VLA permite condicionar la politica de accion sobre la instruccion en lenguaje o el contexto de la tarea.

La configuracion de entrenamiento documentada es: batch de 512, 8000 pasos, semilla 0, conjunto de datos `aegean-ai/clawgrab-operator-demos@v5`, con una perdida final de 1,22 y un tiempo de entrenamiento de 614 segundos. No se especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de clonacion de comportamiento supervisada, no se documenta refuerzo por preferencias.

## Capacidades

- Generacion de acciones de control para la tarea ClawGrab a partir de observaciones, en el marco de una politica VLA entrenada por imitacion.
- Condicionamiento mediante FiLM, lo que permite modular la politica segun una senal de contexto o instruccion.
- Percepcion visual integrada (el prefijo VLA implica entrada visual, aunque la model card no detalla el encoder).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes multi-paso ni multilingue.
- No se documenta soporte de audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Politica de manipulacion robotica en la tarea ClawGrab: el modelo actua como controlador que mapea observaciones a acciones, adecuado por su tamano reducido (menos de 1 millon de parametros) para inferencia en tiempo real en hardware modesto.
- Replicacion de experimentos de behavioral cloning: la configuracion completa (semilla, pasos, batch, dataset) permite reproducir el entrenamiento y comparar variantes con y sin FiLM.
- Docencia y formacion en VLA: el modelo sirve como ejemplo minimo de una politica VLA entrenada por imitacion, alineado con la pagina de libro enlazada por el autor.
- Prototipado rapido de politicas de imitacion: su tamano permite iterar sobre el dataset de demostraciones y reentrenar en minutos (614 segundos documentados para 8000 pasos).
- Evaluacion de tecnicas de condicionamiento: al estar disponible con FiLM activado, permite comparar contra variantes sin FiLM para medir el impacto del condicionamiento en la tarea.
- Integracion en pipelines de simulacion robotica: el formato safetensors y la licencia Apache 2.0 facilitan su carga en frameworks de aprendizaje por imitacion y su uso en entornos simulados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de entrenamiento final (1,22) y el tiempo de entrenamiento (614 segundos), que no constituyen benchmarks comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 915.853 parametros; no se proporciona una estimacion oficial.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna es suficiente en terminos de memoria, aunque no se documentan requisitos de latencia.
- Cabe en GPU consumer: si, con amplio margen, dado el numero de parametros.
- Opciones de despliegue: no disponible; el formato safetensors permite carga en PyTorch, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La familia PicoVLA incluye variantes (el sufijo "-D" sugiere una variante concreta), pero no se detallan sus caracteristicas ni las de alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoVLA-D (este modelo) | 915.853 | no disponible | perdida 1,22 (entrenamiento) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre demostraciones de un operador concreto, la politica puede heredar sesgos y sesgos de distribucion de ese experto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de generalizacion pobre fuera de la distribucion de las demostraciones de ClawGrab.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto ni idiomas soportados; el modelo esta especializado en una unica tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: no se publican benchmarks, requisitos de hardware ni evaluaciones de robustez; el modelo esta pensado para investigacion y docencia, no para despliegue en produccion sin validacion adicional.
- El tamano del repositorio aparece como 0,0 GB en los metadatos, lo que puede indicar que los pesos no estan subidos o que el redondeo oculta su tamano real; conviene verificar la disponibilidad de los ficheros safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del libro (PicoVLA): https://aegean.ai/aiml-common/lectures/vla/picovla
- Dataset de demostraciones: aegean-ai/clawgrab-operator-demos@v5 (referenciado en la model card; no se proporciona URL directa)
