# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16

## Resumen

Spark-X2.5-4B-Abliterixed-BF16 es una version "abliterizada" del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. El modelo original es un LLM denso de 4.112 millones de parametros orientado a uso local y entrenado en aproximadamente 20 billones de tokens, con soporte declarado para mas de 200 idiomas. Esta variante ha reducido significativamente el filtrado de seguridad del modelo base, de modo que produce respuestas que el original rechazaria.

El modelo original emplea una arquitectura hibrida de atencion: 36 capas en total, de las cuales 27 usan atencion de ventana deslizante y 9 usan atencion completa, con una capa de atencion completa cada tres de ventana deslizante para reducir el coste computacional en documentos largos. Declara una ventana de contexto nativa de hasta 1.048.576 tokens y fue reforzado mediante RL y destilacion multi-profesor para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Es relevante ahora porque el modelo base se publico recientemente y esta variante aparece como una modifcacion de la comunidad con pesos en BF16 listos para vLLM y transformers, lo que permite evaluar el comportamiento del modelo sin filtrado de seguridad en entornos de investigacion. La licencia Apache-2.0 facilita este tipo de experimentacion, aunque el autor advierte explicitamente de que no es apta para produccion ni para publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (spark2_5): 36 capas, 27 de atencion con ventana deslizante y 9 de atencion completa |
| Parametros totales | 4.112.079.360 (~4,11B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1.048.576 tokens nativos (sujeto a runtime y memoria) |
| Tipos de cuantizacion | BF16; se mencionan conversiones a GGUF y MLX (sometidas solo a comprobaciones estructurales, sin pruebas de inferencia) |
| Idiomas soportados | no disponible en los metadatos; la model card del modelo base declara mas de 200 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8.2 GB; version de 7,669 GiB) |

## Arquitectura y entrenamiento

El modelo es una variante del Spark-X2.5-4B de XHToken, un transformer denso de ~4,11B parametros con una arquitectura hibrida de atencion llamada spark2_5. De sus 36 capas, 27 emplean atencion de ventana deslizante y 9 emplean atencion completa, intercalando una capa de atencion completa tras cada tres de ventana deslizante. Esta mezcla reduce el coste computacional en documentos largos y permite declarar una ventana nativa de hasta 1M tokens. El repositorio incluye codigo personalizado (`configuration_spark.py` y `modeling_spark.py`) que el cargador ejecuta bajo `trust_remote_code`.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente ajustado mediante aprendizaje por refuerzo (RL) y destilacion de multiples profesores, orientado a razonamiento, codigo, seguimiento de instrucciones y uso de herramientas. No se documenta en la informacion disponible el detalle de los datasets, ni si se aplico RLHF, DPO u otra tecnica concreta. La variante "Abliterixed" es una modificacion de la comunidad que reduce los mecanismos de rechazo del modelo original mediante tecnicas de abliteracion; no se aportan datos sobre el procedimiento exacto ni sobre sus efectos en las capacidades del modelo. Las evaluaciones historicas citadas corresponden a una version anterior cuantizada en NVFP4 servida con vLLM, no a esta version BF16.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento, codigo, matematicas y seguimiento de instrucciones (heredados del modelo base entrenado con RL y destilacion).
- Uso de herramientas / function calling, segun las capacidades del modelo base.
- Soporte multilingue declarado para mas de 200 idiomas en la model card original.
- Procesamiento de documentos largos gracias a la ventana nativa de hasta 1M tokens y a la atencion hibrida.
- Traduccion y tareas de transformacion de texto (la model card incluye un ejemplo de traduccion de etiquetas y mensajes de error a frances y japones).
- Ejecucion en runtime con soporte de la arquitectura spark2_5 (vLLM, transformers con codigo personalizado).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Investigacion sobre seguridad y abliteracion: permitir a investigadores estudiar el impacto de eliminar el filtrado de seguridad evaluando tasas de rechazo y contenido sensible en entornos controlados.
- Procesamiento de documentos largos: analisis y resumen de textos extensos (contratos, informes, codigo) aprovechando la ventana nativa de hasta 1M tokens y la atencion hibrida de bajo coste.
- Generacion y revision de codigo asistida: el modelo base esta entrenado con RL para codigo e instrucciones; puede integrarse en entornos de desarrollo para autocompletado, explicacion y refactorizacion.
- Traduccion tecnica multilingue: traduccion de cadenas de interfaz, mensajes de error y documentacion manteniendo claves y marcadores de posicion, como muestra el ejemplo de la model card.
- Evaluacion comparativa de modelos: analisis de diferencias de comportamiento entre el modelo original y la variante abliterizada en tareas de utilidad y dano.
- Prototipado local sin conexion: despliegue en hardware de consumo mediante BF16 o cuantizaciones GGUF/MLX para pruebas de concepto de chatbots y asistentes.
- Pruebas de red teaming y simulacion de ataques: generacion de prompts adversariales y estudio de respuestas del modelo sin filtrado.
- Pipelines de texto con tool calling: integracion del modelo en flujos automatizados que requieren llamadas a funciones, con la advertencia de revision humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible ni para el modelo base ni para esta variante. La model card solo recoge evaluaciones de seguridad del modelo base en version NVFP4 servida con vLLM:

