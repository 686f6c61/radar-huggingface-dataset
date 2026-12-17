# mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF

## Resumen

`mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF` es una recopilacion de cuantizaciones GGUF generadas con metodo imatrix (i1) a partir del modelo `GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16`, una variante "uncensored" (abliterada) del modelo multimodal LFM3-VL de 2B de parametros. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de GGUF en el ecosistema de llama.cpp, y esta orientado a ejecucion en dispositivos de borde (edge) y equipos de consumo.

El modelo es de tipo vision-lenguaje (VL): acepta imagenes y texto como entrada y genera texto. Segun los metadatos del Hub, el checkpoint pesa 899.013 parametros en el campo de pesos completos, un dato que no es coherente con un modelo de 2B y que probablemente refleje un error de metadatos; el nombre del modelo indica 2B. La etiqueta `abliterix` sugiere que se ha aplicado una tecnica de abliteracion para eliminar los mecanismos de rechazo del modelo base.

Su relevancia practica es acotada pero concreta: permite desplegar un modelo multimodal pequeno en local con llama.cpp u Ollama, con cuantizaciones desde Q2 hasta Q6, y sin las restricciones de contenido del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3_vl`, familia LFM3 vision-lenguaje) |
| Parametros totales | 2B segun el nombre del modelo; los metadatos del Hub indican 899.013 en el campo de pesos completos, dato inconsistente |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base esta en BF16 |
| Modelo base | GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16 |
| Libreria | transformers |
| Etiquetas | lfm3_vl, abliterix, edge, bf16, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Las etiquetas indican que pertenece a la familia `lfm3_vl`, un modelo vision-lenguaje, y que el checkpoint base esta en BF16. La etiqueta `edge` sugiere que esta disenado para despliegue en dispositivos con recursos limitados.

El modelo base `GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16` es una variante "uncensored" del LFM3-VL-2B original, presumiblemente obtenida mediante abliteracion (eliminacion de direcciones de rechazo en los pesos), segun la etiqueta `abliterix`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica mas alla de la cuantizacion imatrix aplicada por mradermacher para preservar la calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto y comprension de imagenes (modelo vision-lenguaje).
- Razonamiento multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Capacidades conversacionales multi-turno (no cuantificadas en la documentacion).
- Soporte multilingue limitado a ingles y chino (en, zh).
- Variante "uncensored": el modelo base ha sido abliterado para reducir los rechazos ante contenido sensible.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que indica que puede servirse mediante infraestructura compatible con llama.cpp.

## Casos de uso

- **Asistente visual local en dispositivos de borde**: el modelo puede ejecutarse en un portatil o mini-PC con llama.cpp y una cuantizacion Q4_K_M, gestionando consultas sobre imagenes sin enviar datos a la nube.
- **Descripcion automatica de imagenes en pipelines de accesibilidad**: generar texto alternativo para imagenes en un CMS o aplicacion web, aprovechando el soporte de vision y el bajo coste de inferencia de un modelo de 2B.
- **Moderacion y analisis de contenido sin filtros predefinidos**: al ser una variante abliterada, puede utilizarse en tareas de clasificacion o analisis de contenido que los modelos alineados rechazan, como investigacion sobre discurso de odio o contenido sensible.
- **Prototipado rapido de aplicaciones multimodales**: usar la cuantizacion Q6_K o Q5_K_M para validar ideas de producto en local antes de invertir en modelos mayores.
- **Extraccion de informacion de capturas de pantalla y documentos**: preguntas y respuestas sobre imagenes de interfaces, tablas o formularios en un flujo de automatizacion local.
- **Generacion de texto en ingles y chino**: tareas de redaccion o traduccion acotadas a esos dos idiomas, con la advertencia de que no hay evaluacion publicada de calidad.
- **Investigacion sobre alineacion y abliteracion**: comparar el comportamiento del modelo abliterado frente al original para estudiar el efecto de la eliminacion de mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra evaluacion en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 2B en GGUF, las cuantizaciones Q4_K_M ocuparian del orden de 1,2-1,5 GB y las Q6_K en torno a 1,8-2 GB, pero estos valores no estan confirmados en la informacion disponible.
- **GPU recomendadas**: no disponibles. Por el tamano declarado (2B) y la etiqueta `edge`, el modelo deberia caber en GPU de consumo, pero no hay datos confirmados.
- **Compatibilidad con GPU de consumo**: previsiblemente si, dado el tamano de 2B y el formato GGUF, aunque no se proporcionan requisitos oficiales.
- **Opciones de despliegue**: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers. No se menciona vLLM ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles.
- **Nota sobre vision**: el autor indica que los ficheros mmproj (necesarios para la parte visual) estan en el repositorio estatico `mradermacher/LFM3-VL-2B-Uncensored-BF16-GGUF`, no en este repositorio imatrix.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-BF16-i1-GGUF (este) | 2B (segun nombre) | no disponible | en, zh | lfm1.0 | GGUF imatrix |
| GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16 (base) | 2B (segun nombre) | no disponible | en, zh | lfm1.0 | BF16 |
| LFM3-VL-2B original | 2B (segun nombre) | no disponible | no disponible | lfm1.0 (presumible) | no disponible |

No hay datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sesgos y contenido**: al tratarse de una variante "uncensored" obtenida por abliteracion, el modelo puede generar contenido que los modelos alineados rechazan. No hay evaluacion publicada de seguridad ni de sesgos.
- **Riesgo de alucinacion**: no hay datos de evaluacion; los modelos de 2B suelen presentar mayor tasa de alucinacion que modelos mayores, especialmente en tareas de razonamiento y vision compleja.
- **Idiomas**: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y no deberia asumirse.
- **Contexto**: la longitud de contexto no esta disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- **Licencia**: la licencia es `lfm1.0` (etiquetada como `other` en el Hub). Es necesario revisar el fichero LICENSE del modelo base para conocer las restricciones de uso comercial antes de desplegarlo en produccion.
- **Metadatos inconsistentes**: el campo de parametros del Hub (899.013) no coincide con el nombre del modelo (2B); conviene verificar el tamano real del checkpoint antes de planificar recursos.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion comunitaria.
- **Ficheros mmproj separados**: para usar la capacidad de vision es necesario descargar los ficheros mmproj del repositorio estatico, no de este repositorio imatrix.
- **Cuantizaciones de muy baja precision**: las variantes IQ1 e IQ2 pueden degradar notablemente la calidad; el propio autor recomienda las IQ frente a las no-IQ de tamano similar, pero no hay evaluaciones especificas para este modelo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#LFM3-VL-2B-Uncensored-BF16-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
