# Anes-03/EmbeddingGemma-2-CoreML

## Resumen

EmbeddingGemma-2-CoreML es una conversión a Core ML de `google/embeddinggemma-2`, el modelo de embeddings multimodales de Google DeepMind, orientada a la búsqueda en dispositivo por contenido de imagen en iPhone e iPad. La publica el usuario Anes-03 y se utiliza en la aplicación NarraCam. El paquete `EG2Search.mlpackage` (iOS 18+) expone dos funciones que comparten la torre de texto: una de imagen (hasta 140 soft tokens, con 9 parches de 16×16 px) y otra de texto (hasta 64 tokens), ambas con salida de embedding de 256 dimensiones.

El modelo resuelve el problema de la búsqueda semántica multimodal sin conexión en dispositivos Apple: al fijar todas las formas de entrada, la inferencia se ejecuta en el Neural Engine con un coste aproximado de 0,2 s por imagen en un iPhone 15 Pro Max, incluso en segundo plano. Los pesos se almacenan en 8 bits lineal (simétrico, por canal) y el cálculo se realiza en float16, con una precisión de coseno ≥ 0,999 frente a la referencia en PyTorch float32.

Su relevancia radica en que demuestra que un modelo de embeddings de Google puede desplegarse íntegramente en el Neural Engine con precisión prácticamente idéntica a la referencia, aunque con alcance limitado: no incluye las torres de audio y vídeo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de imagen y torre de texto compartiendo torre de texto), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto limitada a 64 tokens; imagen hasta 140 soft tokens) |
| Tipos de cuantizacion | Pesos en 8 bits lineal simétrico por canal; cálculo en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`EG2Search.mlpackage`), más `tokenizer.json` y `tokenizer_config.json` sin cambios respecto al modelo base |

## Arquitectura y entrenamiento

Se trata de una conversión del modelo `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`) a Core ML mediante `coremltools 9`. El paquete contiene dos funciones que comparten la torre de texto: `image`, que acepta una imagen de hasta 140 soft tokens (9 parches de 16×16 px) y devuelve un embedding de forma [1, 256]; y `text`, que acepta una consulta de hasta 64 tokens con el prefijo `task: search result | query: …` y devuelve igualmente un embedding [1, 256]. Las salidas se obtienen por mean-pooling y se truncan a 256 dimensiones mediante Matryoshka; es necesario normalizarlas antes de comparar.

