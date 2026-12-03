# Jubinganga/musclog-voice-router

## Resumen

Musclog voice router es una conversión a GGUF del modelo de embeddings `intfloat/multilingual-e5-small`, publicada por el usuario Jubinganga para su uso dentro de la aplicación Musclog. No se trata de un modelo generativo, sino de un encoder de frases (pipeline `sentence-similarity`, tarea `feature-extraction`) que produce embeddings vectoriales normalizados, pensados para alimentar un enrutador de decisiones por voz. El modelo base, de 47,3 millones de parámetros, está optimizado para similitud semántica multilingüe.

La aportación propia de esta publicación es doble: por un lado, la conversión al formato GGUF para su uso con llama.cpp (versión b10256); por otro, un recorte del vocabulario original de 250.002 piezas a 67.342, limitándolo a los diez idiomas que maneja Musclog (inglés, español, portugués, neerlandés, ruso, alemán, francés, italiano, polaco y turco). Las filas de los tokens eliminados se suprimen y los identificadores se renumeran, de modo que el resto de los pesos permanece byte a byte idéntico a la conversión completa.

Es relevante ahora por su carácter de ejemplo práctico de destilación de vocabulario para despliegue en el borde: reduce el tamaño del vocabulario y, con ello, la huella del modelo, manteniendo los embeddings de los textos cuyos tokens sobreviven. La licencia MIT del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base multilingual-e5-small); no disponible el detalle exacto de capas y dimensiones ocultas en la informacion proporcionada |
| Parametros totales | 47.351.040 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo `multilingual-e5-small-q8_0-trimmed.gguf`) |
| Idiomas soportados | Ingles, espanol, portugues, neerlandes, ruso, aleman, frances, italiano, polaco y turco (vocabulario recortado a estos diez); otros idiomas y escrituras no soportados |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `intfloat/multilingual-e5-small`, un encoder transformer de 47,3 millones de parámetros entrenado para similitud de frases multilingüe. Esta publicación no reentrena el modelo: solo cambia el formato (conversión a GGUF con llama.cpp b10256) y recorta el vocabulario. Según la model card, el conversor de llama.cpp asignaba a este modelo un tokenizador WordPiece, mientras que este archivo incorpora el tokenizador SentencePiece propio del modelo original.

El recorte de vocabulario conserva 67.342 de las 250.002 piezas, elimina las filas de los tokens descartados y renumera los identificadores. Cada fila conservada y el resto del modelo son idénticos byte a byte a los de la conversión completa, por lo que un texto cuyos tokens se hayan mantenido produce el mismo embedding; una palabra que requiera una pieza eliminada se divide en piezas más pequeñas. El código de entrenamiento, los datos y el procedimiento de recorte están en el directorio `tiny-decision-model/` del repositorio de Musclog. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

El uso previsto requiere prefijar el texto con `query: `, aplicar mean pooling y normalizar el vector resultante en L2.

## Capacidades

- Generación de embeddings de frases para similitud semántica (`sentence-similarity`) y extracción de características (`feature-extraction`).
- Codificación multilingüe limitada a los diez idiomas del vocabulario recortado.
- Producción de vectores normalizados listos para búsqueda por similitud coseno o clasificación por vecino más cercano.
- Uso como enrutador de decisiones por voz dentro de la aplicación Musclog: clasificar la intención del usuario comparando el embedding de la consulta con embeddings de referencia.
- Compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión; es un encoder, no un modelo generativo.

## Casos de uso

- Enrutamiento de comandos de voz en aplicaciones móviles: el modelo codifica la transcripción del usuario con el prefijo `query: ` y compara el vector con un conjunto de frases de referencia para decidir qué acción ejecutar; el tamaño reducido (0,1 GB en Q8_0) permite ejecutarlo en el dispositivo.
- Clasificación de intenciones en asistentes de bajo consumo: al ser un encoder de 47 millones de parámetros, se puede desplegar en entornos con recursos limitados donde un LLM generativo no es viable, usando similitud coseno contra prototipos por intención.
- Búsqueda semántica multilingüe en catálogos pequeños: indexar documentos en los diez idiomas soportados y recuperar por similitud con la consulta, aprovechando que los embeddings están normalizados en L2.
- Deduplicación y agrupación de textos: agrupar mensajes o entradas similares en aplicaciones de registro (el propio proyecto Musclog es una app de registro de entrenamiento) mediante clustering sobre los embeddings.
- Filtrado y moderación ligera: comparar entradas de usuario contra listas de frases de referencia para detectar contenido similar a patrones conocidos, con la advertencia de que el vocabulario recortado limita la cobertura léxica.
- Prototipado de pipelines RAG en el borde: usar el modelo como recuperador inicial en dispositivos sin GPU, combinándolo con un generador remoto para la respuesta final.
- Integración en CI/CD como paso de validación semántica: comprobar que descripciones o mensajes generados se mantienen cercanos a una referencia mediante umbrales de similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB y el archivo está cuantizado en Q8_0, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU, que es el escenario habitual para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, series GTX 10xx en adelante) e incluso en dispositivos móviles.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), endpoints compatibles con la API de llama.cpp; no se indica soporte de vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jubinganga/musclog-voice-router | 47,3 M | no disponible | 10 (vocabulario recortado) | MIT | GGUF Q8_0 |
| intfloat/multilingual-e5-small (base) | 47,3 M | no disponible | multilingüe amplio (250.002 piezas) | MIT | safetensors |
| Otros modelos de embeddings pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: comparten pesos, pero esta versión recorta el vocabulario a diez idiomas, lo que reduce el tamaño y limita la cobertura léxica. No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- El vocabulario está recortado a diez idiomas; el texto en otros idiomas o escrituras no está soportado y puede tokenizarse de forma deficiente o incorrecta.
- Las palabras que requieren piezas eliminadas se dividen en piezas más pequeñas, lo que puede alterar ligeramente el embedding respecto al modelo completo.
- Es un encoder de similitud, no un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la clasificación por similitud si los umbrales no se calibran.
- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `intfloat/multilingual-e5-small` y citar a sus autores.
- El uso previsto exige el prefijo `query: `, mean pooling y normalización L2; omitir estos pasos degrada la calidad de los embeddings.
- No hay información sobre la longitud máxima de secuencia soportada, lo que impide garantizar el comportamiento con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jubinganga/musclog-voice-router
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio de la aplicación Musclog: https://github.com/blopa/musclog-app
- Código de entrenamiento y recorte: https://github.com/blopa/musclog-app/tree/main/tiny-decision-model
- Script de recorte del vocabulario: `tiny-decision-model/training/trim.py` (dentro del repositorio anterior)
