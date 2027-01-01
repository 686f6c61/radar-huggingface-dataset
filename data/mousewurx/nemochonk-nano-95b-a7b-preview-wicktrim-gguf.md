# MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF es una cuantización GGUF de precisión mixta creada por MouseWurX (proyecto WickTrim) a partir del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Mistral el 17 de diciembre de 2026. El original es un transformer de tipo Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y 7B activos por token, según los metadatos del Hub.

El valor de esta versión radica en que comprime el modelo base hasta 45,9 GB (5 archivos GGUF entre 27,3 GB y 45,9 GB) frente a los 53 GB de la release oficial de Mistral, usando cuantización de precisión mixta con matrices de importancia (imatrix) para minimizar la divergencia respecto al modelo original. Los archivos IQ3_M de 45,9 GB reproducen el siguiente token del modelo completo en el 94,1 % de los casos en Wikipedia, el 95,2 % en código C y el 95,7 % en otro código; los IQ2_M de 34,0 GB bajan al 88,7 % en Wikipedia.

Es relevante porque permite ejecutar un MoE de 95B en hardware de consumo mediante offloading de expertos a RAM con `--cpu-moe` en llama.cpp, y porque la model card declara soporte de visión con un archivo adicional (confirmar antes de asumirlo en producción). La licencia es la Mistral 5 Ecosystem Open Weight License, en la categoría `other` del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun modelo base |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (denominacion A7B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB), con precisión mixta e imatrix |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | GGUF (llama.cpp); 276,9 GB de repositorio en total por contener varias cuantizaciones |

Datos adicionales: tarea `text-generation`, repo de 79.665 descargas y 5 likes, creado el 23 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 95B parámetros totales y 7B activos, cifras que proceden de los metadatos del Hub y de la denominación del checkpoint. La model card de esta cuantización no documenta número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO; la documentación técnica de Mistral para el base tampoco se cita en la información disponible.

La contribución técnica de WickTrim es el proceso de *trimming* de la mecha ("trimming the wick lets it burn brighter with less"): una cuantización de precisión mixta guiada por matrices de importancia que reduce el tamaño a 46 GB (frente a 53 GB de la versión oficial), conservando el comportamiento del modelo full-precision. La model card reporta, para cada archivo, el porcentaje de veces que reproduce el mismo siguiente token que el modelo de tamaño completo, medido en Wikipedia, código C y otro código; se trata de una métrica de fidelidad a la cuantización, no de un benchmark de calidad de tarea.

## Capacidades

- Generación de texto conversacional (`conversational` en los metadatos del Hub).
- Razonamiento y generación de código: las métricas de fidelidad se miden sobre código C y otro código, con valores del 89,2 % al 95,7 % según tamaño de archivo.
- Capacidad de visión declarada: la model card incluye una sección que menciona manejar texto e imágenes con un archivo adicional. Es una afirmación del autor, no verificable desde los metadatos del Hub.
- Uso con llama.cpp mediante el formato GGUF.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingüe: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con 48 GB en GPU: cargar el archivo IQ3_M de 45,9 GB deja margen mínimo y ofrece la fidelidad más alta de la familia (94,1 % en Wikipedia, 95,7 % en código); es el punto de partida para probar el modelo sin servidor.
- Despliegue en consumer GPU con offloading de expertos: activar `--cpu-moe` en llama.cpp mantiene los pesos de expertos en memoria RAM y deja en la GPU solo los tensores densos (2,7 GB con 27,3GB-IQ2_XXS sin expertos en tarjeta, o 4,6 GB en el resto de variantes), lo que permite arrancar con una RTX 4090 o una tarjeta de 16 GB sacrificando velocidad.
- Asistencia de programación en local para autocompletado de C y otros lenguajes: la fidelidad al modelo full-precision en código (89,2 % en C con el archivo de 27,3 GB, 95,2 % con el de 45,9 GB) conviene combinarla con el respaldo de un editor tipo `llama.vscode`; la latencia dependerá del tamaño del archivo y de si los expertos están en GPU.
- Chat conversacional privado y sin conexión: el pipeline es `text-generation` y el modelo está etiquetado como `conversational`, por lo que encaja en un asistente local desplegado con llama.cpp u Ollama-compatible, sin envío de datos a terceros.
- Despliegue como servicio de endpoints compatibles del Hub o servidor propio (vLLM, TGI): el prefijo `endpoints_compatible` sugiere compatibilidad con la infraestructura de inferencia del Hub, útil para equipos que ya gestionan modelos GGUF en producción.
- Análisis de imágenes en local: la model card afirma capacidad de visión con un archivo adicional; conviene validarlo en pruebas propias antes de integrarlo en un flujo de trabajo real.
- Evaluación comparativa de cuantizaciones: los cinco tamaños forman una curva explícita de compromiso memoria/fidelidad (de 84,7 % a 94,1 % en Wikipedia), útil para calibrar qué archivo asignar a cada perfil de hardware en un equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. Lo único publicado por el autor es una métrica de fidelidad de cuantización: porcentaje de coincidencia del siguiente token con el modelo de tamaño completo.

