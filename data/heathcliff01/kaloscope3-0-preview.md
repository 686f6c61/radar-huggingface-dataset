# heathcliff01/Kaloscope3.0-preview

## Resumen

Kaloscope 3.0 Preview es un modelo de visión por computador orientado a la identificación de artistas de ilustración anime, la extracción de representaciones visuales y la recuperación de estilos. Lo desarrolla el usuario heathcliff01 y se construye sobre DINOv3 ViT-B/16 (pesos preentrenados LVD-1689M), al que se añade un cabezal de proyección que produce vectores de 256 dimensiones para búsqueda por similitud coseno. El modelo aprende representaciones mediante aprendizaje de similitud sobre pares de imágenes del mismo artista con proximidad temporal, en lugar de una clasificación cerrada clásica.

La versión Preview corresponde al checkpoint óptimo del paso 46.000 de un entrenamiento completo sobre 6.569.159 imágenes de Danbooru2026. Además del modelo de representación original, se publica una variante v1 con un cabezal lineal de clasificación entrenado sobre el backbone congelado que cubre 44.129 clases de artista. El modelo es relevante para quienes construyen sistemas de búsqueda visual, recomendación de ilustradores o indexación de galerías de arte digital, porque permite extraer vectores reutilizables y ampliar índices con nuevas imágenes sin reentrenar el backbone.

El repositorio ocupa 1,2 GB y la licencia es la de DINOv3 (licencia "other"), lo que condiciona su uso comercial. El modelo declara únicamente el idioma chino en sus metadatos, aunque su naturaleza es puramente visual y no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 con cabezal de proyección lineal (Linear 1536→1536, GELU, Linear 1536→256) |
| Parametros totales | 88.423.938 (modelo de representación); 156.250.211 con cabezal de clasificación de 44.129 clases |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 512×512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (según metadatos; el modelo es visual y no procesa lenguaje) |
| Licencia | other (licencia DINOv3, ver LICENSE.md) |
| Formato de pesos | safetensors (repo); checkpoints de entrenamiento en best.pt |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer DINOv3 ViT-B/16 preentrenado con LVD-1689M. La representación de imagen se obtiene concatenando el token CLS con la media de los tokens de parche, dando 1536 dimensiones, que se proyectan a 256 dimensiones mediante un cabezal lineal con GELU. La entrada es RGB con el lado corto escalado a 512 y recorte central a 512×512; la normalización ImageNet se aplica dentro del codificador. Solo se entrenaron los últimos cuatro bloques Transformer (8–11) y la capa de normalización final, junto con el cabezal de proyección.

El entrenamiento usó 8 GPU NVIDIA H100 de 80 GB en precisión BF16 mixta, con batch de 256 por tarjeta y un pool global de 2.048 pares, optimizador AdamW, learning rate de 2e-5 para el backbone y 2e-4 para el cabezal, weight decay 0,05, gradient clipping 1,0 y 1.000 pasos de warmup. Se empleó una pérdida sigmoide por pares con temperatura y sesgo aprendibles sobre similitud coseno. Los positivos son pares del mismo artista con diferencia de fecha de publicación no superior a 365 días y distinto grupo de obra; los negativos son de distinto artista y distinto grupo de obra. El entrenamiento completo duró unas 32 horas y se detuvo por meseta en el paso 52.000, seleccionándose el paso 46.000 por Hit@10 temporal macro-promediado por artista en el conjunto de desarrollo.

## Capacidades

- Extracción de características visuales de ilustraciones anime: genera vectores de 256 dimensiones L2-normalizados aptos para búsqueda por similitud coseno.
- Recuperación de imágenes similares (image-retrieval) sobre galerías indexadas.
- Identificación de artista mediante votación kNN sobre la galería de referencia (sin cabezal entrenado).
- Clasificación cerrada de artista con el cabezal v1 de 44.129 clases (variante separada).
- Agrupamiento de estilos mediante KMeans esférico sobre los vectores de 256 dimensiones.
- Extracción de características de imagen de propósito general (image-feature-extraction) heredada de DINOv3.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- Capacidades multilingües no aplicables; los metadatos declaran solo zh.

## Casos de uso

- Búsqueda inversa de ilustraciones: indexar una galería con los vectores de 256 dimensiones y recuperar las imágenes más similares a una consulta mediante similitud coseno, aprovechando que la representación está optimizada para agrupar por artista.
- Identificación de artista en una imagen nueva: usar votación kNN ponderada por similitud con k=5 sobre una galería etiquetada, opción que el autor señala como punto de partida para validación en aplicaciones.
- Enriquecimiento de catálogos: asignar automáticamente un artista candidato a imágenes sin etiquetar usando el cabezal v1 de 44.129 clases, con revisión humana posterior.
- Agrupación y curación de colecciones: aplicar KMeans esférico sobre los vectores para organizar grandes volúmenes de ilustraciones por similitud visual y detectar estilos afines.
- Sistemas de recomendación de ilustradores: dado el historial de imágenes que le gustan a un usuario, recuperar artistas con representaciones cercanas en el espacio de 256 dimensiones.
- Detección de duplicados y near-duplicates: comparar vectores L2-normalizados para localizar imágenes repetidas o variantes de una misma obra en una plataforma.
- Moderación y trazabilidad de contenido: indexar obras y localizar su origen o artista probable para verificar atribuciones y derechos.

