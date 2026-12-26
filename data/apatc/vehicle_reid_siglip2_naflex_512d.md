# apatc/vehicle_reid_siglip2_naflex_512d

## Resumen

`apatc/vehicle_reid_siglip2_naflex_512d` es un modelo de reidentificación visual de vehículos (*vehicle re-ID*) desarrollado por el usuario apatc. Su función es convertir un recorte (*crop*) de vehículo en un vector de 512 dimensiones con norma unitaria, de modo que la similitud entre dos recortes se calcula con un simple producto escalar (similitud coseno). El problema que resuelve es la recuperación de la misma identidad de vehículo entre cámaras, días y condiciones de iluminación distintas, algo relevante en videovigilancia, control de tráfico y análisis forense.

La arquitectura deriva del codificador visual de `google/siglip2-base-patch16-naflex`, un transformer de visión con *NaFlex* (resolución flexible que respeta la relación de aspecto original en lugar de reescalar a un cuadrado fijo). El modelo toma las imágenes como secuencias de hasta 256 parches de 16×16 píxeles, admite rejillas de parches heterogéneas dentro del mismo lote y añade una proyección a 512 dimensiones que conserva el 99,8 % de la varianza del embedding nativo de 768 dimensiones.

Su interés actual reside en que se distribuye en ONNX (opset 17) con tres entradas y una salida L2-normalizada, lo que simplifica el despliegue en producción, y en que supera con claridad a CLIP-ReID ViT-B/16 en los conjuntos de cámaras reales evaluados, aunque sigue por detrás en el benchmark VeRi-776 para el que CLIP-ReID fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión SigLIP 2 base (NaFlex, patch 16) con cuello de proyección a 512 dimensiones |
| Parametros totales | no disponible (backbone base de SigLIP 2; dimensión de embedding 768 reducida a 512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de hasta 256 parches de 16×16 por imagen |
| Tipos de cuantizacion | no disponible (pesos ONNX float32 y bundle `.pth` en torch) |
| Idiomas soportados | no disponible (modelo de visión sin componente textual) |
| Licencia | CC BY-NC 4.0 (uso no comercial); backbone original bajo Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y `.pth` (bundle de torch con `config`, `backbone`, `neck_scale`, `neck_shift`, `proj_weight`, `proj_bias`) |

## Arquitectura y entrenamiento

El modelo parte del codificador visual de `google/siglip2-base-patch16-naflex`, un transformer de visión con tokenización en parches de 16×16 píxeles y codificación posicional interpolada por imagen, lo que permite procesar rejillas de parches de tamaños diversos en un mismo lote. Sobre ese backbone se añadió un *neck* con parámetros `neck_scale` y `neck_shift` y una proyección lineal (`proj_weight`, `proj_bias`) que reduce de 768 a 512 dimensiones. La salida se normaliza L2 dentro del grafo ONNX.

El backbone fue reentrenado para la tarea de reidentificación de vehículos con imágenes consumidas a su relación de aspecto natural y sin redimensionado fijo a cuadrado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo puramente visual). El protocolo de evaluación emplea la regla estándar de descarte de entradas de galería que comparten identidad y cámara con la consulta, desactivada deliberadamente en el conjunto de cámaras real B para medir la invariancia temporal.

## Capacidades

- Extracción de características de imagen para reidentificación de vehículos: convierte un recorte en un vector de 512 dimensiones normalizado.
- Recuperación imagen-a-imagen mediante similitud coseno (producto escalar) sobre los embeddings.
- Procesamiento a relación de aspecto natural, sin reescalado forzado a cuadrado, mediante tokenización NaFlex en parches de 16×16.
- Manejo de rejillas de parches heterogéneas dentro de un mismo lote, gracias al redimensionado posicional en grafo por imagen.
- Invariancia temporal y de condiciones: el conjunto de cámaras real B mide coincidencias separadas de mediana 24,8 horas entre consulta y coincidencia real.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni procesamiento multimodal de audio o texto.

## Casos de uso

- Videovigilancia urbana y control de tráfico: indexar los recortes de vehículos detectados en múltiples cámaras en una base vectorial yconsultar por similitud coseno para localizar el rastro de un vehículo entre tomas separadas por horas o días, aprovechando la invariancia temporal medida en el conjunto de cámaras real B.
- Búsqueda forense de vehículos: dado un recorte de un vehículo obtenido de una grabación, recuperar coincidencias en archivos históricos de otras cámaras; los embeddings de 512 dimensiones permiten almacenar millones de vectores con huella reducida.
- Gestión de acceso a flotas o parkings: identificar un vehículo por su apariencia visual como complemento a la lectura de matrículas cuando esta falla por suciedad, ángulo u oclusión.
- Deduplicación y agrupación de recortes: agrupar automáticamente detecciones del mismo vehículo en un dataset de anotación para reducir el trabajo manual, comparando embeddings y usando umbrales de similitud coseno.
- Análisis de afluencia y reaparición de vehículos en campañas de aforo: medir cuántos vehículos vuelven a una misma cámara en días distintos, tarea para la que la regla de descarte estándar se desactiva y que el modelo aborda sin coincidencias triviales.
- Despliegue en servidores de inferencia sin GPU dedicada o con ONNX Runtime: la interfaz de tres entradas (`pixel_values`, `pixel_attention_mask`, `spatial_shapes`) y salida normalizada en grafo facilita integrar el modelo en servicios de recuperación vectorial existentes.
- Como encoder visual de referencia en investigación sobre re-ID: la evaluación publicada en cuatro benchmarks (dos conjuntos propios de cámaras reales, VeRi-776 y VERI-Wild) permite medir variantes de cuantización, retroproyección o ajuste fino contra cifras de referencia.

