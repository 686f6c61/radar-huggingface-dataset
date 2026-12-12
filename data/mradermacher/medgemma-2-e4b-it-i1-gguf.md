# mradermacher/medgemma-2-E4B-it-i1-GGUF

## Resumen

medgemma-2-E4B-it-i1-GGUF es una cuantizacion en formato GGUF del modelo medico google/medgemma-2-E4B-it, publicada por el usuario mradermacher. El modelo original es un modelo multimodal de Google orientado al dominio sanitario, con aproximadamente 7.518 millones de parametros totales en safetensors y capacidades de vision (la model card indica explicitamente que se trata de un modelo de vision y remite los ficheros mmproj al repositorio estatico). Esta version concreta no es un modelo nuevo, sino un empaquetado para inferencia local eficiente.

La aportacion de esta ficha es el conjunto de cuantizaciones con imatrix (etiqueta i1), que permiten ejecutar el modelo en hardware de consumo con tamanos que van desde 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K. Esto rebaja drasticamente los requisitos de VRAM frente a los pesos originales en safetensors, a costa de perdida de calidad en las cuantizaciones mas agresivas.

Es relevante porque acerca un modelo medico multimodal a entornos con GPU consumer y a despliegues tipo llama.cpp/Ollama, algo poco habitual en el ambito sanitario. La licencia, sin embargo, es la Health AI Developer Foundations de Google, con condiciones especificas que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con capacidad de vision; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | health-ai-developer-foundations (termines en developers.google.com) |
| Formato de pesos | GGUF (cuantizaciones i1); los mmproj estan en el repositorio estatico |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card del repositorio cuantizado no describe el tipo de transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico confirmado es que el modelo base es google/medgemma-2-E4B-it y que se trata de un modelo de vision, por lo que incorpora un codificador visual y ficheros mmproj para su uso en llama.cpp.

La innovacion tecnica de esta version es el proceso de cuantizacion con imatrix (importance matrix), que genera pesos de cuantizacion ponderados para reducir la perdida de calidad respecto a las cuantizaciones estaticas. La model card incluye ademas un enlace a cuantizaciones estaticas alternativas en el repositorio medgemma-2-E4B-it-GGUF.

## Capacidades

- Generacion de texto conversacional en el dominio medico (etiqueta conversational en el repositorio).
- Procesamiento de imagenes: es un modelo de vision, con ficheros mmproj para el pipeline multimodal.
- Razonamiento y respuesta a preguntas de caracter clinico, segun la orientacion del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de documentacion clinica: el modelo puede redactar resumenes de notas medicas y estructurar informacion de historiales, aprovechando su especializacion sanitaria y su capacidad de procesar texto e imagenes en una misma conversacion.
- Triaje de imagenes medicas en entornos de investigacion: al ser un modelo de vision, permite describir y clasificar imagenes (radiografias, fotografias dermatologicas) como apoyo a la revision humana, nunca como sustituto del diagnostico.
- Formacion y simulacion clinica: generar casos de estudio y preguntas de evaluacion para estudiantes de medicina, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Procesamiento por lotes en local con llama.cpp: las cuantizaciones i1-Q4_K_M (5,4 GB) permiten ejecutar el modelo en una GPU consumer de 8 GB o en CPU con RAM suficiente, util para prototipos y pruebas de concepto.
- Investigacion en NLP clinico: servir como linea base cuantizada para experimentos de evaluacion en dominios sanitarios, comparando cuantizaciones IQ frente a K-quants con el mismo modelo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio, evita la transferencia de datos de pacientes a servicios en la nube, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Integracion en aplicaciones de escritorio: mediante Ollama o llama.cpp, el modelo puede incorporarse a herramientas de escritorio para consultas medicas de referencia con contexto local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: 3,4 GB (i1-IQ1_S) hasta 6,3 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 5,4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para las cuantizaciones altas; A100/H100 no son necesarias para este tamano, pero pueden usarse para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas de VRAM para las cuantizaciones de 4 bits; las de 1-2 bits caben en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF (transformers para los pesos originales). Los ficheros mmproj necesarios para vision estan en el repositorio estatico medgemma-2-E4B-it-GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-i1-GGUF (este) | 7.518 M | no disponible | health-ai-developer-foundations | GGUF i1 | Cuantizacion con imatrix, vision, ingles |
| medgemma-2-E4B-it-GGUF (estatico) | 7.518 M | no disponible | health-ai-developer-foundations | GGUF estatico | Misma base, cuantizaciones sin imatrix, incluye mmproj |
| google/medgemma-2-E4B-it (original) | 7.518 M | no disponible | health-ai-developer-foundations | safetensors | Pesos completos, mayor requisito de VRAM |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe usarse como sustituto del criterio clinico ni para diagnostico autonomo; requiere supervision profesional.
- Riesgo de alucinacion: como cualquier LLM, puede generar informacion clinica incorrecta con apariencia de verosimilitud.
- Idiomas: la model card solo declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia restrictiva: la Health AI Developer Foundations de Google impone condiciones especificas de uso; es imprescindible revisar los terminos antes de cualquier uso comercial o sanitario.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; hay que descargarlos aparte para usar la capacidad multimodal.
- Contexto: no se ha publicado la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Fecha de creacion del repositorio: 2026-12-09, con actualizacion el mismo dia; no hay historial de mantenimiento posterior en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-2-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/medgemma-2-E4B-it-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-2-E4B-it-i1-GGUF
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
