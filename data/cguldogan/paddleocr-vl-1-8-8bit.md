# cguldogan/PaddleOCR-VL-1.8-8bit

## Resumen

PaddleOCR-VL-1.8-8bit es una cuantización de 8 bits del modelo PaddleOCR-VL-1.8, un modelo de vision-lenguaje de 0,9 mil millones de parámetros especializado en el análisis de documentos, desarrollado originalmente por el equipo PaddlePaddle de Baidu. Esta versión concreta la publica el usuario cguldogan y está empaquetada en formato MLX para su ejecución nativa en Apple silicon mediante mlx-vlm. El modelo resuelve tareas de extracción estructurada de información a partir de imágenes de páginas: reconocimiento de texto, tablas, fórmulas, gráficos, sellos y localización de líneas de texto con sus coordenadas.

La relevancia de esta variante es práctica: reproduce las salidas del checkpoint original en precisión fp32 en 9 de cada 10 páginas de prueba, con un tamaño de 1,09 GB frente a los 1,81 GB de la versión bf16, y decodifica a 385 tokens por segundo frente a 241 del bf16 en un Apple M4 Pro. El autor la marca como la opción por defecto recomendada dentro de su familia de cuantizaciones.

Arquitectónicamente es un modelo transformer de tipo vision-lenguaje, con una torre de visión que también se cuantiza en esta variante, y comparte arquitectura con las versiones 1.5 y 1.6 del mismo modelo base, por lo que las versiones actuales de mlx-vlm lo cargan sin cambios en el código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (PaddleOCR-VL, torre de vision + modelo de lenguaje) |
| Parametros totales | 905.601.648 (aproximadamente 0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (affine), group size 64; existen variantes bf16, 6-bit, 5-bit y 4-bit del mismo autor |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), custom_code |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de 0,9B parámetros que combina una torre de visión con un modelo de lenguaje para realizar tareas de análisis documental guiadas por prompt. La arquitectura es idéntica a la de PaddleOCR-VL 1.5 y 1.6, de modo que las versiones actuales de mlx-vlm pueden cargarlo sin modificaciones; solo cambian los pesos. En esta variante cuantizada, la torre de visión también está cuantizada, no solo el modelo de lenguaje.

