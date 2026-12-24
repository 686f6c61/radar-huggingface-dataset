# maximksn/redimnet2-plus-safetensors

## Resumen

ReDimNet2+ en formato safetensors es una conversión comunitaria, publicada por maximksn, de los pesos de lab260/redimnet2-plus (variante ReDimNet2-B6) orientada a una implementación en ggml. El modelo resuelve la tarea de verificación y reconocimiento de hablante: a partir de audio de 16 kHz produce un embedding de voz de 192 dimensiones que permite comparar si dos fragmentos pertenecen al mismo locutor.

La conversión no altera los valores numéricos originales de forma sustancial: se elimina la cabeza clasificadora de entrenamiento, se pliegan las capas BatchNorm en sus convoluciones, se aplica el softmax de los pesos de etapa y se reordenan los tensores para que el índice de canales sea el más rápido, lo que facilita la ejecución en ggml. La coincidencia con el modelo original en PyTorch es de coseno 0,9999 o superior en clips de prueba de entre 0,7 y 20 segundos.

Su relevancia ahora es de tipo práctico: ofrece el modelo en un formato de pesos estándar y ligero (el repositorio ocupa aproximadamente 0,1 GB), con licencia Apache 2.0, para integrar biometría de voz en pipelines de clasificación de audio sin depender del código de entrenamiento original ni de un framework concreto de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (ReDimNet2-B6), red convolucional para embeddings de hablante; conversión orientada a ggml |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de audio de 16 kHz sin límite de contexto fijado en la información disponible |
| Tipos de cuantizacion | no disponible (formato safetensors con pesos sin cuantizar; la conversión está pensada para ggml) |
| Idiomas soportados | no disponible (el modelo opera sobre señales de voz, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (reordenados para ggml, con canales como índice más rápido) |

## Arquitectura y entrenamiento

El modelo base es ReDimNet2-B6, una arquitectura convolucional desarrollada por el grupo lab260 y descrita en los artículos arXiv:2603.11841 (ReDimNet2) y arXiv:2609.37014 (ReDimNet2+). La red devuelve un vector de 192 valores float, el denominado embedding de voz, a partir de audio muestreado a 16 kHz. En la tarjeta se menciona que el modelo original incluye pesos por etapa sometidos a softmax y convoluciones agrupadas con *stride*, que en esta conversión se reescriben como matrices densas y pesos de etapa normalizados. No se dispone en la información proporcionada de datos sobre el número de tokens, composición del dataset de entrenamiento, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO.

La conversión es puramente estructural y numérica: se ha eliminado la cabeza clasificadora usada durante el entrenamiento, se han plegado todas las capas BatchNorm que siguen a una convolución, y los tensores se han renombrado y reordenado para maximizar la localidad de memoria en ggml. El autor indica que las diferencias numéricas respecto al modelo original en PyTorch son despreciables, con un coseno de 0,9999 o mejor en clips de prueba. La extracción de características no está embebida en el grafo de la conversión: la información disponible especifica que las entradas esperadas son señales de 16 kHz con media cero y varianza unitaria, pre-énfasis de 0,97, ventanas Hamming de 25 ms con paso de 10 ms, 72 bandas mel, logaritmo y resta de la media por banda.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante: comparación de dos embeddings mediante similitud de coseno para determinar si corresponden al mismo locutor.
- Reconocimiento e identificación de hablante: comparación del embedding contra una base de perfiles o contra un clúster de hablantes.
- Segmentación y agrupación de hablantes (diarización) cuando se utiliza como extractor de características dentro de un pipeline con un algoritmo de clustering.
- Clasificación de audio y biometría de voz integrada en flujos de autenticación.
- Funciona sobre clips de duración variable; el autor reporta acuerdo con el modelo original en clips de entre 0,7 y 20 segundos.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Autenticación biométrica de voz en aplicaciones bancarias o de acceso: el modelo genera un embedding de 192 dimensiones a partir de la frase leída por el usuario, y el sistema calcula la similitud de coseno contra el embedding registrado para aceptar o rechazar la verificación; el peso de 0,1 GB y la salida compacta lo hacen adecuado para servicios de baja latencia.
- Sistemas de control de asistencia o registro horario con verificación de identidad: a partir de una grabación de 16 kHz se obtiene el embedding de cada intervención y se comprueba el parecido con el perfil del empleado, lo que permite añadir una capa biométrica a un flujo ya existente de audio.
- Diarización de reuniones y transcripciones: el modelo actúa como extractor de características por segmento y un algoritmo de clustering agrupa los embeddings; así se etiqueta quién ha hablado en cada tramo de una reunión grabada.
- Detección de fraude por suplantación en centros de atención telefónica: se compara en tiempo real el embedding del llamante con el de clientes conocidos para señalar posibles suplantaciones o identificar reincidentes.
- Indexación y búsqueda por voz en archivos de audio: los embeddings se almacenan junto a metadatos y permiten recuperar los clips correspondientes a un mismo locutor sin necesidad de transcripción previa.
- Control de acceso a espacios o dispositivos con huella vocal: el modelo se integra como extractor en un microcontrolador o servicio local usando ggml, con la compuerta de acceso basada en la similitud de coseno frente al embedding enrrolado.
- Evaluación y anonimización de datasets de voz: los embeddings permiten agrupar y analizar la composición de hablantes de un corpus de audio, así como detectar duplicados o hablantes solapados entre particiones de entrenamiento y test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra exacta; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella de memoria en pesos es del orden de centenares de megabytes y el modelo cabe con holgura en cualquier GPU actual.
- GPU recomendadas: cualquier GPU consumer o de datacenter; no se especifican modelos concretos en la información disponible, pero el tamaño reducido del repositorio sugiere que una RTX 3060, RTX 4090, A100 o H100 son más que suficientes para una sola instancia.
- Cabe en GPU consumer: sí; el tamaño de los pesos (≈0,1 GB) permite ejecutarlo en tarjetas de gama baja e incluso en CPU.
- Opciones de despliegue: la conversión está pensada para ggml, lo que facilita su uso en llama.cpp y en entornos con esta biblioteca; también se pueden cargar los safetensors en PyTorch para inferencia directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de benchmarks para establecer una comparativa con alternativas de la misma familia (por ejemplo, otras variantes de ReDimNet2 o de ReDimNet). La información disponible solo permite señalar que este repositorio es una conversión de lab260/redimnet2-plus a safetensors y ggml, por lo que la comparativa natural es frente al modelo original: este comparte pesos y calidad de embedding (coseno ≥0,9999) y se distingue por el formato de almacenamiento y la preparación para ggml.

| Modelo | Parametros | Contexto | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maximksn/redimnet2-plus-safetensors | no disponible | no aplica (audio de 16 kHz) | 192 float | Apache 2.0 | Hugging Face |
| lab260/redimnet2-plus (original) | no disponible | no aplica | 192 float | Apache 2.0 | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un fichero "drop-in" para el código original de PyTorch: el proceso de extracción de características (16 kHz, media cero, varianza unitaria, pre-énfasis 0,97, ventanas Hamming de 25 ms con paso de 10 ms, 72 bandas mel, logaritmo y centrado por banda) debe implementarse o documentarse correctamente antes de usar el modelo.
- Los embeddings están pensados para comparación de similitud; el modelo no ofrece una decisión final de aceptación o rechazo ni umbrales calibrados, que deben definirse según la aplicación.
- Riesgo de errores de verificación en condiciones adversas (ruido, canales de telefonía, cambio de dispositivo) sin información disponible sobre pruebas de robustez en la tarjeta.
- La información no especifica la composición de los datos de entrenamiento ni sesgos demográficos por edad, sexo, acento o lengua; estos datos deben evaluarse por cuenta del integrador antes de usarlo en producción.
- No hay métricas de benchmarks publicadas para esta conversión, por lo que el rendimiento de verificación debe medirse contra el propio conjunto de datos del proyecto.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la publicación de esta ficha; es una conversión reciente y no cuenta con validación externa.
- La licencia Apache 2.0 permite uso comercial siempre que se mantengan los avisos de copyright y la atribución correspondiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maximksn/redimnet2-plus-safetensors
- Modelo base: https://huggingface.co/lab260/redimnet2-plus (revisión `8c27e7129ed1f532062e82f507c172ef70a4cfe5`)
- Artículo ReDimNet2: https://arxiv.org/abs/2603.11841
- Artículo ReDimNet2+: https://arxiv.org/abs/2609.37014
