# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1 es una edición de pesos (weight editing) experimental derivada de Qwen/Qwen4-35B-A3B, publicada por el usuario cowWhySo. No es un modelo podado ni reentrenado: conserva la arquitectura y el recuento de parámetros completos de Qwen4 (56.823.261.843 parámetros según los metadatos del Hub) y aplica una edición de bajo rango sobre el delta de pesos entre Qwen4 y Swift-Qwen4 (ukisai/Swift-Qwen4-35B-A3B).

La edición retiene como máximo dos direcciones por matriz seleccionada (107 direcciones en total) y las aplica a 71 matrices de atención mediante SVD aleatorizado, calculando base + 1 × (B @ A) en FP32 y convirtiendo el resultado directamente a FP16. El checkpoint es mixto BF16/FP16 en safetensors, con el identificador de investigación `first_2`.

Su relevancia es metodológica: es un candidato experimental de investigación sobre edición de pesos en modelos MoE multimodales, con evidencia limitada a matemáticas y sin evaluación del paquete exportado. El autor advierte explícitamente de que los resultados deben tratarse como no fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), derivada de Qwen/Qwen4-35B-A3B; sin cambios arquitectónicos |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16/FP16 mixto; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16/FP16 mixto; 71 matrices de atención en FP16, resto BF16) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen4-35B-A3B, incluyendo los tensores de visión y MTP (multi-token prediction) del checkpoint original. La modificación consiste en una edición de pesos de bajo rango: se calcula el delta entre Swift-Qwen4 y Qwen4, se retienen hasta dos direcciones por matriz mediante SVD aleatorizado (107 direcciones sobre 71 matrices de atención) y se recompone como base + 1 × (B @ A) en FP32, con conversión directa a FP16. Los factores FP32 ocupan 3,03 MiB.

No se realizó entrenamiento por gradiente para esta derivada. El checkpoint conserva el recuento de parámetros original y solo cambia el dtype de las 71 matrices seleccionadas de BF16 a FP16. Incluye una subcarpeta `tokenizer-compat` para Transformers y archivos BUILD.json, SHA256SUMS y CHANGES.md con procedencia e integridad.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), con los tensores de visión del checkpoint original intactos.
- Razonamiento matemático: en el experimento previo con Q3 fijo, el modelo resolvió 48/48 problemas de matemáticas retenidos.
- Modo de razonamiento con etiquetas think (mencionado en la evidencia sobre tokens previos al marcador de cierre de pensamiento).
- Soporte de tool calling, agentes y multilingüismo: no disponible (no documentado en la información proporcionada; se asume herencia del base, pero no se confirma).
- Decodificación MTP (multi-token prediction) disponible por herencia de los tensores del modelo base.

## Casos de uso

- Investigación en edición de pesos: reproducir y auditar la metodología de retención de direcciones de bajo rango sobre deltas de modelos MoE, usando los archivos BUILD.json y SHA256SUMS para verificar la integridad de la transformación.
- Evaluación comparativa de eficiencia en razonamiento matemático: replicar el protocolo de 24 preguntas GSM8K y 24 problemas MATH-500 con respuesta entera para medir la reducción de tokens generados (18,53% en el experimento previo).
- Estudio de robustez de checkpoints derivados: analizar cómo la conversión selectiva a FP16 de matrices de atención afecta a la calidad de salida y a la estabilidad numérica frente al base BF16.
- Análisis de tokens de razonamiento: medir la variación en la longitud del bloque de pensamiento (26,07% de reducción observada en el conjunto matemático) para estudiar el comportamiento del modo de razonamiento.
- Docencia y formación técnica: usar el modelo como ejemplo práctico de edición de pesos sin reentrenamiento, con notebook de construcción incluido en el repositorio.
- Integración experimental en pipelines de Transformers: cargar el checkpoint con `AutoModelForMultimodalLM` y la subcarpeta `tokenizer-compat` para pruebas de inferencia multimodal en entornos de investigación con memoria suficiente.

## Benchmarks y rendimiento

Datos disponibles del experimento previo con Q3 fijo (no del paquete exportado v0.2.1):

| Metrica | Base | SwiftCut | Variacion |
|---|---|---|---|
| Problemas matematicos resueltos (retenidos) | 48/48 | 48/48 | 0 |
| Tokens generados totales | 27.884 | 22.717 | -18,53% |
| GSM8K (24 preguntas) | no disponible | no disponible | -10,68% |
| MATH-500 (24 problemas con respuesta entera) | no disponible | no disponible | -20,38% |
| Tokens antes del marcador de cierre de think | no disponible | no disponible | -26,07% |

El autor indica que el constructor de la release no ha ejecutado benchmarks sobre estos archivos concretos y que estas mediciones no demuestran ahorros en código, planificación, escritura, otros dominios ni en tiempo de reloj. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56,8 mil millones de parámetros en BF16/FP16, el checkpoint completo requiere del orden de 110-115 GB de memoria en el formato publicado; el tamaño del repositorio es 113,7 GB.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del checkpoint, se requiere hardware de clase servidor (A100/H100 de 80 GB en configuraciones multi-GPU o con cuantización).
- Cabe en GPU de consumo: no en el formato BF16/FP16 completo; no se documentan opciones de cuantización para reducir la huella.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM`, `dtype="auto"` y `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito adicional: el autor indica que se necesita una cuenta autenticada para pesos privados y memoria suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1 | 56,8B (metadatos Hub) | no disponible | apache-2.0 | Edición de pesos experimental; sin benchmarks del paquete |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base oficial del que deriva |
| ukisai/Swift-Qwen4-35B-A3B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo del que se extrae el delta de pesos |

No se dispone de datos de rendimiento del paquete exportado para comparar frente a alternativas en igualdad de condiciones.

## Limitaciones y advertencias

- Los resultados del paquete exportado no están verificados: el constructor de la release no ejecutó benchmarks sobre estos archivos y el autor pide tratar las salidas como no fiables.
- La evidencia de eficiencia es exclusivamente matemática (GSM8K y MATH-500 seleccionados) y proviene de un experimento previo con Q3 fijo; no demuestra ahorros en código, planificación, escritura, otros dominios, tiempo de reloj ni en este paquete.
- Mezcla de dtypes BF16/FP16: un loader puede reconvertir las 71 matrices a BF16; es necesario comprobar los dtypes en tiempo de ejecución antes de comparar resultados.
- Repositorio de investigación en GitHub puede requerir acceso de colaborador, lo que limita la reproducibilidad externa.
- Requiere cuenta autenticada para pesos privados según la model card.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles (no documentados).
- Restricciones de licencia: apache-2.0, pero los archivos de licencia y atribución de los modelos upstream acompañan a la derivada; deben revisarse antes de uso comercial.
- Es un candidato experimental v0.2.1; no se recomienda su uso en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Repositorio de investigación: https://github.com/whit3rabbit/qwen4-weight-lab
- Snapshot de evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodología: https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construcción: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Modelo Swift-Qwen4: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