| Archivo | Tamaño | Memoria gráfica (expertos en GPU) | Wikipedia | Código C | Otro código |
|---|---|---|---|---|---|
| 27.3GB-IQ2_XXS | 27,3 GB | 27,0 GB | 84,7 % | 89,2 % | 89,6 % |
| 29.8GB-IQ2_XXS | 29,8 GB | 29,0 GB | 85,9 % | 89,8 % | 90,3 % |
| 34.0GB-IQ2_M | 34,0 GB | 33,1 GB | 88,7 % | 91,6 % | 92,1 % |
| 40.0GB-IQ3_XXS | 40,0 GB | 39,1 GB | 92,4 % | 94,1 % | 94,3 % |
| 45.9GB-IQ3_M | 45,9 GB | 45,1 GB | 94,1 % | 95,2 % | 95,7 % |

Comparación de referencia de tamaño: la release oficial de Mistral ocupa 53 GB. La model card indica que el archivo de 40 GB tiene aproximadamente la mitad del error del de 34 GB.

## Requisitos de hardware

- VRAM con todos los expertos en GPU: 27,0 GB (27.3GB-IQ2_XXS), 29,0 GB (29.8GB-IQ2_XXS), 33,1 GB (34.0GB-IQ2_M), 39,1 GB (40.0GB-IQ3_XXS) y 45,1 GB (45.9GB-IQ3_M).
- VRAM con expertos en RAM (`--cpu-moe` de llama.cpp): 2,7 GB para el archivo de 27,3 GB y 4,6 GB para el resto, más el espacio de la conversación y la caché KV.
- GPU recomendadas: ninguna figura en la información proporcionada; por capacidad de memoria encajarían tarjetas de 48 GB (clase RTX A6000 o L40S) para el archivo IQ3_M completo, y tarjetas de 24 GB (RTX 4090) solo con offloading de expertos.
- Cabe en GPU de consumo únicamente con `--cpu-moe` activado; sin ese modo, ningún archivo (mínimo 27,0 GB) entra en una tarjeta de 24 GB.
- Opciones de despliegue: llama.cpp para el formato GGUF; los tags indican `endpoints_compatible` con el Hub. No se confirma disponibilidad nativa en Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card no reporta tiempos y el propio autor advierte de que las mediciones de memoria se derivaron de los archivos y no se cronometraron con todos los expertos presentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamaños | Licencia | Notas |
|---|---|---|---|---|---|
| MouseWurX NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF | 95B totales, 7B activos | No disponible | GGUF, 27,3–45,9 GB | Mistral 5 Ecosystem Open Weight | Cuantización no oficial; fidelidad reportada por el autor |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (oficial) | 95B totales, 7B activos | No disponible | 53 GB | Mistral 5 Ecosystem Open Weight | Modelo base original; referencia de calidad |
| Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF (MouseWurX, version anterior) | 95B totales, 7B activos | No disponible | GGUF | Mistral 5 Ecosystem Open Weight | Primera publicación del autor, del 23 de diciembre de 2026; la model card remite a otras fuentes para archivos de 50 GB |

No se dispone de información sobre benchmarks comparativos entre estas opciones ni sobre alternativas de otros creadores más allá de la referencia genérica de la model card a "files from other makers" para tamaños de 50 GB.

## Limitaciones y advertencias

- Cuantización no oficial: no es una release de Mistral y Mistral no la respalda, según indica expresamente la model card.
- Divergencia respecto al original: encoger el modelo cambia las respuestas; la fidelidad medida baja hasta el 84,7 % en Wikipedia con el archivo más pequeño.
- Archivos pequeños con riesgo de degeneración: la model card advierte que los archivos de 27 y 34 GB pueden quedarse atascados repitiendo (el texto citado está truncado).
- Licencia: Mistral 5 Ecosystem Open Weight License, categoría `other`; es necesario leer `LICENSE.md` antes de uso comercial y no asumir permisos por defecto.
- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de calidad de tarea ni evaluaciones de veracidad.
- Idiomas y longitud de contexto: no disponibles; conviene verificarlos antes de usarlo en aplicaciones multilingües o con ventanas largas.
- Visión: la capacidad de imagen requiere un archivo extra y es una afirmación del autor sin verificación independiente en los datos disponibles.
- Rendimiento en producción: no hay datos de latencia ni throughput; el modo `--cpu-moe` mueve expertos a RAM y reduce sustancialmente la velocidad de generación.
- Repositorio de 276,9 GB: descargar el conjunto completo no es necesario; seleccionar un único archivo.
- La model card incluye un vídeo explicativo y un *paper* de terceros (Sentinel AI Partners) que no se ha podido revisar; no se debe asumir que sus conclusiones coinciden con este análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Paper técnico WickTrim (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell (Space): https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Perfil del autor: https://huggingface.co/MouseWurX
- Test externo (Sentinel AI Partners): https://sentinelaipartners.com/model-testing/wickednanoiq3
- Primera publicación de Mistral sobre el modelo: https://x.com/MistralAI/status/2133583970558263676
- Historial de commits del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/commits/main
- Historial de commits de la primera versión de WickTrim: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF/commits/main
