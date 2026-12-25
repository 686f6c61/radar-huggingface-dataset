# mradermacher/finerich_8B-i1-GGUF

## Resumen

finerich_8B-i1-GGUF es la version cuantizada en formato GGUF del modelo inclusionAI/finerich_8B, un modelo multimodal de 8.190.735.360 parametros orientado a comprension de documentos, reconocimiento optico de caracteres (OCR), visual grounding y respuesta a preguntas sobre imagenes (VQA). La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema Hugging Face por publicar versiones GGUF e imatrix de modelos abiertos para su uso con llama.cpp y derivados.

El modelo base fue entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, y etiquetado con la tarea de visual-question-answering en el Hub. La version que nos ocupa ofrece cuantizaciones de tipo i1 (imatrix) en un rango que va desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), lo que permite ejecutar el modelo en GPUs de consumo con distintos niveles de fidelidad.

Su relevancia practica reside en que permite desplegar un modelo de 8B con capacidades de vision en hardware modesto mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible). El repositorio acumula 4495 descargas desde su publicacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base de inclusionAI/finerich_8B; detalles de arquitectura no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como inclusionAI/finerich_8B, con 8190 millones de parametros y capacidades multimodales (vision y lenguaje). Las etiquetas del Hub indican que se trata de un modelo para document understanding, OCR, visual grounding y visual question answering. La model card del repositorio cuantizado no detalla la arquitectura interna (numero de capas, dimension de atencion, tipo de encoder visual ni si emplea attention lineal o decodificacion especulativa), por lo que esos datos se consideran no disponibles.

En cuanto al entrenamiento, la unica informacion tecnica disponible es la etiqueta `grpo`, que indica el uso de Group Relative Policy Optimization, un algoritmo de aprendizaje por refuerzo popularizado por DeepSeek y empleado habitualmente para mejorar capacidades de razonamiento y alineacion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico SFT o DPO previo. Tampoco se ha documentado el proceso de cuantizacion mas alla de que se trata de cuantizaciones i1 generadas con un fichero imatrix (matriz de importancia) para mejorar la calidad de los pesos cuantizados.

## Capacidades

- Comprension de documentos: extraccion e interpretacion de contenido en imagenes de documentos.
- OCR (reconocimiento optico de caracteres): lectura de texto presente en imagenes.
- Visual grounding: localizacion de elementos visuales referidos mediante lenguaje natural.
- Visual question answering: respuesta a preguntas formuladas sobre imagenes.
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatible con endpoints de la API de OpenAI (etiqueta `endpoints_compatible`) mediante servidores GGUF compatibles.
- Capacidad multimodal: soporta entrada de imagenes; para ello requiere el fichero mmproj, que segun la model card se encuentra en el repositorio estatico hermano mradermacher/finerich_8B-GGUF.
- Idiomas: solo ingles segun la model card del autor del cuantizado.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede procesar imagenes de documentos y responder preguntas o extraer campos, aprovechando sus capacidades de OCR y document understanding para automatizar la entrada de datos contable.
- Revision de documentos escaneados en pipelines de back-office: con cuantizaciones Q4_K_M (5,1 GB) puede ejecutarse en una sola GPU de consumo y procesar lotes de imagenes para clasificar y resumir documentos.
- Extraccion de informacion de formularios: mediante visual grounding y VQA, se pueden lanzar preguntas dirigidas sobre imagenes de formularios para obtener valores concretos de campos.
- Accesibilidad de imagenes: generacion de descripciones y respuestas a preguntas sobre imagenes para usuarios con discapacidad visual, desplegando el modelo localmente para no enviar imagenes a terceros.
- Asistente de consulta sobre capturas de pantalla: integrado en una herramienta de soporte interno, permite preguntar por el contenido de una captura (mensajes de error, tablas, graficos) sin salir del entorno local.
- Prototipado en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ3_S (3,9 GB) o Q4_K_S (4,9 GB) permiten pruebas locales con llama.cpp y comparar resultados antes de escalar a un despliegue mayor.
- Analisis de documentos en entornos aislados (air-gapped): el formato GGUF y su ejecucion en llama.cpp facilitan el despliegue en redes sin acceso a Internet, algo relevante para informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con IQ4_XS (4,7 GB) o Q4_K_S (4,9 GB) se necesitan aproximadamente 5-6 GB de VRAM; con Q6_K (6,8 GB) en torno a 7-8 GB. Las cuantizaciones IQ3_S (3,9 GB) o IQ3_M (4,0 GB) bajan de los 5 GB. Hay que anadir la memoria del fichero mmproj para el componente de vision (tamano no disponible en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mas margen de contexto; RTX 4090 (24 GB) y RTX 3090 (24 GB) permiten cuantizaciones altas como Q6_K sin problema.
- GPU de consumo: cabe en tarjetas de 6-8 GB de VRAM con cuantizaciones Q4_K_M o inferiores; tarjetas de 4 GB indicadas solo para cuantizaciones IQ2/IQ3 con calidad reducida.
- Opciones de despliegue: llama.cpp (con soporte multimodal mediante mmproj), Ollama y cualquier servidor GGUF compatible con la API de OpenAI. El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

Un detalle practico importante: la model card advierte de que los ficheros mmproj (necesarios para el componente de vision) estan en el repositorio estatico mradermacher/finerich_8B-GGUF, no en este repositorio i1. Quien quiera usar la capacidad multimodal debe descargarlos de alli.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de modelos comparables documentados por el autor. Como referencia estructural, el modelo puede compararse a otros modelos de vision-lenguaje de ~8B en formato GGUF (por ejemplo, la familia Qwen2.5-VL 7B o Gemma 3 4B/12B), pero no se han aportado cifras que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| finerich_8B-i1-GGUF | 8,19B | No disponible | No disponible | GGUF |
| Alternativas VLM ~8B | No disponible | No disponible | No disponible | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; con 8B de parametros y entrenamiento principalmente en ingles, es razonable esperar sesgos de los datos de entrenamiento, pero no se ha publicado analisis al respecto.
- Riesgo de alucinacion: presente en modelos de OCR/VQA, especialmente al extraer texto de imagenes de baja calidad o al responder preguntas sobre contenido no visible. No hay evaluaciones publicadas en la informacion proporcionada.
- Limitaciones de idioma: la model card declara solo ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia no aparece en la informacion disponible. Antes de un uso comercial es imprescindible consultar la licencia del modelo base inclusionAI/finerich_8B y la del propio repositorio cuantizado.
- Calidad de las cuantizaciones bajas: el autor advierte en la tabla que IQ1_S ("for the desperate"), IQ1_M ("mostly desperate"), Q2_K ( "very low quality") y similares degradan la calidad de forma significativa. Para produccion se recomienda Q4_K_M (5,1 GB) o superior; el autor lo marca como "fast, recommended".
- Contexto y vision: al ser un modelo multimodal, el useContexto real depende de la configuracion del servidor y del tamaño del componente visual; no hay datos disponibles.
- Repositorio pesado: el repo completo ocupa 96,4 GB, por lo que conviene descargar unicamente el fichero de cuantizacion deseado y el mmproj del repositorio estatico.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/finerich_8B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_8B
- Repositorio estatico (incluye mmproj y cuantizaciones estaticas): https://huggingface.co/mradermacher/finerich_8B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#finerich_8B-i1-GGUF
- Guia de uso de GGUF (TheBloke, referenciada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
