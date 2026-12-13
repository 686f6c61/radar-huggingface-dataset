# akshayjoshi999/hom-extract-4b-anchor

## Resumen

hom-extract-4b-anchor es un ajuste fino ligero mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario de Hugging Face akshayjoshi999 como entrada de competicion para el System One Extraction Challenge (13 de diciembre de 2026). El modelo esta especializado en extraccion de informacion estructurada: recibe documentos en formato texto, imagen o transcripciones de audio y devuelve JSON valido conforme a un esquema proporcionado. Se distribuye con los pesos LoRA fusionados en precision de 16 bits sobre el modelo base, con 4.539.265.536 parametros totales.

La propuesta tecnica es deliberadamente conservadora: todos los objetivos de entrenamiento son las propias salidas del modelo base (Qwen3.5-4B en modo no-thinking con decodificacion JSON restringida), no anotaciones humanas ni respuestas de otros modelos. El corpus de 256 registros combina 56 documentos del conjunto de practica publico del reto y 200 documentos sinteticos de extraccion aritmetica generados por codigo determinista. El objetivo declarado es preservar el comportamiento y el formato de salida del modelo base sin introducir nuevos modos de fallo.

Es relevante ahora por dos motivos: ilustra una receta de ajuste fino "ancla" que evita el desalineamiento tipico de los fine-tunes pequenos sobre datos escasos, y aprovecha la arquitectura multimodal y el contexto largo del modelo base (hasta 262.144 tokens, verificado en el modelo base) para tareas de extraccion sobre documentos extensos. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5; incluye tensores de prediccion multi-token (mtp.*) copiados sin modificar del modelo base |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens soportados por la arquitectura base (verificado en el modelo base, no en este checkpoint); el autor recomienda servir con --max-model-len 32768 |
| Tipos de cuantizacion | Pesos publicados en 16 bits (safetensors); el autor documenta servicio con cuantizacion fp8 en vLLM (no reverificado para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de ~4.500 millones de parametros que procesa entradas de imagen y texto y genera texto. Sobre el se aplico un LoRA con r=8 y alpha=16, tasa de aprendizaje 2e-5, en una unica pasada determinista. El checkpoint publicado corresponde a la actualizacion 6 de un ciclo de 12 actualizaciones (6 actualizaciones x 22 registros de un corpus ordenado de 256 registros), con el delta LoRA fusionado en los pesos de 16 bits. Los tensores de prediccion multi-token (mtp.*) son los del modelo base, copiados sin cambios.

El diseno del dataset es la innovacion principal: los 256 objetivos de entrenamiento son las salidas del propio Qwen3.5-4B con decodificacion JSON restringida, conservadas byte a byte (solo se recorta el espacio en blanco final). De ellos, 56 provienen del conjunto de practica publico del reto (interfaze-ai/system-one-extraction, solo ids de practice-train; el holdout de 30 ids no se uso) y 200 son documentos sinteticos de extraccion aritmetica generados por codigo determinista. No se emplearon etiquetas gold ni respuestas de otros LLM como objetivos, y ningun registro del benchmark SOB se uso para entrenamiento. Ademas, se modificaron los valores por defecto: la plantilla de chat queda en modo no-thinking salvo que se pase enable_thinking: true, y generation_config.json fija decodificacion greedy (do_sample: false, temperature: 0.0, eos_token_id: 248044).

## Capacidades

- Extraccion de informacion estructurada: genera JSON conforme a un json_schema estricto a partir de documentos de entrada.
- Entrada multimodal: acepta texto, imagenes y transcripciones de audio (pipeline image-text-to-text).
- Salida JSON restringida: disenado para usarse con response_format de tipo json_schema en la API de chat-completions.
- Modo thinking opcional: la plantilla de chat abre un bloque de razonamiento solo si se pasa enable_thinking: true; por defecto opera en modo no-thinking.
- Extraccion aritmetica: el corpus sintetico de entrenamiento refuerza la extraccion de cantidades y operaciones numericas de documentos.
- Servicio compatible con OpenAI: etiquetado endpoints_compatible y pensado para vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Razonamiento multi-paso y agentes: no documentado especificamente; hereda lo que ofrezca el modelo base, sin verificacion en esta ficha.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y devuelve un JSON con campos como importes, fechas y lineas de detalle, validado contra un json_schema estricto; la ventana de contexto base de 262.144 tokens permite procesar documentos extensos o lotes.
- Procesamiento de formularios escaneados: extraccion de campos estructurados de formularios en imagen a un esquema fijo, con decodificacion greedy por defecto que favorece la reproducibilidad de la salida.
- Enriquecimiento de transcripciones: a partir de transcripciones de audio (reuniones, llamadas), extraer entidades, acciones y cifras a JSON para su carga en un CRM o base de datos.
- Extraccion aritmetica de informes: el entrenamiento sintetico especifico refuerza la captura de cantidades, totales y operaciones de documentos financieros o tecnicos en un esquema de salida controlado.
- Pipeline ETL documental: integracion en vLLM con la API de chat-completions y response_format json_schema para insertar la extraccion como paso determinista de un pipeline de datos, con decodificacion greedy.
- Procesamiento por lotes con contexto largo: servir con --max-model-len 262144 para extraer informacion de documentos muy extensos o de multiples documentos concatenados en una sola peticion.
- Prototipado rapido de esquemas: al estar entrenado para respetar el esquema JSON proporcionado, permite iterar sobre distintos esquemas de extraccion sin reentrenar, siempre dentro del dominio cubierto por el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 16 bits suman aproximadamente 9,1 GB (tamano del repo: 9,3 GB); en fp8 se reduce a unos 4,5 GB, aunque el autor no ha reverificado el servicio fp8 para este checkpoint.
- GPU recomendadas: A100 o H100 para despliegues de produccion con contexto largo; RTX 4090 (24 GB) suficiente para los pesos en 16 bits con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para pesos en 16 bits con contexto corto; en 8 GB requiere cuantizacion adicional no documentada por el autor.
- Opciones de despliegue: vLLM (recomendado por el autor, con --max-model-len 32768 o 262144); el autor documenta ademas decodificacion especulativa con el metodo mtp y 3 tokens especulativos en la configuracion de servicio fp8.
- Latencia y throughput: no disponibles. La configuracion especulativa mtp se midio sobre el modelo base, no sobre este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hom-extract-4b-anchor | 4.539.265.536 | 262.144 (arquitectura base) | Si (texto, imagen, audio transcrito) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | ~4.500 millones | 262.144 | Si | Apache-2.0 | Hugging Face |
| Alternativas de extraccion estructurada de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el entrenamiento replica las salidas del modelo base, por lo que hereda sus errores y no los corrige; no se usaron etiquetas gold, de modo que el modelo no esta calibrado contra la verdad de referencia del reto.
- Corpus de entrenamiento muy pequeno (256 registros, 6 actualizaciones de 22 registros): la especializacion es limitada y puede no generalizar fuera de los dominios de practica y aritmetico cubiertos.
- El checkpoint es la actualizacion 6 de 12, no el modelo final del ciclo de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Contexto largo: los 262.144 tokens estan verificados en el modelo base, no en este checkpoint; el autor recomienda 32.768 tokens para el servicio.
- La configuracion de servicio fp8 con decodificacion especulativa mtp no estaba reverificada para este checkpoint en el momento de escribir la model card.
- Uso comercial: permitido por Apache-2.0, con las condiciones de la licencia del modelo base incluidas sin cambios en el repositorio.
- Modelo con 0 descargas y 0 likes: sin validacion externa ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayjoshi999/hom-extract-4b-anchor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Conjunto de practica del reto: https://huggingface.co/interfaze-ai/system-one-extraction
- Repositorio de vLLM (servicio recomendado): https://github.com/vllm-project/vllm
