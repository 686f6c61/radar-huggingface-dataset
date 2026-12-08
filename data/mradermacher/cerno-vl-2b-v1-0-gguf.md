# mradermacher/cerno-vl-2b-v1.0-GGUF

## Resumen

Cerno VL 2B v1.0 es un modelo de lenguaje y vision (vision-language) de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) desarrollado por apertixai. La version aqui descrita es una cuantizacion GGUF estatica publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo se presenta bajo los tags "cerno", "system-one", "typed-decisions" y "decision-index", lo que sugiere un enfoque en la generacion de decisiones tipadas y estructuradas en lugar de texto libre, aunque la model card del cuantizador no desarrolla estos conceptos.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal pequeno (2B) en entornos con recursos limitados, con cuantizaciones que van desde 1,1 GB (Q2_K) hasta 3,9 GB (f16), ademas de un proyector multimodal (mmproj) separado para el procesamiento de imagenes. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

No obstante, la informacion publicada es escasa: la model card del cuantizador se limita a listar los ficheros GGUF y no incluye detalles sobre arquitectura, datos de entrenamiento, contexto, benchmarks ni capacidades especificas mas alla de la naturaleza vision-language. Esta ficha refleja esa limitacion e indica explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language; arquitectura concreta no especificada) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj en f16 y Q8_0 |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base apertixai/cerno-vl-2b-v1.0. Los tags "vision-language" y la presencia de un fichero mmproj independiente confirman que se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, pero no se especifica el tipo de transformer, el mecanismo de atencion ni la forma de fusionar las modalidades.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los tags "system-one", "typed-decisions" y "decision-index" apuntan a un diseno orientado a producir decisiones estructuradas y tipadas, probablemente mediante un formato de salida controlado, pero la model card no documenta el mecanismo. Esta version es una cuantizacion estatica del modelo original, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Procesamiento de imagen y texto (vision-language): el modelo acepta entradas visuales mediante el proyector mmproj incluido en el repositorio.
- Generacion de decisiones tipadas: los tags "typed-decisions" y "decision-index" indican que el modelo esta disenado para emitir decisiones estructuradas en lugar de texto libre, aunque el formato exacto no esta documentado.
- Conversacion: el repositorio incluye la etiqueta "conversational", lo que sugiere soporte de dialogos multi-turno.
- Capacidades multilingues: limitadas al ingles segun los metadatos disponibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutamiento de imagenes en pipelines: dado que el modelo emite decisiones tipadas, puede emplearse para etiquetar o categorizar imagenes entrantes y devolver una decision estructurada que alimente un sistema posterior, con la ventaja de su reducido tamano (1,3-1,5 GB en Q4).
- Verificacion visual en entornos con recursos limitados: su cuantizacion Q4_K_S (1,3 GB) permite ejecutar comprobaciones de contenido visual en maquinas sin GPU dedicada o con GPUs de gama baja, integrándose en scripts de validacion automatizada.
- Asistente de escritorio offline: al caber en memoria de un portatil convencional, puede desplegarse con llama.cpp u Ollama para tareas de descripcion de imagenes y conversacion local sin conexion.
- Preprocesamiento multimodal en pipelines de datos: puede utilizarse como primer filtro para describir o clasificar grandes volumenes de imagenes antes de pasarlas a modelos mayores, reduciendo coste computacional.
- Prototipado rapido de aplicaciones vision-language: la licencia Apache 2.0 y el formato GGUF facilitan experimentar con un modelo multimodal sin coste de licencia ni infraestructura dedicada.
- Educacion e investigacion: su tamano manejable permite estudiar el comportamiento de modelos vision-language y el paradigma de decisiones tipadas en entornos academicos con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K) hasta 3,9 GB (f16); las cuantizaciones recomendadas Q4_K_M y Q4_K_S ocupan 1,4 GB y 1,3 GB respectivamente. El proyector multimodal anade 0,5 GB (Q8_0) o 0,8 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones bajas; para f16 se recomienda al menos 6 GB. No se requiere una A100 ni H100.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 e incluso en iGPUs con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta "endpoints_compatible".
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cerno VL 2B v1.0 (esta ficha) | 1,88 B | no disponible | Apache 2.0 | GGUF, safetensors | Vision-language, decisiones tipadas |
| Alternativas de 2B vision-language | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria. Se recomienda consultar la model card del modelo base (apertixai/cerno-vl-2b-v1.0) para obtener datos comparativos.

## Limitaciones y advertencias

- Informacion documental muy escasa: la model card del cuantizador no describe arquitectura, contexto, entrenamiento ni capacidades detalladas, lo que dificulta evaluar su idoneidad para produccion.
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B, la fiabilidad en tareas de razonamiento complejo es previsiblemente inferior a la de modelos mayores.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- Sesgos: no documentados.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base por si existieran condiciones adicionales no reflejadas en el cuantizador.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S (1,1 GB) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Proyector multimodal separado: es necesario descargar el fichero mmproj ademas del GGUF principal para el procesamiento de imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cerno-vl-2b-v1.0-GGUF
- Modelo base: https://huggingface.co/apertixai/cerno-vl-2b-v1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#cerno-vl-2b-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