Los pesos se convirtieron con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`). El tokenizer, la plantilla de chat y la configuración del preprocesador se mantienen sin cambios respecto al modelo original; se omitieron el `args.json` de argumentos de entrenamiento y los `.eval_results`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base se asocia en las etiquetas a ERNIE4.5 y está documentado en el paper arXiv:2612.04209.

La innovación técnica destacable de esta publicación no está en la arquitectura sino en el proceso de cuantización y su validación: el autor compara cada variante contra el checkpoint original ejecutado en PyTorch float32 con decodificación greedy, verificando coincidencia exacta de tokens, error de caracteres y deriva de coordenadas en la tarea de spotting.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes de páginas mediante el prompt `OCR:`.
- Reconocimiento de tablas con etiquetas OTSL mediante el prompt `Table Recognition:`.
- Reconocimiento de fórmulas y conversión a LaTeX mediante el prompt `Formula Recognition:`.
- Reconocimiento de gráficos y conversión a tabla mediante el prompt `Chart Recognition:`.
- Text spotting: devuelve cada línea de texto seguida de ocho tokens de localización que codifican las cuatro esquinas del cuadrilátero en pares x, y normalizados de 0 a 1000.
- Reconocimiento de sellos mediante el prompt `Seal Recognition:`.
- Procesamiento multilingüe con soporte de inglés, chino y otros idiomas.
- Interfaz conversacional de imagen a texto (pipeline image-text-to-text).
- No se documenta en la información disponible soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de archivos administrativos: el modelo procesa páginas escaneadas y devuelve el texto reconocido, adecuado para pipelines de ingesta documental donde se necesita extraer contenido de facturas, expedientes o formularios con estructura variable.
- Extracción de tablas a formato estructurado: con el prompt de reconocimiento de tablas y etiquetas OTSL, se pueden convertir tablas de informes financieros o científicos en estructuras parseables para bases de datos o hojas de cálculo.
- Conversión de fórmulas matemáticas a LaTeX: útil en la digitalización de artículos académicos y libros de texto, donde el modelo transforma fórmulas en imagen a código LaTeX reutilizable en editores científicos.
- Análisis de gráficos en informes: la tarea de reconocimiento de gráficos devuelve una tabla con los valores estimados de las barras, lo que permite extraer series de datos de figuras sin acceso a los datos originales, con la advertencia de que las estimaciones son sensibles a la precisión.
- Localización de texto para sistemas de indexación: la tarea de spotting devuelve texto más coordenadas de cada línea, lo que habilita la creación de índices espaciales sobre documentos escaneados o la anotación de regiones para revisión humana.
- Detección y lectura de sellos oficiales: en la verificación documental, el prompt de reconocimiento de sellos permite identificar y transcribir sellos en contratos y certificados, una tarea habitualmente delegada a revisión manual.
- Ejecución local en portátiles Apple: al ocupar 1,09 GB de pesos y requerir 2,2 GB de RAM en pico, el modelo puede desplegarse en un Mac con Apple silicon para procesar documentos de forma privada, sin enviar imágenes a servicios externos.

## Benchmarks y rendimiento

El autor publica una comparación de fidelidad de las variantes de cuantización frente al checkpoint original en PyTorch float32 con decodificación greedy, sobre 10 páginas que cubren las 6 tareas. Las velocidades son medianas medidas en un Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta de tokens vs fp32 | Error de caracteres | Deriva de cajas en spotting (max, /1000) | Decodificacion (tok/s) | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5% | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5% | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3% | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7% | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7% | 2 | 500 | 1,9 GB |

El autor señala que MLX en float32 reproduce la referencia de PyTorch fp32 token por token en las 10 páginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantización. Todos los fallos de bf16 y 8-bit se concentran en la página de gráficos, que carece de eje y y obliga al modelo a estimar los valores de las barras. En OCR plano, tablas y sellos, la coincidencia es exacta desde bf16 hasta 5 bits; a 4 bits el texto de la página densa sigue siendo idéntico, pero dos saltos de línea se convierten en saltos de párrafo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,2 GB de pico en la variante 8-bit (medido en Apple M4 Pro con 64 GB); 1,9 GB en la variante 4-bit.
- Hardware objetivo: Apple silicon con MLX; el autor mide en un Apple M4 Pro. No se documenta soporte para GPU NVIDIA en esta variante concreta.
- GPU de consumo: al requerir solo 2,2 GB de memoria, cabe holgadamente en cualquier Mac con Apple silicon; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Despliegue: mlx-vlm (versión 0.8.2 o superior en las pruebas). Para la tarea de spotting con presupuesto de píxeles ampliado se requiere una versión de mlx-vlm que incluya el PR 2894, o instalar desde la rama del autor.
- Latencia y throughput: 385 tokens por segundo en decodificación con la variante 8-bit en un M4 Pro, frente a 241 del bf16 y 500 del 4-bit.
- Para la tarea de spotting, el autor recomienda elevar el presupuesto de píxeles a `2048 * 28 * 28` y, si ambos lados de la imagen miden menos de 1500 px, reescalar la imagen 2x antes de procesarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-8bit (este) | 0,9B | no disponible | Apache-2.0 | MLX safetensors | Cuantizado a 8 bits, 1,09 GB, 385 tok/s en M4 Pro |
| PaddleOCR-VL-1.8-4bit | 0,9B | no disponible | Apache-2.0 | MLX safetensors | 0,70 GB, 500 tok/s, 4,7% de error de caracteres |
| PaddleOCR-VL-1.8-bf16 | 0,9B | no disponible | Apache-2.0 | MLX safetensors | 1,81 GB, 241 tok/s, referencia de fidelidad alta |
| PaddleOCR-VL-1.8 (original) | 0,9B | no disponible | Apache-2.0 | safetensors (PyTorch) | Checkpoint de referencia en fp32 |

Las tres variantes cuantizadas y el original comparten arquitectura, licencia y capacidades; la diferencia está en el equilibrio entre tamaño, velocidad y fidelidad. No se dispone en la información proporcionada de comparaciones con modelos de OCR de otros fabricantes.

## Limitaciones y advertencias

- La tarea de reconocimiento de gráficos es sensible a la precisión: sin eje y, el modelo estima los valores de las barras y cambia esas estimaciones entre bf16, 8-bit y fp32, incluso en la variante de mayor fidelidad.
- A 4 bits se observa un error de caracteres del 4,7% y cambios en la estructura de párrafos de páginas densas; no es recomendable para producción que exija fidelidad estricta.
- El modelo solo está empaquetado para MLX y Apple silicon; no se documenta una ruta de despliegue en GPU NVIDIA o entornos de servidor convencionales para esta variante.
- La tarea de spotting requiere una versión de mlx-vlm con el PR 2894; las versiones anteriores ignoran el parámetro `max_pixels` y producen cajas ligeramente distintas.
- No se dispone de información sobre sesgos, riesgo de alucinación en dominios específicos ni evaluación multilingüe más allá de las etiquetas de idioma.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción; la validación publicada se limita a 10 páginas de prueba.
- El modelo tiene 0,9B parámetros, por lo que su capacidad de razonamiento general es limitada frente a modelos de mayor tamaño; está especializado en análisis documental, no en tareas conversacionales abiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante equivalente en mlx-community: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Variante bf16 del mismo autor: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-bf16
- Variante 6-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-5bit
- Variante 4-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-4bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- PR de mlx-vlm con la corrección de `max_pixels`: https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama del autor con la corrección: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets sintéticos de prueba de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
