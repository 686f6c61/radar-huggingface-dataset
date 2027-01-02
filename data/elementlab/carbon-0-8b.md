# ElementLab/Carbon-0.8B

## Resumen

Carbon-0.8B es un modelo de lenguaje de 752 millones de parámetros desarrollado por Element (perfil WpyQwq en ModelScope) y publicado en Hugging Face bajo licencia Apache 2.0. Está diseñado específicamente para despliegue local en GPU de consumo, con pesos en BF16 de aproximadamente 1,50 GB, y cubre cinco idiomas: inglés, chino, japonés, francés y ruso.

Su propuesta técnica se apoya en un backbone híbrido de atención que combina capas Gated DeltaNet recurrentes con capas de atención completa: de las 24 capas totales, solo 6 mantienen caché KV completa y las otras 18 mantienen estado recurrente. Este diseño reduce el coste de memoria durante la decodificación en contextos largos, con una ventana máxima de entrada de 256k tokens y hasta 128k tokens nuevos de generación.

El modelo ofrece dos modos de razonamiento (`off` y `high`) con etiquetas think internas y perfiles de muestreo predefinidos. La relevancia actual reside en que el autor publica una evaluación comparativa frente a Qwen3.5-0.8B en modo thinking, con mejoras en varios benchmarks de conocimiento y seguimiento de instrucciones, aunque con conjuntos de evaluación propios y muestras reducidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 6 grupos de 3 capas Gated DeltaNet + 1 capa de atención completa; 24 capas en total, hidden size 1.024, feed-forward 3.584 |
| Parametros totales | 752.393.024 (embeddings de entrada y cabeza de salida compartidos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrada máxima de 256k tokens (incluye historial, plantilla y tokens de control); hasta 128k tokens nuevos de generación compartidos entre thinking, respuesta final y reintentos |
| Tipos de cuantizacion | No disponible documentado por el autor; los pesos se distribuyen en BF16 Safetensors y el modelo puede ejecutarse con llama.cpp |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja), francés (fr), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en BF16 (repositorio de 1,5 GB) |

## Arquitectura y entrenamiento

Carbon-0.8B adopta el diseño de atención híbrida del backbone de texto de Qwen3.5. La red se organiza en 6 grupos de 4 capas: dentro de cada grupo, las tres primeras capas son Gated DeltaNet con actualización de estado recurrente y las tres cabezas de clave y valor con dimensión de cabeza 128 (16 heads), mientras que la cuarta capa es una atención completa con 8 query heads, 2 key-value heads y dimensión de cabeza 256. En decodificación, solo 6 capas mantienen caché KV completa y las otras 18 mantienen estado recurrente y una caché de convolución corta.

El modelo incorpora dos modos de razonamiento (`off` y `high`) con etiquetas think internas, junto con tres perfiles de muestreo predefinidos: `reason` (temperatura 1,00, top-p 0,95, top-k 20, presence penalty 1,50) para thinking, `balanced` (0,70 / 0,80 / 20 / 1,50) para respuesta directa y `cool` (0,45 / 0,95 / 20 / 0,45) para preguntas numéricas. Existe además una rama numérica opcional que solo se activa en prompts de un solo turno elegibles: se prefija con cuatro posiciones de control que representan un bloque think vacío ya cerrado, intenta generar hasta 288 tokens nuevos y reintenta una vez por la ruta estándar si la salida no termina correctamente o el número de la última línea no se puede parsear.

No se han proporcionado en la información disponible los datos de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones adicionales más allá del diseño híbrido y la rama numérica descrita.

## Capacidades

