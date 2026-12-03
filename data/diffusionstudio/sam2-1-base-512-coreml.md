# diffusionstudio/sam2.1-base-512-coreml

## Resumen

SAM 2.1 base-plus 512 px Core ML es una conversión a Core ML del modelo Segment Anything Model 2.1 (SAM 2.1) de Meta, en su variante hiera-base-plus, realizada por el equipo de Diffusion Studio. El modelo original resuelve la segmentación y el seguimiento de objetos en vídeo a partir de indicaciones geométricas (puntos o cajas) sobre el primer fotograma, y esta versión lo empaqueta en cinco programas Core ML de formas fijas optimizados para ejecutarse en Apple Silicon con macOS 15 o superior.

La particularidad de esta conversión es que no se distribuye como un único grafo monolítico, sino como cinco subprogramas independientes (vision_encoder, mask_decoder, memory_encoder, memory_attention y pointer_position) que el integrador debe orquestar manualmente para reproducir el bucle de seguimiento de SAM 2.1. Los cálculos internos se realizan en fp16 y las entradas y salidas se exponen en fp32, lo que reduce el peso del repositorio a unos 0,2 GB.

Es relevante para desarrolladores que necesiten segmentación y tracking de vídeo en local sobre hardware Apple sin depender de CUDA ni de servicios en la nube, a costa de asumir una integración más laboriosa y de limitaciones estrictas de resolución y número de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (vision transformer jerárquico Hiera + memory attention + mask decoder), convertido a Core ML |
| Parametros totales | no disponible (el modelo base es facebook/sam2.1-hiera-base-plus; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 7 memorias de fotogramas previos |
| Tipos de cuantizacion | fp16 en cómputo interno, fp32 en entradas y salidas; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes Core ML (.mlpackage/.mlmodelc) con constants.json de dimensiones |
| Resolucion de entrada | 512 × 512 (fotograma estirado) |
| Salida de máscara | logits de 128 × 128 |
| Puntos de prompt | 16 filas de (x, y, etiqueta) |
| Requisito de sistema | macOS 15 o superior |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 de Meta en la variante hiera-base-plus, un transformer de visión con backbone jerárquico Hiera que produce características multiescala (strides 4, 8 y 16) más un vector semilla. Sobre esa representación opera un decodificador de máscaras que combina las características con las indicaciones del usuario (puntos positivos, negativos y esquinas de caja) para generar una máscara en forma de logits de 128 × 128, junto con una puntuación de calidad (score) e IoU. Para el seguimiento en vídeo, un codificador de memoria condensa el estado del objeto en cada fotograma y una atención de memoria lo propaga a fotogramas posteriores, manteniendo una tabla temporal de 7 memorias.

La conversión de Diffusion Studio fija todas las formas y divide el grafo en cinco programas Core ML: vision_encoder (fotograma a características multiescala), mask_decoder (características y puntos a máscara), memory_encoder (características, máscara y score a memoria), memory_attention (características y memorias a características del fotograma actual) y pointer_position (distancias normalizadas a posiciones de puntero). El fotograma se estira a 512 × 512 y la normalización se realiza dentro del propio programa. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo ajuste por refuerzo o preferencias; esos datos pertenecen a la model card original de facebook/sam2.1-hiera-base-plus.

## Capacidades

- Segmentación de objetos en imagen a partir de puntos positivos, puntos negativos o cajas delimitadoras.
- Seguimiento de un único objeto a lo largo de un vídeo, propagando la máscara fotograma a fotograma mediante memoria temporal.
- Generación de máscaras como logits de 128 × 128, con puntuación de confianza e IoU por objeto.
- Gestión de hasta 16 puntos de prompt por fotograma, con etiquetas que distinguen punto interior, punto exterior y esquinas de caja.
- Mantenimiento de una tabla temporal de 7 memorias para el objeto seguido.
- Ejecución en fp16 sobre Apple Silicon mediante Core ML, sin dependencia de CUDA.
- No soporta tool calling, function calling, agentes, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Rotoscopia y extracción de máscaras en edición de vídeo: el integrador selecciona el objeto en el primer fotograma con un punto o una caja y el modelo propaga la máscara por el resto de la secuencia, lo que permite generar mates alfa sin trabajo manual fotograma a fotograma.
- Efectos de sustitución de fondo en aplicaciones de escritorio para macOS: al ejecutarse en Core ML sobre Apple Silicon, la segmentación puede correr en local dentro de una app nativa sin enviar vídeo a servidores externos.
- Seguimiento de sujetos en herramientas de análisis deportivo: el modelo mantiene la máscara de un jugador o un balón a lo largo de la grabación, lo que facilita métricas de posición y trayectoria.
- Anotación asistida de datasets de visión: un anotador marca el objeto una sola vez y el modelo prellena las máscaras de los fotogramas siguientes, reduciendo el coste de etiquetado en proyectos de detección y segmentación.
- Edición de vídeo para redes sociales en pipelines de Diffusion Studio: al estar empaquetado para el mismo entorno que la herramienta del autor, encaja en flujos de composición donde se necesita aislar un objeto para aplicar color, desenfoque o recorte.
- Prototipado de investigación en segmentación de vídeo sin GPU NVIDIA: equipos con portátiles Apple pueden reproducir el bucle de SAM 2.1 en local, útil para validar ideas antes de escalar a hardware con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de J&F, IoU ni latencias medidas, y tampoco se aportan comparaciones con el modelo original en PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está pensado para memoria unificada de Apple Silicon; el repositorio ocupa 0,2 GB, pero el consumo en ejecución no se documenta.
- GPU recomendadas: cualquier Mac con Apple Silicon y macOS 15 o superior; no se especifican modelos mínimos de chip (M1, M2, M3, M4).
- Cabe en GPU de consumo: sí, en el sentido de que está diseñado para GPUs integradas de Apple; no está pensado para GPUs discretas NVIDIA o AMD.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se ofrecen variantes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria temporal | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusionstudio/sam2.1-base-512-coreml | no disponible (base hiera-base-plus) | 7 memorias de fotogramas | 512 × 512 fijo | Apache 2.0 | Core ML, macOS 15 |
| facebook/sam2.1-hiera-base-plus | no disponible en la información | memoria temporal de SAM 2.1 | resolución flexible | Apache 2.0 | PyTorch, Hugging Face |
| SAM 2 original (facebook/sam2-hiera-*) | no disponible en la información | memoria temporal de SAM 2 | resolución flexible | Apache 2.0 | PyTorch, Hugging Face |

La comparación se limita a la familia SAM 2 porque la información disponible no incluye datos de otros segmentadores de vídeo comparables (por ejemplo, variantes de tracking con máscaras de otros autores) ni métricas que permitan contrastar rendimiento.

## Limitaciones y advertencias

- El modelo sigue un único objeto por secuencia; no está diseñado para segmentar varios objetos simultáneamente en el mismo grafo.
- La resolución de entrada está fija en 512 × 512 y el fotograma se estira, lo que puede distorsionar objetos con relaciones de aspecto muy alejadas de 1:1.
- La máscara de salida es de 128 × 128 logits, por lo que los bordes finos requieren postprocesado y reescalado.
- Solo funciona en macOS 15 o superior sobre Apple Silicon; no hay variantes para Linux, Windows ni GPUs NVIDIA.
- La integración exige orquestar manualmente cinco programas Core ML y respetar el contrato de formas y etiquetas de puntos descrito en la model card; un uso incorrecto de las filas de memoria o de las etiquetas produce resultados erróneos.
- No se documentan sesgos específicos, pero al ser un modelo visual hereda los sesgos del dataset de entrenamiento original de SAM 2.1, no detallado en esta conversión.
- Riesgo de alucinación de máscaras: en fotogramas con oclusiones, movimiento rápido o cambios de iluminación, el seguimiento puede derivar y mantener una máscara incorrecta sin aviso explícito más allá del score e IoU.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base facebook/sam2.1-hiera-base-plus y de los datos con los que se entrenó.
- El autor no publica métricas de calidad ni latencias, por lo que cualquier despliegue en producción debería validarse con un conjunto propio antes de asumir un rendimiento concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diffusionstudio/sam2.1-base-512-coreml
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Diffusion Studio: https://diffusion.studio
- Repositorio de Diffusion Studio (carpeta crates/segmenter con convert.py): no disponible en la información proporcionada
- Paper de SAM 2: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