## Benchmarks y rendimiento

Datos publicados por el autor (mAP / rank-1), con los pesos de 512 dimensiones, comparados con la versión anterior y con CLIP-ReID ViT-B/16. Mejor resultado por fila en negrita:

| Benchmark | Este modelo | Versión anterior | CLIP-ReID ViT-B/16 |
|---|---|---|---|
| Conjunto de cámaras real A (480 consultas / 1.243 galería) | **0,6674 / 0,8042** | 0,6660 / **0,8333** | 0,2550 / 0,5729 |
| Conjunto de cámaras real B (296 consultas / 3.927 galería) | **0,7470 / 0,8209** | 0,7263 / 0,8074 | 0,2647 / 0,4155 |
| VeRi-776 | 0,6451 / 0,8439 | 0,5801 / 0,8045 | **0,7100 / 0,9321** |
| VERI-Wild (test-3000) | **0,4474 / 0,5763** | 0,4158 / 0,5365 | 0,2274 / 0,4548 |

Notas publicadas:

- El conjunto de cámaras real A es un benchmark interno de capturas de cámara fija: 290 identidades, 1.243 imágenes verificadas por anotadores y 480 consultas.
- El conjunto de cámaras real B se construyó con etiquetas de coincidencia temporal y fusión de identidades confirmada por humanos; la mediana entre consulta y coincidencia más cercana es de 24,8 horas, y la regla estándar de descarte de coincidencias triviales se desactiva allí porque descartaría el 92 % de sus positivos.
- CLIP-ReID todavía lidera en VeRi-776 (brecha reducida de 0,130 a 0,065 mAP), pero queda 0,41–0,48 mAP por detrás en ambos conjuntos de cámaras reales. Las cifras de CLIP-ReID se midieron con sus pesos publicados usando normalización CLIP, necesaria para reproducir su puntuación publicada en VeRi-776 (0,7100 / 0,9321).
- Esta versión mejora a la anterior en mAP en los cuatro benchmarks; su única regresión es rank-1 en el conjunto real A (0,8042 frente a 0,8333).
- La proyección a 512 dimensiones retiene el 99,8 % de la varianza del embedding de 768 y se mantiene dentro de ±0,004 mAP en todos los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información publicada; el repositorio ocupa 1,5 GB, por lo que el conjunto de pesos en float32 ronda ese orden de magnitud.
- GPU recomendadas: no disponibles en la documentación; por tamaño de backbone (SigLIP 2 base) es esperable que funcione en GPU de consumo, aunque no se ofrecen cifras verificadas.
- Cabe en GPU de consumo: no disponible (sin datos de VRAM medidos que lo confirmen).
- Opciones de despliegue: ONNX Runtime (opset 17) con los tres tensores de entrada documentados, o carga del bundle `.pth` de torch con `config`, `backbone`, `neck_scale`, `neck_shift`, `proj_weight` y `proj_bias`.
- Latencia y throughput: no disponibles.
- Nota de preprocesado: RGB, relación de aspecto natural, tokenización patch-16 hasta un máximo de 256 parches, media y desviación 0,5, interpolación bilineal.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| `apatc/vehicle_reid_siglip2_naflex_512d` | Re-ID de vehículos sobre SigLIP 2 base NaFlex | 512 d, L2-normalizado | CC BY-NC 4.0 | 0,6674 / 0,7470 mAP en cámaras reales A/B; 0,4474 en VERI-Wild |
| Versión anterior de apatc (mismo backbone, 768 d) | Re-ID de vehículos | 768 d | no disponible | 0,6660 / 0,7263 mAP en cámaras reales A/B; 0,4158 en VERI-Wild |
| CLIP-ReID ViT-B/16 | Re-ID genérico de personas y vehículos | no disponible en la ficha | no disponible en la información proporcionada | 0,7100 / 0,9321 en VeRi-776; 0,2550 y 0,2647 mAP en cámaras reales A/B |
| `google/siglip2-base-patch16-naflex` | Encoder de visión multimodal (base del modelo) | 768 d | Apache 2.0 | No especializado en re-ID; usado como inicialización del backbone |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial está prohibido; solo se permite uso, compartición y modificación no comercial con atribución. El backbone original de Google es Apache 2.0, pero el modelo derivado no lo es.
- No es un modelo generalista: solo produce embeddings visuales de vehículos; no genera texto ni responde preguntas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el rendimiento depende de las condiciones de captura (cámaras reales, iluminación, clima) representadas en los conjuntos usados.
- Riesgo de falsos positivos en recuperación: con similitud coseno y umbrales mal calibrados, vehículos del mismo modelo y color pueden confundirse; se recomienda calibrar el umbral con un conjunto propio.
- Limitación de idioma: no aplica al ser un modelo visual; no se listan idiomas soportados.
- Limitación de contexto visual: máximo de 256 parches por recorte, lo que limita la resolución efectiva del detalle de matrícula o de motivos pequeños en recortes grandes.
- Caveat de producción: en el conjunto real A regresa el top-1 frente a la versión anterior (0,8042 frente a 0,8333) aunque mejore el mAP; considerar ambos indicadores según el caso.
- Los benchmarks incluyen dos conjuntos internos del autor, no públicos, por lo que la comparabilidad con otros modelos en esas filas es limitada.
- El modelo no especifica cuantización; si se convierte a formatos de menor precisión, no hay cifras publicadas del impacto en mAP.

## Enlaces

- Hugging Face: https://huggingface.co/apatc/vehicle_reid_siglip2_naflex_512d
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
