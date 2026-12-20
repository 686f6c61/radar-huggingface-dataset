# apptotech/apptotech-Bilge-9B-Instruct-TR

## Resumen

apptotech Bilge 9B Instruct TR es un ajuste fino por instrucciones en turco del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario apptotech como versión alfa (v1-alpha) orientada a conversación, resumen de texto y seguimiento de instrucciones en turco. Se construye sobre una arquitectura Qwen3 de aproximadamente 9.031 millones de parámetros, con adaptadores LoRA entrenados en dos fases y fusionados en los pesos finales.

El modelo se distribuye en formato safetensors (18,1 GB de repositorio) y se carga con la librería transformers. Está etiquetado para turco e inglés, aunque la propia model card advierte de que el soporte de inglés es limitado. Su relevancia principal es cubrir el hueco de modelos instructivos en turco de tamaño medio (9B), un idioma con menos oferta de modelos abiertos que el inglés o el español.

La ficha debe leerse con cautela: la model card lo declara explícitamente como modelo de investigación y pruebas, no apto para producción, y señala que puede equivocarse sobre su propia identidad y sobre la actualidad de su conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | Turco (tr), inglés (en); el inglés con soporte limitado según el autor |
| Licencia | bilge-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Bilge-9B-base (TÜBİTAK BİLGEM) y comparte la arquitectura de este, etiquetada como Qwen3 en los metadatos del Hub. Sobre esa base, apptotech aplicó un ajuste fino por instrucciones en dos fases mediante LoRA específicamente en turco, y después fusionó los adaptadores con los pesos base para obtener un único paquete desplegable.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de la fusión de LoRA. El chat template es ChatML, el modo de razonamiento está desactivado y el token de fin de secuencia es `<|im_end|>` con id 1, por lo que la generación debe detenerse con `eos_token_id=[1]` en transformers o `stop_token_ids=[1]` en vLLM.

## Capacidades

- Generación de texto en turco para conversación multi-turno mediante plantilla ChatML.
- Seguimiento de instrucciones y tareas de resumen de texto (el autor lo orienta a resumen y seguimiento de instrucciones).
- Generación de código básico en turco, con ejemplos de Python en la model card.
- Transformación de notas de reunión en listas de tareas con responsables y fechas.
- Extracción de información y respuesta restringida a un contexto dado (el ejemplo de vLLM pide responder solo según la nota).
- Capacidad multilingüe limitada a turco e inglés, con inglés de calidad reducida según el propio autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo maneja diálogos multi-turno con ChatML y respuestas deterministas si se fija temperatura 0; su tamaño 9B permite desplegarlo en una GPU de gama alta sin infraestructura distribuida.
- Resumen de actas y notas de reunión: convierte texto libre en listas de acciones con responsable y fecha, como demuestra el ejemplo de la model card; útil para equipos que trabajan en turco.
- Extracción de campos estructurados de documentos: el patrón de "responde solo según la nota" permite usarlo para extraer fechas, horas o datos faltantes indicando "no especificado", reduciendo invenciones si se controla la temperatura.
- Generación de código auxiliar en turco: responde a preguntas de programación con fragmentos de Python, adecuado para asistentes de desarrollo internos en equipos turcos.
- Prototipado de chatbots en investigación: al ser una versión alfa, encaja en entornos de evaluación y pruebas de calidad lingüística en turco antes de pasar a un modelo de producción.
- Traducción y adaptación turco-inglés en tareas sencillas: aunque el inglés es limitado, puede servir para borradores internos y revisión humana posterior.
- Clasificación y etiquetado de texto turco mediante prompts: con temperatura 0 y salidas acotadas, puede usarse para categorizar tickets o correos en un pipeline por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de "test sonuçları" en los enlaces internos, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan 18,06 GB, por lo que la inferencia necesita al menos unos 20-24 GB de VRAM sumando caché KV y activaciones; con cuantización a 8 bits o 4 bits se reduciría a rangos aproximados de 10-12 GB y 6-8 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs de 16 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs de 16-24 GB con cuantización.
- Opciones de despliegue: transformers (ejemplo oficial con `dtype="bfloat16"` y `device_map="auto"`), vLLM (ejemplo oficial con `vllm serve` y `stop_token_ids=[1]`) y text-generation-inference según los tags del Hub. No se documentan GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| apptotech Bilge 9B Instruct TR | 9,03B | No disponible | tr, en | bilge-community-1.0 | Alfa, solo investigación; LoRA fusionado sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | 9B (según nombre) | No disponible | No disponible | No disponible | Modelo base del que deriva; sin ajuste por instrucciones documentado |
| Qwen3 8B/9B (familia) | ~8-9B | No disponible | Multilingüe | Apache 2.0 (según familia Qwen) | Arquitectura de referencia del tag `qwen3`; no verificado en esta búsqueda |

La comparación con alternativas concretas no está respaldada por datos de benchmarks en la información disponible; los datos de la familia Qwen3 deben verificarse en sus fichas oficiales antes de usarse.

## Limitaciones y advertencias

- Versión alfa de investigación: el autor indica explícitamente que no debe usarse en producción.
- El modelo puede equivocarse sobre quién lo desarrolló y sobre la actualidad de su conocimiento; en el ejemplo de la model card responde que sus datos llegan hasta 2026, fecha no verificada.
- Soporte de inglés limitado según el propio autor.
- No es un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y no está aprobado, probado ni certificado por ellos; sus salidas no representan su opinión.
- Licencia bilge-community-1.0: es necesario revisar el texto completo antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Longitud de contexto no documentada, lo que impide planificar cargas con textos largos o muchas peticiones concurrentes.
- Riesgo de alucinación en datos ausentes del contexto; el autor recomienda comprobar que el modelo no invente información faltante.
- El token de parada debe configurarse explícitamente (`eos_token_id=[1]` o `stop_token_ids=[1]`); de lo contrario la generación puede no terminar correctamente.
- Repositorio con muy poca tracción (126 descargas, 1 like en el momento de la consulta), lo que reduce la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia (archivo en el repo): https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/LICENSE
- Licencia Bilge (sitio oficial): https://bilge.gov.tr/license
- Archivos del repositorio: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/tree/main
- NOTICE: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/NOTICE
- Fuentes de datos: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/blob/main/DATA_SOURCES.md
- Discusiones y feedback: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR/discussions
