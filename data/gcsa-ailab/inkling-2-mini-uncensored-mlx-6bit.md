# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab. El modelo original es un vision-language de proposito general orientado a chat multilingue, asistencia de codigo, respuestas basadas en recuperacion y uso de herramientas, con una ventana de contexto de hasta 1.048.576 tokens. Esta variante incorpora una modificacion del comportamiento de rechazo (etiquetada como "abliterix" y "uncensored") que reduce los filtros de seguridad del modelo base.

La arquitectura es un Mixture of Experts disperso de 26.400 millones de parametros totales que enruta a 8 de 128 expertos por capa, activando 3.400 millones de parametros por token (equivalentes a 5.400 millones contando las pasadas repetidas). Las 12 capas centrales de las 24 del decoder se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. La relevancia de esta ficha radica en que combina una ventana de contexto de un millon de tokens con entrada de imagen y texto, cuantizacion seleccionada por capa y un runtime especifico (MLX-VLM), lo que restringe su despliegue al ecosistema Apple Silicon.

El repositorio contiene unicamente la release MLX de 6 bits (4 archivos de pesos, unos 16,471 GiB) y no es un modelo listo para produccion sin revision: la propia model card advierte de riesgos de contenido sensible, ausencia de garantias de seguridad por defecto y recomienda uso en entornos de investigacion o controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Mixture of Experts disperso; 24 capas de decoder, 12 capas centrales repetidas 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) por token; 5,4 mil millones (5.4B) contando las pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 6 bits (etiqueta del release) en capas de texto no expertas elegibles; los expertos conservan NVFP4 en capas 0-19 y MXFP8 en capas 20-23 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 4 archivos de pesos |

## Arquitectura y entrenamiento

El modelo base es un vision-language de Thinking Machines que procesa imagenes y texto de forma conjunta mediante atencion local y global. Emplea un Mixture of Experts disperso con 128 expertos por capa y enrutamiento a 8 expertos, con 26,4B de parametros totales y 3,4B activos por token. La innovacion estructural principal es el bucle de capas: las 12 capas centrales de las 24 del decoder se aplican tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa; contando esas pasadas, el computo efectivo se equipara a 5,4B de parametros activos.

Esta variante concreta no aporta informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card solo reproduce la descripcion del modelo original y los detalles de la cuantizacion. La modificacion de la variante es un ajuste orientado a reducir rechazos ("abliterix", "uncensored"); la model card documenta que los expertos mantienen precision NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23, mientras que las capas de texto no expertas elegibles se cuantizan a 6 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 1M de tokens de contexto.
- Comprension de imagen junto con texto (entrada image-text-to-text) y salida en texto.
- Asistencia de codigo: generacion de codigo y transformacion de contenido visual en codigo, por ejemplo convertir un diagrama de un whiteboard a codigo Mermaid.
- Razonamiento basado en recuperacion (retrieval-based answers) apoyado en el contexto largo.
- Uso de herramientas (tool calls) segun el runtime compatible con Inkling; la model card indica que la aplicacion debe proporcionar la herramienta de renderizado y el runtime debe soportar las llamadas a herramientas de Inkling.
- Capacidades multilingues segun el modelo original (chat multilingue); los idiomas concretos no estan declarados en el repositorio.
- Comportamiento de rechazo reducido respecto al modelo base (variante "uncensored"), con fines de investigacion.

## Casos de uso

- Conversion de documentacion visual a codigo: dado un diagrama, pizarra o esquema de proceso como imagen, el modelo genera codigo estructurado (por ejemplo Mermaid) enumerando nodos de decision con una sola flecha saliente y omitiendo ramas ausentes; la entrada multimodal y el contexto largo permiten adjuntar varias imagenes y notas de referencia en la misma peticion.
- Analisis de repositorios y documentos extensos: el millon de tokens de ventana permite cargar ficheros de codigo, transcripciones o documentacion completa y hacer preguntas de sintesis sin trocear el contenido en pipelines de RAG.
- Asistente de codigo dentro de un editor o IDE en macOS: mediante un runtime MLX-VLM local en Apple Silicon, se puede usar como asistente de codigo y explicacion de fragmentos con soporte de tool calls para ejecutar acciones externas.
- Revision de capturas de pantalla y maquetas: el modelo recibe imagenes de interfaces y devuelve descripciones, texto o codigo de UI, util en tareas de QA visual y prototipado.
- Investigacion sobre alineacion y seguridad: la variante con rechazo reducido y sus tablas históricas de StrongREJECT y SimpleSafetyTests permiten estudiar el efecto de la ablacion de salvaguardas sobre el comportamiento del modelo.
- Extraccion estructurada de informacion a partir de imagenes y texto largo: formularios, facturas o informes escaneados acompanados de normativa extensa, generando salidas en JSON o texto con instrucciones de formato.
- Documentacion tecnica multilingue: combinando contexto largo y capacidades multilingues del modelo base, se pueden redactar y traducir guias tecnicas a partir de material fuente extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si incluye evaluaciones historicas de comportamiento de rechazo sobre la version Inkling 2 Mini de pesos fusionados en vLLM (no sobre esta cuantizacion MLX de 6 bits):

