# EIDORA/SigLIP_Base_Video

## Resumen

SigLIP Base Video es una adaptación del codificador visual de `google/siglip-base-patch16-224` publicada por EIDORA dentro de su catálogo de modelos en formato ONNX. No se trata de un modelo de vídeo entrenado de forma específica, sino de un pipeline de extracción de características que aplica el encoder de imágenes SigLIP de forma independiente a ocho fotogramas muestreados de un clip y combina los vectores resultantes en un único embedding de 768 dimensiones que representa el contenido visual del fragmento.

El modelo resuelve el problema de obtener representaciones vectoriales de vídeo reutilizando un encoder imagen-texto ya entrenado, sin necesidad de entrenamiento temporal adicional. Es relevante para tareas de búsqueda y comparación de contenido visual en clips cortos, recuperación de escenas y agrupación de material audiovisual, siempre que no se requiera modelado de movimiento ni información de audio.

La arquitectura subyacente es un vision transformer SigLIP Base con parches de 16 píxeles y resolución de entrada de 224 × 224. El paquete se distribuye como grafo ONNX (opset 17) de aproximadamente 372 MB, con licencia Apache-2.0 y soporte declarado para los execution providers CUDA, CPU y CoreML de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP Base (parches 16, 224 × 224) con pooling de fotogramas |
| Parametros totales | no disponible (el paquete ONNX ocupa ~372 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; por defecto 8 fotogramas de los primeros 2 segundos del clip |
| Tipos de cuantizacion | no disponible; el paquete se distribuye en float32 |
| Idiomas soportados | no disponible (el encoder procede de pares imagen-texto en inglés de WebLI) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), tensor de entrada `pixel_values` float32 `[1, 8, 3, 224, 224]`, salida `embedding` float32 `[1, 768]` |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador visual de SigLIP Base, un transformer de visión con parches de 16 × 16 píxeles y resolución de 224 × 224, originalmente entrenado por Google con el objetivo de aprendizaje sigmoide por pares sobre pares imagen-texto en inglés extraídos de WebLI, tal como se describe en el paper *Sigmoid Loss for Language Image Pre-Training* (ICCV 2023). EIDORA congela ese encoder y lo aplica de forma independiente a cada uno de los ocho fotogramas muestreados, sin ningún entrenamiento temporal adicional ni ajuste fino sobre vídeo.

El pipeline de preprocesado decodifica los fotogramas en RGB, los estira a 224 × 224 con interpolación bicúbica, reescala los píxeles por 1/255 y normaliza con media y desviación estándar de 0,5 en los tres canales, organizando el tensor en formato BTCHW. Cada vector de fotograma se normaliza L2, se promedia entre los ocho fotogramas y el resultado se vuelve a normalizar L2, de modo que la comparación entre clips se realiza mediante similitud coseno. Cuando el vídeo termina antes de completar el muestreo, se repite el último fotograma disponible. El checkpoint base está fijado a la revisión `7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed`.

## Capacidades

- Extracción de un embedding visual de 768 dimensiones por fragmento de vídeo, apto para similitud coseno.
- Comparación de contenido visual entre clips cortos (escenas, planos, material de archivo).
- Procesamiento de múltiples contenedores de vídeo: MP4, M4V, MOV, MKV, WebM, AVI, MPG/MPEG, TS, MTS y M2TS, con soporte de códec dependiente del decodificador instalado.
- Configuración ajustable del preprocesado: posición del extracto, tiempo de inicio personalizado, duración, modo de redimensionado, interpolación, posición de recorte y tamaño del lado corto.
- Ejecución mediante ONNX Runtime con execution providers CUDA, CPU y CoreML declarados.
- No soporta audio, subtítulos, transcripciones ni modelado temporal del movimiento.
- No genera texto ni realiza tool calling, function calling ni razonamiento multi-step; es exclusivamente un extractor de características.

## Casos de uso