## Benchmarks y rendimiento

Resultados del vector de proyección de 256 dimensiones en el paso 46.000, sobre conjunto de desarrollo fijo, con similitud coseno:

| Métrica | Resultado |
|---|---:|
| Recuperación de artista Top-1, galería convencional | 95,23% |
| Recuperación de artista Top-1, contenido cruzado | 83,29% |
| Hit@10 temporal, galería convencional | 96,50% |
| Hit@1 temporal, contenido cruzado | 60,86% |
| Hit@10 temporal macro-promediado por artista, contenido cruzado (criterio de selección) | 87,78% |

Comparación con el backbone DINOv3 sin ajuste en el mismo panel:

| Métrica | DINOv3 original (1536D) | Kaloscope 3.0 (256D) |
|---|---:|---:|
| Top-1 artista, galería convencional | 31,85% | 95,23% |
| Top-1 artista, contenido cruzado | 10,38% | 83,29% |
| Hit@10 temporal macro, contenido cruzado | 18,18% | 87,78% |

Votación kNN (256D), precisión de artista:

| k | Convencional uniforme | Convencional ponderada | Contenido cruzado uniforme | Contenido cruzado ponderada |
|---:|---:|---:|---:|---:|
| 1 | 95,23% | 95,23% | 83,29% | 83,29% |
| 5 | 95,99% | 96,45% | 82,15% | 84,08% |
| 10 | 96,10% | 96,60% | 78,63% | 83,55% |
| 20 | 95,59% | 96,65% | 70,89% | 81,62% |

KMeans esférico con 512 clústeres (media de tres semillas):

| Representación | ARI artista | AMI artista | Precisión tras mapeo de clúster |
|---|---:|---:|---:|
| DINOv3 original, 1536D | 0,1026 | 0,1781 | 13,78% |
| Backbone principal, 1536D | 0,5997 | 0,6977 | 70,33% |
| Proyección principal, 256D | 0,7670 | 0,8343 | 82,78% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de representación tiene unos 88 millones de parámetros; en BF16 requiere aproximadamente 0,2 GB de pesos, y en FP32 unos 0,35 GB. Con activaciones y batch pequeño cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en lote pequeño; para extracción masiva se recomiendan A100, H100 o RTX 4090 por throughput.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: el repo entrega safetensors, por lo que puede cargarse con PyTorch y Transformers; el código de referencia está en el repositorio kaloscope-dinov3. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salida | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kaloscope 3.0 Preview | 88,4 M (representación); 156,3 M con clasificador | 512×512 | 256D + 44.129 clases | DINOv3 (other) | Recuperación e identificación de artista anime |
| DINOv3 ViT-B/16 | 86 M aprox. | variable | 1536D | DINOv3 (other) | Características visuales generales |
| Kaloscope 2.0 | no disponible | no disponible | clasificación de artista | no disponible | Clasificación cerrada con LSNet |

La comparación directa con DINOv3 original en el mismo panel muestra la mejora sustancial en tareas de recuperación de artista (Top-1 del 31,85% al 95,23%). Kaloscope 2.0 usaba LSNet y clasificación fija, por lo que no es directamente comparable en métricas ni protocolo de evaluación.

## Limitaciones y advertencias

- Sesgo de identidad de artista: el objetivo de entrenamiento usa pares del mismo artista y proximidad temporal como señal débil de estilo; no es una etiqueta de estilo verificada por humanos, y distintos artistas pueden compartir estilo.
- La fecha de publicación es un proxy de la época de creación y puede no coincidir con la fecha real de dibujo.
- El recorte central puede eliminar contenido en imágenes con relaciones de aspecto extremas.
- Los resultados se limitan a artistas vistos durante el entrenamiento en el panel de desarrollo; no se usó un conjunto de test sellado.
- La evaluación de agrupamiento no ha sido validada por revisión humana de imágenes; los grupos no equivalen necesariamente a estilos naturales.
- El número de clústeres óptimo depende del tamaño de la galería y no debe extrapolarse directamente a catálogos con decenas de miles de artistas.
- La variante de clasificación v1 requiere la tabla de etiquetas correspondiente y un plugin que normalice la entrada de clasificación; no es compatible con la configuración LSNet de versiones anteriores.
- La licencia DINOv3 (other) puede imponer restricciones al uso comercial; debe revisarse LICENSE.md antes de desplegar en producción.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en la atribución de artista cuando la galería carece de referencias cercanas.
- Los metadatos declaran solo chino como idioma, aunque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heathcliff01/Kaloscope3.0-preview
- Repositorio de código: https://github.com/Chenkin-x/kaloscope-dinov3
- Versión anterior Kaloscope 2.0: https://huggingface.co/heathcliff01/Kaloscope2.0
- Paper DINOv3 referenciado: arxiv:2508.10104
- Licencia DINOv3: LICENSE.md en el repositorio del modelo
