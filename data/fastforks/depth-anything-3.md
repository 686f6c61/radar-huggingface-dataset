# fastforks/depth-anything-3

## Resumen

Depth Anything 3 es un modelo de estimación de profundidad monocular desarrollado por ByteDance (Lin et al., 2025) que combina un backbone DINOv2 ViT con cabeceras DPT para producir mapas de profundidad a partir de una única imagen RGB. La familia incluye variantes relativas (Mono), métricas (Metric) y de profundidad multivista con estimación de cámara (Large, Giant), además de una variante Nested que alinea Giant con Metric. Esta ficha corresponde al repositorio `fastforks/depth-anything-3`, que no aloja pesos: actúa como tarjeta de modelo y descargador verificado por SHA-256 de los pesos originales de ByteDance.

El repositorio es relevante porque unifica en un solo punto de entrada cinco variantes con licencias distintas, verifica la integridad de los pesos mediante hashes SHA-256 y ofrece dos backends de inferencia (`portable` y `kernels`) con aceleraciones documentadas de hasta 1,7x. Está pensado para desarrolladores que necesitan evaluar rápidamente qué variante de Depth Anything 3 encaja en su caso de uso, con datos concretos de memoria, latencia y licencia por variante.

La tarea principal es `depth-estimation`. El modelo acepta una imagen RGB de cualquier resolución (alto y ancho mayores o iguales que 8, redimensionada o rellenada internamente con parche ViT de 14) y devuelve mapas de profundidad o profundidad inversa, junto con confianza, intrínsecos de cámara, máscara y máscara de cielo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT DINOv2 con cabeceras DPT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; pruebas documentadas en fp16 |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | Mixta: Apache-2.0 (Mono y Metric), CC-BY-NC-4.0 (Large, Giant, Nested); codigo Apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | Una imagen RGB, cualquier H x W >= 8 |
| Salidas | depth, confidence, intrinsics, mask, sky |
| Backends | `portable`, `kernels` |
| Variantes | da3-giant-1.1, da3-large-1.1, da3metric-large, da3mono-large, da3nested-giant-large-1.1 |

## Arquitectura y entrenamiento

El modelo emplea un transformer de visión DINOv2 (ViT) como backbone y cabeceras DPT para la predicción densa de profundidad. La variante Giant y la variante Nested-Giant-Large combinan un ViT de gran tamaño con las cabeceras DPT; la variante Large y las variantes Metric y Mono usan un ViT de tamaño grande. Las variantes Large y Giant estiman además la cámara (intrínsecos) y producen profundidad para múltiples vistas; la variante Nested alinea la salida de Giant con la escala métrica de Metric. La variante Metric requiere la longitud focal como entrada (`model(image, intrinsics=K)`, con K de forma [3, 3] en píxeles de la imagen de entrada) para producir metros correctos: sin `intrinsics=`, asume una focal de 300 px, lo cual es incorrecto para una cámara real.

Según la model card, el entrenamiento se realizó únicamente con conjuntos de datos académicos públicos, mediante entrenamiento profesor-alumno sobre datos multivista sintéticos y reales, conforme al artículo original. No se detalla el número de tokens ni la composición exacta del dataset. El repositorio `fastforks` no entrena ni modifica los pesos: descarga los archivos originales de ByteDance y los verifica contra los SHA-256 recogidos en `card.toml`.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Producción de mapas de profundidad métrica (en metros) en las variantes Metric y Nested.
- Producción de mapas de profundidad relativa (invariante a escala, afín o afín logarítmica) en las variantes Mono y relativas.
- Estimación de intrínsecos de cámara (matriz K) en las variantes Large, Giant y Nested.
- Salida de mapa de confianza, máscara y máscara de cielo junto con la profundidad.
- Soporte de entrada a resolución arbitraria (redimensionado o rellenado interno con parche ViT de 14).
- Dos backends de inferencia: `portable` (compatible con cualquier entorno PyTorch/CUDA) y `kernels` (kernels optimizados con aceleración de 1,6x a 1,7x).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: la variante Nested-Giant-Large-1.1 produce profundidad métrica alineada con la escala de Metric y estima intrínsecos de cámara, lo que permite generar nubes de puntos y mallas a partir de una sola imagen sin calibración previa.
- Realidad aumentada en móvil: la variante Mono (Apache-2.0, uso comercial permitido) ofrece profundidad relativa con 24,1 ms por imagen a 994x1482 en backend portable, adecuada para inserción de objetos virtuales con oclusión aproximada.
- Automoción y robótica: la variante Metric (Apache-2.0) proporciona distancias en metros a partir de la focal de la cámara, útil para detección de obstáculos y planificación de trayectorias en sistemas embebidos con GPU consumer.
- Edición fotográfica y efecto bokeh: las variantes Mono y Metric generan mapas de profundidad densos que permiten desenfocar selectivamente el fondo; la máscara de cielo incluida simplifica el tratamiento de horizontes.
- Segmentación asistida por profundidad: la salida de confianza y la máscara permiten filtrar píxeles poco fiables antes de alimentar pipelines de segmentación semántica o detección de objetos.
- Generación de datos sintéticos para entrenamiento: la variante Giant-1.1, con 5,1 GiB de memoria pico a 3000x4000 en fp16, puede etiquetar grandes lotes de imágenes con profundidad de alta calidad para aumentar datasets de otros modelos.
- Inspección industrial y medición: la variante Metric con intrínsecos reales permite medir dimensiones aproximadas de objetos a distancia conocida, útil en control de calidad con cámara calibrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de visión) en la información disponible. Los datos de rendimiento disponibles son de latencia y memoria:

