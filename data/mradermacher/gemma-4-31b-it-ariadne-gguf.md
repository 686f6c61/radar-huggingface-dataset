# mradermacher/gemma-4-31B-it-ariadne-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-ariadne-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `slashreboot/gemma-4-31B-it-ariadne`, un Gemma 4 de 31B parametros en version instruct (`-it`) modificado mediante edicion de pesos (weight editing) para mitigar bucles de repeticion. El trabajo de cuantizacion lo publica mradermacher, un conocido cuantizador de la comunidad open source, y el modelo base lo produce slashreboot.

El interes de esta ficha radica en que el modelo base aplica una edicion de pesos orientada a un problema muy concreto y frecuente en modelos instruct: los bucles de repeticion en generacion. El repo ofrece 12 variantes GGUF (desde Q2_K de 12,0 GB hasta Q8_0 de 32,7 GB) mas dos suplementos multimodales `mmproj` (Q8_0 y f16), lo que permite desplegar el modelo en hardware muy variado, desde GPUs de consumo hasta servidores.

El modelo pesa 30.697.345.596 parametros segun los metadatos del Hub, se distribuye bajo licencia Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) y esta etiquetado como solo ingles (`en`). No se proporcionan datos de arquitectura interna, contexto ni entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4, familia transformer; detalles no publicados en la informacion) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj Q8_0 y f16; existen tambien quants ponderados/imatrix en repo separado (`-i1-GGUF`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (enlace a licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, atencion, contexto, datos de entrenamiento, uso de RLHF/DPO, etc.). Lo que si se documenta es que se trata de un Gemma 4 de 31B en variante instruct (`-it`), sobre el que se ha aplicado una edicion de pesos (weight edit / model editing) con el objetivo especifico de reducir bucles de repeticion, segun las etiquetas `weight-edit`, `model-editing` y `repetition-loop`.

El proceso de cuantizacion de mradermacher es estandar: conversion desde el checkpoint Hugging Face (safetensors) a GGUF con `convert_type: hf` y `quantize_version: 2`, generando quants estaticos. El repo incluye tambien suplementos multimodales `mmproj` (Q8_0 y f16), lo que indica que el modelo base conserva capacidad multimodal (vision) aunque la model card no la describa en detalle. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`, pipeline no disponible).
- Edicion de pesos orientada a eliminar o reducir bucles de repeticion, lo que mejora la estabilidad en generaciones largas.
- Capacidad multimodal: el repo incluye ficheros `mmproj` (Q8_0 y f16) para vision, aunque la model card no detalla tareas concretas.
- Uso con `transformers` y con el ecosistema GGUF (llama.cpp y derivados).
- Compatible con endpoints (`endpoints_compatible` en tags).
- No se documenta soporte explicito de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.
- Multilingue: no; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Generacion de texto conversacional en ingles con estabilidad mejorada: el modelo base ha sido editado para evitar bucles de repeticion, por lo que es adecuado en chats multi-turno donde los modelos instruct suelen degenerar repitiendo frases.
- Despliegue en GPU de consumo: las variantes Q4_K_S (17,9 GB) y Q4_K_M (18,8 GB) caben en GPUs de 24 GB (RTX 3090/4090) y permiten ejecucion local con llama.cpp u Ollama.
- Servicio de inferencia en servidor con vLLM o TGI: las variantes Q5/Q6/Q8 (21,4-32,7 GB) se ajustan a A100 40GB, L40S o H100 para mayor calidad.
- Investigacion sobre edicion de pesos: el modelo es un caso de estudio util para evaluar tecnicas de model editing contra bucles de repeticion, comparando el base con el editado.
- Aplicaciones multimodales basicas: gracias a los ficheros `mmproj`, puede usarse en pipelines que requieran descripcion de imagenes o razonamiento visual, aunque la model card no detalla el alcance.
- Prototipado y evaluacion rapida: la disponibilidad de quants desde Q2_K (12,0 GB) permite probar el modelo en equipos modestos antes de invertir en despliegues mayores.
- Generacion de contenido en ingles con contexto conversacional: util para asistentes, resumenes o redaccion donde la coherencia en salidas largas es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto):
  - Q2_K: 12,0 GB
  - Q3_K_S: 13,9 GB; Q3_K_M: 15,4 GB; Q3_K_L: 16,7 GB
  - IQ4_XS: 17,0 GB
  - Q4_K_S: 17,9 GB; Q4_K_M: 18,8 GB
  - Q5_K_S: 21,4 GB; Q5_K_M: 21,9 GB
  - Q6_K: 25,3 GB
  - Q8_0: 32,7 GB
  - Suplementos multimodales: mmproj-Q8_0 0,9 GB; mmproj-f16 1,3 GB (sumar si se usa vision)
- GPU recomendadas: Q4_K_M cabe en RTX 3090/4090 (24 GB) con margen ajustado; Q5/Q6 en A100 40GB o L40S; Q8_0 en A100 80GB o H100. Las variantes Q2/Q3 pueden ejecutarse en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_S/Q4_K_M; en GPUs de 16 GB con Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo original en safetensors permite vLLM/TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (31B, instruct, GGUF) con otros modelos de ~30B de la familia Gemma 4, pero no se aportan cifras para comparar parametros activos, contexto, rendimiento ni licencia de alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para tareas en castellano u otros idiomas.
- No se documentan datos de entrenamiento, alineacion ni evaluaciones, por lo que el riesgo de alucinacion no puede cuantificarse.
- La edicion de pesos para reducir bucles de repeticion puede alterar otros comportamientos del modelo base; conviene validar en el caso de uso concreto.
- La licencia Apache 2.0 se acompania de un enlace a la licencia de Gemma 4 de Google; revisar los terminos de uso de Gemma 4 antes de uso comercial, ya que pueden imponer restricciones adicionales.
- Los quants de baja precision (Q2_K, Q3_K) degradan la calidad; mradermacher marca Q3_K_M como "lower quality".
- El repo ocupa 213,9 GB en total; descargar solo la variante necesaria.
- La model card no detalla la longitud de contexto ni el soporte de tool calling/agentes; no asumir estas capacidades sin verificar en el modelo base.
- El modelo base es de terceros (`slashreboot`); la trazabilidad y el mantenimiento dependen de ese autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-ariadne-GGUF
- Modelo base: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-ariadne-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#gemma-4-31B-it-ariadne-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
