# keypa/Inkling-2-Mini-NoThink-GGUF

## Resumen

Inkling-2-Mini-NoThink-GGUF es una modificación no oficial del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario keypa, que elimina por completo la capacidad de generar bloques de razonamiento interno. En lugar de reentrenar el modelo, el autor edita dos filas de la matriz de salida (output head) sobre 201.024 totales y modifica la plantilla de chat para que todas las configuraciones de esfuerzo se comporten como si fuesen mínimas. El resultado es un modelo conversacional que responde directamente, sin emitir tokens de pensamiento, lo que reduce drásticamente el coste de inferencia en tareas acotadas.

La versión lista para ejecutar es un único archivo GGUF de 11,4 GB en cuantización IQ3_S, derivada de la cuantización de ISTA-DASLab, con la plantilla de chat incluida. También se distribuye un add-on en formato LoRA de 1,6 MB (computado algebraicamente, no entrenado) y scripts para aplicar el parche a otras cuantizaciones GGUF o a los pesos oficiales en safetensors.

Su relevancia radica en que demuestra que un comportamiento de razonamiento extenso puede suprimirse mediante manipulación quirúrgica de pesos de salida y plantilla, sin coste de entrenamiento, manteniendo la precisión del modelo original en varios conjuntos de evaluación. Es un enfoque útil para quienes despliegan el modelo en entornos con latencia o coste estrictos y no necesitan cadenas de razonamiento largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (archivo completo); el add-on LoRA puede aplicarse a otras cuantizaciones GGUF no probadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo completo IQ3_S y add-on LoRA de 1,6 MB); scripts para safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensión, mecanismo de atención, etc.), más allá de que pertenece a la familia thinkingmachines/Inkling-2-Mini. La modificación introduce dos cambios concretos sobre el modelo original: primero, dos de las filas del output head (que tiene 201.024 filas) se reasignan para que el token de inicio de contenido de texto pase a comportarse como inicio de texto y de razonamiento, y el token de inicio de razonamiento se sustituye por una copia de un token nunca utilizado; segundo, la plantilla de chat se reescribe para que cualquier valor de esfuerzo, desde `none` hasta `max`, aparezca como 0,1, y para insertar un bloque cerrado fijo ("I know what to do next.") antes de cada respuesta. No hay entrenamiento ni ajuste fino: el procedimiento es determinista y algebraico.

El autor declara explícitamente que no se ha entrenado el modelo y que los embeddings permanecen intactos, de modo que un historial de conversación antiguo con bloques de razonamiento sigue siendo legible por el modelo. El add-on LoRA se describe como "computado, no entrenado", y su aplicación requiere además la plantilla de chat modificada, porque el LoRA bloquea la generación de pensamiento mientras la plantilla impide que el modelo lo verbalice en el texto visible.

## Capacidades

- Generación de texto conversacional directa, sin bloques de razonamiento interno.
- Eliminación total de tokens de pensamiento: 0 tokens de este tipo generados en todos los test realizados (frente a 503 en GSM8K y más de 2.288 en MMLU-Pro por respuesta en el original).
- Razonamiento acotado para tareas matemáticas: 27/28 aciertos en GSM8K con una media de 87 tokens por respuesta.
- Capacidad de selección y uso de herramientas: 24/24 solicitudes que requerían llamada a herramienta y 4/4 solicitudes que no la requerían, aunque la redacción de las herramientas se eligió sobre esas mismas pruebas.
- Conversación multi-turno: heredada del modelo base, pero no se ha validado en este parche.
- Sin capacidad conocida de visión, audio ni otras modalidades en este repositorio.
- No se documenta capacidad multilingüe.

## Casos de uso

- Atención al cliente automatizada: el modelo genera respuestas sin razonamiento previo, lo que reduce la latencia y el coste por turno en flujos donde el cliente espera una contestación inmediata y directa.
- Asistente de búsqueda y consulta de datos: puede invocar herramientas de forma fiable (24/24 en las pruebas) para recuperar información externa y responder sin una cadena de pensamiento larga.
- Clasificación y extracción de información en pipelines: al no generar tokens de razonamiento, el coste computacional es menor y los tiempos de respuesta más predecibles, adecuados para procesos por lotes con miles de documentos.
- Generación de respuestas en aplicaciones con presupuesto de contexto reducido: al evitar bloques de pensamiento de miles de tokens, el modelo cabe con más margen dentro de ventanas de contexto cortas.
- Desarrollo de prototipos con llama.cpp: el archivo IQ3_S funciona directamente con `llama-server` y `--jinja`, lo que permite desplegar el modelo en local sin infraestructura de servidor.
- Evaluación académica de técnicas de edición de modelos: el repositorio incluye scripts, registro de decisiones y resultados brutos, lo que lo convierte en una referencia reproducible para estudiar la supresión de razonamiento en modelos existentes.
- Tareas matemáticas sencillas de respuesta directa: con 27/28 en GSM8K y 87 tokens por respuesta, es utilizable para problemas aritméticos en contextos donde no se necesita la enumeración de pasos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las muestras son pequeñas (12 preguntas para la comparación directa, 28 para las pruebas retenidas), con decodificación greedy y cuantización IQ3_S.

