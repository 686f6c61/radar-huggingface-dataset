# MythThrazz/nalesniki-pan-detector

## Resumen

Naleśniki pan detector es un clasificador de imágenes binario, extremadamente pequeño y construido a mano, desarrollado por el usuario MythThrazz. Su única tarea es detectar un tipo muy concreto de fotografía: un crepe polaco con encaje ("nalesniki") fotografiado desde arriba dentro de una sartén oscura. No es un modelo de lenguaje ni un modelo de propósito general, sino un filtro especializado para una galería personal publicada en crepes.lol.

El modelo no se entrenó: sus parámetros (81 bytes congelados en pan.json) y sus umbrales se ajustaron manualmente a partir de una serie de fotos seleccionadas con ayuda de una puntuación SigLIP y aprobadas por una persona. La inferencia se ejecuta en CPU con Python 3.11+, Pillow y un compilador C99, sin GPU ni servidor.

Su relevancia es metodológica más que de rendimiento: demuestra que un clasificador ternario de 81 bytes puede reducir los falsos positivos frente a un filtro previo (V1) en un 99,917 % sobre 75.694 fotos de Food-101, a costa de una cobertura muy estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes artesanal: 3 proyecciones RGB con pesos ternarios + 32 características de intervalo en dos ventanas circulares centradas |
| Parametros totales | 81 bytes congelados (pan.json) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 64 x 64 RGB) |
| Tipos de cuantizacion | pesos ternarios (valores -1, 0, +1) |
| Idiomas soportados | no disponible (no aplica; clasificador de imagen) |
| Licencia | MIT |
| Formato de pesos | pan.json (81 bytes); código C y Python incluido |

## Arquitectura y entrenamiento

No hay entrenamiento. El detector es un pipeline determinista escrito en C y Python: la imagen se redimensiona con Pillow a 64 x 64 RGB, se aplican tres proyecciones RGB con pesos ternarios y se miden 32 características de intervalo en dos ventanas circulares centradas. Las características incluyen proporciones de área, desviaciones de color, componente conectado más grande de la máscara, perímetro, textura, contraste de bordes y píxeles fuera del círculo de la sartén.

Sobre esa base se añade una capa de consenso que evalúa cinco perturbaciones de una entrada aceptada: recorte más ajustado, brillo más bajo, brillo más alto, desplazamiento de color cálido y desplazamiento de color frío. Si la primera decisión falla y el fondo neutro tiene una dominante de color fuerte, se puede reintentar una corrección de color opuesta. Los fallos en las esquinas terminan el cálculo de inmediato. Los umbrales se fijaron a mano; no hubo RLHF, DPO ni ningún otro proceso de optimización automática.

## Capacidades

- Clasificación binaria de imagen (match / no match) para un único tipo de foto: crepe con encaje visto desde arriba en sartén oscura.
- Modos de decisión: `single`, `double`, `auto`, `stable` (por defecto, consenso con tolerancia de una a tres vistas fallidas) y `strict` (exige que la original y las cinco vistas extra pasen).
- Salida en JSON por línea con campos `match`, `failed`, `correction`, `radius`, `failed_views` y `original_code` según el modo.
- Modo `--details` que conserva las mediciones de características.
- Ejecución en CPU sin GPU, sin servidor y sin datos de entrenamiento en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Filtrado previo de una galería personal: el detector descarta automáticamente fotos que no cumplen el formato de la serie de crepes antes de publicarlas en crepes.lol, gracias a su bajo coste (81 bytes y ejecución en CPU).
- Moderación de subidas en un formulario web: se integra como paso previo a la revisión humana para evitar que se publiquen fotos de otras sartenes, ángulos o comidas, usando el modo `strict` cuando se prioriza precisión sobre cobertura.
- Etiquetado de un dataset propio: sirve para separar rápidamente positivos candidatos y luego revisarlos a mano, aprovechando que el modo `stable` reduce los falsos positivos sin exigir consenso total.
- Pruebas de regresión de un pipeline de visión: como el comportamiento es determinista y el modelo pesa 81 bytes, es útil como caso de test para validar versiones de Pillow, ya que el redimensionado puede variar un nivel por canal entre versiones.
- Demostración educativa de clasificadores ternarios: ilustra cómo un filtro artesanal con pesos -1/0/+1 y características geométricas puede sustituir a una red neuronal en tareas muy acotadas.
- Pre-filtro en un pipeline de clasificación de alimentos: combinado con un modelo mayor (por ejemplo, el SigLIP que se usó para proponer las fotos), reduce el número de imágenes que llegan al modelo costoso.

