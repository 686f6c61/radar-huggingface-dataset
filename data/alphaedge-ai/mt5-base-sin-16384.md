# alphaedge-ai/mt5-base-sin-16384

## Resumen

`alphaedge-ai/mt5-base-sin-16384` es una version podada (trimmed) de `google/mt5-base`, el transformer encoder-decoder multilingue de Google presentado en el paper mT5 (Xue et al., 2021). El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 16.384, seleccionando los tokens mas frecuentes en cingales (sinhala, codigo `si`), lo que disminuye el numero de parametros de 582.401.280 a 223.395.072, una reduccion del 61,64 %.

El modelo conserva la arquitectura y los pesos del mT5-base original salvo por el recorte del embedding y de la matriz de proyeccion de salida, por lo que mantiene las capacidades de generacion texto-a-texto y de relleno de mascaras (fill-mask) del modelo base. Su interes practico es el despliegue en entornos con memoria limitada para tareas en cingales: el repositorio ocupa 0,9 GB y la inferencia requiere bastante menos VRAM que el mT5-base completo, a costa de perder cobertura en el resto de idiomas.

Se trata de un modelo de nicho con muy poca traccion en el Hub (10 descargas, 0 likes en el momento de la consulta) y con una model card breve que no documenta evaluaciones de calidad tras el podado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5), variante base |
| Parametros totales | 223.395.072 (frente a 582.401.280 del mT5-base original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indica cuantizacion oficial) |
| Idiomas soportados | Cingales (`si`); el resto de idiomas del mT5 original quedan degradados por el recorte de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del vocabulario | 16.384 tokens (250.112 en el original; reduccion del 93,45 %) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | google/mt5-base |
| Pipeline | fill-mask / text2text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de mT5-base: un transformer encoder-decoder con atencion completa, normalizacion pre-LN y un vocabulario SentencePiece compartido entre entrada y salida. El modelo no se ha reentrenado desde cero: parte de los pesos de `google/mt5-base` y aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en conservar unicamente los tokens mas frecuentes de un corpus del idioma objetivo y recortar las filas correspondientes de la matriz de embeddings y de la proyeccion de salida.

Para seleccionar el vocabulario se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando por cingales. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, necesarios para el preentrenamiento estilo T5 y para tareas de relleno de mascaras. No hay informacion sobre datos adicionales de entrenamiento, ajuste fino, RLHF ni DPO; el proceso es exclusivamente de podado del vocabulario, sin actualizacion de pesos.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en cingales, heredada del preentrenamiento de mT5.
- Relleno de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>` conservados.
- Tareas de comprension y generacion supervisadas tras ajuste fino: traduccion, resumen, respuesta a preguntas, clasificacion de texto.
- Capacidad multilingue residual: el modelo conserva la arquitectura multilingue, pero la cobertura de idiomas distintos del cingales es muy limitada tras el recorte.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision, audio ni modalidades adicionales.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Traduccion cingales-ingles: el modelo puede ajustarse con pares paralelos para traducir textos administrativos o noticias, aprovechando que el vocabulario recortado cubre los tokens mas frecuentes del cingales y reduce el coste de inferencia frente al mT5-base completo.
- Relleno de mascaras para correccion ortografica: usando los tokens `<extra_id_N>` conservados, el modelo permite reconstruir palabras enmascaradas en frases en cingales, util en herramientas de edicion de texto.
- Clasificacion de documentos en cingales: ajustando una cabeza de clasificacion sobre el encoder, sirve para categorizar noticias, formularios o mensajes de atencion ciudadana con un modelo de 223 M de parametros desplegable en CPU.
- Resumen de articulos en cingales: con ajuste fino supervisado, el decoder puede generar resumenes de noticias o informes, tarea para la que el mT5-base es una base razonable de tamano.
- Generacion aumentada por recuperacion (RAG) en cingales: el encoder puede usarse para indexar y codificar fragmentos de documentos, y el decoder para redactar respuestas condicionadas al contexto recuperado, con un coste de memoria bajo.
- Prototipado e investigacion en PLN de bajo recursos: al ocupar 0,9 GB y tener licencia Apache 2.0, es adecuado para experimentos academicos con presupuesto de GPU limitado en un idioma con pocos modelos publicos.
- Despliegue en entornos embebidos o CPU: el recorte del 61,64 % de parametros facilita ejecutar inferencia en servidores sin GPU para tareas de clasificacion o relleno de mascaras de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario, parametros y porcentaje de reduccion) y no incluye evaluaciones como MMLU, XNLI, Flores-200 ni metricas especificas en cingales.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,9 GB solo para pesos (223 M de parametros), mas overhead de activaciones; en la practica, entre 1,5 y 2,5 GB para secuencias moderadas.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos, con pico total en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, T4 o L4 cubren de sobra el modelo en fp16.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (libreria indicada en el Hub), servidores de inferencia compatibles con modelos encoder-decoder de Hugging Face (por ejemplo TGI o vLLM, aunque no se documenta compatibilidad explicita), y exportacion a ONNX para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sin-16384 | 223.395.072 | 16.384 | no disponible | Apache 2.0 | Podado de mT5-base para cingales |
| google/mt5-base | 582.401.280 | 250.112 | 512 tokens (por defecto en mT5) | Apache 2.0 | Modelo base multilingue completo |
| google/mt5-small | 300.176.640 | 250.112 | 512 tokens (por defecto en mT5) | Apache 2.0 | Version mas pequena del mT5, multilingue |
| google/mt5-base (fine-tune en cingales) | 582.401.280 | 250.112 | 512 tokens (por defecto en mT5) | Apache 2.0 | Alternativa sin podar, mayor coste de memoria |

La ventaja principal frente a `google/mt5-base` es el menor tamano (61,64 % menos parametros) y un embedding mucho mas compacto; la desventaja es la perdida de cobertura multilingue y la ausencia de evaluaciones que confirmen que la calidad en cingales se mantiene. Frente a `google/mt5-small`, el modelo podado es mas pequeno en parametros totales pero su vocabulario esta especializado en un solo idioma.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del cingales puede degradarse de forma severa; la propia model card lo advierte.
- No hay evaluaciones publicadas que verifiquen que la calidad en cingales se mantiene respecto al mT5-base original; el autor afirma que "deberia comportarse de forma similar", sin datos que lo respalden.
- Al ser un modelo de 223 M de parametros, el riesgo de alucinacion en generacion libre es alto, especialmente sin ajuste fino supervisado.
- La longitud de contexto no se documenta en la ficha; en mT5 el maximo por defecto es de 512 tokens, lo que limita documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/mt5-base`, tambien Apache 2.0.
- La model card no documenta sesgos, datos de entrenamiento adicionales ni procesos de alineacion; no hay garantias de robustez en produccion.
- El modelo tiene muy poca traccion en el Hub (10 descargas), por lo que no hay comunidad ni soporte contrastado.
- No se documenta compatibilidad con tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para flujos agenticos sin ajuste adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sin-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
