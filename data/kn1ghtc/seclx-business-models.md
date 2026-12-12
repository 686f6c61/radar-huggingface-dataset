# kn1ghtc/seclx-business-models

## Resumen

seclx-business-models es un repositorio de distribucion de pesos cuantizados para seclx, una pasarela de inferencia local para Apple Silicon desarrollada por el usuario kn1ghtc. No se trata de un modelo entrenado desde cero: cada artefacto es una cuantizacion de una release upstream, en este caso `Qwen/Qwen3.5-9B`, un transformer denso de 9.000 millones de parametros. La unica transformacion aplicada es cuantizacion mixta de 4 bits con grupo de 64, repacking de pesos y, donde se indica, la preservacion de la cabeza de prediccion multi-token (MTP). No hay reentrenamiento ni calibracion con datos.

El repositorio resuelve un problema de despliegue concreto: servir un nivel auxiliar barato dentro de una pasarela compatible con OpenAI (`/v1/chat/completions`, `/v1/images/*`, `/v1/videos`, `/v1/audio/*`) sin alquilar GPUs. Los pools de modelos se cargan de forma perezosa y liberan memoria cuando estan inactivos, de modo que una sola maquina puede alojar varios modelos de uso esporadico. El artefacto publicado ocupa 4,7 GiB y esta pensado para expansion de prompts, extraccion estructurada y respuestas cortas.

