# fengraoyaoshi/HMH-Vision-Large-EDU

## Resumen

HMH Vision Large EDU es un clasificador de imágenes educativo de dos clases que distingue entre patrones de rayas horizontales (`horizontal`, etiqueta 0) y verticales (`vertical`, etiqueta 1). Lo publica el usuario fengraoyaoshi en Hugging Face como parte de la colección HMH Vision, un conjunto de modelos de vision transformer de distintos tamaños pensados para inspeccionar el coste de arquitecturas densas y el efecto del ancho del encoder.

El modelo cuenta con 86.129.664 parámetros en precisión FP32 y se distribuye como exportación de inferencia en el formato binario propietario HMHVIS01 (`model.hmv`), que requiere el runtime nativo HMH Vision 0.1.1 escrito en C++17. No es cargable mediante un pipeline estándar de Transformers. El repositorio ocupa 0,3 GB.

Su relevancia es exclusivamente didáctica: sirve para estudiar cómo escala un encoder ViT en anchura frente a profundidad, y para reproducir de principio a fin un flujo de generación de datos sintéticos, entrenamiento e inferencia. Los resultados perfectos que reporta (100 % en validación y test) se obtienen sobre datos generados por el mismo generador sintético y no deben extrapolarse a imágenes naturales ni a tareas de reconocimiento de Braille.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer con attention por ventanas de 7 × 7 más enlaces globales, bloques con pesos compartidos |
| Parámetros totales | 86.129.664 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 224 × 224 RGB en parches de 16 × 16, secuencia de 197 tokens) |
| Tipos de cuantización | No disponible; solo se publica exportación FP32 de inferencia |
| Idiomas soportados | Inglés y chino (documentación y metadatos); la tarea no es lingüística |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.hmv` (formato binario HMHVIS01, requiere runtime HMH Vision); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El encoder procesa imágenes de 224 × 224 RGB divididas en parches de 16 × 16, lo que produce una secuencia de 197 tokens incluyendo un token global aprendido. La atención usa 24 cabezas con ventanas locales de 7 × 7 más enlaces globales, con 9.997 aristas por cabeza. El ancho del modelo es de 1.536 canales y el ancho de la red feed-forward con compuerta es de 4.096. La compartición de pesos consiste en 3 bloques distintos aplicados en 2 pasadas, para un total de 6 llamadas. Esta configuración es la más ancha del conjunto de enseñanza, con menos bloques distintos que la variante Base y más canales por token.

El entrenamiento se realizó con 48 pasos, tamaño de lote 8, semilla 42 y tasa de aprendizaje 0,00005, sobre una GTX 1080 Ti con kernels CUDA FP32 públicos y AdamW en host. Los datos son completamente sintéticos: un generador produce patrones en escala de grises de 64 × 64 con ancho de raya, espaciado, fase, polaridad, deriva y ruido de píxel variables. Cada par de orientaciones comparte los mismos parámetros de escena y los pares permanecen dentro de un mismo split. En tiempo de ejecución, el modelo replica la escala de grises en los tres canales RGB, redimensiona bilinealmente y mapea los valores de píxel al intervalo [−1, 1]. El grupo de entrenamiento contiene 512 imágenes; validación y test contienen 64 semillas de escena independientes renderizadas en dos orientaciones cada una. No se emplearon RLHF ni DPO.

## Capacidades

- Clasificación binaria de imágenes entre dos etiquetas fijas: `horizontal` (0) y `vertical` (1).
- Siempre elige una de las dos etiquetas, incluso ante imágenes no relacionadas con rayas.
- Inferencia sobre imágenes en escala de grises o RGB, con preprocesado de redimensionado bilineal y normalización a [−1, 1] incluido en el runtime.
- Inspección de la arquitectura mediante la herramienta `inspect` del runtime nativo.
- Ejecución en CPU y en CUDA FP32 mediante el mismo ejecutable C++17.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües más allá de la documentación en inglés y chino.

## Casos de uso

- Docencia sobre escalado de vision transformers: el modelo permite medir el coste de proyecciones densas con 1.536 canales frente a variantes más estrechas del mismo conjunto, usando la herramienta `inspect` y comparando tiempos de inferencia.
- Reproducción de pipelines de datos sintéticos: el repositorio incluye `stripe_benchmark.py`, que permite regenerar los splits, verificar los digests SHA-256 y volver a entrenar desde cero con `--preset large`.
- Validación de runtimes propios: al usar un formato binario HMHVIS01 con cabecera que describe el layout de tensores y las etiquetas, sirve como banco de pruebas para implementar loaders nativos y comprobar checksums.
- Benchmark de kernels CUDA FP32: con 86 millones de parámetros y 24 cabezas de atención sobre 197 tokens, es un caso manejable para comparar implementaciones de atención con ventanas y enlaces globales en GPUs de gama antigua como la GTX 1080 Ti.
- Pruebas de regresión de preprocesado: el mapeo de gris a RGB, el redimensionado bilineal y la normalización a [−1, 1] están documentados, por lo que el modelo sirve para verificar que una implementación alternativa reproduce exactamente el pipeline.
- Demostración educativa de sobreajuste y evaluación engañosa: con 48 pasos de entrenamiento y un 100 % en splits del mismo generador, es un ejemplo claro de por qué las métricas sobre datos sintéticos no implican generalización a imágenes naturales.

## Benchmarks y rendimiento

| Split | Aciertos | Precisión | Entropía cruzada media |
|---|---:|---:|---:|
| Validación | 128/128 | 100,00 % | 3,86788e-10 |
| Test reservado | 128/128 | 100,00 % | 1,14631e-14 |

La evaluación se realizó con el archivo exportado real sobre CUDA FP32. Todos los splits provienen del mismo generador sintético. No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K, ni para conjuntos de imágenes naturales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 344.518.754 bytes en FP32, aproximadamente 0,32 GB, por lo que cabe holgadamente en cualquier GPU con más de 1 GB de memoria libre.
- GPU recomendadas: el autor entrenó y evaluó en una GTX 1080 Ti; cualquier GPU con soporte CUDA FP32 es suficiente, así como GPUs de centro de datos (A100, H100) si se quiere medir throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, y también en CPU mediante el backend `--backend cpu`.
- Opciones de despliegue: exclusivamente el runtime nativo HMH Vision 0.1.1 compilado en C++17 (`out/gpu/hmh-vision.exe` o `out/cpu/hmh-vision.exe`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y un pipeline de Transformers no puede cargar los pesos.
- Latencia y throughput estimados: no disponible. El autor advierte que el hardware, los compiladores y el orden de las operaciones en coma flotante pueden alterar los resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH Vision Large EDU | 86.129.664 | Imagen 224 × 224, secuencia de 197 tokens | Clasificación binaria de rayas | Apache 2.0 | Hugging Face, formato `model.hmv` |
| HMH Vision Base (misma colección) | No disponible | Misma entrada | Misma tarea | Apache 2.0 | Hugging Face, misma colección |
| Otras variantes de la colección HMH Vision (5 tamaños) | No disponible | Misma entrada | Misma tarea | Apache 2.0 | Hugging Face, misma colección |

No se dispone de datos comparativos frente a clasificadores de imágenes estándar como ViT-B/16 o ResNet-50, ya que la tarea sintética de dos clases no es directamente comparable con benchmarks de ImageNet.

## Limitaciones y advertencias

- El modelo solo distingue dos etiquetas y siempre devuelve una de ellas, incluso ante imágenes sin relación con rayas; no tiene clase de rechazo ni de incertidumbre.
- Los resultados del 100 % provienen de splits generados por el mismo generador sintético que los datos de entrenamiento. No hay evidencia de precisión en imágenes naturales, en reconocimiento de Braille ni en seguridad para uso asistencial, tal como advierte el propio autor.
- Sesgos conocidos: no disponible; no se han realizado análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede clasificar erróneamente cualquier imagen no relacionada como horizontal o vertical con total confianza.
- Riesgo de sobreajuste: el entrenamiento consta de solo 48 pasos con 512 imágenes, por lo que la generalización fuera del dominio sintético es altamente improbable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales (incluir la licencia, conservar los avisos y marcar archivos modificados); las dependencias de terceros y los datos de origen independiente mantienen sus propios términos.
- Caveat de producción: el formato propietario HMHVIS01 obliga a usar el runtime nativo HMH Vision, lo que impide integrarlo en stacks estándar basados en PyTorch o en servidores de inferencia convencionales sin escribir un adaptador.
- Los propios resultados pueden variar según hardware, compilador y orden de coma flotante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU
- Repositorio principal HMH Vision: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Pesos (`model.hmv`): https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU/resolve/main/model.hmv?download=true
- Configuración: https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU/blob/main/config.json
- Script de benchmark y generador: https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU/blob/main/stripe_benchmark.py
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
- Licencia: https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU/blob/main/LICENSE
