# Nanthasit/sakthai-vision-7b

## Resumen

SakThai Vision 7B es un empaquetado en formato GGUF de LLaVA-1.5-7B orientado a inferencia local con llama.cpp, publicado por el usuario Nanthasit bajo la colección SakThai Model Family. No se trata de un fine-tune propio: el autor indica explícitamente que el modelo es obra de los creadores de LLaVA y que el repositorio solo redistribuye los pesos convertidos para su uso con llama.cpp, incluyendo el proyector multimodal necesario para el flujo de imagen a texto.

El paquete resuelve un problema práctico: disponer de un modelo visión-lenguaje de 7B parámetros ejecutable en CPU y en equipos sin GPU dedicada, con dos ficheros (un GGUF cuantizado en Q4_K_M de 4,1 GB y un mmproj en F16 de 624 MB). La arquitectura subyacente es LLaVA-1.5, basada en Llama 2 de 7B con un codificador visual y un proyector entrenado para alinear representaciones de imagen con el espacio de tokens del modelo de lenguaje.

Su relevancia actual es limitada pero concreta: es una alternativa ligera para prototipos offline de descripción de imágenes y respuesta visual a preguntas, aunque el propio autor advierte de que la tarjeta fue corregida, de que no hay resultados de evaluación para este build GGUF y de que no se ha probado en tailandés ni en tareas de tool calling de SakThai. Los metadatos del Hub listan 6.738.939.904 parámetros de pesos, 5.082 descargas y 1 like, con actualización el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (modelo de lenguaje Llama 2 7B + codificador visual y proyector multimodal) |
| Parametros totales | 6.738.939.904 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo de lenguaje; F16 para el mmproj (codificador de imagen y proyector) |
| Idiomas soportados | Inglés (en), tailandés (th), chino (zh) según metadatos; el autor indica que no se ha probado en tailandés |
| Licencia | Llama 2 Community License |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

LLaVA-1.5-7B combina un backbone de lenguaje Llama 2 de 7B parámetros con un codificador visual y un proyector que traduce las características de la imagen a representaciones compatibles con el modelo de lenguaje. El resultado se consume mediante el pipeline `image-text-to-text`, es decir, se introduce una imagen junto con una instrucción textual y el modelo genera una respuesta. Este repositorio no reentrena ni modifica el modelo: únicamente distribuye los pesos convertidos a GGUF, con el modelo de lenguaje cuantizado a Q4_K_M y el componente multimodal (mmproj) en F16, de modo que ambos ficheros deben cargarse conjuntamente con `llama-mtmd-cli`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas de este empaquetado. La model card corrige versiones anteriores que describían un supuesto fine-tune de Qwen2-VL-2B-Instruct y cuatro puntuaciones "verificadas"; el autor elimina ambas afirmaciones porque los ficheros son LLaVA-1.5-7B y no existían ficheros de resultados que respaldaran esas cifras. Tampoco se publican detalles del proceso de cuantización ni de evaluación del build GGUF.

## Capacidades