| Modelo | Entrada | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleracion | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| da3-giant-1.1 | 994x1482 | 71,5 | 45,2 | 1,6x | 2634 / 2728 | 2535 / 2590 |
| da3-large-1.1 | 994x1482 | 30,0 | 17,3 | 1,7x | 988 / 1088 | 891 / 950 |
| da3metric-large | 994x1482 | 24,3 | 15,0 | 1,6x | 811 / 868 | 802 / 848 |
| da3mono-large | 994x1482 | 24,1 | 14,9 | 1,6x | 814 / 868 | 805 / 868 |
| da3nested-giant-large-1.1 | 994x1482 | 92,5 | 59,5 | 1,6x | 3118 / 3194 | 3120 / 3198 |

Pruebas a resolución completa 3000x4000 en fp16 con backend portable sobre RTX 5060 Ti de 16 GB: da3-giant-1.1 usa 5,1 GiB pico asignada (5,4 reservada); da3-large-1.1, da3metric-large y da3mono-large usan 1,9 GiB pico (2,1-2,2 reservada); da3nested-giant-large-1.1 usa 6,3 GiB pico (6,7 reservada).

## Requisitos de hardware

- VRAM estimada: entre 0,8 y 1,1 GiB para las variantes Large a 994x1482 en fp16; entre 2,5 y 3,2 GiB para las variantes Giant y Nested a la misma resolución.
- GPU recomendadas: RTX 4090, RTX 5060 Ti, A100, H100. Las variantes Large caben holgadamente en cualquier GPU consumer con 8 GB o más; las variantes Giant requieren al menos 8 GB para resoluciones moderadas y 16 GB para resoluciones de 3000x4000.
- Cabe en GPU consumer: sí, todas las variantes; la Giant y la Nested necesitan una GPU con 16 GB para imágenes de alta resolución.
- Opciones de despliegue: PyTorch con CUDA a través de la librería `fastforks` (backends `portable` y `kernels`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 14,9-17,3 ms por imagen a 994x1482 con backend `kernels` para las variantes Large; 45,2-59,5 ms para las variantes Giant y Nested. El backend `kernels` ofrece una aceleración de 1,6x a 1,7x frente al backend `portable`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything 3 (este repo) | no disponible (ViT Large y Giant) | no aplica | Relativa, métrica y multivista con cámara | Mixta: Apache-2.0 y CC-BY-NC-4.0 | Hugging Face (pesos en repos de ByteDance) |
| UniDepth v2 ViT-L/14 | no disponible | no aplica | Métrica con estimación propia de cámara | no disponible en esta ficha | Hugging Face |
| Depth Pro | no disponible | no aplica | Métrica con estimación propia de cámara | no disponible en esta ficha | Hugging Face |
| MoGe | no disponible | no aplica | Métrica con estimación propia de cámara | no disponible en esta ficha | Hugging Face |
| ZoeDepth NK | no disponible | no aplica | Relativa | no disponible en esta ficha | Hugging Face |

La información disponible solo permite comparar cualitativamente: Depth Anything 3 se distingue por ofrecer variantes con y sin estimación de cámara, por la variante Nested que alinea escala métrica y Giant, y por publicar datos de latencia y memoria por backend. No se dispone de cifras de precisión comparativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia mixta: las variantes Giant, Large y Nested usan CC-BY-NC-4.0, que prohíbe el uso comercial. Solo las variantes Metric y Mono son Apache-2.0 y permiten uso comercial.
- Los términos de los datos de entrenamiento de las variantes Mono y Metric están sin verificar según la propia model card, lo que introduce incertidumbre legal adicional incluso para uso comercial.
- La variante Metric requiere la longitud focal real de la cámara para producir metros correctos; sin `intrinsics=` asume 300 px de focal, lo que produce medidas erróneas en cámaras reales.
- Las variantes relativas (Mono y afines) no producen metros: la escala o el desplazamiento son desconocidos y no deben usarse para medición absoluta.
- El repositorio `fastforks` no aloja pesos: depende de la disponibilidad de los repositorios de ByteDance y de que los SHA-256 sigan coincidiendo.
- Riesgo de alucinación en regiones sin textura, superficies reflectantes o transparentes, y en escenas fuera de la distribución de los datos académicos de entrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La resolución de entrada se redimensiona o rellena internamente con parche 14; imágenes con relaciones de aspecto extremas pueden degradar la calidad.
- El rendimiento medido corresponde a una RTX 5060 Ti de 16 GB con fp16; otras GPU pueden variar en latencia y memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/depth-anything-3
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de Depth Anything 3: https://github.com/ByteDance-Seed/Depth-Anything-3
- Licencia original: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/README.md
- Pesos DA3-GIANT-1.1: https://huggingface.co/depth-anything/DA3-GIANT-1.1
- Pesos DA3-LARGE-1.1: https://huggingface.co/depth-anything/DA3-LARGE-1.1
- Pesos DA3METRIC-LARGE: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Pesos DA3MONO-LARGE: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Pesos DA3NESTED-GIANT-LARGE-1.1: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/depth_anything_3/card.toml
