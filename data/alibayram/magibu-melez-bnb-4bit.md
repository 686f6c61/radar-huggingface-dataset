# alibayram/magibu-melez-bnb-4bit

## Resumen

Magibu Melez (bnb-4bit) es una versión cuantizada en 4 bits (formato NF4 mediante bitsandbytes) del modelo `alibayram/magibu-melez`, un modelo multimodal de tipo imagen-texto-a-texto con arquitectura híbrida Mamba/Mamba-3 y capacidades conversacionales. Lo desarrolla el usuario alibayram y se distribuye en Hugging Face bajo licencia Apache 2.0, con acceso restringido que exige aceptar las condiciones del repositorio.

El modelo está orientado a tareas de generación de texto y comprensión de imágenes en entornos conversacionales, con soporte declarado para turco (tr) e inglés (en). Su relevancia práctica radica en que la cuantización 4-bit reduce de forma sustancial el espacio de almacenamiento y los requisitos de memoria frente al modelo base, aunque el repositorio ocupa 21,7 GB y el recuento de parámetros no está verificado, por lo que no es posible inferir con fiabilidad el tamaño real de los pesos ni la VRAM necesaria.

La información pública disponible es limitada: no se documentan detalles de entrenamiento, benchmarks ni configuración de despliegue, y el número de descargas (2) y likes (0) indica un modelo recién publicado y con adopción prácticamente nula. Esta ficha refleja únicamente los datos verificables de la model card y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba / Mamba-3 (tags: mamba, mamba-3, hybrid) |
| Parametros totales | No disponible (recuento de parámetros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como híbrido con componentes Mamba y Mamba-3, lo que sugiere una combinación de capas de espacio de estados (SSM) con mecanismos de atención, en lugar de un transformer puramente atencional. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo acepta imágenes y texto como entrada y genera texto como salida. El repositorio requiere `custom_code`, es decir, código propio incluido en el repo para cargar la arquitectura con `trust_remote_code=True`.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá de la propia arquitectura híbrida y la cuantización NF4. El modelo base es `alibayram/magibu-melez`, y esta versión es una cuantización del mismo; tampoco se documenta el proceso de calibración de la cuantización ni qué capas se han cuantizado.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): el modelo recibe imágenes junto con instrucciones textuales.
- Razonamiento y respuesta a instrucciones en formato de diálogo (tag `conversational`).
- Capacidades de código, matemáticas, tool calling y agentes: no documentadas en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Capacidades de audio: no disponibles.
- Multilingüismo fuera de turco e inglés: no disponible.

## Casos de uso

- Descripción y etiquetado de imágenes en turco: el modelo puede recibir una imagen y generar una descripción textual en turco, útil para construir datasets anotados o sistemas de accesibilidad en ese idioma.
- Asistente conversacional multimodal en atención al cliente: integrado en un chat que recibe capturas de pantalla o fotos de productos y responde con texto, aprovechando el pipeline `image-text-to-text` y el formato conversacional.
- Extracción de información de documentos escaneados: dado que acepta imagen y texto, puede emplearse para transcribir o resumir contenidos de facturas, formularios o tickets en inglés y turco, siempre que la calidad de la cuantización 4-bit sea suficiente para la tarea.
- Prototipado de asistentes bilingües turco-inglés: el soporte declarado de ambos idiomas permite construir demos de chat que alternan entre las dos lenguas con entrada de imagen.
- Evaluación de arquitecturas SSM híbridas en investigación: al ser una implementación Mamba/Mamba-3 con código propio, sirve como banco de pruebas para estudiar el comportamiento de modelos híbridos cuantizados en tareas de visión-lenguaje.
- Despliegue en entornos con memoria limitada: la cuantización NF4 reduce el espacio de pesos respecto al modelo base, lo que facilita ejecutar el modelo en GPUs de gama media para pruebas internas, aunque el tamaño real de los pesos no está verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y el repositorio ocupa 21,7 GB, por lo que no es posible calcular la VRAM con fiabilidad.
- GPU recomendadas: no disponibles. Al tratarse de una cuantización 4-bit NF4, se requiere una GPU compatible con bitsandbytes (NVIDIA con soporte CUDA); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. La cuantización 4-bit apunta a reducir el consumo de memoria, pero sin el número de parámetros verificado no se puede afirmar que quepa en una RTX 4090 o similar.
- Opciones de despliegue: la librería declarada es `transformers` con `bitsandbytes` y `custom_code` (requiere `trust_remote_code=True`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama no son aplicables a pesos NF4 de bitsandbytes sin conversión adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alibayram/magibu-melez-bnb-4bit | Híbrida Mamba/Mamba-3, multimodal | No disponible | Apache 2.0 | Gated en Hugging Face | Cuantización NF4 del modelo base |
| alibayram/magibu-melez | Híbrida Mamba/Mamba-3, multimodal | No disponible | No disponible en esta ficha | Hugging Face | Modelo base sin cuantizar |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos equivalentes en la información proporcionada |

No se dispone de datos suficientes para comparar este modelo con alternativas de la misma categoría (modelos multimodales híbridos SSM/atención de tamaño similar), ya que no se han publicado parámetros, contexto ni resultados de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado principalmente en turco e inglés, es previsible un rendimiento inferior en otros idiomas, pero no hay evidencia publicada.
- Riesgo de alucinación: no evaluado. No hay benchmarks ni estudios de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el soporte multilingüe se limita a turco e inglés según los tags.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y exige aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Cuantización 4-bit NF4: puede degradar la calidad respecto al modelo base, especialmente en tareas de visión o razonamiento; no se documenta la pérdida de precisión.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; conviene auditar el código antes de usarlo en producción.
- Madurez: 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Tamaño del repositorio: 21,7 GB, lo que exige espacio en disco considerable incluso en versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-bnb-4bit
- Modelo base: https://huggingface.co/alibayram/magibu-melez
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
