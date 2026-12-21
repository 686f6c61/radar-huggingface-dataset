# lovetech-ai/line-segmenter

## Resumen

`lovetech-ai/line-segmenter` es un modelo de segmentación de imagen especializado en la detección de líneas de texto y diacríticos en documentos impresos densos y libros históricos. Lo desarrolla el usuario lovetech-ai y se distribuye bajo licencia Apache-2.0. Resuelve un problema concreto del pipeline de OCR: separar correctamente cada línea de texto (incluidos ascendentes, descendentes y marcas diacríticas) antes de pasarla al reconocedor, algo crítico en tipografías blackletter, fraktur y ediciones históricas compactas donde los recortes por bounding box contaminan el texto reconocido.

El modelo es una red convolucional con capas recurrentes (CNN + BiGRU) de 23,9 M de parámetros, destilada de un comité de profesores de más de 920 M de parámetros, y no depende de Vision Transformers ni de `timm` en inferencia. Se ofrece en dos variantes: `fast` (1× 23,9 M) y `duo` (2× 23,9 M, multirresolución). Su relevancia actual radica en que reduce el error de OCR aguas abajo entre 11,8× y 24× respecto a Kraken, Surya y PaddleOCR DBNet según el autor, con una velocidad 9×–14× superior a Kraken.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AxialStripResUNet (CNN + Row/Col BiGRU), sin ViT ni timm en inferencia |
| Parametros totales | 23,9 M (variante `fast`); 2× 23,9 M (variante `duo`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en fp32 sin pérdida |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; orientado a impresión histórica y tipografías blackletter/fraktur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch fp32) y pdparams (PaddlePaddle bit-exact) |

## Arquitectura y entrenamiento

La arquitectura es una `AxialStripResUNet` con ancho `w=56`, `stem=32`, profundidad 4 y capas BiGRU en filas y columnas. La variante `duo` combina dos instancias de esta red con resoluciones de referencia `ref_px=20` y `ref_px=18` a partes iguales (50/50). La salida son 6 canales densos: `[bg, core, gap]` y `[up, down, omit]`, que permiten asignar cada píxel a una línea concreta y generar recortes con borrado suave del ink ajeno.

El modelo se destiló a partir de un comité de profesores de más de 920 M de parámetros (`lovetech-ai/line-segmenter-vit`, basado en `lovetech-ai/historical-print-encoder`) sobre 2.131 libros históricos estrictamente libres de fuga. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al ser un modelo de segmentación, estos datos no aplican del mismo modo que en un LLM. La innovación destacable es la destilación cross-paradigm que permite eliminar por completo la dependencia de ViT en inferencia manteniendo el rendimiento del profesor.

## Capacidades

- Segmentación a nivel de píxel de líneas de texto en documentos impresos e históricos.
- Detección y preservación de diacríticos (macrones, breves, acentos) y glifos que se tocan entre sí.
- Manejo de tipografías blackletter y fraktur.
- Generación de recortes de línea con borrado suave del ink perteneciente a líneas vecinas.
- Salida de 6 canales densos con asignación `owner` por píxel.
- Ejecución standalone sin dependencias de Vision Transformer, `timm` o DINOv3.
- Compatibilidad con PyTorch (safetensors) y PaddlePaddle (pdparams bit-exact).
- No es un modelo de lenguaje: no tiene tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Digitalización de libros históricos: el modelo segmenta cada línea y separa diacríticos antes de pasarlos a un OCR, reduciendo el CER ponderado aguas abajo (0,2756 % en el conjunto `blind_v2` según el autor) en comparación con detectores basados en bounding boxes.
- Pipelines de OCR para prensa y diccionarios compactos: la salida de 6 canales con borrado suave evita que ascendentes y descendentes de líneas vecinas contaminen el recorte, algo crítico en columnas densas.
- Reconocimiento de tipografía blackletter y fraktur: la segmentación está entrenada específicamente para estos estilos, donde los detectores genéricos fallan al separar líneas.
- Integración en sistemas de document AI existentes: al ser standalone (sin ViT ni timm), se puede desplegar como un paso previo a Kraken, Surya o PaddleOCR sin añadir dependencias pesadas.
- Procesamiento de grandes volúmenes con requisitos de latencia: la variante `fast` corre a 176 ms/columna en RTX 3090, 13,8× más rápido que Kraken `blla`, adecuada para digitalización masiva.
- Archivística y bibliotecas digitales: segmentación de páginas de libros sellados y no vistos (el conjunto `fly_test` con 35 libros, 1.624 columnas y 68.644 líneas alcanza 93,65 % de clean-line rate).
- Evaluación de calidad de OCR: los canales `up/down/omit` permiten auditar qué píxeles se asignan a cada línea y detectar merges o splits antes de reconocer.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea / Dataset | Metrica | fast (1× 23,9M) | duo (2× 23,9M) |
|---|---|---|---|
| Sealed fly-test (35 libros, 1.624 columnas, 68.644 líneas) | Pooled Clean-Line Rate | 93,65 % | 93,66 % |
| Sealed fly-test | Work-Macro Clean-Line Rate | 89,85 % | 89,82 % |
| Sealed fly-test | Strict Pixel-Exact Line Rate | 87,74 % | 87,70 % |
| Sealed blind_v2 (14 libros, 83 páginas, 4.483 líneas) | Weighted OCR CER (menor mejor) | 0,2756 % | 0,2834 % |
| Sealed blind_v2 | Exact-Match Row Rate | 92,13 % | 92,22 % |
| synth_hist_bench_v1 (240 columnas, 5.649 líneas, 2.094 glifos tocados, 183 fuentes) | Clean-Line Rate | 95,17 % | 95,98 % |
| synth_hist_bench_v1 | Strict Pixel-Exact Rate | 73,52 % | 73,91 % |

