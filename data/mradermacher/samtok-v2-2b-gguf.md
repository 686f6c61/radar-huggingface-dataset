# mradermacher/SAMTok-v2-2B-GGUF

## Resumen

SAMTok-v2-2B es un modelo multimodal vision-lenguaje de 2.400 millones de parámetros desarrollado originalmente por el laboratorio MSALabPKU y distribuido en formato GGUF por mradermacher. Está construido sobre la arquitectura Qwen3.5 (según las etiquetas del repositorio) y está especializado en tareas de segmentación visual, en concreto segmentación referida (referring segmentation), captioning denso con anclaje (dense-grounded captioning), captioning de regiones y prompting visual. No es un modelo conversacional de propósito general, sino una herramienta especializada en la comprensión y descripción detallada de regiones de imagen.

La relevancia de esta ficha radica en que se trata de una cuantización GGUF de un modelo base reciente (MSALabPKU/SAMTok-v2-2B), lo que permite ejecutar un modelo multimodal de segmentación y captioning en hardware de consumo mediante llama.cpp y derivados. El repositorio GGUF incluye tanto los pesos del modelo en distintos niveles de cuantización (de Q2_K a f16) como el proyector multimodal (mmproj) en Q8_0 y f16, necesario para procesar imágenes.

El modelo soporta inglés y chino, con etiqueta multilingüe, y se distribuye bajo licencia Apache 2.0. Su tamaño compacto (2,4B parámetros) y su enfoque en tareas de visión lo sitúan como una alternativa ligera a modelos de segmentación y captioning de mayor tamaño, adecuada para despliegues en local o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje basado en Qwen3.5 (según etiquetas del repo) |
| Parametros totales | 2.406.174.528 (2,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a una base Qwen3.5 y a un diseño multimodal vision-lenguaje. El modelo incorpora un proyector multimodal (mmproj) que se distribuye por separado en el repositorio GGUF, lo que confirma una arquitectura de dos componentes: un codificador visual y un modelo de lenguaje que consume las representaciones visuales proyectadas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las tareas declaradas en las etiquetas (segmentación referida, captioning denso con anclaje, captioning de regiones y prompting visual) indican un entrenamiento orientado a la localización y descripción fina de regiones de imagen, más que a la conversación general. No se han publicado en la información disponible detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación referida: localización de objetos o regiones a partir de una descripción textual.
- Captioning denso con anclaje (dense-grounded captioning): generación de descripciones detalladas vinculadas a regiones concretas de la imagen.
- Captioning de regiones: descripción de áreas específicas indicadas por el usuario.
- Prompting visual: uso de la imagen como entrada junto con instrucciones textuales.
- Comprensión multimodal vision-lenguaje.
- Soporte multilingüe limitado a inglés, chino y etiqueta genérica multilingüe.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar captioning denso con anclaje para etiquetar imágenes y regiones, acelerando la creación de datasets de entrenamiento para otros modelos de detección o segmentación.
- Segmentación referida en pipelines de edición de imagen: dado un prompt textual ("el coche rojo aparcado a la izquierda"), el modelo localiza la región correspondiente para su posterior recorte o modificación.
- Descripción de regiones para accesibilidad: generación de descripciones detalladas de zonas concretas de una imagen para sistemas de lectura de pantalla o audiodescripción.
- Análisis de imágenes en entornos con recursos limitados: al caber en cuantizaciones de 1,3 a 1,9 GB, puede desplegarse en GPUs de consumo mediante llama.cpp para tareas de captioning y segmentación en local.
- Preprocesado en pipelines de visión por computador: uso del modelo como paso previo para generar regiones candidatas o descripciones que alimenten etapas posteriores de un sistema mayor.
- Investigación en visión-lenguaje: modelo ligero para experimentar con prompting visual y segmentación referida sin necesidad de infraestructura de gran escala.
- Moderación o inspección de contenido visual: descripción de regiones específicas de imágenes para revisión semiautomática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,3 GB (Q2_K) y 2,7 GB (Q8_0) para los pesos del modelo, más 0,5 GB (mmproj-Q8_0) o 0,8 GB (mmproj-f16) para el proyector multimodal. En total, aproximadamente 1,8 GB en la configuración más ligera y 3,5 GB en la más pesada.
- La versión f16 completa ocupa 4,9 GB, más el proyector.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor comodidad y throughput.
- Cabe en GPUs de consumo: sí, en cuantizaciones Q2_K a Q8_0 con el proyector correspondiente.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, servidores compatibles con GGUF); requiere cargar el archivo mmproj junto con los pesos del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que el modelo base MSALabPKU/SAMTok-v2-2B es la referencia directa, y que las cuantizaciones GGUF de mradermacher permiten su ejecución en hardware de consumo frente al formato original en safetensors. Para una comparativa rigurosa con alternativas de segmentación referida o captioning denso sería necesario consultar benchmarks publicados, que no están disponibles en esta información.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; las descripciones y segmentaciones pueden ser inexactas.
- Cobertura lingüística limitada a inglés, chino y etiqueta multilingüe genérica; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones o imágenes de gran resolución.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad de las segmentaciones y descripciones; se recomienda Q4_K_M o superior para producción.
- Es necesario cargar el proyector multimodal (mmproj) junto con los pesos; omitirlo impide el procesamiento de imágenes.
- El repositorio GGUF no incluye pesos con imatrix/weighted quants, según indica el autor.
- Modelo especializado: no está pensado como asistente conversacional general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-2B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-2B
- Página de descarga del autor: https://hf.tst.eu/model#SAMTok-v2-2B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
