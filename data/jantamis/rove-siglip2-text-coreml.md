# JanTamis/rove-siglip2-text-coreml

## Resumen
Rove SigLIP2 Text CoreML es una conversión a Core ML del codificador de texto del modelo google/siglip2-base-patch16-256, publicada por JanTamis. No es un modelo generativo: es un extractor de características (feature-extraction) que transforma texto en un vector de 768 dimensiones para búsqueda semántica por similitud. Se usa en la aplicación Rove (gestor de archivos) para buscar fotos por contenido, emparejado con el codificador de imagen JanTamis/rove-siglip2-vision-coreml.

La conversión conserva solo el codificador de texto, dividido en dos artefactos: un programa Core ML en fp16 (SiglipText.mlmodelc) para macOS 14 o posterior, y una tabla de pesos cuantizada a int8 (words.bin) con una escala fp16 por cada grupo de 32 pesos. Se acompaña del tokenizador original sin cambios. El tamaño total del repositorio es de 0,4 GB y la licencia es Apache 2.0.

Su relevancia radica en que permite ejecutar inferencia local de embeddings de texto en Apple Silicon sin dependencias de red ni de frameworks de Python, con una ventana fija de 64 tokens y una entrada de tipo 1 x 64 x 768. Es un artefacto de despliegue muy específico, orientado a aplicaciones de escritorio macOS que necesiten recuperación multimodal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto SigLIP2), convertido a Core ML ML Program |
| Parametros totales | No disponible (modelo base SigLIP2 base; repo de 0,4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 tokens fijos, con relleno (padding) hasta 64 |
| Tipos de cuantizacion | fp16 (modelo Core ML); int8 con escala fp16 por grupo de 32 pesos en words.bin |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (.mlmodelc), words.bin, tokenizer.model |

## Arquitectura y entrenamiento
El modelo es el codificador de texto de google/siglip2-base-patch16-256, un transformer de tipo SigLIP2 con atención multimodal emparejada a un codificador de visión ViT-Base con parches de 16x16 y resolución 256. Esta publicación extrae únicamente la rama textual y la convierte a Core ML: las capas se compilan como ML Program en fp16, mientras que la tabla de palabras se almacena en words.bin con cuantización int8 y una escala fp16 por cada grupo de 32 pesos.

No se especifica el proceso de entrenamiento original ni los datos utilizados (número de tokens, composición del dataset, si hubo RLHF o DPO). Se trata de un artefacto de conversión con inferencia local en macOS 14 o superior. La entrada del grafo es un tensor float32 de forma 1 x 64 x 768 llamado embeds, y la salida es un tensor float32 de forma 1 x 768 llamado embedding, que no está normalizado. El texto se pasa a minúsculas, se termina con EOS y se rellena a 64 tokens con el tokenizador original.

## Capacidades
- Extracción de embeddings de texto largos fijados a 64 tokens, con salida de 768 dimensiones sin normalizar.
- Recuperación semántica texto-a-imagen cuando se combina con el codificador de visión emparejado (JanTamis/rove-siglip2-vision-coreml).
- Búsqueda por similitud vectorial (coseno o producto escalar tras normalizar) en catálogos de fotografías.
- Ejecución local en Apple Silicon mediante Core ML, sin servidor ni llamadas de red.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Un único idioma no determinado en la información disponible; procesamiento en minúsculas y truncado o relleno a 64 tokens.

## Casos de uso
- Búsqueda de fotos por contenido en un gestor de archivos de escritorio: el texto de consulta se vectoriza con SiglipText.mlmodelc y se compara con los embeddings almacenados de las imágenes mediante similitud coseno; es el escenario para el que se creó.
- Indexado fotográfico offline en macOS: los vectores de 768 dimensiones se precalculan una vez por imagen y se consultan con embeddings de texto generados localmente, sin coste de inferencia en la nube.
- Aplicaciones de escritorio con privacidad de datos: al ejecutarse como ML Program en Core ML, las consultas y las imágenes no salen del dispositivo, algo adecuado para catálogos personales.
- Enriquecimiento de metadatos y etiquetado automático: consultas como "perro en la playa" devuelven las imágenes más próximas, que pueden usarse para generar etiquetas sugeridas.
- Sistemas de recomendación de contenido visual: la similitud entre el embedding de texto y el de imagen sirve para ordenar resultados o construir filas "relacionado con".
- Prototipado de búsqueda multimodal en investigación: la pareja texto/visión en Core ML permite validar pipelines de retrieve antes de portarlos a entornos con GPU dedicada.
- Aplicaciones de accesibilidad: transcripción de consultas a vectores para localizar imágenes mediante descripciones de texto, con latencia local baja.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Repositorio total de 0,4 GB; el modelo Core ML en fp16 más la tabla int8 permiten inferencia en memoria unificada de Apple Silicon (M1 y posteriores recomendado por el requisito de macOS 14).
- Requisito de sistema operativo: macOS 14 o superior para el ML Program compilado.
- Viable en equipos consumer de Apple con memoria unificada; no aplica a GPU NVIDIA o AMD sin conversión adicional.
- Opciones de despliegue: ejecución nativa con Core ML en macOS; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste es una pasada del codificador de texto con 64 tokens.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JanTamis/rove-siglip2-text-coreml | No disponible | 64 tokens | Feature extraction de texto (Core ML) | Apache 2.0 | Hugging Face, requiere macOS 14 |
| google/siglip2-base-patch16-256 (original) | No disponible (base) | Segun modelo base | Emparejamiento multimodal texto-imagen | Apache 2.0 | Hugging Face, framework Python |
| JanTamis/rove-siglip2-vision-coreml | No disponible | No aplica | Feature extraction de imagen (Core ML) | No disponible | Hugging Face, emparejado |
| OpenAI CLIP ViT-B/16 | No disponible | 77 tokens | Texto-imagen | No disponible | Diferentes distribuciones |

## Limitaciones y advertencias
- No es un modelo generativo: solo produce embeddings; cualquier uso que requiera texto libre, razonamiento o agentes está fuera de alcance.
- Ventana fija de 64 tokens: las consultas más largas se truncarían; el tokenizador según la model card rellena a 64 tokens y pasa el texto a minúsculas.
- El embedding de salida no está normalizado, por lo que hay que normalizar antes de usar similitud coseno.
- Requiere macOS 14 o posterior y Apple Silicon para el ML Program; no es portable directamente a Linux o Windows.
- La tabla de pesos int8 con escala por grupo de 32 introduce cuantización adicional frente al modelo original fp16/fp32.
- No hay información de idiomas soportados; no se puede garantizar un comportamiento equivalente entre idiomas.
- No hay benchmarks públicos publicados, por lo que el impacto de la conversión en la calidad de recuperación no está cuantificado.
- Licencia Apache 2.0 del artefacto; el uso comercial queda condicionado a los términos Apache 2.0 y a la licencia del modelo base google/siglip2-base-patch16-256.
- Riesgo de falsos positivos en búsqueda semántica por similitud, sin trazabilidad de por qué una imagen se devuelve.

## Enlaces
- https://huggingface.co/JanTamis/rove-siglip2-text-coreml
- https://huggingface.co/google/siglip2-base-patch16-256
- https://huggingface.co/JanTamis/rove-siglip2-vision-coreml