- Generación de texto en cinco idiomas: inglés, chino, japonés, francés y ruso.
- Modo de razonamiento dual: `off` (respuesta directa) y `high` (thinking, con etiquetas think).
- Seguimiento de instrucciones en tareas de formato, validado en IFEval (47,97% con 150 ítems).
- Razonamiento de conocimiento en dominios académicos: evaluado en C-Eval, MMLU-Redux, MMMLU, MMLU-Pro, SuperGPQA y GPQA Diamond.
- Manejo de contextos largos: LongBench v2 con ventana de entrada de hasta 256k tokens y caché KV reducida a 6 capas.
- Capacidad numérica especializada: rama de baja temperatura para preguntas numéricas de un solo turno con presupuesto de al menos 384 tokens nuevos y entrada máxima de 640 tokens por lote.
- Restricciones de ordenación de listas: cubre un subconjunto de listas de enteros no negativos de 2 a 16 elementos (por ejemplo, ordenar en orden descendente y devolver un array JSON).
- Interfaz de ejecución: script `example.py` con funciones `load`, `reply` y `model.release_channel()`, además de ejecución mediante llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Despliegue local en GPU de consumo: con pesos BF16 de 1,50 GB y 752M de parámetros, el modelo cabe en GPUs de gama media y puede ejecutarse sin cuantización adicional en tarjetas compatibles con BF16, lo que lo hace adecuado para prototipos en portátil o estación de trabajo.
- Razonamiento de conocimiento en dominio académico: los resultados de C-Eval (54,50%), MMLU-Redux (62,00%) y MMLU-Pro (56,25%) en modo thinking lo sitúan como asistente para preguntas de cultura general y ciencia en inglés y chino.
- Procesamiento en cinco idiomas: atiende consultas en inglés, chino, japonés, francés y ruso sin modelos adicionales, útil en soporte o documentación multilingüe.
- Tareas de formato estructurado: el caso de ejemplo del autor (ordenar enteros descendente y devolver JSON) demuestra que puede usarse para transformaciones de datos acotadas con salida estricta, siempre dentro del subconjunto de listas de 2 a 16 enteros no negativos.
- Ventana de contexto larga: con 256k tokens de entrada y caché KV limitada a 6 capas, es aplicable a análisis de documentos extensos y resúmenes de historial largo, aunque con verificación adicional de resultados factuales.
- Preguntas numéricas puntuales: la rama numérica con perfil `cool` permite respuestas deterministas de baja temperatura en preguntas de un solo turno, con presupuesto de 384 tokens nuevos y entrada limitada a 640 tokens por lote.
- Integración embebida: al pesar 1,5 GB y ser ejecutable con llama.cpp, puede integrarse en aplicaciones de escritorio o servidores modestos sin infraestructura de GPU de centro de datos.

## Benchmarks y rendimiento

Los resultados siguientes son los publicados por el autor en la model card, medidos en modo thinking y comparados con la columna de thinking de la model card oficial de Qwen3.5-0.8B. El propio autor advierte de que los conjuntos de muestras y los pipelines de evaluación pueden diferir entre ambos. El autor también señala que la tabla oficial reporta 11,9% para GPQA sin especificar si se trata del subconjunto Diamond.

| Benchmark | Items | Carbon | Qwen3.5-0.8B oficial |
|---|---:|---:|---:|
| C-Eval | 80 | 54,50% | 50,5% |
| MMLU-Redux | 80 | 62,00% | 59,5% |
| MMMLU | 140 | 42,14% | 44,3% |
| IFEval | 150 | 47,97% | 44,0% |
| MMLU-Pro | 80 | 56,25% | 42,3% |
| SuperGPQA | 80 | 27,50% | 21,3% |
| GPQA Diamond | 198 | 32,32% | 11,9% |
| LongBench v2 | 180 | 26,53% | 26,1% |

Eficiencia de inferencia en modo thinking frente a respuesta directa (810 prompts idénticos):

| Modo | Items | Tokens generados | Tiempo | Respuestas válidas |
|---|---:|---:|---:|---:|
| Thinking | 810 | 556.265 | 582,0 s | 795/810 |
| Direct | 810 | 215.515 | 292,0 s | 800/810 |

