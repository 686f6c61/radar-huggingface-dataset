# joeynyc/CellGemma-E4B-MLX-8bit-g32

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, orientado a la predicción de expresión génica a partir de experimentos de perturbación en células individuales (single-cell). Esta ficha describe la conversión no oficial a formato MLX 8-bit con grupos de 32 (g32) publicada por el usuario joeynyc, pensada para ejecutarse en Apple Silicon. El modelo base resuelve el problema de predecir cómo cambia el perfil transcriptómico de una célula cuando se perturba un gen, una tarea central en genómica funcional y descubrimiento de fármacos.

La conversión mantiene la arquitectura original de Gemma 4 (variante E4B) con 7.730.531.328 parámetros totales y un promedio medido de 9,5333 bits por peso. No es un modelo conversacional: la etapa 1 emite una lista ordenada de genes con signo a partir de un prompt de línea base y perturbación, y los 13 decodificadores de expresión específicos de cada conjunto de datos de la etapa 2 se incluyen sin modificar en el directorio `decoders/`. La licencia es Apache 2.0.

La relevancia de esta conversión es práctica: permite ejecutar inferencia del modelo biológico en un Mac con memoria unificada (probado en un M4 con 24 GB), con una asignación pico de MLX de 9,41 GiB. El repositorio ocupa 9,2 GB e incluye pesos en safetensors, receta de precisión mixta y sumas de verificación SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (variante E4B), transformer, pesos en precisión mixta MLX |
| Parametros totales | 7.730.531.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark usó un límite de 8.192 tokens de generación) |
| Tipos de cuantizacion | 8-bit afín en grupos de 32 (MLP y proyecciones de atención); embedding por capa en grupos de 64; embedding de tokens y proyecciones/gates lineales por capa en BF16; promedio medido 9,5333 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con decodificadores en `decoders/` |

## Arquitectura y entrenamiento

El modelo base es CellGemma E4B de Google DeepMind, una variante de la familia Gemma 4 adaptada al dominio de transcriptómica de célula única. La conversión de joeynyc aplica una política de precisión mixta: las proyecciones de MLP y atención usan pesos afines de 8 bits en grupos de 32, el lookup de embedding por capa usa grupos de 8 bits de tamaño 64, y el embedding de tokens (atado) y las lineales de proyección/gate por capa permanecen en BF16. No hay destilación. Los dos shards principales suman 9,21 GB en decimal, excluyendo decodificadores y tokenizador.

La etapa 1 del modelo genera una lista ordenada de genes con signo a partir de un prompt de línea base y perturbación. La etapa 2 reconstruye vectores de log-fold-change mediante 13 decodificadores de expresión específicos de conjunto de datos, incluidos sin cambios. El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no está documentado en la información disponible. La conversión registra versiones de librerías en `conversion-runtime.json` y la política de precisión en `recipe.json`.

## Capacidades

- Predicción de expresión génica: genera listas ordenadas de genes con signo a partir de prompts de línea base y perturbación.
- Reconstrucción de log-fold-change mediante decodificadores específicos de conjunto de datos (13 en total).
- Inferencia en Apple Silicon mediante MLX-LM, con soporte de generación en streaming.
- Ejecución local sin código remoto (`trust_remote_code=False`).
- No es un modelo conversacional ni de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Análisis de perturbaciones genéticas in silico: dado un perfil de línea base y una perturbación (por ejemplo, K562), el modelo emite una lista ordenada de genes afectados que el investigador puede priorizar antes de validación experimental.
- Reconstrucción de perfiles transcriptómicos: usando los decodificadores de la etapa 2, se obtienen vectores de log-fold-change comparables con referencia BF16, útiles para explorar respuestas celulares sin coste de secuenciación.
- Prototipado en portátiles Apple Silicon: la conversión cabe en un M4 con 24 GB de memoria unificada (pico de 9,41 GiB), lo que permite iterar localmente sin GPU dedicada.
- Docencia y formación en biología computacional: el ejemplo incluido (`examples/k562-input.txt`) sirve como prueba de humo de carga y generación en un entorno reproducible.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `validation.json` con métricas frente a BF16, útil para decidir entre la versión de 6 bits y la de 8 bits según el equilibrio memoria/precisión.
- Verificación de integridad en pipelines: las sumas SHA256 (`SHA256SUMS`) permiten validar artefactos antes de integrarlos en flujos de análisis reproducibles.

## Benchmarks y rendimiento

Una ejecución nativa en un Apple M4 Mac mini con 24 GB de memoria unificada, MLX 0.32.2 y MLX-LM 0.32.0, decodificación greedy y referencia Spark BF16 de pesos originales.

| Caso | Tokens | Motivo de fin | LFC Pearson | Spearman de rangos con signo |
|---|---:|---|---:|---:|
| K562 | 1.927 | stop | 0,776 | 0,933 |
| Tahoe | 8.192 | límite de longitud | 0,894 | 0,947 |

Asignación pico de MLX: 9,41 GiB, con 0 GiB de crecimiento neto de swap a nivel de sistema en la ejecución emparejada. Frente a la versión de 6 bits mixta en las mismas entradas, la de 8 bits obtuvo mayor acuerdo en Tahoe (0,894 frente a 0,877) pero menor en K562 (0,776 frente a 0,817), y usó 0,77 GiB más de memoria pico. Estos resultados miden acuerdo con BF16 en dos entradas, no precisión experimental ni validez clínica.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 9,41 GiB en MLX; repositorio de 9,2 GB.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada; probado en M4 con 24 GB.
- ¿Cabe en GPU de consumo? Sí, en Macs Apple Silicon; no se documenta soporte para GPU NVIDIA/AMD en esta conversión.
- Opciones de despliegue: MLX-LM (runtime medido, con `requirements-mac.txt`); otras opciones no disponibles.
- Latencia y throughput: no disponibles; el benchmark usó un límite de 8.192 tokens y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B MLX 8-bit g32 (este) | 7.730.531.328 | no disponible | MLX safetensors, 8-bit g32 | Apache 2.0 | Hugging Face (34 descargas) |
| CellGemma E4B MLX 6-bit Mixed | no disponible | no disponible | MLX safetensors, 6-bit mixto | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b (BF16 original) | no disponible | no disponible | Transformers safetensors | Apache 2.0 | Hugging Face |

En las mismas entradas, la versión de 8 bits mostró mayor acuerdo en Tahoe (0,894 frente a 0,877) y menor en K562 (0,776 frente a 0,817) que la de 6 bits, con 0,77 GiB más de memoria pico. No se dispone de datos de benchmarks frente a otros modelos biológicos comparables.

## Limitaciones y advertencias

- No es un modelo de chat ni un asistente general; su uso está restringido a predicción de expresión génica.
- Los resultados miden acuerdo con BF16 en dos entradas, no precisión experimental ni validez clínica.
- Una ejecución anterior de este artefacto superó el presupuesto de 1 GiB de crecimiento de swap; el delta es a nivel de host y no garantiza el uso de memoria en otro Mac.
- El informe de revisión está marcado como `review_needed`, no aprobado por el operador.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; tratándose de un modelo biológico, las predicciones requieren validación experimental.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero esta conversión es no oficial y no es un lanzamiento de Google.
- El ejemplo de 32 tokens es solo una prueba de humo, no una predicción completa.

## Enlaces

- Hugging Face: https://huggingface.co/joeynyc/CellGemma-E4B-MLX-8bit-g32
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Versión de 6 bits mixta: https://huggingface.co/joeynyc/CellGemma-E4B-MLX-6bit-Mixed
- Model card original (referenciada como `UPSTREAM_README.md` en el repositorio)
