# goldnode/gemma-4-E2B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-gnde-GGUF` es un repositorio de cuantizaciones GGUF del modelo instructivo `google/gemma-4-E2B-it`, publicado por el usuario goldnode. No es un modelo nuevo ni un ajuste fino: son pesos cuantizados derivados de los pesos originales de Google, con una matriz de importancia (imatrix) propia y una selección de formatos optimizada por medición para cada tamaño de fichero.

La propuesta diferencial del autor es que cada fichero es más pequeño que la cuantización estándar del mismo nombre y, a la vez, más fiel al modelo original. Según las mediciones de la model card, el fichero `Q3_K_M` (2,84 GB) presenta una divergencia KL media de 0,0187 y coincide en el 96,1 % de los siguientes tokens con el modelo en precisión completa, frente al 83,2 % del `Q3_K_M` estándar (3,20 GB). El `Q4_K_M` (3,35 GB) alcanza el 97,5 % de coincidencia con divergencia KL de 0,0088.

El modelo base tiene 4.647.450.147 parámetros según los metadatos del Hub y está pensado para ejecutarse en GPU de 3 o 4 GB, o incluso solo en CPU. Es relevante para desarrolladores que necesitan desplegar un modelo conversacional en hardware muy limitado sin renunciar a la fidelidad respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8k mencionado en las mediciones de la model card; longitud maxima no disponible |
| Tipos de cuantizacion | GGUF: Q3_K_M (2,84 GB), Q4_K_M (3,35 GB); cuantizaciones con imatrix propia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos de Gemma 4) |
| Formato de pesos | GGUF (libreria `gguf`); imatrix en `gemma-4-E2B-it-gnde.imatrix.gguf` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it` en la informacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron fases de RLHF o DPO. Lo unico conocido es que se trata de la variante instructiva (`-it`) de la familia Gemma 4 de Google y que el modelo base cuenta con 4.647.450.147 parametros.

El trabajo de este repositorio es exclusivamente de cuantizacion. El autor indica que los formatos de cada fichero se eligen por medicion para ese modelo y ese tamano, en lugar de aplicar las reglas fijas estandar, y que la matriz de importancia se construyo a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). Las mediciones de fidelidad se realizaron sobre 120 conversaciones generadas por el propio modelo, en ventanas de 512 tokens, comparando contra el modelo en precision completa; los ficheros estandar de referencia se generaron desde los mismos pesos con la misma matriz.

## Capacidades

- Generacion de texto conversacional en modo instructivo (`-it`).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub).
- Ejecucion en CPU: segun el autor, el fichero de 2,84 GB genera 14 tokens/s en llama.cpp y 16 tokens/s en tensrun sobre un Intel i7-10700K de 8 nucleos con 8 hilos, con lectura de prompts a unos 450 tokens/s.
- Ejecucion integra en GPU de 3 GB (Q3_K_M) o 4 GB (Q4_K_M) con contexto de 8k.
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos sin GPU: el fichero Q3_K_M de 2,84 GB rinde a unos 14 tokens/s en un i7-10700K de 8 hilos, suficiente para un chatbot de escritorio o una CLI de preguntas y respuestas que no depende de la nube.
- Despliegue en portatiles o mini-PC con GPU integrada de 3 o 4 GB: el Q4_K_M ocupa 2,2 GB de memoria de GPU a 8k de contexto en llama.cpp, dejando margen para el escritorio en tarjetas de 4 GB.
- Prototipado y evaluacion de pipelines de generacion de texto: al mantener el 96-97 % de coincidencia de siguiente token con el modelo original, sirve para validar prompts y flujos antes de pasar a la version completa o a un modelo mayor.
- Aplicaciones de privacidad por diseno: al ejecutarse integramente en local con llama.cpp, LM Studio, Ollama o tensrun, los datos del usuario no salen de la maquina.
- Educacion y experimentacion con cuantizacion: el repositorio documenta divergencia KL y tasa de coincidencia por fichero, lo que lo convierte en un material util para estudiar el impacto de la cuantizacion en la fidelidad.
- Integracion en entornos con restricciones de memoria en servidores compartidos: el consumo de 2,0-2,2 GB de GPU a 8k permite co-alojar el modelo junto a otros servicios en tarjetas pequenas.
- Generacion de texto por lotes en CPU en entornos sin acelerador: con lectura de prompts a unos 450 tokens/s, es viable procesar volumenes moderados de peticiones cortas en servidores solo-CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente al modelo en precision completa:

| Fichero | Tamano | Divergencia KL media | Coincidencia siguiente token | Fichero estandar equivalente | Tamano estandar | KL estandar | Coincidencia estandar |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 2,84 GB | 0,0187 | 96,1 % | Q3_K_M | 3,20 GB | 0,347 | 83,2 % |
| gnde Q4_K_M | 3,35 GB | 0,0088 | 97,5 % | Q4_K_M | 3,43 GB | 0,084 | 91,8 % |

Mediciones realizadas sobre 120 conversaciones del propio modelo, en ventanas de 512 tokens, contra el modelo en precision completa.

## Requisitos de hardware

- VRAM estimada a 8k de contexto: 2,0 GB con Q3_K_M (2,3 GB en tensrun) y 2,2 GB con Q4_K_M (2,6 GB en tensrun), en unidades de tarjeta (un "4 GB" son 4 GiB).
- GPU recomendadas: tarjetas de 3 GB (Q3_K_M) y 4 GB (Q4_K_M); el autor lo enmarca en el segmento de GPU de 16 GB o menos.
- Cabe en GPU de consumo: si, en tarjetas de 3 GB y 4 GB; el Q4_K_M deja unos 1 GB libre para el escritorio a 8k de contexto.
- Sin GPU: ejecutable en CPU; 14 tokens/s en llama.cpp y 16 tokens/s en tensrun sobre un i7-10700K de 8 nucleos, con lectura de prompts a unos 450 tokens/s.
- Opciones de despliegue: llama.cpp (`llama-server -hf goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), LM Studio, tensrun (`tensrun chat -m goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M --download`) y cualquier programa compatible con GGUF.
- Seleccion por defecto: las herramientas eligen `Q4_K_M` cuando no se especifica etiqueta; para el fichero pequeno hay que pedir `:Q3_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goldnode gemma-4-E2B-it-gnde Q3_K_M | 4,65 B (base) | 8k medido | KL 0,0187; 96,1 % coincidencia | Apache 2.0 | GGUF, 2,84 GB |
| goldnode gemma-4-E2B-it-gnde Q4_K_M | 4,65 B (base) | 8k medido | KL 0,0088; 97,5 % coincidencia | Apache 2.0 | GGUF, 3,35 GB |
| Q3_K_M estandar de gemma-4-E2B-it | 4,65 B (base) | 8k medido | KL 0,347; 83,2 % coincidencia | Apache 2.0 | GGUF, 3,20 GB |
| Q4_K_M estandar de gemma-4-E2B-it | 4,65 B (base) | 8k medido | KL 0,084; 91,8 % coincidencia | Apache 2.0 | GGUF, 3,43 GB |
| goldnode gemma-4-E4B-it-gnde (familia) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| goldnode gemma-4-12B-it-gnde (familia) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| goldnode gemma-4-26B-A4B-it-gnde (familia) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |

La comparativa con modelos de otros autores o familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce perdida de fidelidad respecto al modelo en precision completa: entre el 2,5 % y el 3,9 % de los siguientes tokens difieren segun el fichero.
- Las metricas de fidelidad las publica el propio autor del repositorio y se midieron sobre conversaciones generadas por el modelo, no sobre benchmarks estandar independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento en castellano ni en otros idiomas distintos del ingles.
- Capacidades avanzadas (tool calling, agentes, vision, razonamiento con etiquetas think) no confirmadas en la informacion disponible; conviene verificar en la model card del modelo base.
- El autor indica que el comportamiento, incluidas las barreras de seguridad del modelo original, se conserva; no es un ajuste fino y no se ha eliminado ni modificado el comportamiento del modelo base.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 segun la model card, con enlace a los terminos de Gemma 4 de Google; conviene revisar dichos terminos antes de un uso comercial.
- La imatrix se construyo con WikiText-103 (CC BY-SA 4.0), lo que puede influir en la fidelidad fuera de dominios similares a ese corpus.
- Los tiempos de publicacion de nuevos modelos son mayores que en cuantizaciones estandar, ya que el autor mide cada modelo antes de publicarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Repositorios relacionados de la familia: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF, https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF, https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
