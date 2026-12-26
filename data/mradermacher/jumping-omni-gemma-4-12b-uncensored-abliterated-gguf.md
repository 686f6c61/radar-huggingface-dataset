# mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF

## Resumen

Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF es la version cuantizada en formato GGUF, publicada por mradermacher, del modelo Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated de master-is-six. Se trata de un modelo de lenguaje multimodal (VLM) de aproximadamente 11.900 millones de parametros derivado de la familia Gemma 4, al que se han aplicado tecnicas de "abliteration" y "uncensoring" para reducir los mecanismos de rechazo y los sesgos de seguridad del modelo original.

La ficha actual corresponde exclusivamente a la redistribucion en GGUF, con 12 variantes de cuantizacion (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB) mas dos ficheros mmproj para el componente multimodal. El modelo base conserva la licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints.

Su relevancia practica radica en que permite ejecutar un VLM de casi 12B en hardware de consumo mediante llama.cpp y derivados, a costa de asumir los riesgos propios de un modelo con los filtros de seguridad eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Gemma 4; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base es un VLM de la familia Gemma 4 de aproximadamente 12B de parametros, segun los metadatos del Hub (11.907.350.576 parametros). La model card del repositorio GGUF no documenta la arquitectura interna, la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion. Tampoco se detalla que metodo concreto de abliteration se aplico ni cuantas capas o direcciones se modificaron.

Lo unico documentado es que se trata de una variante "uncensored" y "abliterated", es decir, con los comportamientos de rechazo atenuados o eliminados mediante intervencion sobre los pesos, y que el componente multimodal se distribuye como ficheros mmproj independientes (uno en f16 y otro en Q8_0). La cuantizacion la ha realizado mradermacher con su pipeline de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1), y la model card indica que no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, con el modelo etiquetado como "conversational".
- Procesamiento multimodal (imagen y texto) gracias a los ficheros mmproj incluidos en el repositorio.
- Comportamiento sin filtros de seguridad: el proceso de abliteration elimina o reduce los rechazos ante peticiones que el modelo original declinaria.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Idiomas adicionales al ingles: no disponible.

## Casos de uso

- Despliegue local de un VLM en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (7,1 GB) y Q4_K_M (7,5 GB) permiten ejecutar el modelo completo con llama.cpp u Ollama en tarjetas de 8-12 GB de VRAM.
- Analisis y descripcion de imagenes en entornos aislados sin conexion: el modelo puede recibir imagenes junto con instrucciones de texto y generar descripciones o extracciones, util en flujos internos donde no se puede enviar informacion a APIs externas.
- Investigacion sobre seguridad y alineacion: al ser un modelo explicitamente abliterated, resulta util como sujeto de estudio para medir el impacto de la eliminacion de los mecanismos de rechazo en el comportamiento y la calidad del modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion con distintos tamaños, lo que permite medir la degradacion de calidad frente al modelo base en tareas concretas (perplejidad, generacion de codigo, descripcion de imagenes).
- Prototipado de asistentes conversacionales en ingles con componente visual: un desarrollador puede integrar el modelo mediante el endpoint compatible de llama.cpp y validar la experiencia de usuario antes de invertir en modelos mayores.
- Generacion de contenido sin restricciones de rechazo en contextos editoriales o creativos donde los filtros estandar bloquean material legitimo (ficcion, escenarios de conflicto, temas sensibles), asumiendo la supervision humana necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead del runtime): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,8 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_S ~8,4 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Añadir 0,2-0,3 GB si se usa el componente multimodal (mmproj).
- GPU recomendadas: no se especifican en la model card; por tamaño de pesos, las cuantizaciones Q4-Q5 encajan en tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) y Q8_0 requiere 16 GB o mas (RTX 4080/4090) o descarga parcial a CPU. El modelo puede ejecutarse en CPU via GGUF, aunque el rendimiento dependera del hardware.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB para cuantizaciones Q3-Q4; el repositorio no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, servidores basados en GGUF compatibles con endpoints, Ollama (siendo GGUF el formato nativo de estos runtimes); vLLM y TGI no tienen soporte de GGUF documentado en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (GGUF) | 11,9B | no disponible | si | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Modelo base Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (master-is-six) | 11,9B (aproximado, no confirmado) | no disponible | si | no disponible | Hugging Face |
| Alternativas de la familia Gemma 4 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Filtros de seguridad eliminados: el modelo ha sido abliterated y uncensored, por lo que puede generar contenido que los modelos alineados rechazan. No es apto para produccion orientada al publico sin moderacion adicional.
- Idioma: unicamente ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_S pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas.
- Riesgo de alucinacion: inherente a los modelos de 12B y potencialmente agravado por la intervencion sobre los pesos, sin datos de evaluacion disponibles.
- Licencia: apache-2.0 en el repositorio GGUF, pero la licencia y condiciones del modelo base deben verificarse en su propia model card, que no se ha proporcionado.
- Procedencia limitada: el modelo base no ofrece documentacion tecnica detallada (entrenamiento, datos, evaluaciones), lo que dificulta auditar su comportamiento.
- Repositorio recien creado (25 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.
- El modelo no debe usarse para toma de decisiones medicas, legales o de seguridad sin revision humana, especialmente dado que sus mecanismos de rechazo han sido reducidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (enlace de referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