Según el autor, la respuesta directa genera un 61,3% menos de tokens y reduce el tiempo total de generación un 49,8% respecto al modo thinking.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de 1,50 GB, el peso del modelo ocupa aproximadamente 1,5 GB; hay que añadir el estado recurrente de 18 capas y la caché KV de 6 capas, cuya magnitud depende de la longitud de contexto y del batch.
- GPU recomendadas: el autor indica usar una GPU NVIDIA con soporte de BF16 y dependencias CUDA y Python coincidentes; no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño de pesos (1,50 GB en BF16) y la reducción de caché KV a 6 capas lo hacen viable en GPUs de consumo compatibles con BF16.
- Opciones de despliegue: el script `example.py` del repositorio (funciones `load`, `reply`, `release_channel`) y llama.cpp; el autor no documenta vLLM, Ollama ni TGI.
- Latencia y throughput: el autor reporta 582,0 s para 810 prompts en modo thinking (556.265 tokens generados) y 292,0 s en modo directo (215.515 tokens). No se indica el hardware empleado en esas mediciones.
- Limitaciones de la rama numérica: requiere presupuesto de al menos 384 tokens nuevos y entrada máxima de 640 tokens por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (modo thinking) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Carbon-0.8B (ElementLab) | 752.393.024 | Entrada 256k, generación 128k | C-Eval 54,50%, MMLU-Redux 62,00%, IFEval 47,97%, GPQA Diamond 32,32% | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3.5-0.8B (Qwen) | No disponible en la información | No disponible | C-Eval 50,5%, MMLU-Redux 59,5%, IFEval 44,0%, GPQA 11,9% | No disponible en la información | Model card oficial en ModelScope y Hugging Face |

No se han documentado en la información disponible otros modelos comparables de la misma categoría (aproximadamente 0,8B parámetros, orientados a despliegue local). La única referencia aportada por el autor es Qwen3.5-0.8B, del que además se reutiliza el diseño de atención híbrida.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos del modelo.
- Riesgo de alucinación: el autor advierte explícitamente de que las respuestas largas, las preguntas de conocimiento factual y los cálculos complejos requieren verificación adicional.
- Cobertura multilingüe parcial: solo se declaran en, zh, ja, fr y ru; no hay soporte documentado para español u otros idiomas, y el rendimiento por idioma no se desglosa en los benchmarks.
- Modo thinking limitado: la evaluación publicada usa muestras pequeñas (80 ítems en C-Eval, MMLU-Redux, MMLU-Pro, SuperGPQA y MMMLU; 140-198 en el resto) y el autor reconoce que los pipelines y conjuntos pueden diferir de los de Qwen, por lo que las comparativas no son estrictamente homogéneas.
- GPQA ambiguo: la cifra oficial de Qwen (11,9%) no especifica si corresponde al subconjunto Diamond, de modo que la comparación en esa fila es imprecisa.
- Rama numérica restringida: se activa solo en prompts de un solo turno elegibles, con presupuesto mínimo de 384 tokens nuevos y entrada máxima de 640 tokens por lote; queda desactivada en modo thinking, diálogo multi-turno, salidas numéricas estrictas, entradas demasiado largas y presupuestos insuficientes.
- Restricciones de formato: las restricciones de ordenación de listas cubren solo un subconjunto de listas de enteros no negativos de 2 a 16 elementos.
- Solo texto: la implementación actual no admite visión ni audio.
- Rendimiento en contextos largos moderado: LongBench v2 se sitúa en 26,53%, similar al 26,1% de Qwen, lo que indica margen de mejora en tareas de contexto extenso.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial; no obstante, al ser un modelo de razonamiento generativo, conviene auditar las salidas en producción.
- Modelo reciente y con tracción nula: 0 descargas y 1 like en el momento de la ficha (creado y actualizado el 2 de enero de 2027), sin `pipeline` declarado en el Hub, lo que implica ausencia de validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ElementLab/Carbon-0.8B
- Perfil de Element en ModelScope: https://www.modelscope.cn/profile/WpyQwq
- Descarga del modelo en ModelScope: `modelscope download --model WpyQwq/Carbon-0.8B --local_dir ./Carbon-0.8B`
- Model card oficial de Qwen3.5-0.8B en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen3.5-0.8B
- Tabla oficial de Qwen3.5-0.8B en Hugging Face (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/README.md#language
- Script de ejemplo incluido en el repositorio: `./example.py`
- Diagrama de arquitectura incluido en el repositorio: `./assets/architecture.png`
- Material gráfico del proyecto: `./assets/element.png`