- Búsqueda y recuperación de escenas en archivos audiovisuales: indexar cada clip corto con su vector de 768 dimensiones y recuperar por similitud coseno los fragmentos visualmente parecidos a una consulta de referencia.
- Deduplicación y agrupación de material de archivo: agrupar clips de filmotecas o hemerotecas que comparten composición o contenido visual, filtrando duplicados antes de la catalogación manual.
- Detección de contenido repetido en pipelines de moderación: comparar fotogramas clave de vídeos subidos por usuarios contra un catálogo de referencia para identificar reutilización de material.
- Organización automática de colecciones de vídeo: generar clusters de escenas por similitud visual para construir líneas temporales o agrupaciones temáticas en herramientas de gestión de medios.
- Prefiltrado en sistemas de recomendación visual: reducir el espacio de candidatos comparando embeddings de clips antes de aplicar modelos más costosos de ranking.
- Análisis de material documental y noticiarios: comparar fragmentos de archivo para localizar planos recurrentes o verificar la procedencia visual de un clip, teniendo en cuenta que el pooling descarta el orden de los fotogramas.
- Extracción de características para pipelines de aprendizaje automático posteriores: usar los embeddings como entrada de clasificadores o modelos de clustering entrenados sobre representaciones visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa aproximadamente 372 MB en float32; con overhead de activaciones para un lote de 8 fotogramas a 224 × 224, se puede ejecutar con menos de 2 GB de VRAM en la práctica.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime (por ejemplo, RTX 3060 en adelante); también funciona en CPU y en CoreML en hardware Apple.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM disponible.
- Opciones de despliegue: ONNX Runtime con execution providers CUDA, CPU o CoreML; el paquete está pensado para la aplicación EIDORA (versión mínima 0.3.0), no se documenta integración directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependerán del hardware, del decodificador de vídeo y del número de clips procesados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/SigLIP_Base_Video | no disponible (~372 MB ONNX) | 8 fotogramas de 224 × 224 | Vídeo (encoder de imagen + pooling) | Apache-2.0 | Hugging Face, formato ONNX |
| google/siglip-base-patch16-224 | no disponible | 1 imagen de 224 × 224 | Imagen-texto | Apache-2.0 | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 1 imagen de 224 × 224 | Imagen-texto | MIT (pesos) | Hugging Face, múltiples formatos |
| VideoMAE / Videoclip | no disponible | secuencias de vídeo | Vídeo con modelado temporal | varía según checkpoint | Hugging Face |

La diferencia principal frente a CLIP o al SigLIP original es que esta adaptación produce un vector por clip en lugar de por imagen, pero sin aprendizaje temporal: el orden de los fotogramas se pierde en el pooling. Frente a modelos específicos de vídeo como VideoMAE, carece de modelado de movimiento y de audio.

## Limitaciones y advertencias

- El pooling por media descarta el orden de los fotogramas, por lo que no captura movimiento, dirección ni evolución temporal de la escena.
- No procesa audio, subtítulos ni transcripciones; solo el contenido visual de los fotogramas.
- Por defecto solo analiza los primeros dos segundos del clip; para representar fragmentos más largos hay que preparar clips separados.
- El encoder base se entrenó con pares imagen-texto en inglés de WebLI, lo que puede introducir sesgos culturales y de representación en los embeddings.
- Riesgo de que clips visualmente similares pero sin relación real (mismo encuadre, mismo tipo de plano) se agrupen como parecidos; la similitud coseno no establece procedencia ni cronología.
- La distorsión de relación de aspecto, los bordes, los intertítulos y los artefactos de compresión influyen en la similitud entre clips.
- El soporte de códecs depende del decodificador instalado, no solo de la extensión del archivo.
- La lista de execution providers declarados no garantiza que todos hayan sido probados en todas las plataformas.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse la atribución y los avisos aplicables del checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/SigLIP_Base_Video
- Checkpoint base: https://huggingface.co/google/siglip-base-patch16-224
- Revisión fijada del checkpoint base: https://huggingface.co/google/siglip-base-patch16-224/blob/7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed/README.md
- Paper SigLIP: https://arxiv.org/abs/2303.15343
- Web de EIDORA: https://www.eidora.org/