- Generación de texto a partir de imágenes: descripción, respuesta a preguntas sobre el contenido visual y conversación multimodal básica.
- Pipeline de imagen a texto (`image-text-to-text`) compatible con llama.cpp mediante el par de ficheros GGUF + mmproj.
- Ejecución local y offline en CPU, con la opción de usar GPU si está disponible en llama.cpp.
- Conversación con plantilla de chat estilo vicuna, según el ejemplo de uso proporcionado.
- Idiomas declarados en metadatos: inglés, tailandés y chino; el autor advierte de que no se ha probado en tailandés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento ni capacidades de audio.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones textuales de fotografías en equipos sin GPU dedicada, cargando el GGUF Q4_K_M y el mmproj con llama.cpp.
- Preguntas y respuestas visuales en escritorio: un usuario puede interrogar a la aplicación sobre el contenido de una imagen concreta usando `llama-mtmd-cli` y la plantilla de chat vicuna.
- Prototipado de pipelines de visión-lenguaje: sirve para validar flujos de imagen a texto antes de migrar a modelos mayores o a un despliegue en servidor.
- Procesamiento offline en entornos sin conectividad: al no requerir descarga en tiempo de inferencia ni servicio remoto, es adecuado para equipos aislados o con requisitos de privacidad.
- Etiquetado asistido de imágenes para conjuntos pequeños: puede generar borradores de descripciones o categorías que un humano revisa posteriormente.
- Evaluación comparativa de cuantizaciones: el fichero Q4_K_M permite medir el equilibrio entre tamaño (4,1 GB) y calidad percibida frente al modelo original en transformers.
- Integración en aplicaciones de escritorio con llama.cpp: la librería GGUF permite incrustar el modelo en herramientas nativas sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que este build GGUF no ha sido evaluado y remite a los resultados del proyecto LLaVA original para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje en Q4_K_M ocupa 4,1 GB y el mmproj en F16 ocupa 624 MB; el total de ficheros es de aproximadamente 4,7 GB, por lo que se recomienda al menos 5-6 GB de memoria disponible para cargar ambos componentes.
- GPU recomendadas: no se especifican en la información disponible; al ser un GGUF de llama.cpp es compatible con GPU con soporte de llama.cpp, pero no hay lista de modelos recomendados.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM, aunque no se documenta ninguna prueba concreta.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli`; el autor indica que los ficheros no cargan con `transformers` y que, para ese caso, debe usarse `llava-hf/llava-1.5-7b-hf`. No se mencionan vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: el autor indica que la inferencia serverless de Hugging Face no soportaba este repositorio cuando se comprobó en julio de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Vision 7B (este repo) | 6.738.939.904 | No disponible | Sin evaluación publicada para el build GGUF | Llama 2 Community License | GGUF en Hugging Face, 5.082 descargas |
| llava-hf/llava-1.5-7b-hf | 7B (modelo base) | No disponible | Resultados publicados por el proyecto LLaVA | Llama 2 Community License | Pesos originales en Hugging Face, compatibles con transformers |
| LLaVA-1.5-13B | 13B | No disponible | Resultados publicados por el proyecto LLaVA | Llama 2 Community License | Pesos originales en Hugging Face |

La comparativa se limita al modelo base y su variante de mayor tamaño, ya que la información proporcionada no incluye otros modelos comparables de la misma categoría. Este repositorio se distingue por ofrecer una conversión GGUF lista para llama.cpp, mientras que el modelo base requiere `transformers`.

## Limitaciones y advertencias

- Riesgo de alucinación visual: el autor advierte de que el modelo puede describir cosas que no están en la imagen, por lo que conviene verificar cualquier resultado importante.
- Texto pequeño y documentos densos: el modelo tiene dificultades con texto pequeño y documentos con mucha densidad de información.
- Idiomas no probados: aunque los metadatos listan tailandés y chino, el autor indica que no se ha probado en tailandés; el inglés es el idioma con soporte documentado.
- Tool calling no verificado: no se ha probado en tareas de tool calling de SakThai.
- Licencia: Llama 2 Community License, con restricciones de uso comercial y obligaciones de atribución según los términos de Meta; es necesario revisar el texto completo antes de un despliegue comercial.
- Compatibilidad: los ficheros no cargan con `transformers`; solo funcionan con llama.cpp y requieren ambos ficheros (GGUF y mmproj).
- Sin evaluación del build: no hay resultados de benchmarks para esta cuantización, por lo que la calidad real del Q4_K_M no está cuantificada.
- Historial de la tarjeta: versiones previas describían un fine-tune de Qwen2-VL-2B-Instruct y puntuaciones no respaldadas, corregidas por el autor; conviene tratar con cautela cualquier referencia externa a esas afirmaciones.
- Inferencia serverless de Hugging Face: no soportada según la comprobación del autor en julio de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nanthasit/sakthai-vision-7b
- Modelo base en Hugging Face: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Proyecto LLaVA: https://llava-vl.github.io/
- Licencia Llama 2: https://github.com/meta-llama/llama/blob/main/LICENSE
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
