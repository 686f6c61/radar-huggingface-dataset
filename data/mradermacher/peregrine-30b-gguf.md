# mradermacher/Peregrine-30B-GGUF

## Resumen

Peregrine-30B-GGUF es la version cuantizada en formato GGUF del modelo Negix/Peregrine-30B, publicada por mradermacher. El modelo base esta orientado a tareas de programacion, salida estructurada y ciberseguridad (SOC), segun las etiquetas de la model card. Los pesos completos declarados en el Hub suman 27.854.794.240 parametros (cerca de 27,9 mil millones).

Esta publicacion no es un modelo nuevo entrenado desde cero: es un repositorio de cuantizaciones estaticas generadas a partir del modelo original, con el objetivo de facilitar su ejecucion en entornos con memoria limitada mediante llama.cpp y derivados. El repositorio ocupa 197,5 GB e incluye 11 cuantizaciones GGUF mas dos ficheros mmproj (para modalidad multimodal), con tamanos que van de 10,8 GB (Q2_K) a 29,7 GB (Q8_0).

Su relevancia ahora es practica: permite desplegar un modelo de ~28B con licencia Apache 2.0 en hardware de consumo o servidores modestos, eligiendo el equilibrio entre calidad y huella de memoria, aunque no se han publicado datos de benchmarks ni especificaciones de arquitectura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `muse_glimmer` en el repo; sin detalle de arquitectura en la model card) |
| Parametros totales | 27.854.794.240 (~27,9B), segun metadatos del Hub |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (`en`) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado estatico); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. Las etiquetas del repositorio indican `muse_glimmer`, `peregrine`, `verified-rsi`, `lora-merged`, `coding`, `structured-output` y `cybersoc`, lo que sugiere que el modelo base incorpora una fusion de adaptadores LoRA (lora-merged) y esta especializado en programacion, generacion con salida estructurada y dominio de ciberseguridad. No hay datos publicados sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones de mradermacher son estaticas (sin imatrix ponderada ni quantization_version 2 activa, segun las notas internas de la model card) y se generan a partir del modelo original mediante conversion HF a GGUF. Se proporcionan ficheros mmproj Q8_0 (2,2 GB) y f16 (3,9 GB) como suplemento multimodal, lo que indica que el modelo base admite entrada multimodal, aunque no se especifica el tipo concreto de modalidad.

## Capacidades

- Generacion de texto conversacional (etiquetas `conversational`).
- Programacion y generacion de codigo (etiqueta `coding`).
- Generacion con salida estructurada (etiqueta `structured-output`).
- Aplicaciones de ciberseguridad y operaciones SOC (etiqueta `cybersoc`).
- Capacidad multimodal (presencia de ficheros mmproj en el repositorio).
- Soporte de endpoints compatibles con la API de transformers/Hub (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringido a ingles segun metadatos.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en desarrollo de software: el modelo puede usarse como copiloto de programacion en entornos locales mediante llama.cpp u Ollama, generando codigo a partir de instrucciones en ingles.
- Generacion de salida estructurada: adecuado para pipelines que requieren JSON o esquemas concretos, gracias a la etiqueta `structured-output` y a la disponibilidad de cuantizaciones ligeras para prototipado rapido.
- Prototipado de analisis de seguridad: la etiqueta `cybersoc` sugiere utilidad en tareas de triaje y apoyo a analistas SOC, aunque sin datos publicados sobre calidad en este dominio.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) permiten ejecutar un modelo de ~28B en GPU de consumo con 24 GB de VRAM, algo inviable con pesos f16.
- Investigacion comparativa de cuantizaciones: el repositorio ofrece un abanico completo (de Q2_K a Q8_0) para medir el impacto de la cuantizacion en calidad y latencia.
- Procesamiento multimodal en local: los ficheros mmproj habilitan el uso de la componente multimodal del modelo base en entornos con llama.cpp, siempre que se disponga de la cuantizacion principal correspondiente.
- Entornos con restricciones de memoria: la cuantizacion Q2_K (10,8 GB) permite ejecutar el modelo en configuraciones muy ajustadas a costa de calidad, util para pruebas o entornos de baja prioridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto):
  - Q2_K: ~11 GB.
  - Q3_K_S: ~13 GB.
  - Q3_K_M: ~14 GB.
  - Q3_K_L: ~15 GB.
  - Q4_K_S: ~16 GB.
  - Q4_K_M: ~17 GB.
  - Q5_K_S: ~20 GB.
  - Q5_K_M: ~20 GB.
  - Q6_K: ~23 GB.
  - Q8_0: ~30 GB.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 32-48 GB (A6000, L40S, A100 40GB); para Q4_K_M, GPUs de 24 GB (RTX 4090, RTX 3090, L4 de 24 GB). Para Q2_K, GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q4_K_M en tarjetas de 12-24 GB de VRAM. Las cuantizaciones Q5 a Q8 requieren 20-30 GB y quedan fuera de la mayoria de consumer GPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp); tambien es posible usar los pesos originales en transformers/vLLM con el modelo base Negix/Peregrine-30B.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio completo ocupa 197,5 GB; descargar solo el fichero de cuantizacion elegido y el mmproj si se necesita soporte multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Peregrine-30B (GGUF, este repo) | ~27,9B | No disponible | Apache 2.0 | GGUF, transformers | Especializado en coding, structured-output, cybersoc; solo ingles |
| Negix/Peregrine-30B (base) | ~27,9B | No disponible | Apache 2.0 | transformers | Modelo original; las cuantizaciones derivan de el |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes para comparar con otros modelos de la misma categoria en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se ha entrenado solo en ingles, por lo que su uso en otros idiomas (incluido el castellano) sera limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones; como cualquier LLM de ~28B, existe riesgo de alucinacion, especialmente en tareas factuales o de ciberseguridad donde la precision es critica.
- Limitaciones de contexto: la longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento originales (no disponibles en esta ficha).
- Cuantizaciones de baja calidad: Q2_K y Q3 degradan notablemente la calidad; mradermacher recomienda Q4_K_S y Q4_K_M como equilibrio, y Q6_K/Q8_0 para calidad alta. Los quants estaticos sin imatrix ponderada pueden rendir peor que un IQ equivalente del mismo tamano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- No se han publicado resultados de benchmarks; no se recomienda su despliegue en produccion sin una evaluacion previa en el dominio de uso.
- El soporte multimodal depende de los ficheros mmproj, pero no se especifica el tipo de modalidad ni la calidad de la misma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Peregrine-30B-GGUF
- Modelo base: https://huggingface.co/Negix/Peregrine-30B
- Pagina de descargas del autor: https://hf.tst.eu/model#Peregrine-30B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