La relevancia actual esta en la combinacion de tres factores: inferencia local en Apple Silicon con MLX, una interfaz compatible con OpenAI que facilita la integracion con clientes existentes, y un coste de memoria residente de 5,7 GiB medido en un Apple M5 Ultra con 96 GiB de memoria unificada. La licencia Apache-2.0 del upstream se mantiene en los derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) |
| Parametros totales | 9.000 millones (aproximado, segun base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 4-bit, group size 64, 4,501 bits/peso |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con mapa de cuantizacion en `config.json` |
| Tamano del artefacto | 4,7 GiB |
| Memoria residente medida | 5,7 GiB |
| Calibracion | ninguna (post-training round-to-nearest, sin datos) |
| Plataforma | Apple Silicon exclusivamente (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. El repositorio no aporta detalles adicionales sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del upstream y no se incluye en la documentacion disponible. Lo que si se documenta es el proceso de derivacion: conversion con `mlx_lm convert -q --q-bits 4 --q-group-size 64`, resultando en 4,501 bits por peso, sin calibracion alguna.

La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de distribucion. El repositorio incluye un manifiesto legible por maquina (`.seclx-manifest.json`) que registra el directorio destino, los parametros de cuantizacion y el tamano de cada artefacto, permitiendo verificar lo descargado y reproducir la conversion byte a byte. Ademas, el mapa de cuantizacion vive en `config.json`, lo que permite cargar el artefacto directamente con `mlx_lm.load` sin depender de la pasarela. El autor indica que se preserva la cabeza MTP donde se anota, aunque para el artefacto publicado no se detalla si esta activa.

## Capacidades

- Generacion de texto en ingles y chino, con el comportamiento y la alineacion de seguridad del modelo upstream intactos al no haber calibracion.
- Expansion de prompts: convertir una frase corta del usuario en un prompt elaborado para endpoints de imagen, video y audio.
- Extraccion estructurada de informacion y respuestas cortas, que es el proposito declarado del nivel auxiliar.
- Respuestas de formato corto y predecible, sin trazas de razonamiento (el modo thinking esta desactivado por diseno en este nivel).
- Integracion con clientes compatibles con OpenAI a traves de la pasarela seclx (`/v1/chat/completions`, `/v1/responses`).
- Carga perezosa y liberacion de memoria en reposo, lo que permite coexistencia de varios pools en una sola maquina.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio para este artefacto concreto.

## Casos de uso

- Expansion de prompts para generacion de imagenes: el endpoint `/v1/images/*` recibe una frase breve del usuario y este nivel de 9B la convierte en un prompt detallado, evitando despertar un modelo mayor y ahorrando memoria en la misma maquina.
- Expansion de prompts para video y audio: mismo patron sobre `/v1/videos` y `/v1/audio/*`, donde el LLM solo necesita reformular la peticion y el coste de un modelo de 27B seria desproporcionado.
- Extraccion estructurada en pipelines de datos: convertir texto libre en JSON con campos fijos para ingestas posteriores, aprovechando el contexto de 32.768 tokens para documentos de tamano medio.
- Asistentes locales mono-inquilino: despliegue completo en una estacion de trabajo Apple Silicon para un unico usuario, sin llamadas a APIs alojadas y con los datos sin salir del equipo.
- Control de costes por enrutado por niveles: derivar las peticiones triviales al nivel auxiliar de 4,7 GiB y reservar los artefactos mayores para razonamiento multi-paso, reduciendo el consumo de memoria unificada.
- Despliegues offline o en red aislada: la pasarela y los pesos funcionan sin conectividad, lo que encaja en entornos con restricciones de salida a Internet.
- Linea base para comparar recetas de cuantizacion: al publicarse el manifiesto y los parametros exactos, un tercero puede reproducir la conversion y contrastar sus propios resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de rendimiento de inferencia medidas en un Apple M5 Ultra con 96 GiB de memoria unificada:

| Metrica | Valor |
|---|---|
| Arranque en frio | 3,8 s |
| Peticion en caliente | 0,54 s |
| Memoria residente | 5,7 GiB |
| Tamano del artefacto | 4,7 GiB |

El autor advierte explicitamente que no se debe reclamar paridad de benchmarks con las releases bf16 upstream, ya que la cuantizacion altera la numerica.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 5,7 GiB residentes medidos para el artefacto de 4,7 GiB; conviene reservar margen adicional para el contexto y el tokenizador.
- Plataforma: exclusivamente Apple Silicon. No hay builds GGUF ni CUDA en este repositorio.
- GPU recomendadas: el autor midio sobre un Apple M5 Ultra con 96 GiB de memoria unificada. Cualquier Mac con memoria unificada suficiente para alojar 5,7 GiB mas margen deberia poder ejecutarlo, aunque no se publican mediciones en otros chips.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; no aplica a GPUs NVIDIA o AMD por la ausencia de builds CUDA o GGUF.
- Opciones de despliegue: pasarela seclx (`pip install seclx`, `seclx up --config configs/seclx.yaml`) o carga directa con `mlx_lm.load`.
- Latencia: 0,54 s por peticion en caliente y 3,8 s de arranque en frio en el hardware medido. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seclx-aux-9b-4bit | 9B (denso) | 32.768 | MLX 4-bit | Apache-2.0 | Hugging Face, via seclx |
| Qwen3.5-9B (upstream) | 9B (denso) | no disponible en la informacion | bf16 | Apache-2.0 | Hugging Face |
| Otros artefactos del pool seclx | no disponible | no disponible | MLX | Apache-2.0 | mismo repositorio |

La unica comparacion documentada es contra el propio upstream bf16, del que este artefacto es una cuantizacion sin calibracion. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no hay builds GGUF ni CUDA, por lo que no se puede desplegar en GPUs NVIDIA, AMD ni en CPU convencional.
- Modo thinking desactivado por diseno: una traza de razonamiento consumiria todo el presupuesto y contaminaria el formato de salida de expansion de prompts. El razonamiento multi-paso debe enrutarse a un artefacto mayor.
- La cuantizacion cambia la numerica: el autor advierte de no mezclar salidas bf16 y 4-bit en una misma evaluacion.
- Sin calibracion: al ser round-to-nearest sin datos, se preservan el comportamiento y la alineacion upstream, pero no hay garantia de paridad de rendimiento con bf16.
- Fuera de alcance la moderacion de seguridad critica: para ello existe la familia guard, publicada por separado.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Contexto maximo de 32.768 tokens, con tope aplicado por pool en la pasarela; no se soporta contexto mas alla de la ventana entrenada.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al heredarse del upstream sin calibracion, aplican los sesgos del modelo base.
- Redistribucion: permitida bajo Apache-2.0, pero el autor pide no publicar como otro nombre sin conservar los campos de procedencia.
- Repositorio con cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kn1ghtc/seclx-business-models
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete seclx en PyPI: https://pypi.org/project/seclx/
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
