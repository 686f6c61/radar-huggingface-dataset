# Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-ngram-mtp es un checkpoint cuantizado en precision mixta del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen y distribuido bajo licencia Apache 2.0. La cuantizacion la realiza el autor Jundot mediante su herramienta oQ, en el formato propietario oQh trellis (v2), pensado para el motor de inferencia oMLX sobre Apple Silicon.

El modelo original combina 35.000 millones de parametros totales con 3.000 millones activos por token, y a ello se anaden un modulo de embedding n-grama de 20.480 millones de parametros y una cabeza de prediccion multi-token (MTP) de 0.859 millones. La arquitectura hibrida une Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas, e incorpora un codificador de vision para tareas imagen-texto.

Su relevancia practica radica en que comprime una arquitectura grande a un consumo residente de 22,4 GB cuando se activa la descarga de la tabla n-grama a SSD en oMLX, manteniendo el modulo n-grama en BF16 en lugar de 4 bits para preservar calidad. El checkpoint completo ocupa 63,365 GB en disco (59,013 GiB), con una media efectiva de 8,921 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuertas; incluye codificador de vision y cabeza MTP |
| Parametros totales | 56,823B en el checkpoint completo (35,038B en el modelo de lenguaje, 20,480B en el embedding n-grama, 0,447B en vision, 0,859B en la cabeza MTP) |
| Parametros activos | 3B (segun el modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis de 4, 5 y 6 bits con escala por fila; afin 4 bits (grupo 64), afin 6 bits (grupo 64), afin 8 bits (grupos 64 y 128) y BF16 para el embedding n-grama |
| Idiomas soportados | no disponible (la evaluacion Aya usa 304 documentos en 7 idiomas, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh trellis v2, libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 35B de parametros totales y 3B activos, orientada a tareas de vision y lenguaje. La columna vertebral combina capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de Qwen Sparse Attention, y utiliza flujos residuales con compuertas (Gated Residual streams). A la torre de lenguaje se suman tres componentes adicionales: un codificador de vision de 0,447B, una cabeza de prediccion multi-token de 0,859B y un modulo de embedding n-grama de 20,480B que el checkpoint mantiene en BF16.

La cuantizacion se ha realizado con el planificador oQ, que asigna el numero de bits por tensor. Segun la tabla de distribucion de bits, el 36,869 % de los pesos logicos permanece en BF16 (39,023 GiB, principalmente el embedding n-grama), el 32,596 % se almacena como trellis de 5 bits y el 24,093 % como trellis de 4 bits, con proporciones menores en afin 4, afin 6, trellis 6 y afin 8 bits. El resultado excluye la tabla n-grama de la media de 4,932 bits por peso, mientras que el checkpoint completo mide 8,921 bits por peso.

La innovacion tecnica principal del formato oQh es el almacenamiento de pesos como codigos trellis con escala por fila en lugar de niveles uniformes, lo que mejora la calidad por bit sin cambiar el tamano del archivo respecto al formato oQe equivalente. Segun la tarjeta del autor, la decodificacion es unos pocos puntos porcentuales mas lenta que con oQe. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal de tipo imagen-texto, segun la etiqueta de pipeline image-text-to-text.
- Procesamiento de imagenes mediante el codificador de vision incluido en el checkpoint.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (MTP), que acelera la generacion.
- Modelado de secuencias apoyado en una tabla de embedding n-grama de 20,48B parametros con descarga a SSD selectiva.
- Capacidades multilingues parcialmente evidenciadas: la evaluacion del autor reporta KL sobre Aya, un conjunto de 304 documentos en 7 idiomas y 64 documentos de codigo Python.
- No se dispone de informacion explicita sobre tool calling, function calling, uso de agentes o modo de razonamiento tipo thinking en la documentacion proporcionada; el autor menciona que la evaluacion se hizo con thinking desactivado, lo que sugiere que el modelo base contempla un modo de razonamiento interno, aunque no se detalla su funcionamiento.

## Casos de uso

- Asistencia multimodal en macOS con Apple Silicon: el checkpoint esta disenado para oMLX y puede gestionar consultas sobre imagenes y texto con un consumo residente de 22,4 GB, lo que permite ejecutarlo en equipos de escritorio Apple con memoria unificada alta sin GPU discreta.
- Prototipado local de modelos MoE de gran tamano: gracias al formato trellis y al embedding n-grama en BF16, es posible validar la calidad de un modelo de 35B activos de 3B en una estacion de trabajo antes de desplegarlo en un servidor de produccion, manteniendo una divergencia KL de 0,0637 frente al modelo BF16 en Aya.
- Generacion asistida de codigo en entornos locales: la tabla de calidad del autor reporta una KL de 0,00659 en un conjunto de 64 documentos Python, por lo que el modelo es adecuado para autocompletar y refactorizar codigo donde se prioriza baja latencia y privacidad de datos.
- Analisis de documentos con imagenes: al incluir codificador de vision y soporte imagen-texto, el modelo sirve para extraer texto de capturas, describir diagramas o responder preguntas sobre graficos en flujos de trabajo internos.
- Investigacion sobre cuantizacion en modelos MoE: el checkpoint y las tablas de distribucion de bits permiten estudiar el compromiso entre precision por tensor y calidad, comparando directamente con las variantes oQe y oQh a distintos niveles desde oQ2 hasta oQ6.
- Evaluacion de decodificacion especulativa con MTP: la inclusion de la cabeza de prediccion multi-token permite medir el impacto del MTP en el throughput de generacion sobre el motor oMLX.
- Despliegue en equipos con memoria limitada: con la opcion SSD N-gram Offload de oMLX, la tabla de 41,0 GB permanece en disco y solo se leen las filas necesarias por token, lo que reduce el consumo residente a 22,4 GB y hace viable el modelo en portatiles con 32 GB o 48 GB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si proporciona una comparativa de divergencia KL frente al modelo BF16 para distintas configuraciones de cuantizacion:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

La evaluacion Aya comprende 304 documentos en 7 idiomas y la de codigo 64 documentos Python, ambas con thinking desactivado. Los tamanos no incluyen el embedding n-grama ni la cabeza MTP. Para esta variante concreta con tabla n-grama en 4 bits de precision, el autor reporta Aya KL 0,0637 y code KL 0,00659, frente a 0,0671 y 0,00673 del build oQ4h-mtp estandar.

## Requisitos de hardware

- Memoria residente: 22,4 GB (20,9 GiB) de pesos en memoria con SSD N-gram Offload activado, a lo que se suman el KV cache y los buffers de ejecucion.
- Tamano total del repositorio: 63,4 GB, de los cuales 40,961 GB corresponden al embedding n-grama almacenado en BF16 y 21,001 GB al modelo de lenguaje; la cabeza MTP ocupa 0,510 GB y el codificador de vision 0,893 GB.
- GPU recomendada: el checkpoint esta en formato oQh trellis v2 de la libreria MLX, pensado para Apple Silicon; no se proporcionan datos para GPUs NVIDIA como A100, H100 o RTX 4090. No se ha verificado compatibilidad con GPUs de consumo convencionales.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (versiones anteriores no pueden cargarlo). En 0.8.6rc2 es obligatorio activar Trust Remote Code antes de la carga, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio; desde 0.8.6 en adelante dicha activacion deja de ser necesaria.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion en oQh es unos pocos puntos porcentuales mas lenta que en oQe al mismo nivel de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-ngram-mtp | 35,038B en LM (3B activos) + 20,480B n-grama + 0,859B MTP + 0,447B vision | no disponible | KL 0,0637 en Aya y 0,00659 en codigo frente a BF16 | Apache 2.0 | Hugging Face, solo oMLX 0.8.6rc2 o superior |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales, 3B activos | no disponible | Referencia de calidad BF16 | Apache 2.0 | Hugging Face, motor MLX y otros |
| oQ4h-mtp (mismo nivel, tabla n-grama en 4 bits) | Igual al anterior, con tabla n-grama cuantizada | no disponible | KL 0,0671 en Aya y 0,00673 en codigo | Apache 2.0 | Hugging Face, oMLX |
| oQe al mismo nivel | Similar en tamano al oQh | no disponible | KL 0,0869 en Aya y 0,00963 en codigo (nivel oQ4) | Apache 2.0 | Formato MLX estandar, compatible con cualquier motor MLX |

## Limitaciones y advertencias

- Restriccion de motor: el checkpoint exige oMLX 0.8.6rc2 o posterior y usa el formato oQh trellis v2, que no es compatible con otros motores de inferencia MLX; frente a oQe, que si lo es.
- Riesgo de seguridad en 0.8.6rc2: para cargar el modelo hay que activar Trust Remote Code, porque el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio. Solo debe hacerse con repositorios de confianza.
- Alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del checkpoint cuantizado.
- Idiomas: la tarjeta no lista los idiomas oficialmente soportados; la evidencia empirica se limita a 7 idiomas en el conjunto Aya.
- Calidad cuantizada: la cuantizacion introduce divergencia medible frente al BF16 (KL 0,0637 en Aya y 0,00659 en codigo en esta variante), que aumenta de forma apreciable en niveles bajos como oQ2 (KL 0,206).
- Consumo de disco: el repositorio ocupa 63,4 GB, y sin SSD N-gram Offload la tabla de 41,0 GB debe residir en memoria, lo que eleva el requisito por encima de 60 GB.
- Licencia: Apache 2.0, igual que el modelo base, permite uso comercial. No se anaden restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX / oQ: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
