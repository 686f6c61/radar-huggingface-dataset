# Lopinx2/geograph-dinov2-s14-colonoscopy

## Resumen

GeoGraph DINOv2 ViT-S/14 for colonoscopy es un adaptador LoRA de visión por computador desarrollado por Lopinx2 sobre el backbone DINOv2 ViT-S/14 de timm. Su tarea es el emparejamiento de puntos (image matching) entre distintas vistas de un endoscopio, de modo que, resolviendo un grafo de cámaras, se puedan estimar las poses de cámara y el tamaño de un pólipo a partir de cuatro views sintéticas. El modelo produce, para una imagen RGB de 336 x 336 px, una rejilla de 48 x 48 celdas con un descriptor unitario de 128 dimensiones y una confianza de emparejamiento por celda.

El modelo se entrenó durante 1000 pasos exclusivamente sobre imágenes generadas por ordenador (cuatro vistas por escena), combinando una pérdida de correspondencias verdaderas entre vistas con el error de pose de las cuatro cámaras propagado a través de un solucionador diferenciable del grafo de cámaras. Es relevante como ejemplo de entrenamiento con datos sintéticos y supervisión geométrica para tareas de reconstrucción en entornos donde no hay datos reales etiquetados, aunque su estado es puramente de investigación: no se ha probado con imágenes reales de colonoscopia.

El repositorio tiene un tamaño de 0,0 GB (solo contiene `adapter.safetensors` y `config.json`), no registra descargas ni likes y su código de carga no es público todavía, por lo que no funciona directamente con `transformers` ni con `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre DINOv2 ViT-S/14 (vision transformer), con layer norm y una pequeña cabeza convolucional |
| Parametros totales | No disponible (el repositorio pesa 0,0 GB; solo se publican los adaptadores, no el backbone) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada de 336 x 336 px y salida en rejilla de 48 x 48 celdas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter.safetensors`) más `config.json` |

## Arquitectura y entrenamiento

El backbone es DINOv2 ViT-S/14 (`timm/vit_small_patch14_dinov2.lvd142m`), cuyos pesos no se incluyen y mantienen su propia licencia Apache-2.0. La parte entrenada (el archivo publicado) consta de adaptadores LoRA de rango 8 en las capas de atención de los bloques 6 a 9, una layer norm y una pequeña cabeza convolucional. Los cinco primeros bloques permanecen congelados y los bloques posteriores no se utilizan. La entrada son imágenes RGB de 336 x 336 px normalizadas con la media y la desviación estándar de ImageNet, y la salida es una rejilla de 48 x 48 con un descriptor unitario de 128 dimensiones y una confianza de emparejamiento por celda.

El entrenamiento consistió en 1000 pasos sobre escenas generadas por ordenador con cuatro vistas cada una. La función de pérdida combina las correspondencias verdaderas entre vistas con el error de pose de las cuatro cámaras, retropropagado a través de un solucionador diferenciable del grafo de cámaras. No se usaron datos de pacientes. No se mencionan etapas de RLHF, DPO ni ajuste por refuerzo en la información disponible.

## Capacidades

- Emparejamiento de imágenes: encuentra el mismo punto entre varias vistas de un endoscopio.
- Estimación de pose de cámara: estima posiciones relativas de cámara a partir de las correspondencias.
- Extracción de características de imagen: salida en rejilla de 48 x 48 con descriptores de 128 dimensiones por celda.
- Puntuación de confianza de emparejamiento por celda.
- Estimación del tamaño de un pólipo, condicionada a disponer de contorno, profundidad y resolución de poses correcta.
- Sin soporte de texto, tool calling, agentes, razonamiento multilingüe, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Investigación en reconstrucción 3D endoscópica: usar el adaptador para obtener correspondencias entre vistas y alimentar un solucionador de grafo de cámaras que estime poses en un pipeline de reconstrucción geométrica.
- Generación de datos sintéticos para entrenamiento: servir como módulo de emparejamiento dentro de un simulador que evalúe la coherencia geométrica de escenas generadas.
- Estimación de tamaño de pólipo sobre simulación: en un entorno sintético con profundidad conocida, combinar las correspondencias del modelo con el contorno del pólipo para estimar su tamaño en milímetros.
- Validación de pipelines de pose: usar las métricas de pares de cámaras dentro de 1° y 0,5 mm para verificar la precisión de un sistema de reconstrucción antes de probarlo con datos reales.
- Estudio de adaptadores LoRA sobre backbones DINOv2: el repositorio sirve como referencia de configuración (rango 8 en bloques 6 a 9) para experimentos con supervisión geométrica diferenciable.
- Benchmarking de métodos de matching en entornos sintéticos: comparar el porcentaje de correspondencias correctas dentro de 7 px frente a otros extractores sobre las mismas 100 escenas de test generadas.
- Prototipado de detección de correspondencias en imágenes médicas de simulación: base para futuros experimentos de transferencia a datos reales, siempre dentro de un marco de investigación.

## Benchmarks y rendimiento

Evaluación sobre 100 escenas de test generadas por ordenador no usadas en entrenamiento, con poses resueltas usando la profundidad exacta de la simulación:

| Medida | Este modelo | Media ± desviación de tres entrenamientos |
|---|---|---|
| Correspondencias correctas (dentro de 7 px) | 68,9% | 69,0 ± 0,1% |
| Pares de cámaras dentro de 1° y 0,5 mm | 74,5% | 73,3 ± 1,0% |
| Error medio del tamaño del pólipo | 0,43 mm | 0,43 ± 0,00 mm |

Este es el primero de los tres entrenamientos y se eligió por ese motivo, no por su puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos publicados no se indica (repositorio de 0,0 GB) y el backbone DINOv2 ViT-S/14 no está incluido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el código de carga del adaptador no es público y el archivo no funciona con `transformers` ni `peft` directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la información disponible, por lo que la comparativa con alternativas de la misma categoría (extractores de características tipo DINOv2 o métodos de image matching para endoscopia) no está disponible.

## Limitaciones y advertencias

- Entrenado únicamente con imágenes generadas por ordenador: nunca se ha probado con colonoscopias reales.
- Las imágenes reales presentan desenfoque por movimiento, fluidos, instrumentos y distorsión de lente que el modelo no ha visto.
- No es un dispositivo médico y no debe usarse para diagnóstico.
- La estimación del tamaño del pólipo requiere además el contorno del pólipo y profundidad, datos que un endoscopio convencional no mide.
- Una profundidad incorrecta reduce la precisión de las estimaciones de tamaño.
- El código de carga del adaptador no es público, lo que impide su uso directo con `transformers` o `peft`.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto recién publicado (creado el 2026-12-25) sin validación independiente.
- La licencia MIT cubre los archivos publicados; el backbone DINOv2 mantiene su propia licencia Apache-2.0.
- No se ha usado ningún dato de pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lopinx2/geograph-dinov2-s14-colonoscopy
- Web con ejemplos almacenados: https://yasssssssserrr.github.io/geograph/colonoscopy/
- Modelo base DINOv2 ViT-S/14: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
