# mradermacher/CTRL-26B-A3B-All-i1-GGUF

## Resumen

CTRL-26B-A3B-All-i1-GGUF es la colección de cuantizaciones GGUF, generadas con imatrix, del modelo base expedient-ai/CTRL-26B-A3B-All. El trabajo de cuantización lo firma mradermacher, un autor conocido en el ecosistema por publicar versiones comprimidas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original es un transformer de tipo mezcla de expertos (MoE) con arquitectura "looped", orientado a contexto largo y con capacidades de visión segun las etiquetas del repositorio.

El interés de esta ficha radica en que permite ejecutar un modelo de 26.070 millones de parámetros totales en hardware de consumo gracias a la cuantización. El repositorio ofrece un abanico amplio de niveles de compresión, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que cubre desde GPUs de gama media con poca VRAM hasta estaciones de trabajo con 24 GB o más. La licencia Apache 2.0 del modelo base facilita su uso comercial.

La información pública disponible es limitada: la model card del cuantizador se centra en los aspectos prácticos de los ficheros GGUF y no detalla la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks del modelo original. Esta ficha recoge lo que se puede verificar y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con arquitectura "looped", transformer; el autor la etiqueta como MoE y looped |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere del orden de 3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una arquitectura descrita como "looped", lo que implica que algunos bloques se reutilizan en varias pasadas para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Las etiquetas del repositorio indican además soporte de visión y de contexto largo, así como el uso de nvfp4 en el modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La aportación de este repositorio es la cuantización: mradermacher ha generado las versiones i1 utilizando un fichero imatrix (incluido en el repositorio, de 0,2 GB) para ponderar la cuantización según la importancia de los pesos. Esto produce, según el autor, cuantizaciones de calidad superior a las estáticas de tamaño equivalente. Los ficheros mmproj necesarios para la parte de visión, si existen, se alojan en el repositorio estático hermano, no en este.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta "conversational" en el repositorio.
- Razonamiento y procesamiento de contexto largo, según la etiqueta long-context.
- Capacidades de visión, indicadas en la model card y en las etiquetas del repositorio; los ficheros mmproj se distribuyen en el repositorio estático.
- Arquitectura MoE con activación parcial de expertos, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamaño.
- No consta soporte explícito de tool calling ni de function calling en la información disponible.
- No consta soporte explícito de modo thinking ni de audio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere uso tras APIs compatibles con el formato estándar.

## Casos de uso

- Despliegue local en GPU de consumo: con las cuantizaciones IQ4_XS (14,5 GB) o Q4_K_M (17,6 GB) el modelo cabe en tarjetas de 16 a 24 GB de VRAM, lo que permite ejecutar un MoE de 26 mil millones de parámetros en un equipo personal para prototipado y experimentación.
- Procesamiento de documentos largos: la etiqueta long-context sugiere que el modelo puede manejar entradas extensas; se usaría para resumir informes, contratos o artículos técnicos en una sola pasada, siempre que se verifique la ventana real con pruebas.
- Análisis de imágenes en local: al ser un modelo con visión, puede emplearse para describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas, cargando el mmproj correspondiente desde el repositorio estático.
- Asistentes conversacionales autoalojados: su naturaleza conversacional y su licencia Apache 2.0 permiten integrarlo en un chatbot interno sin costes de licencia, con la cuantización Q4_K_S como compromiso entre tamaño y calidad.
- Investigación sobre arquitecturas MoE y looped: al ser un modelo abierto con pesos publicados, sirve para estudiar el comportamiento de mezclas de expertos y de bloques reutilizados en tareas controladas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye prácticamente toda la escala de IQ1 a Q6, lo que permite medir la degradación de perplejidad y calidad al bajar de bits, útil para calibrar políticas de despliegue.
- Entornos con VRAM muy limitada: las versiones IQ2_M (10,8 GB) o IQ3_S (12,7 GB) permiten ejecutar el modelo en GPUs de 12 GB, aceptando una pérdida de calidad que el autor advierte explícitamente en las notas de cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 10 GB en IQ1_S/IQ2_XXS, alrededor de 11-13 GB en IQ2_M a IQ3_S, 14,5-17,6 GB en IQ4_XS a Q4_K_M, y 18,7-23,6 GB en Q5_K_S a Q6_K. Hay que sumar la VRAM del contexto y, en su caso, del mmproj de visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q6_K; RTX 4080/4070 Ti Super (16 GB) para IQ4_XS o Q4_K_S; RTX 4060 Ti 16 GB o RTX 3060 12 GB para IQ3_S o IQ2_M; A100/H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q6_K en tarjetas de 24 GB; las versiones IQ2 e IQ3 caben en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para los GGUF; para el modelo base en safetensors, transformers con aceleración por GPU y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles. Al ser un MoE, el throughput por token debería ser inferior al de un modelo denso de 26B, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTRL-26B-A3B-All (este) | 26,07 mil millones (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Vision y long-context segun etiquetas |
| Modelos MoE abiertos de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion para una comparacion rigurosa |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas sin inventar datos. Se recomienda consultar el repositorio del modelo base para localizar posibles comparaciones publicadas por el autor original.

## Limitaciones y advertencias

- La model card del cuantizador no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay garantías sobre el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- El único idioma declarado es el inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) degradan la calidad de forma notable; el propio autor las describe como "for the desperate" o "very low quality".
- La parte de visión requiere descargar los ficheros mmproj desde el repositorio estático; este repositorio i1 no los incluye.
- Aunque la licencia es Apache 2.0, conviene revisar la model card del modelo base por si añade condiciones adicionales sobre los datos de entrenamiento.
- El repositorio ocupa 311,6 GB en total; la descarga selectiva de un único fichero es imprescindible para un uso práctico.
- No hay información sobre la longitud de contexto real ni sobre el soporte de tool calling, lo que limita su uso en pipelines de agentes sin una validación previa.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/CTRL-26B-A3B-All-i1-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Cuantizaciones estáticas (incluye mmproj de visión): https://huggingface.co/mradermacher/CTRL-26B-A3B-All-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#CTRL-26B-A3B-All-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
