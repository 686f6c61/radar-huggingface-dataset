# mradermacher/atom-proton-1.0-i1-GGUF

## Resumen

`mradermacher/atom-proton-1.0-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `CrowtherLabs/atom-proton-1.2`, un modelo vision-language con capacidades de razonamiento desarrollado por CrowtherLabs. Las cuantizaciones han sido generadas por mradermacher utilizando el metodo imatrix (importance matrix), que produce versiones de menor precision con una perdida de calidad menor que las cuantizaciones estaticas tradicionales.

El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y esta orientado a tareas de vision-lenguaje y razonamiento en ingles. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para despliegues en produccion.

El repositorio ofrece un amplio abanico de cuantizaciones que van desde Q2_K (11,0 GB) hasta Q6_K (22,5 GB), permitiendo adaptar el modelo a diferentes presupuestos de memoria. El tamano total del repositorio es de 218,6 GB, ya que incluye todas las variantes. La relevancia actual radica en que permite ejecutar un modelo de 27B con capacidades multimodales en hardware de consumo mediante cuantizacion agresiva, manteniendo un rendimiento razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como vision-language y reasoning) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `CrowtherLabs/atom-proton-1.2` en la informacion proporcionada. Los metadatos indican que se trata de un modelo vision-language con capacidades de razonamiento, lo que sugiere una arquitectura multimodal que combina un codificador visual con un modelo de lenguaje. El numero de parametros (27,3B) es consistente con un transformer de gran tamano, aunque no se especifica si emplea tecnicas como MoE, atencion lineal o arquitecturas hibridas.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion imatrix realizado por mradermacher, que utiliza una matriz de importancia para preservar mejor los pesos criticos durante la cuantizacion. El modelo incluye un archivo imatrix (`atom-proton-1.0.imatrix.gguf`, 0,1 GB) que permite generar cuantizaciones personalizadas.

## Capacidades

- Generacion de texto en ingles con capacidades de razonamiento.
- Procesamiento de vision-lenguaje (el modelo esta etiquetado como vision-language; los archivos mmproj, si existen, se encuentran en el repositorio estatico `mradermacher/atom-proton-1.0-GGUF`).
- Razonamiento multi-paso (etiquetado como reasoning).
- Conversacion multi-turno (etiquetado como conversational).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar imagenes junto con texto para extraer informacion de facturas, formularios o capturas de pantalla, aprovechando su naturaleza vision-language. Es adecuado para automatizar la digitalizacion de documentos en entornos donde no se requiere multilingue.
- Asistente de razonamiento tecnico: gracias a sus capacidades de reasoning, puede emplearse para resolver problemas de logica, analizar configuraciones o diagnosticar errores en entornos de desarrollo, siempre que las consultas se realicen en ingles.
- Generacion de codigo asistida por contexto visual: al combinar vision y generacion de texto, puede describir o transcribir diagramas de arquitectura, capturas de interfaces o esquemas de bases de datos para generar documentacion tecnica o codigo asociado.
- Chatbot de atencion al cliente en ingles: su naturaleza conversacional y su ventana de contexto (no disponible) permiten gestionar conversaciones multi-turno, aunque la ausencia de datos sobre longitud de contexto limita la planificacion de escenarios con historiales muy largos.
- Prototipado de aplicaciones multimodales en local: las cuantizaciones Q4_K_M (16,9 GB) o Q4_K_S (15,9 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24 GB, facilitando el desarrollo de prototipos sin depender de APIs externas.
- Investigacion en razonamiento multimodal: el modelo puede utilizarse como base para experimentos academicos sobre razonamiento visual, comparando el efecto de distintas cuantizaciones (Q2_K frente a Q6_K) en tareas de razonamiento.
- Evaluacion de cuantizaciones: el repositorio incluye 14 variantes de cuantizacion, lo que permite estudiar el impacto de la precision en el rendimiento de un modelo de 27B con capacidades multimodales, un caso de uso relevante para ingenieros de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (11,0 GB): aproximadamente 12-14 GB de VRAM con overhead de contexto.
  - Q3_K_M (13,6 GB): aproximadamente 15-17 GB de VRAM.
  - Q4_K_S (15,9 GB): aproximadamente 17-19 GB de VRAM.
  - Q4_K_M (16,9 GB): aproximadamente 18-20 GB de VRAM.
  - Q5_K_M (19,6 GB): aproximadamente 21-23 GB de VRAM.
  - Q6_K (22,5 GB): aproximadamente 24-26 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar hasta Q5_K_M con contexto moderado; RTX 3090 (24 GB) similar. Las cuantizaciones Q4_K_S y Q4_K_M caben comodamente en GPUs de 24 GB.
  - Profesional: A100 (40/80 GB), H100 (80 GB) permiten ejecutar Q6_K con contexto amplio y mayor throughput.
  - GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB): pueden ejecutar Q2_K o Q3_K_S con contexto limitado.
- Cabe en consumer GPU: si, en GPUs de 24 GB (RTX 3090, RTX 4090) con cuantizaciones Q4_K_M o inferiores. En GPUs de 16 GB solo con cuantizaciones Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| atom-proton-1.0-i1-GGUF (este) | 27,3B | no disponible | apache-2.0 | GGUF (imatrix) | Vision-language, reasoning, solo ingles |
| Modelos comparables de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

No se identifican en la informacion proporcionada alternativas concretas de la misma categoria (vision-language de ~27B) con datos verificables. Se recomienda consultar el repositorio del modelo base `CrowtherLabs/atom-proton-1.2` para obtener informacion comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al estar entrenado principalmente en ingles, puede presentar sesgos culturales anglosajones.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 27B; las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden incrementar la tasa de errores y alucinaciones respecto a las versiones de mayor precision.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos. No se especifica la longitud de contexto, lo que impide planificar escenarios con documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion:
  - Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad significativamente; para produccion se recomienda Q4_K_M o superior.
  - El archivo mmproj (proyeccion multimodal) no esta en este repositorio, sino en el repositorio estatico `mradermacher/atom-proton-1.0-GGUF`; sin el, las capacidades de vision pueden no funcionar correctamente.
  - El modelo base es `CrowtherLabs/atom-proton-1.2`, pero el repositorio se denomina `atom-proton-1.0-i1-GGUF`; verificar la correspondencia de versiones antes de desplegar.
  - No se dispone de datos sobre el rendimiento real del modelo en tareas de razonamiento o vision, por lo que se recomienda realizar evaluaciones propias antes de usarlo en produccion.
  - El tamano del repositorio (218,6 GB) implica que descargar todas las variantes no es practico; seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/atom-proton-1.0-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/atom-proton-1.0-GGUF
- Modelo base: https://huggingface.co/CrowtherLabs/atom-proton-1.2
- Pagina de resumen del modelo: https://hf.tst.eu/model#atom-proton-1.0-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
