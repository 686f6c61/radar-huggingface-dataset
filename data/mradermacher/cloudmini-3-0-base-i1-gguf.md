# mradermacher/cloudmini-3.0-base-i1-GGUF

## Resumen

cloudmini-3.0-base-i1-GGUF es una cuantizacion en formato GGUF del modelo cloudmini-3.0-base, publicada por el usuario mradermacher. El modelo original, alojado en el repositorio waddie/cloudmini-3.0-base, es un transformer de aproximadamente 7.460 millones de parametros (7,46 B) que, segun los metadatos disponibles, incorpora capacidades de vision. Esta version concreta emplea cuantizacion con imatrix (etiqueta i1) para reducir el peso de los pesos manteniendo la calidad relativa, y se distribuye en multiples niveles de compresion (de Q2_K a Q4_K_M en este repositorio, con cuantizaciones estaticas adicionales en un repositorio hermano).

La relevancia de esta publicacion radica en su caracter practico: permite ejecutar un modelo de tamano medio en hardware de consumo mediante llama.cpp y derivados, con ficheros que van desde 4,1 GB (IQ3_XXS) hasta 5,4 GB (Q4_K_M). Ademas, el modelo se presenta con etiquetas de "heretic", "uncensored", "decensored" y "abliterated", lo que indica que ha sido modificado para eliminar los mecanismos de rechazo de contenido, un aspecto que condiciona fuertemente su uso responsable y su idoneidad en produccion.

La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia de Gemma 4 de Google, lo que introduce una ambiguedad relevante sobre las condiciones reales de uso comercial. El idioma declarado es unicamente el ingles. El repositorio tiene 33,5 GB de tamano total y, en el momento de la consulta, no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); el modelo base incorpora vision segun la model card |
| Parametros totales | 7.463.013.674 (7,46 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ3_XXS, i1-Q2_K, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M (con imatrix); cuantizaciones estaticas adicionales en repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google en la model card) |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base cloudmini-3.0-base en la informacion proporcionada. Los metadatos indican que se trata de un transformer de 7,46 B de parametros con capacidad de vision (la model card menciona explicitamente que es un "vision model" y que los ficheros mmproj, si existen, residen en el repositorio estatico). No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card lista los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, que son tipicos en procesos de abliteracion o "decensoring": el primero aporta ejemplos de comportamientos considerados daninos y el segundo de respuestas inofensivas, empleados habitualmente para identificar y neutralizar direcciones de rechazo en el espacio de activaciones. Las etiquetas "heretic", "uncensored", "decensored" y "abliterated" confirman que el modelo ha sido sometido a este tipo de intervencion. No se indica el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. La cuantizacion i1 emplea un fichero imatrix generado a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision frente a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Capacidades de vision heredadas del modelo base (procesamiento de imagenes mediante ficheros mmproj, disponibles en el repositorio estatico).
- Comportamiento sin filtros de rechazo (uncensored/abliterated), lo que implica que responde a peticiones que un modelo alineado rechazaria.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido (thinking).
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del modelo base original, util para analizar que direcciones de activacion codifican el rechazo.
- Despliegue local en hardware de consumo: con cuantizaciones de 4-5 GB, puede ejecutarse en GPUs de gama media (8-12 GB de VRAM) mediante llama.cpp u Ollama, lo que facilita prototipado sin infraestructura cloud.
- Generacion de texto creativo sin restricciones: para proyectos de ficcion o guiones donde se requiere explorar tematicas sensibles sin los filtros habituales, siempre con supervision humana.
- Procesamiento de imagenes en local: al heredar vision del modelo base, puede emplearse para tareas de descripcion o analisis de imagenes en entornos con requisitos de privacidad, usando los ficheros mmproj del repositorio estatico.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece multiples niveles de compresion con imatrix, lo que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de salida en un modelo de 7,46 B.
- Fine-tuning posterior sobre dominio especifico: al ser un modelo de tamano contenido y licencia Apache 2.0 (con la salvedad de Gemma), puede servir como base para ajuste en tareas concretas en ingles.
- Docencia y demostraciones de tecnicas de cuantizacion: util para explicar el flujo imatrix y la seleccion de cuantizaciones IQ frente a K-quants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB para las cuantizaciones Q2_K a Q4_K_M (ficheros de 4,1 a 5,4 GB), mas overhead de contexto y, en su caso, del proyector de vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, y en el ambito profesional A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPUs de consumo: si, en tarjetas con 6-8 GB o mas de VRAM para las cuantizaciones mas pequenas; las de 12 GB o mas permiten contexto amplio y vision.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints (la etiqueta endpoints_compatible sugiere integracion con APIs tipo OpenAI). vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base-i1-GGUF | 7,46 B | no disponible | apache-2.0 (ambiguo con Gemma 4) | GGUF | Vision, abliterated, solo ingles |
| Mistral 7B Instruct (GGUF) | 7,24 B | 32 K | Apache 2.0 | GGUF, safetensors | Referencia de 7 B ampliamente cuantizada |
| Llama 3.1 8B Instruct (GGUF) | 8,03 B | 128 K | Llama 3.1 Community | GGUF, safetensors | Mayor contexto, multilingue |
| Qwen2.5 7B Instruct (GGUF) | 7,62 B | 128 K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo |

No se dispone de datos de rendimiento comparativo para el modelo evaluado, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no incorpora mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion: al haberse modificado los mecanismos de alineacion, la calibracion de la confianza y la veracidad puede verse afectada; no hay benchmarks que lo cuantifiquen.
- Solo ingles: no se declaran capacidades multilingues, por lo que su uso en castellano u otros idiomas producira resultados de calidad inferior.
- Ambiguedad de licencia: aunque se declara apache-2.0, la model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones adicionales de uso comercial. Conviene verificar la licencia del modelo base antes de un uso en produccion.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que requieran ventanas largas sin verificacion empirica.
- Sin descargas ni validacion comunitaria: el repositorio no registra interacciones, lo que reduce la confianza en la calidad de las cuantizaciones y en la reproducibilidad.
- Los ficheros mmproj para vision residen en el repositorio estatico, no en este; es necesario descargarlos por separado para usar las capacidades multimodales.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que sugiere posible inconsistencia en la informacion del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/cloudmini-3.0-base-i1-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/cloudmini-3.0-base-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#cloudmini-3.0-base-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Gemma 4 (referenciada): https://ai.google.dev/gemma/docs/gemma_4_license
