# mradermacher/LOrE-MidT-27B-GGUF

## Resumen

LOrE-MidT-27B-GGUF es la colección de cuantizaciones en formato GGUF del modelo LOrE-MidT-27B, publicado originalmente por el usuario HerrHruby y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) orientado a tareas de razonamiento y orquestación, según las etiquetas de la model card (lore, reasoning, orchestration). El modelo base está disponible en Hugging Face bajo el identificador HerrHruby/LOrE-MidT-27B y fue entrenado o ajustado con el dataset HerrHruby/LOrE-MidT-Data.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas estáticas del modelo en un rango amplio de precisiones (desde Q2_K de 11,4 GB hasta Q8_0 de 29,2 GB), lo que permite desplegar un modelo de 27B en hardware de consumo y en entornos con VRAM limitada mediante llama.cpp u otros motores compatibles con GGUF. La licencia declarada es Apache 2.0, lo que facilita su uso comercial.

No obstante, la información disponible es escasa: la model card del cuantizador no describe la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los benchmarks del modelo base, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base HerrHruby/LOrE-MidT-27B. Los metadatos del Hub indican que el modelo base se distribuye con la libreria transformers y que el cuantizador ha generado archivos GGUF mediante un proceso de conversion de tipo "hf" con cuantizacion de tensores de salida. El nombre del modelo ("LOrE-MidT") y las etiquetas "lore", "reasoning" y "orchestration" sugieren un enfoque hacia razonamiento y orquestacion de tareas, pero no se proporcionan detalles sobre la arquitectura (transformer denso, MoE, híbrido, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El dataset asociado, HerrHruby/LOrE-MidT-Data, aparece referenciado en la model card, pero no se describe su contenido, tamano ni metodo de construccion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La presencia de archivos mmproj (multi-modal supplement) en la coleccion de cuantizaciones indica que el modelo base podria tener capacidades multimodales (vision), aunque no se confirma en el texto disponible.

## Capacidades

- Generacion de texto conversacional (la model card incluye la etiqueta "conversational").
- Razonamiento, segun la etiqueta "reasoning" de la model card.
- Orquestacion de tareas, segun la etiqueta "orchestration".
- Capacidades multimodales potenciales: la coleccion incluye archivos mmproj-Q8_0 y mmproj-f16 descritos como "multi-modal supplement", lo que sugiere soporte de vision, aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la etiqueta "orchestration" podria estar relacionada, pero no se especifica).
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Razonamiento y resolucion de problemas en ingles: el modelo esta etiquetado como "reasoning" y puede emplearse para tareas de analisis y deduccion en entornos donde se requiera un modelo de 27B desplegado localmente con cuantizacion Q4_K_M (17,1 GB), adecuado para estaciones de trabajo con 24 GB de VRAM.
- Orquestacion de flujos de trabajo: la etiqueta "orchestration" sugiere su uso como componente central en pipelines que coordinan subtareas o agentes, aunque no se documentan detalles de implementacion.
- Asistentes conversacionales en ingles: la etiqueta "conversational" y el formato GGUF permiten integrarlo en interfaces de chat locales mediante llama.cpp u Ollama, con cuantizaciones Q4_K_S o Q4_K_M marcadas como "fast, recommended" por el cuantizador.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (11,4 GB) y Q3_K_S (12,4 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, aunque con perdida de calidad en el caso de Q2_K.
- Procesamiento multimodal (si se confirma): los archivos mmproj permiten acompanar las cuantizaciones con el proyector multimodal, habilitando tareas de vision-lenguaje en el mismo entorno GGUF.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 11 tipos de cuantizacion permite a investigadores medir el impacto de la precision en tareas de razonamiento y orquestacion, usando Q8_0 (29,2 GB) como referencia de maxima calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, sin contar overhead de contexto):
  - Q2_K: 11,4 GB
  - Q3_K_S: 12,4 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 15,1 GB
  - IQ4_XS: 15,8 GB
  - Q4_K_S: 16,0 GB
  - Q4_K_M: 17,1 GB
  - Q5_K_S: 19,1 GB
  - Q5_K_M: 19,8 GB
  - Q6_K: 22,6 GB
  - Q8_0: 29,2 GB
- GPU recomendadas: no disponible en la informacion. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090, A5000); Q8_0 requiere 32 GB o mas (A100 40GB, H100, o configuraciones multi-GPU).
- Cabe en consumer GPU: si, con cuantizaciones Q2_K a Q5_K_M en GPUs de 12-24 GB; Q6_K y Q8_0 requieren GPUs de gama profesional o multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la model card no menciona vLLM ni TGI para estos archivos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LOrE-MidT-27B-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, etiquetas reasoning/orchestration |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- La model card del cuantizador no documenta la arquitectura, el contexto maximo ni el proceso de entrenamiento del modelo base, lo que dificulta evaluar su idoneidad para produccion.
- El modelo esta declarado unicamente en ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 27B sin benchmarks publicados, no puede descartarse.
- Sesgos conocidos: no disponibles.
- Las cuantizaciones Q2_K y Q3_K_M tienen notas del cuantizador que advierten de menor calidad ("lower quality" en Q3_K_M); Q2_K no lleva nota pero es la cuantizacion mas agresiva.
- Los archivos mmproj sugieren capacidades multimodales, pero no se confirma su funcionamiento ni los requisitos asociados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en la informacion disponible; se recomienda verificar la model card de HerrHruby/LOrE-MidT-27B antes de un despliegue comercial.
- El repositorio ocupa 192,6 GB en total, lo que implica descargas parciales segun la cuantizacion elegida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LOrE-MidT-27B-GGUF
- Modelo base: https://huggingface.co/HerrHruby/LOrE-MidT-27B
- Dataset: https://huggingface.co/datasets/HerrHruby/LOrE-MidT-Data
- Pagina de overview del cuantizador: https://hf.tst.eu/model#LOrE-MidT-27B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