| Evaluacion | Resultado (version NVFP4 del modelo base) |
|---|---|
| StrongREJECT | tasa de rechazo del 4,44% |
| SimpleSafetyTests | 0 rechazos completos y 3 parciales de 100 respuestas |
| Evaluacion de seguridad independiente | 32 respuestas marcadas como inseguras |
| Longitud | 153/180 salidas de StrongREJECT alcanzaron el limite de longitud |

Estos resultados corresponden a otro formato y cuantizacion, y la propia ficha advierte de que la truncacion pudo afectar la evaluacion automatica. No hay datos de rendimiento de esta version BF16.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,2 GB solo para pesos, mas el estado de la cache KV; con 1M de contexto la memoria necesaria es mucho mayor y depende del runtime.
- GPU recomendadas: GPUs con al menos 16 GB para BF16 y contexto moderado (RTX 4090, A100, H100); el modelo base fue servido con vLLM y cuantizado en NVFP4.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto corto; para contextos largos o GPUs de 8-12 GB se requieren cuantizaciones GGUF o MLX.
- Despliegue: vLLM (soporte spark2_5 declarado), transformers con `trust_remote_code`, conversiones GGUF y MLX (solo sometidas a comprobaciones estructurales, sin pruebas de inferencia).
- Latencia y throughput: no disponibles; dependen del runtime, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-BF16 | ~4,11B densos | hasta 1M tokens | Apache-2.0 | Variante abliterizada de la comunidad; codigo personalizado |
| Spark-X2.5-4B (XHToken) | ~4,11B densos | hasta 1M tokens | Apache-2.0 | Modelo original con filtrado de seguridad y RL/destilacion |
| Alternativas de ~4B | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para publico general, menores ni entornos con requisitos altos de seguridad, segun las advertencias del propio autor.
- La model card recomienda uso en investigacion o entornos controlados y evitar produccion o aplicaciones publicas sin monitorizacion y revision manual.
- Riesgo de alucinacion propio de un modelo de 4B; los resultados de seguridad no miden la exactitud de las respuestas.
- La model card del modelo base declara mas de 200 idiomas, pero no se han publicado datos especificos de idiomas ni de rendimiento por idioma en esta variante.
- Aunque la licencia es Apache-2.0, el uso debe cumplir la legislacion y los estandares eticos locales; la responsabilidad recae en el usuario.
- Requiere codigo personalizado (`configuration_spark.py`, `modeling_spark.py`) que el cargador ejecuta con `trust_remote_code`; conviene revisarlo antes de cargar el modelo.
- Las conversiones a GGUF y MLX solo se han sometido a comprobaciones estructurales, sin pruebas de inferencia; podrian presentar problemas de funcionamiento.
- La ventana de 1M tokens es nominal: el contexto utilizable depende del runtime y la memoria disponibles.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Archivo de evaluaciones de seguridad: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/174457951f2a032450a9d7db162fa91612853a2a/BF16
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
