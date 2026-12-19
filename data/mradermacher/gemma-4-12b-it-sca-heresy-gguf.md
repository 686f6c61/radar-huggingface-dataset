# mradermacher/gemma-4-12B-it-SCA-heresy-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-SCA-heresy-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `MuXodious/gemma-4-12B-it-SCA-heresy`, una variante "abliterated" o "decensored" derivada de Gemma 4 12B instruction-tuned. El autor de las cuantizaciones es mradermacher, que publica versiones estaticas (Q2_K a Q8_0, IQ4_XS y ficheros mmproj multimodales) pensadas para su uso en llama.cpp, Ollama y otros runtimes compatibles con GGUF.

El modelo base pesa 11.907.350.576 parametros (aproximadamente 11,9 mil millones) y esta etiquetado como modelo conversacional en ingles, con licencia Apache 2.0 en el repositorio de cuantizacion (aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google). La variante "heresy" aplica tecnicas de abliteration para reducir los rechazos del modelo original, lo que la hace relevante para quienes necesitan un asistente sin filtros de contenido, pero tambien incrementa los riesgos de uso en produccion.

La relevancia practica de este repositorio es que ofrece pesos GGUF listos para ejecutar en hardware de consumo, con opciones desde 4,9 GB (Q2_K) hasta 12,8 GB (Q8_0), lo que permite desplegar un modelo de ~12B en GPUs de 8-16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, transformer; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por el nombre y los metadatos se trata de una variante de Gemma 4 12B instruction-tuned, por lo que se asume una arquitectura transformer decoder-only, pero no se confirman numero de capas, dimensiones de atencion ni longitud de contexto.

El modelo base `MuXodious/gemma-4-12B-it-SCA-heresy` incorpora tecnicas de abliteration (etiquetas `heretic`, `uncensored`, `decensored`, `abliterated`), un proceso de edicion de pesos que reduce la direccion de rechazo en el espacio de activaciones para disminuir las negativas del modelo. No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO adicional. El repositorio de mradermacher solo contiene las cuantizaciones GGUF estaticas del modelo base, sin entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `conversational`).
- Razonamiento y respuesta a instrucciones heredadas del modelo base instruction-tuned.
- Capacidad multimodal: el repositorio incluye ficheros `mmproj-f16` y `mmproj-Q8_0` etiquetados como "multi-modal supplement", lo que indica soporte de entrada de imagen en el modelo base.
- Modo "uncensored"/"abliterated": el modelo reduce los rechazos ante solicitudes que el modelo original filtraria.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede ejecutarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (7,5 GB) para conversaciones generales en ingles donde se requiere menor tasa de rechazo que en el modelo original.
- Investigacion sobre seguridad y alineamiento: util como modelo de referencia para estudiar el efecto de la abliteration comparando respuestas frente a Gemma 4 12B original.
- Generacion de texto creativo sin restricciones: cuantizaciones Q6_K o Q8_0 (9,9-12,8 GB) permiten generar narrativa o guiones con menos bloqueos, en entornos de investigacion controlados.
- Prototipado multimodal en local: los ficheros mmproj permiten usar el modelo con entrada de imagen en runtimes GGUF compatibles (por ejemplo, llama.cpp con soporte multimodal), para tareas de descripcion de imagenes en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el trade-off calidad/tamano en un mismo modelo (Q2_K de 4,9 GB frente a Q8_0 de 12,8 GB).
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_S (7,1 GB) cabe en GPUs de 8 GB de VRAM y sirve como asistente de codigo o redaccion en ingles para uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,9 GB; Q3_K_M ~6,2 GB; IQ4_XS ~6,8 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Anadir 1-2 GB adicionales para contexto y overhead del runtime.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 12 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100/H100 solo si se necesita alto throughput concurrente.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con Q3_K_S/IQ4_XS, y de forma comoda en 12-16 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) se puede cargar con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-SCA-heresy-GGUF (este) | ~11,9B | no disponible | apache-2.0 (con license_link a Gemma 4) | GGUF | Variante abliterated, solo ingles, multimodal via mmproj |
| Gemma 4 12B it (original) | ~12B | no disponible | licencia de Gemma 4 de Google | safetensors, GGUF | Modelo oficial con filtros de seguridad; no disponible en la informacion proporcionada como comparativa directa |
| Otras variantes abliterated de ~12B | no disponible | no disponible | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que implica mayor riesgo de generar contenido danino, sesgado o inapropiado; no es apto para despliegues en produccion orientados al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Solo soporta ingles segun los metadatos (`language: en`); el rendimiento en castellano no esta garantizado.
- La licencia declarada en el repo es Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial del modelo base antes de desplegarlo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor recomienda Q4_K_S/Q4_K_M como equilibrio.
- El repositorio ocupa 83,7 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#gemma-4-12B-it-SCA-heresy-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
