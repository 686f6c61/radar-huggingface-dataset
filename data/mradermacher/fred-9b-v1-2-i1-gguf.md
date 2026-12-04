# mradermacher/Fred-9B-v1.2-i1-GGUF

## Resumen

Fred-9B-v1.2-i1-GGUF es una colección de cuantizaciones GGUF del modelo base CrowdMind/Fred-9B-v1.2, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos. El modelo base cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y está etiquetado por el autor con el identificador de arquitectura `qwen3_5`, lo que lo sitúa en la familia de transformers tipo Qwen. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

El interés de esta publicación reside en que ofrece cuantizaciones con matriz de importancia (imatrix) en un rango muy amplio de precisiones, desde i1-Q2_K (4,0 GB) hasta i1-Q6_K (7,7 GB), lo que permite desplegar un modelo de 9B en hardware de consumo. El repositorio ocupa 81,3 GB en total, incluyendo todos los ficheros de cuantización y el fichero imatrix para generar cuantizaciones propias.

La model card indica además que se trata de un modelo de visión, con ficheros mmproj (si existen) alojados en el repositorio estático del mismo autor. No se proporcionan datos sobre el contexto máximo, la composición del dataset de entrenamiento ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia `qwen3_5` (según tags del autor) |
| Parámetros totales | 9.197.093.888 (9,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | inglés (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá del tag `qwen3_5`, que sugiere una variante de la familia Qwen 3.5. Con 9,2 mil millones de parámetros, se trata de un transformer denso (no se menciona mezcla de expertos). El repositorio cuantizado emplea el pipeline de `unsloth` y el formato `convert_type: hf`, con cuantizaciones generadas mediante `quantize_version: 2` y `output_tensor_quantised: 1`, es decir, cuantización de tensores de salida activada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del cuantizador es puramente operativa: describe los ficheros, tamaños y recomendaciones de uso de cada cuantización, sin entrar en detalles del entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo.
- Procesamiento de visión: la model card del cuantizador afirma explícitamente que es un modelo de visión, con ficheros mmproj en el repositorio estático.
- Compatibilidad con text-generation-inference (TGI): el tag correspondiente aparece en la metadata.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructuras de inferencia gestionadas.
- Idiomas: únicamente inglés según la model card; no se documentan capacidades multilingües adicionales.
- No se documentan explícitamente capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (5,9 GB) e i1-Q5_K_M (6,7 GB) permiten ejecutar un modelo de 9B en GPUs con 8-12 GB de VRAM, útil para prototipado local de asistentes conversacionales.
- Prototipado de asistentes conversacionales en inglés: el tag `conversational` y la licencia Apache 2.0 permiten integrar el modelo en productos comerciales de chat sin coste de licencia, usando la cuantización i1-Q4_K_S como equilibrio entre tamaño y calidad.
- Aplicaciones multimodales ligeras: al tratarse de un modelo de visión, puede emplearse para tareas de descripción de imágenes o respuesta a preguntas sobre imágenes, cargando el fichero mmproj junto con la cuantización principal en llama.cpp.
- Inferencia en servidores con TGI: el tag `text-generation-inference` permite desplegar el modelo en infraestructura de serving estándar para cargas de generación de texto a media escala.
- Generación de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite a otros usuarios generar sus propias cuantizaciones con matriz de importancia ajustada a su caso de uso.
- Evaluación comparativa de precisiones: la amplia gama de cuantizaciones (de Q2_K a Q6_K) facilita experimentos controlados sobre el impacto de la cuantización en la calidad de salida para un modelo de 9B.
- Fine-tuning posterior sobre la base: al ser Apache 2.0 y estar disponible el modelo base en safetensors, se puede ajustar el modelo original y luego cuantizar el resultado con el pipeline de mradermacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-Q2_K: ~4,0 GB
  - i1-Q3_K_M: ~4,8 GB
  - i1-Q4_K_M: ~5,9 GB
  - i1-Q5_K_M: ~6,7 GB
  - i1-Q6_K: ~7,7 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100/H100 para despliegues concurrentes o con contexto largo.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q2-Q3, y de forma holgada en GPUs de 12-16 GB con Q4-Q5.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference (para el modelo base en safetensors), y servidores compatibles con endpoints según el tag del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fred-9B-v1.2 (este) | 9,2 B | no disponible | Apache 2.0 | GGUF, safetensors | Visión, inglés, cuantizaciones imatrix |
| Qwen2.5-7B | 7,6 B | 32k (típico en la familia) | Apache 2.0 | safetensors, GGUF | Referencia de la familia; datos de contexto no verificados en esta ficha |
| Llama 3.1 8B | 8,0 B | 128k | Llama 3.1 Community License | safetensors, GGUF | Licencia con restricciones de uso comercial |

La comparación con Qwen2.5-7B y Llama 3.1 8B se ofrece como referencia de categoría (modelos densos de 7-9B), pero no se dispone de datos de benchmarks del modelo Fred-9B-v1.2 que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Contexto: no se especifica la longitud máxima de contexto, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Alucinación: no hay información sobre tasas de alucinación ni sobre fases de alineamiento (RLHF/DPO) del modelo base.
- Cuantizaciones de baja precisión: las variantes Q2_K e IQ1/IQ2 sufren degradación notable de calidad; el propio autor recomienda IQ3_XXS o superiores frente a Q2_K.
- Visión: los ficheros mmproj no están en este repositorio, sino en el estático; hay que descargarlos por separado para uso multimodal.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base CrowdMind/Fred-9B-v1.2 antes de producción.
- Datos de entrenamiento y benchmarks ausentes: no es posible evaluar sesgos, calidad en tareas específicas ni comparar objetivamente con alternativas sin pruebas propias.
- Repositorio de 81,3 GB: la descarga completa es costosa; conviene descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Fred-9B-v1.2-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Fred-9B-v1.2-GGUF
- Modelo base: https://huggingface.co/CrowdMind/Fred-9B-v1.2
- Página de descargas del autor: https://hf.tst.eu/model#Fred-9B-v1.2-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
