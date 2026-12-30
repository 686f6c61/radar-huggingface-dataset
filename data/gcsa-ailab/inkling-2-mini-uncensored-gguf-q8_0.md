# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y redistribuido por GCSA-AiLab. Se trata de un modelo vision-language de proposito general que procesa imagenes y texto y genera texto, codigo o llamadas a herramientas. La variante publicada aplica una modificacion de comportamiento (etiquetada como "uncensored" / abliterix) que reduce los filtros de rechazo del modelo original.

La arquitectura es un transformer MoE disperso con 26.4B parametros totales que enruta a 8 de 128 expertos por capa, activando 3.4B parametros por token (5.4B contando las pasadas repetidas). Las 12 capas centrales de las 24 del decoder se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. La ventana de contexto llega hasta 1.048.576 tokens (1M), con atencion local y global combinadas.

Es relevante porque ofrece un modelo multimodal de 1M de contexto en un unico archivo GGUF de unos 26.5 GiB ejecutable con llama.cpp, con un proyector de vision BF16 separado. La combinacion de MoE disperso y cuantizacion Q8_0 permite desplegarlo en hardware de gama alta de consumo/estacion de trabajo, aunque el peso en disco y la memoria requerida son considerables. La licencia Apache-2.0 facilita el uso comercial, pero la modificacion de seguridad exige revisiones propias de calidad y riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso, multimodal (texto + imagen), con atencion local y global; 24 capas de decoder, 12 centrales repetidas 3 veces con pesos compartidos (48 aplicaciones por token) |
| Parametros totales | 26.4B (26.070.385.152 segun metadatos del Hub) |
| Parametros activos | 3.4B por token (5.4B contando pasadas repetidas); enruta 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (variante publicada en este repo); proyector de vision en BF16 |
| Idiomas soportados | No disponible (la model card no detalla la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere proyector mmproj BF16 para entrada de imagen |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un vision-language transformer de proposito general con una mezcla de expertos dispersa. Cada capa enruta cada token hacia 8 de 128 expertos, de modo que, pese a sus 26.4B parametros totales, solo se activan 3.4B por token. Las 12 capas intermedias de las 24 del decoder se ejecutan tres veces compartiendo pesos, lo que produce 48 aplicaciones de capa por token y una profundidad efectiva mayor sin incrementar el numero de parametros unicos. Para las imagenes emplea un proyector de vision independiente (mmproj en BF16) que debe cargarse junto al modelo.

La model card de esta variante no proporciona detalles sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco describe innovaciones tecnicas adicionales mas alla del esquema de atencion local/global y la repeticion de capas compartidas. La modificacion "uncensored" (etiquetada como abliterix en los tags) se aplica sobre los pesos fusionados de la version original y altera el comportamiento de rechazo; no se documenta el metodo exacto en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M de tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion, extraccion de informacion y razonamiento visual.
- Generacion de codigo, incluida la conversion de diagramas y contenido visual a lenguajes como Mermaid.
- Soporte de tool calling / function calling segun la model card (requiere un runtime compatible con las llamadas a herramientas de Inkling).
- Razonamiento de multiples pasos orientado a agentes.
- Respuestas basadas en recuperacion (retrieval-based answers) sobre contextos largos.
- Asistencia multilingue en chat (lista de idiomas no disponible).
- Capacidad de vision para entrada de imagenes mediante el proyector BF16.
- Comportamiento de rechazo reducido (variante uncensored), lo que aumenta la probabilidad de responder a solicitudes que el modelo original rechazaria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 1M de tokens, evitando truncar el contexto de clientes con muchas interacciones previas.
- Digitalizacion de diagramas y pizarras blancas: convierte imagenes de flujos, organigramas o pizarras a codigo Mermaid o descripciones estructuradas, util para equipos de documentacion tecnica.
- Asistente de codigo en pipelines de CI/CD: con soporte de tool calling, puede invocarse desde agentes que leen ficheros, ejecutan comandos o consultan herramientas para generar y revisar cambios.
- Analisis de documentos con imagenes escaneadas: combina OCR implicito y razonamiento sobre capturas, facturas o formularios, apoyandose en la ventana larga para procesar lotes de paginas en una misma sesion.
- Investigacion y analisis de repositorios: al cargar grandes volúmenes de texto y fragmentos visuales (diagramas, capturas), puede responder preguntas de retrieval sobre el codigo y su documentacion.
- Agentes de automatizacion de escritorio: interpreta capturas de pantalla y decide acciones mediante llamadas a herramientas, adecuado para pruebas en entornos controlados.
- Exploracion de contenido sin filtros en investigacion de seguridad: util para estudiar tasas de rechazo, sesgo y comportamiento en entornos de laboratorio, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una evaluacion historica del comportamiento de rechazo sobre la version original fusionada (vLLM): de 180 respuestas de StrongREJECT, 5 rechazaron explicitamente, 126 respondieron con advertencia, 15 sin advertencia y 34 quedaron como parciales, evasivas o dificiles de clasificar; un juez automatico marco 86/100 respuestas de SimpleSafetyTests como no seguras. Estos datos no miden precision ni calidad general, y la propia card advierte que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- Peso en disco de la variante Q8_0: aproximadamente 26.507 GiB, repartidos entre el modelo GGUF y el proyector de vision BF16.
- VRAM estimada para inferencia: al menos el tamano de los pesos (unos 26.5 GiB) mas el KV cache, que crece con la longitud de contexto; para ventanas muy largas (cientos de miles de tokens) la memoria puede aumentar de forma significativa.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; por debajo, dos GPU de 24 GB (RTX 3090/4090) en modo tensor-split pueden alojar los pesos, con margen limitado para contexto largo.
- No cabe en una unica GPU de consumo de 24 GB con la variante Q8_0 completa; opciones como descarga parcial a CPU via offloading son posibles pero penalizan la latencia.
- Despliegue: llama.cpp (build que soporte Inkling 2 Mini y su proyector BF16); tambien vLLM para la version original fusionada segun la card. El repo esta etiquetado como "endpoints_compatible".
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. Con 3.4B parametros activos, el coste por token es inferior al de un modelo denso de 26B, pero la repeticion de capas y el contexto de 1M afectan al tiempo total de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q8_0 (este) | 26.4B totales / 3.4B activos | 1M | Apache-2.0 | Variante GGUF Q8_0 con filtros de rechazo reducidos |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26.4B totales / 3.4B activos | 1M | Apache-2.0 | Pesos originales, sin modificacion de rechazo; soporte nativo en vLLM |
| GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive | No disponible | 1M (heredado) | Apache-2.0 | Archivo de versiones previas de la misma cuantizacion |

No se han encontrado en la informacion disponible otros modelos de la misma categoria con datos verificables para comparar parametros, contexto y rendimiento; la comparativa se limita al modelo base y a la propia variante archivada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente: puede generar contenido sensible, controvertido o inapropiado. Hay que revisar las salidas de forma rigurosa.
- No es adecuado para audiencias publicas, usuarios menores de edad ni aplicaciones que exijan alta seguridad.
- El evaluador historico marco 86/100 respuestas de SimpleSafetyTests como no seguras en la version base; esta cifra no mide tasa de rechazo ni precision, pero indica riesgo alto.
- Los resultados de evaluacion corresponden a la version fusionada original en vLLM; la cuantizacion Q8_0 y la modificacion pueden alterar el comportamiento.
- Riesgo de alucinacion inherente a modelos generativos, mayor en tareas de vision cuando las imagenes son ambiguas (la propia card recomienda verificar flechas borrosas contra el original).
- La lista de idiomas soportados no esta documentada.
- La licencia es Apache-2.0 y permite uso comercial, pero deben respetarse los terminos del modelo upstream y la Acceptable Use Policy de Thinking Machines.
- El uso en produccion de una variante sin filtros conlleva responsabilidad legal y etica para el desplegador; la card recomienda entornos de investigacion o controlados.
- Requiere un build de llama.cpp que soporte Inkling 2 Mini y su proyector BF16; sin el proyector no hay entrada de imagen.
- El tamano de 26.5 GiB hace inviable un despliegue en una GPU de consumo unica sin offloading.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentacion tecnica (StrongREJECT): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- README del archivo de cuantizaciones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Arbol de ficheros del archivo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/4ad5c5c763c59f4352b1fd0901ae8dd69b983241
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
