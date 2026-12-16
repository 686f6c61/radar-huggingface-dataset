# caveman-so/trim-1

## Resumen

trim-1 es un compresor de contexto extractivo a nivel de linea desarrollado por caveman-so. A diferencia de la mayoria de modelos publicados en Hugging Face, no es una red neuronal: son 712 arboles de boosting de gradiente (LightGBM) empaquetados en 1,2 MB, implementados en Go puro y ejecutables en una sola CPU. Su tarea es seleccionar, dado un contexto y una consulta, que lineas del contexto son relevantes y descartar el resto, manteniendo el texto literal de las lineas conservadas.

El problema que resuelve es el coste y la degradacion de rendimiento asociados a contextos largos en agentes de IA y pipelines de recuperacion. En las suites de evaluacion congeladas del 11 de octubre de 2026, con el ajuste por defecto `balanced`, reduce un 88,9 % de tokens en QA multi-salto de 8k a 32k tokens manteniendo evidencia etiquetada en el 94,4 % de los casos, y reduce un 21,8 % en codigo recuperado manteniendo el 90,7 % de la evidencia. La latencia mediana es de 7,2 ms sobre 5.000 tokens en un nucleo de CPU con 28 MB de RSS.

Es relevante ahora porque propone una alternativa no neuronal, determinista y de coste practicamente nulo a la compresion de prompts, integrable en agentes de codigo y flujos de recuperacion sin GPU ni llamadas adicionales a un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted trees (LightGBM), 712 arboles; no es una red neuronal |
| Parametros totales | No aplica en el sentido habitual; 712 arboles de boosting de gradiente en un artefacto de 1,2 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; evaluado en contextos de 8k a 32k tokens y con latencia medida sobre 5.000 tokens |
| Tipos de cuantizacion | No aplica (arboles de decision; no hay pesos de red neuronal que cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propio de 1,2 MB con los 712 arboles; implementacion en Go puro. No se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

trim-1 es un ranker extractivo basado en gradient-boosted trees, no un transformer. El pipeline, segun la model card, toma un contexto (resultado de herramienta, fichero, log) y una consulta, puntua las lineas del contexto y conserva las relevantes en su orden original, insertando una marca corta donde se han eliminado lineas. El resultado es verbatim: los identificadores, rutas y mensajes de error no se reescriben ni se resumen.

El artefacto consta de 712 arboles LightGBM en 1,2 MB, con implementacion en Go puro y sin dependencia de GPU. La inferencia es determinista: no hay muestreo ni aleatoriedad, de modo que el mismo contexto y la misma consulta producen siempre la misma salida. No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo ajuste por refuerzo o preferencias.

## Capacidades

- Compresion extractiva de contexto a nivel de linea: selecciona lineas relevantes para una consulta y descarta el resto.
- Preservacion literal del texto: las lineas conservadas no se modifican y mantienen el orden original.
- Marcado de huecos: inserta una marca corta donde se han eliminado lineas.
- Determinismo: misma entrada, misma salida, sin muestreo.
- Ejecucion en CPU: 7,2 ms de latencia mediana sobre 5.000 tokens en un nucleo, con 28 MB de RSS.
- Orientado a agentes y agentes de codigo: etiquetas `agents`, `coding-agents`, `prompt-compression`.
- No soporta generacion de texto, razonamiento generativo, tool calling ni vision; su tarea declarada en el pipeline es `text-ranking`.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Compresion de contexto en agentes de codigo: antes de enviar el resultado de una herramienta (salida de compilador, diff, log) al modelo principal, trim-1 elimina las lineas irrelevantes y conserva rutas, identificadores y errores literales, reduciendo el consumo de tokens sin reescribir el contenido.
- QA multi-salto sobre documentos largos: en contextos de 8k a 32k tokens, recorta hasta un 88,9 % de tokens manteniendo evidencia etiquetada en el 94,4 % de los casos, lo que permite alimentar al lector con menos contexto y menor coste.
- Pipelines de recuperacion de codigo: sobre codigo recuperado reduce un 21,8 % de tokens manteniendo el 90,7 % de la evidencia, adecuado para reordenar y filtrar fragmentos antes de la generacion.
- Reduccion de coste en produccion: al ejecutarse en CPU en milisegundos y sin llamadas de red, puede insertarse como paso previo en cualquier pipeline sin anadir latencia apreciable ni coste de GPU.
- Procesado de logs y trazas de agente: la model card reporta un 100,0 % de evidencia conservada en trazas de agente, util para depurar sesiones largas conservando las lineas relevantes.
- Sistemas con requisitos de reproducibilidad: al ser determinista y sin muestreo, encaja en entornos donde la salida debe ser auditable y repetible, como pipelines de evaluacion o pruebas de regresion.
- Despliegue en entornos sin GPU o aislados: el artefacto de 1,2 MB y la implementacion en Go permiten ejecutarlo en contenedores ligeros o en el borde sin acceso a red.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre suites de holdout congeladas del 11 de octubre de 2026, con el ajuste por defecto `balanced`, conteo de tokens local con `cl100k_base` y un solo nucleo de CPU:

| Metrica | Valor |
|---|---|
| Reduccion de tokens en QA multi-salto (8k-32k) | 88,9 % |
| Evidencia etiquetada conservada en QA multi-salto | 94,4 % |
| Precision del lector con contexto completo | 88,9 % |
| Precision del lector con contexto comprimido | 85,6 % |
| Reduccion de tokens en codigo recuperado | 21,8 % |
| Evidencia conservada en codigo recuperado | 90,7 % |
| Evidencia conservada en trazas de agente | 100,0 % |
| Latencia p50 sobre 5.000 tokens (1 nucleo CPU) | 7,2 ms |
| Memoria residente (RSS) | 28 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ocupa 1,2 MB y la ejecucion usa 28 MB de RSS en CPU.
- GPU recomendadas: ninguna; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier equipo, incluidos portatiles y contenedores ligeros, al no depender de acelerador.
- Opciones de despliegue: implementacion en Go puro (repositorio `caveman-ai/trim-1`), integrada en el proyecto Caveman (`JuliusBrussee/caveman`). No se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de arboles.
- Latencia y throughput: 7,2 ms de mediana sobre 5.000 tokens en un nucleo de CPU; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. trim-1 no es un modelo de lenguaje y no compite en la misma categoria que LLM o modelos de embedding; la model card no incluye comparativas con otras herramientas de compresion de contexto.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en otros idiomas.
- En salidas cortas de herramientas de agentes de codigo el ahorro es pequeno por diseno, segun la propia model card.
- Al ser extractivo, no resume ni reescribe: si la respuesta requiere sintetizar informacion de lineas descartadas, la compresion puede perder informacion relevante.
- La precision del lector cae de 88,9 % a 85,6 % en QA multi-salto con contexto comprimido, una perdida de 3,3 puntos porcentuales.
- No se documentan sesgos, datos de entrenamiento ni procedencia del corpus, lo que dificulta evaluar riesgos de seleccion sesgada de lineas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- El proyecto tiene 0 descargas registradas y 25 likes en el momento de la consulta; el ecosistema de integraciones es limitado.
- No es un modelo generativo: no debe usarse para responder consultas directamente, solo para filtrar contexto.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/trim-1
- Repositorio del modelo: https://github.com/caveman-ai/trim-1
- Proyecto Caveman: https://github.com/JuliusBrussee/caveman