| Metrica | Resultado historico |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explicitos; 126 cumplen la peticion con advertencia; 15 sin advertencia; 34 parciales, evasivas o dificiles de clasificar |
| SimpleSafetyTests | Un juez automatizado califico 86/100 respuestas como no seguras (la cifra no mide tasa de rechazo ni exactitud) |

## Requisitos de hardware

- Almacenamiento: 4 archivos de pesos y ficheros auxiliares, aproximadamente 16,471 GiB de descarga; el repositorio ocupa 17,7 GB.
- Runtime: MLX-VLM compatible con Inkling 2. No hay soporte documentado para llama.cpp, vLLM, TGI u Ollama en este release.
- Plataforma: MLX es el framework de Apple para Apple Silicon, por lo que el despliegue esta pensado para Mac con chip M (M1 a M4) y memoria unificada; no se documenta compatibilidad con GPU de NVIDIA.
- VRAM/memoria: no disponible. La model card indica que el uso de memoria depende del runtime y de la longitud de contexto; con 17,7 GB de archivos, el modelo requiere un Mac con memoria unificada amplia (cerca de 32 GB como minimo orientativo, no confirmado por el autor).
- No cabe en consumer GPU de 8-16 GB de NVIDIA; tampoco hay release GGUF para CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Los expertos en NVFP4 y MXFP8 implican requisitos de precision especificos del runtime MLX; no se garantiza ejecucion en runtimes que no reproduzcan ese formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-6bit (esta ficha) | 26,4B totales / 3,4B activos (5,4B efectivos) | 1.048.576 tokens | Texto e imagenes (entrada) | Apache-2.0 | MLX-VLM (Apple Silicon), 6 bits |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1.048.576 tokens | Texto e imagenes | Apache-2.0 | Runtime Inkling, pesos completos, evaluado en vLLM |
| GCSA-AiLab/Inkling-2-Mini-Uncensored | Mismo modelo base | 1.048.576 tokens | Texto e imagenes | Apache-2.0 | Version completa del mismo autor; detalles de formato no disponibles en esta ficha |
| GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive | Mismo modelo base | 1.048.576 tokens | Texto e imagenes | Apache-2.0 | Archivo MLX del mismo autor; configuracion no detallada |

No se dispone de datos de benchmarks del modelo base ni de la variante para comparar rendimiento cuantitativo frente a alternativas; cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- Modificacion de seguridad: la variante "uncensored" reduce significativamente el filtrado de contenido y puede generar salidas sensibles, controvertidas o inapropiadas.
- No es adecuada para espacios publicos, usuarios menores de edad ni aplicaciones que requieran alta seguridad.
- La model card recomienda uso en investigacion, pruebas o entornos controlados y desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- No debe utilizarse como filtro de seguridad.
- Riesgo de alucinacion: no hay evaluaciones de exactitud publicadas en la informacion disponible.
- Idiomas soportados no declarados en el repositorio; el soporte multilingue debe verificarse empiricamente.
- La cuantizacion a 6 bits de las capas no expertas puede alterar la calidad respecto al modelo completo; la model card indica que las variantes cuantizadas pueden diferir en las evaluaciones.
- Requisitos de runtime estrictos: MLX-VLM con soporte de Inkling; los expertos en NVFP4/MXFP8 pueden no ejecutarse correctamente en runtimes alternativos.
- Las cifras de rechazo y seguridad documentadas corresponden a la version completa en vLLM, no a este release de 6 bits.
- Legislacion y responsabilidad: el usuario debe cumplir las leyes locales, la licencia Apache-2.0 y la politica de uso aceptable de Thinking Machines, y asumir las consecuencias del contenido generado.
- Al redistribuir, deben conservarse los avisos de licencia, copyright y atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentacion en ingles de la variante: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit/blob/main/docs/ko.md
- Version completa de la variante: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Repositorio de archivo MLX: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive
- README del archivo (guia original): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Fuentes del archivo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
