# MarBad/metaclip-2-worldwide-huge-378-eng-8192-fineweb-2

## Resumen

metaclip-2-worldwide-huge-378-eng-8192-fineweb-2 es una variante de facebook/metaclip-2-worldwide-huge-378, el modelo multimodal de vision-lenguaje de Meta (MetaCLIP 2), en la que el autor (MarBad) ha aplicado una reduccion del vocabulario del tokenizador de texto de 8.192 tokens, seleccionados a partir de estadisticas de frecuencia sobre el corpus fineweb-2 en ingles. El resto de los pesos del modelo es identico a la base, de modo que cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido produce exactamente los mismos vectores de embedding que el modelo original.

El modelo base es un CLIP de gran escala con un codificador de imagenes ViT-H/14 (patch 14, resolucion 378) y un codificador de texto transformer, entrenado por Meta con el enfoque MetaCLIP 2 sobre datos multilingues a escala web. Cuenta con 944.509.696 parametros totales en formato safetensors y un repositorio de 3,8 GB.

La relevancia de esta variante es practica: al recortar el vocabulario se reduce el tamano de la matriz de embeddings de texto y se acelera la tokenizacion, lo que puede interesar en despliegues donde solo se procesa texto en ingles y se busca minimizar memoria y latencia en la rama de texto. No obstante, la ficha del autor no documenta metricas de rendimiento tras el recorte, y la licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (ViT para imagen + transformer para texto), base MetaCLIP 2 |
| Parametros totales | 944.509.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (vocabulario recortado sobre fineweb-2 en ingles); el modelo base es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base facebook/metaclip-2-worldwide-huge-378: un CLIP con codificador visual ViT-H/14 a resolucion 378 y un codificador de texto transformer, alineados mediante aprendizaje contrastivo imagen-texto. El entrenamiento original de MetaCLIP 2 se realiza sobre pares imagen-texto a escala web con curaduria de datos basada en el algoritmo MetaCLIP, disenado para producir una distribucion equilibrada de conceptos sin necesidad de listas de palabras clave. No se dispone de detalles sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplica tipicamente a modelos contrastivos).

La modificacion introducida por MarBad es exclusivamente de tokenizacion: se ha construido un vocabulario reducido a 8.192 tokens seleccionando los mas frecuentes en fineweb-2 (subconjunto en ingles) y se ha recortado la matriz de embeddings de texto en consecuencia. El autor afirma que los textos completamente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que la base, lo que implica que los tokens conservados mantienen sus embeddings originales. No se documenta reentrenamiento de los pesos ni ajuste fino adicional.

## Capacidades

- Representaciones conjuntas imagen-texto para busqueda y recuperacion multimodal (zero-shot).
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Similitud imagen-texto y texto-imagen (embedding contrastivo).
- Procesamiento de texto en ingles con el vocabulario reducido; textos con tokens fuera del vocabulario recortado no pueden representarse fielmente.
- Capacidades multilingues del modelo base potencialmente degradadas por el recorte de vocabulario a ingles.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no es un modelo generativo de instrucciones).
- No se documenta soporte de audio.

## Casos de uso

- Busqueda semantica de imagenes por descripcion textual en ingles: se generan embeddings de imagenes con el codificador visual y de consultas con el codificador de texto recortado; util en catalogos y bibliotecas de medios donde las consultas son en ingles.
- Etiquetado y moderacion de contenido visual: clasificacion zero-shot de imagenes contra un conjunto fijo de categorias descritas en texto, aprovechando la alineacion contrastiva del modelo base.
- Filtrado de datasets multimodales: calculo de similitud imagen-texto para descartar pares mal emparejados en pipelines de curaduria de datos, con menor huella de memoria en la rama de texto gracias al vocabulario reducido.
- Sistemas de recomendacion visual: generacion de embeddings de producto e imagen para recuperacion por similitud en ingles, con despliegue en infraestructura limitada.
- Prototipado de aplicaciones de vision-lenguaje en entornos con restricciones de VRAM: al reducir la matriz de embeddings de texto, el modelo puede caber en GPUs de consumo para inferencia por lotes pequenos.
- Investigacion sobre compresion de vocabularios: servir como punto de comparacion controlado frente al modelo base para medir el impacto del recorte de vocabulario en tareas downstream.
- Accesibilidad y descripcion de imagenes en ingles: uso de los embeddings para recuperar descripciones o etiquetas asociadas a imagenes en bases de datos preexistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de recuperacion, clasificacion zero-shot ni comparaciones con el modelo base tras el recorte de vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,8 GB en safetensors (pesos en precision original, probablemente fp32 o bf16); en bf16 se estiman aproximadamente 1,9 GB de pesos, mas activaciones y memoria del codificador visual a resolucion 378.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes a gran escala; RTX 4090 o RTX 3090 para lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para inferencia en bf16/fp16 con lotes pequenos; el codificador visual a 378 px es el principal consumidor de memoria.
- Opciones de despliegue: transformers (carga directa desde safetensors), open_clip si el tokenizador recortado es compatible, y frameworks de inferencia tipo TorchScript/ONNX. No se documentan variantes GGUF ni soporte en llama.cpp u Ollama (no aplica a un CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-8192-fineweb-2 | 944,5 M | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-huge-378 | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-H/14 (OpenAI) | aprox. 986 M | 77 tokens de texto | licencia MIT (pesos) | Hugging Face, open_clip |
| SigLIP SO400M | aprox. 878 M | 64 tokens de texto | licencia Apache 2.0 (variantes) | Hugging Face |

La comparativa con SigLIP y CLIP ViT-H/14 se ofrece como referencia de categoria (CLIP de gran escala); los datos de licencia y contexto de esas alternativas pueden variar segun la variante concreta. No se dispone de datos de rendimiento comparado para esta variante recortada.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens en ingles degrada o impide la representacion de textos con tokens fuera del vocabulario conservado; no es equivalente al modelo base para entradas multilingues o con vocabulario poco frecuente.
- No hay evidencia publicada de que el rendimiento en tareas downstream se mantenga tras el recorte; el autor solo garantiza equivalencia para textos totalmente cubiertos por el vocabulario.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin garantias hasta verificar la licencia del modelo base (facebook/metaclip-2-worldwide-huge-378).
- Riesgo de sesgos heredados del corpus de entrenamiento original de MetaCLIP 2 (datos web a escala), no evaluados en esta variante.
- Al ser un modelo contrastivo y no generativo, no produce texto libre; su uso se limita a embeddings, similitud y clasificacion zero-shot.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; conviene verificar la integridad de los pesos y del tokenizador antes de usarlo en produccion.
- No se documenta la longitud de contexto del codificador de texto ni el maximo de tokens por prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Repositorio MetaCLIP: https://github.com/facebookresearch/MetaCLIP
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