En `real_test` (3.117 líneas), la variante `fast` obtiene 94,19 % clean, 94,22 % WM y 90,21 % strict; `duo` obtiene 94,10 %, 94,16 % y 90,25 % respectivamente. En `blind_v2`, `fast` pasa 72/83 páginas y `duo` 71/83.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 96 MB en fp32 (variante `fast`) y 192 MB (variante `duo`), por lo que cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: RTX 3090 para los tiempos reportados (176 ms/col en `fast`, 271 ms/col en `duo`); funciona en GPUs de gama media y baja sin problema por el tamaño reducido.
- Cabe en GPU consumer: sí, ampliamente (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con safetensors o PaddlePaddle con pdparams; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: 176 ms/columna (`fast`) y 271 ms/columna (`duo`) en RTX 3090 incluyendo decodificación, según el autor; 13,8× y 9,0× más rápido que Kraken `blla` respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento relativo (según autor) | Licencia |
|---|---|---|---|---|
| lovetech-ai/line-segmenter (`fast`) | 23,9 M | CNN+BiGRU, 6 canales densos | Referencia; 11,8×–24× menor error OCR que Kraken/Surya/PaddleOCR DBNet | Apache-2.0 |
| lovetech-ai/line-segmenter (`duo`) | 2× 23,9 M | Multirresolución | Ligeramente superior en clean-line rate, 9× más rápido que Kraken | Apache-2.0 |
| Kraken `blla` | no disponible | Segmentación de líneas | Peor CER aguas abajo y 9×–14× más lento | no disponible |
| Surya | no disponible | Detección de líneas | Peor CER aguas abajo; tendencia a merges de 2 líneas en texto compacto | no disponible |
| PaddleOCR DBNet (PP-OCRv4) | no disponible | Detección por bounding box | Peor CER aguas abajo; splits a mitad de palabra | no disponible |

Los datos comparativos provienen del autor del modelo y no están verificados de forma independiente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene reproducirlos antes de usarlos en producción.
- El modelo está orientado a impresión histórica y tipografías blackletter/fraktur; su rendimiento en documentos modernos o manuscritos no está documentado.
- La tasa de acierto estricta a nivel de píxel (73,52 %–73,91 % en el conjunto sintético) indica que la asignación exacta de píxeles no es perfecta y puede requerir revisión en casos límite.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de falsos merges o splits en líneas muy juntas o glifos que se tocan.
- No se documentan sesgos conocidos ni limitaciones de idioma específicas más allá de la etiqueta `multilingual`.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar el `NOTICE` del profesor offline incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/line-segmenter
- Profesor ViT: https://huggingface.co/lovetech-ai/line-segmenter-vit
- Encoder de impresión histórica: https://huggingface.co/lovetech-ai/historical-print-encoder
- Resultado de búsqueda web no relacionado con el modelo: https://store.steampowered.com/app/4369490/Soulbound_Online/