Todas las formas son fijas para que el modelo se ejecute en el Neural Engine. El llamador debe preparar las entradas dependientes de la imagen (parches, posiciones, tablas rotatorias, máscaras, pooling 3×3 y colocación de tokens), cuyo diseño está documentado en el script de conversión (`scripts/photo-content-search/convert_embeddinggemma2_coreml.py`, dentro del código fuente de NarraCam). La implementación en PyTorch sigue el port de la librería `EmbeddingGemma2Swift`. No se han publicado detalles sobre el entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica (consultas de hasta 64 tokens).
- Extracción de características de imagen para búsqueda por contenido visual (hasta 140 soft tokens por imagen).
- Búsqueda multimodal imagen-texto en un mismo espacio de embeddings de 256 dimensiones.
- Ejecución completamente en dispositivo en iOS 18+ sobre el Neural Engine.
- Inferencia en segundo plano con un coste aproximado de 0,2 s por imagen en iPhone 15 Pro Max.
- Soporte de prefijos de tarea (`task: search result | query: …`) para orientar el embedding.
- No incluye torres de audio ni de vídeo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Búsqueda de fotos por contenido en apps de iOS: la función `image` genera un embedding de 256 dimensiones por foto y la función `text` genera el embedding de la consulta; comparando ambos con similitud coseno tras normalizar se obtiene búsqueda semántica sin conexión en el dispositivo.
- Clasificación y agrupación de galerías locales: al ejecutar la inferencia en segundo plano (0,2 s por imagen en iPhone 15 Pro Max), se pueden indexar colecciones grandes de fotos durante la carga o en tareas de mantenimiento sin bloquear la interfaz.
- Filtrado previo en pipelines de visión en servidor: el modelo puede actuar como extractor ligero de características para descartar imágenes irrelevantes antes de pasar a modelos más pesados, aprovechando su salida de 256 dimensiones.
- Recomendación visual en aplicaciones de moda o productos: se indexan catálogos mediante embeddings de imagen y se recuperan artículos similares a partir de una foto tomada por el usuario o de una consulta textual.
- Búsqueda de documentos escaneados o capturas: la torre de texto permite consultas cortas (hasta 64 tokens) sobre metadatos o descripciones asociadas a imágenes, útil en gestores de archivos móviles.
- Prototipado de recuperación multimodal en macOS/iOS: al ser un paquete Core ML con formas fijas, se integra directamente en Xcode y permite validar flujos de búsqueda sin depender de servicios en la nube.
- Aplicaciones de privacidad estricta: al no requerir conexión ni enviar datos a servidores, encaja en escenarios donde las imágenes no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la fidelidad numérica de la conversión: similitud coseno ≥ 0,999 frente a la referencia en PyTorch float32 y frente a la implementación MLX de `EmbeddingGemma2Swift`.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 0,5 GB; los pesos están en 8 bits lineal, por lo que la huella en memoria es del orden de cientos de MB (no se especifica el tamaño exacto en la información disponible).
- GPU recomendadas: no aplica GPU de escritorio; el destino es el Neural Engine de Apple (iOS 18+). Se ha medido en iPhone 15 Pro Max (aproximadamente 0,2 s por imagen).
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con iOS 18+; no se documenta compatibilidad con GPU de consumo NVIDIA/AMD.
- Opciones de despliegue: paquete Core ML (`EG2Search.mlpackage`) integrado en apps iOS mediante Xcode; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 0,2 s por imagen en iPhone 15 Pro Max, también en segundo plano; no se documenta throughput para texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-CoreML (esta ficha) | no disponible | texto 64 tokens; imagen 140 soft tokens | coseno ≥ 0,999 frente a PyTorch float32; ~0,2 s/imagen en iPhone 15 Pro Max | Apache 2.0 | Hugging Face (Core ML) |
| google/embeddinggemma-2 | no disponible | no disponible | referencia del modelo base | Apache 2.0 | Hugging Face |
| EmbeddingGemma2Swift | no disponible | no disponible | implementación MLX de referencia citada por el autor | no disponible | GitHub (Obscyra-app) |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de embeddings multimodales (por ejemplo, CLIP o SigLIP).

## Limitaciones y advertencias

- No incluye las torres de audio y vídeo del modelo base, por lo que no sirve para búsqueda sobre esos formatos.
- Las formas de entrada son fijas: texto limitado a 64 tokens e imagen a 140 soft tokens (9 parches de 16×16 px); entradas más largas deben recortarse o dividirse.
- El llamador debe preparar manualmente las entradas dependientes de la imagen (parches, posiciones, tablas rotatorias, máscaras, pooling 3×3 y colocación de tokens), lo que aumenta la complejidad de integración.
- Los embeddings deben normalizarse antes de comparar; omitirlo sesga la similitud coseno.
- La cuantización a 8 bits introduce una pequeña desviación frente a float32 (coseno ≥ 0,999), aceptable para búsqueda pero no idéntica a la referencia.
- Es una conversión no oficial: no está afiliada ni respaldada por Google.
- No se documentan sesgos conocidos ni idiomas soportados; la información sobre el modelo base es escasa.
- Restricción de plataforma: requiere iOS 18+ y ejecución en Neural Engine; no se documenta soporte en otros sistemas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anes-03/EmbeddingGemma-2-CoreML
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Implementación Swift/MLX de referencia: https://github.com/Obscyra-app/EmbeddingGemma2Swift