## Benchmarks y rendimiento

Los resultados publicados son recuentos de errores, no métricas de exactitud. Las filas se solapan y las 35 fotos positivas de la galería se usaron durante el diseño, por lo que no hay ejemplos positivos independientes.

| Muestra | Tipo de error | V1 | stable | strict |
|---|---|---:|---:|---:|
| 35 WebP 480 de la galería | fallos | 3 | 0 | 0 |
| 35 WebP 1600 de la galería | fallos | 3 | 0 | 2 |
| 35 JPEG de la galería | fallos | 4 | 0 | 3 |
| 175 cambios de recorte, brillo y balance de blancos | fallos | 33 | 3 | 56 |
| 75.694 fotos de entrenamiento de Food-101 | falsos positivos | 3.630 | 8 | 3 |

En las 75.694 fotos de Food-101 no vistas previamente, `strict` redujo los falsos positivos de 3.630 (V1) a 3, una reducción del 99,917 %. No es exactitud ni mide reconocimiento de positivos. El coste del recorte ajustado es relevante: `strict` falló 18 de 35 recortes positivos más ajustados, mientras que `stable` falló 0 de 35.

## Requisitos de hardware

- VRAM estimada: 0 (inferencia en CPU; no requiere GPU).
- GPU recomendadas: ninguna; el modelo no usa aceleración gráfica.
- Cabe en cualquier equipo: el modelo ocupa 81 bytes y el coste dominante es el redimensionado con Pillow.
- Opciones de despliegue: script Python (`detector.py`) con Pillow, `make` y un compilador C99; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la documentación; por el tamaño de la entrada (64 x 64 RGB) y la ausencia de red neuronal, se espera un coste por imagen muy bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naleśniki pan detector | Clasificador binario artesanal | 81 bytes | 64 x 64 RGB | MIT | Hugging Face |
| V1 (filtro previo del mismo autor) | Filtro manual más simple | no disponible | no disponible | no disponible | No forma parte del paquete |
| SigLIP (usado para proponer fotos) | Modelo visión-lenguaje | no disponible en la información | no disponible | no disponible | No disponible en la información |

No se han identificado otros modelos comparables en la información proporcionada. La comparación con V1 y SigLIP es la única referencia disponible y proviene de la propia model card.

## Limitaciones y advertencias

- Los umbrales se fijaron a mano y no hubo entrenamiento; el comportamiento depende fuertemente de esas decisiones manuales.
- Solo reconoce la presentación estrecha descrita (crepe con encaje, vista cenital, sartén oscura) y suele fallar con otras sartenes, ángulos o comidas.
- No debe usarse en solitario para publicación automática.
- El redimensionado con Pillow puede variar un nivel por canal entre versiones, de modo que una foto límite puede cambiar de veredicto.
- No hay ejemplos positivos independientes: las 35 fotos positivas se usaron durante el diseño, por lo que las cifras de fallos no miden generalización real.
- `strict` tiene una tasa alta de fallos con recortes ajustados (18 de 35), lo que limita su uso en producción con imágenes recortadas.
- Riesgo de sesgo: el detector está ajustado a una serie fotográfica concreta y a un estilo de iluminación y color; no se documentan sesgos adicionales.
- Licencia MIT: permite uso comercial con atribución, pero el modelo no está pensado para aplicaciones generales.
- No se documentan riesgos de alucinación porque no genera texto; el riesgo equivalente son los falsos positivos y negativos descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MythThrazz/nalesniki-pan-detector
- Dataset: https://huggingface.co/datasets/MythThrazz/nalesniki
- Galería: https://crepes.lol/