| Prueba | Original, esfuerzo por defecto | No-think |
|---|---|---|
| GSM8K, mismas 12 preguntas | 12/12, 596 tokens por respuesta | 12/12, 77 tokens por respuesta |
| MMLU-Pro, mismas 12 preguntas | 7/12, 5 cortadas sin terminar al alcanzar el límite de 4.000 tokens; 2.432+ tokens por respuesta | 10/12, 289 tokens por respuesta (1 cortada en 1.024) |
| GSM8K, 28 preguntas retenidas | no ejecutado | 27/28, 87 tokens por respuesta |
| MMLU-Pro, 28 preguntas retenidas | no ejecutado | 23/28, 316 tokens por respuesta |
| Solicitudes que requieren llamada a herramienta | no ejecutado | 24/24 |
| Solicitudes que no requieren herramienta | no ejecutado | 4/4 |
| Tokens de pensamiento generados por respuesta | 503 (GSM8K), 2.288+ (MMLU-Pro) | 0 |

El propio autor advierte que la comparación en MMLU-Pro no demuestra que la versión no-think sea más precisa: el modelo original todavía estaba computando en 5 preguntas cuando se cortó por el límite de tokens, y en una pregunta difícil terminó correctamente tras 3.685 tokens, mientras que la versión no-think falló. Según el autor, el rendimiento en selección de herramientas descenderá en nuevas solicitudes ante la redacción empleada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el archivo completo IQ3_S ocupa 11,4 GB en disco, por lo que la carga en memoria requiere al menos ese espacio más el overhead de llama.cpp.
- GPU recomendadas: no disponibles en la documentación; no se especifican modelos como A100, H100 o RTX 4090.
- GPU de consumo: no se documenta. Con 11,4 GB de archivo, cabe teóricamente en GPU de consumo con 16 GB o más de VRAM, pero no se ha verificado.
- Opciones de despliegue: `llama-server -m Inkling-2-Mini-NoThink-IQ3_S.gguf --jinja`; también llama.cpp con add-on LoRA y plantilla; scripts para safetensors destinados a vLLM y transformers, aunque el autor indica explícitamente que no se probaron con una ejecución completa del modelo.
- Latencia y throughput: no se reportan medidas; la reducción a 0 tokens de razonamiento y la media de 77 a 316 tokens de salida sugiere una latencia muy inferior a la del original, pero no cuantificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | 12/12 GSM8K con 596 tokens por respuesta; 7/12 MMLU-Pro con 5 cortadas; genera 503-2.288+ tokens de pensamiento | Apache 2.0 | Hugging Face |
| keypa/Inkling-2-Mini-NoThink-GGUF | no disponible | no disponible | 27/28 GSM8K con 87 tokens; 23/28 MMLU-Pro con 316 tokens; 0 tokens de pensamiento | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | no disponible | Cuantización IQ3_S de referencia usada como base | no disponible | Hugging Face |

Alternativas como deepfates/inky (https://github.com/deepfates/inky) son utilidades de escritura local para Inkling-2-Mini-Base en Apple Silicon, no modelos comparables. No se dispone de información sobre otros modelos con parámetros, contexto y benchmarks equivalentes.

## Limitaciones y advertencias

- En cálculos difíciles, la versión no-think puede divagar en la respuesta visible: en 6 de 28 respuestas de MMLU-Pro aparecieron notas de trabajo, respuestas repetidas o respuestas sin finalizar dentro de 1.024 tokens; en GSM8K, 0 de 28.
- Si el usuario pide explícitamente al modelo que muestre su razonamiento, lo escribirá como texto normal.
- No se han probado conversaciones multi-turno largas, imágenes, benchmarks de código ni otras cuantizaciones distintas de IQ3_S.
- La cuantización IQ3_S puede degradar el rendimiento respecto a pesos de mayor precisión, aunque no se han publicado comparaciones.
- La evaluación se realizó con muestras pequeñas (12 y 28 preguntas), por lo que los resultados deben interpretarse con cautela.
- La redacción de las solicitudes de herramienta se eligió sobre las mismas pruebas, por lo que cabe esperar una tasa de acierto inferior en solicitudes nuevas.
- Los scripts para safetensors no se han validado en una ejecución completa del modelo; el add-on LoRA solo se probó sobre la cuantización IQ3_S de ISTA-DASLab.
- Es una modificación no oficial del modelo base, no respaldada por thinkingmachines.
- El recuento de parámetros no está verificado y no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- La ficha no documenta sesgos conocidos ni disponibilidad de idiomas; la licencia Apache 2.0 permite uso comercial siempre que se cumplan sus condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keypa/Inkling-2-Mini-NoThink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de referencia: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Proyecto relacionado (utilidad de escritura para Inkling-2-Mini-Base): https://github.com/deepfates/inky
