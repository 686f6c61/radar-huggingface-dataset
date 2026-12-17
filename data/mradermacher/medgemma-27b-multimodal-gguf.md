# mradermacher/medgemma-27b-multimodal-GGUF

## Resumen

medgemma-27b-multimodal-GGUF es la version cuantizada en formato GGUF del modelo Columbidae/medgemma-27b-multimodal, un modelo multimodal de 27.009.346.304 parametros (unos 27.000 millones) orientado al ambito medico y con capacidad de procesar imagen y texto. La cuantizacion la publica mradermacher, un autor conocido por generar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles.

El modelo base se distribuye con la libreria transformers y un pipeline conversacional, lo que indica que esta pensado para dialogos multi-turno. La version GGUF incluye ficheros mmproj (proyeccion multimodal) en precision f16 y Q8_0, necesarios para que el modelo pueda procesar imagenes junto con el texto. La relevancia de esta ficha radica en que permite ejecutar un modelo medico multimodal de 27B en hardware de consumo mediante cuantizacion, algo imposible con los pesos completos.

No se dispone de informacion detallada sobre la arquitectura interna, el entrenamiento ni la licencia en la informacion proporcionada; la ficha refleja unicamente los datos disponibles en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.009.346.304 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con ficheros mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la informacion disponible. El nombre y la estructura del repositorio (presencia de ficheros mmproj) indican que se trata de un modelo multimodal capaz de procesar imagenes y texto, pero no se especifica si emplea un transformer estandar, un adaptador de vision concreto ni el mecanismo de fusion multimodal.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion realizada por mradermacher es de tipo estatico (static quants) y existe una version separada con cuantizaciones ponderadas/imatrix en mradermacher/medgemma-27b-multimodal-i1-GGUF.

## Capacidades

- Procesamiento multimodal: el modelo maneja entradas de imagen y texto, segun indican los ficheros mmproj incluidos en el repositorio.
- Generacion de texto y dialogo conversacional: el pipeline es conversacional y el modelo esta etiquetado como "conversational".
- Uso en ingles: el unico idioma declarado es en.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Capacidades medicas: el nombre "medgemma" indica un enfoque en dominios medicos, aunque no se detallan capacidades concretas en la informacion disponible.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes medicas en local: gracias a los ficheros mmproj y a las cuantizaciones Q4_K_M o Q5_K_M (16,6-19,4 GB), el modelo puede ejecutarse en una GPU de consumo de 24 GB para tareas de descripcion o interpretacion preliminar de imagenes medicas, sin enviar datos sensibles a la nube.
- Asistente conversacional clinico en entornos con requisitos de privacidad: el pipeline conversacional y el enfoque medico permiten desplegar un asistente multi-turno en infraestructura propia, manteniendo los datos de pacientes dentro de la organizacion.
- Prototipado de aplicaciones de salud digital: la disponibilidad de cuantizaciones desde Q2_K (10,6 GB) hasta Q8_0 (28,8 GB) permite ajustar el modelo al hardware disponible durante fases de desarrollo y pruebas.
- Investigacion en procesamiento multimodal medico: el modelo puede integrarse en pipelines de investigacion que combinen texto e imagen, usando llama.cpp o servidores compatibles con GGUF.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que facilita estudiar el compromiso entre calidad y memoria en un modelo multimodal de 27B.
- Despliegue en entornos con GPU limitada: las versiones Q3_K_S (12,3 GB) o IQ4_XS (15,0 GB) permiten ejecutar el modelo en GPUs de 16 GB, aunque con perdida de calidad respecto a Q6_K o Q8_0.
- Integracion en herramientas de escritorio: al ser GGUF, el modelo puede cargarse en aplicaciones basadas en llama.cpp, como interfaces de chat locales, para consultas medicas de caracter general en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: 10,6 GB
  - Q3_K_S: 12,3 GB
  - Q3_K_M: 13,5 GB
  - Q3_K_L: 14,6 GB
  - IQ4_XS: 15,0 GB
  - Q4_K_S: 15,8 GB
  - Q4_K_M: 16,6 GB
  - Q5_K_S: 18,9 GB
  - Q5_K_M: 19,4 GB
  - Q6_K: 22,3 GB
  - Q8_0: 28,8 GB
  - Ficheros mmproj adicionales: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (por ejemplo, RTX 4090), mientras que Q8_0 requiere alrededor de 32 GB o mas (por ejemplo, A100 40 GB o H100).
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones Q4 o Q5; en GPUs de 16 GB con cuantizaciones Q3 o IQ4_XS, asumiendo margen para el contexto y el proyector multimodal.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, servidores compatibles con llama.cpp). No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-27b-multimodal-GGUF | ~27B | no disponible | no disponible | GGUF | Cuantizacion de Columbidae/medgemma-27b-multimodal |
| Columbidae/medgemma-27b-multimodal | ~27B | no disponible | no disponible | transformers | Modelo base original |
| mradermacher/medgemma-27b-multimodal-i1-GGUF | ~27B | no disponible | no disponible | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo modelo base |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Columbidae/medgemma-27b-multimodal antes de usarlo en produccion.
- Solo ingles: el modelo declara unicamente el idioma en, por lo que no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Ambito medico: el nombre sugiere un modelo orientado a medicina; cualquier uso en contextos clinicos requiere validacion profesional y no debe sustituir el juicio de un especialista.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fiabilidad en la informacion disponible.
- Cuantizaciones de baja precision: las versiones Q2_K y Q3 pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q6_K/Q8_0 para mayor calidad.
- Contexto desconocido: al no disponerse de la longitud de contexto, no se puede planificar el uso en tareas que requieran ventanas largas.
- Sesgos: no se dispone de informacion sobre sesgos conocidos.
- Repositorio de gran tamano: 188,1 GB en total; conviene descargar solo la cuantizacion necesaria.
- Sin datos de benchmarks: no es posible verificar el rendimiento frente a alternativas sin evaluaciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-27b-multimodal-GGUF
- Modelo base: https://huggingface.co/Columbidae/medgemma-27b-multimodal
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/medgemma-27b-multimodal-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-27b-multimodal-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
