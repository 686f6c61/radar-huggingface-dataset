# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kingjones777. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, con capacidades de visión y tool calling. El objetivo de esta publicación es ofrecer una versión optimizada para máquinas AMD "Strix Halo" (Ryzen AI Max+ 395, gfx1151) que pueda ejecutarse con memoria unificada.

La relevancia de esta ficha radica en que documenta un flujo de trabajo completo de cuantización y aceleración sobre hardware AMD: cuantización ROCmFP4 con matriz de importancia (imatrix), decodificación especulativa mediante MTP (multi-token prediction) y DFlash2, y mediciones reales de rendimiento en un chip concreto. El repositorio ocupa 39,1 GB y acumula más de 10.000 descargas, lo que indica un interés notable en alternativas de inferencia local sobre GPUs AMD.

La arquitectura subyacente es un transformer MoE con atención estándar y soporte multimodal, derivado del modelo base de Qwen. La ficha se centra en la versión cuantizada y en los datos de rendimiento publicados por el autor, que incluyen velocidades de procesamiento de prompt y generación medidas en condiciones concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con soporte de visión |
| Parámetros totales | 35B (según el nombre del modelo base) |
| Parámetros activos | ~3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantización | ROCmFP4 (4 bits), Q4_0, imatrix, hcq8, ssmf32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración permite un rendimiento computacional cercano a un modelo denso de 3B mientras mantiene la capacidad representacional de un modelo de 35B. El modelo incluye capacidades de visión y tool calling, y soporta decodificación especulativa mediante MTP (multi-token prediction), lo que acelera la generación al predecir varios tokens por paso.

La versión publicada por kingjones777 es una cuantización de 4 bits en formato ROCmFP4, construida a partir del GGUF en BF16 y la matriz de importancia (imatrix) publicados en el repositorio oficial de GGUF. El autor ha medido el rendimiento en un Ryzen AI Max+ 395 (gfx1151) con 128 GiB de memoria unificada y ROCm 7.13.0. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es el uso de decodificación especulativa con dos drafters (MTP y DFlash2) que se seleccionan según la longitud del prompt, junto con rutas de procesamiento de prompt optimizadas (checkpoints dentro de una pasada de prompt, proyecciones de salida en F16, recurrencia de instrucciones matriciales y filas con padding para longitudes no múltiplos de 128). Estas optimizaciones están implementadas en el motor Super Roc, no en el modelo en sí.

## Capacidades

- Generación de texto y razonamiento en modo conversacional y de completado.
- Generación de código y matemáticas (el autor reporta pruebas con prompts de código).
- Capacidades de visión (el modelo base incluye soporte multimodal).
- Tool calling y function calling (verificado en las pruebas del autor).
- Soporte de agentes y razonamiento multi-paso (etiquetas think mencionadas en la model card del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking) activable o desactivable; las mediciones se hicieron con thinking desactivado.
- Decodificación especulativa con MTP y DFlash2 para acelerar la generación.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el modelo está optimizado para Ryzen AI Max+ 395 con memoria unificada, permitiendo ejecutar un MoE de 35B en un equipo compacto con velocidades de generación de 90-158 tok/s según el tipo de petición.
- Asistente de código en estación de trabajo: con tool calling y 65.536 tokens de contexto, puede integrarse en editores o pipelines de desarrollo para autocompletado y generación de código, con un rendimiento medido de 126 tok/s en prompts de código.
- Procesamiento de prompts largos: el autor reporta 4.169 tok/s de procesamiento de prompt para 11.731 tokens, lo que lo hace adecuado para tareas de análisis de documentos extensos o resumen de repositorios.
- Atención al cliente automatizada: la ventana de contexto de 65.536 tokens permite mantener conversaciones multi-turno con historial extenso; el autor verificó que el segundo turno reutiliza el 99,1 % del prompt desde caché.
- Agentes autónomos con tool calling: el soporte de function calling verificado en las pruebas permite construir agentes que invocan herramientas externas en flujos multi-paso.
- Análisis multimodal: las capacidades de visión del modelo base permiten procesar imágenes junto con texto, aunque el autor no publica mediciones específicas para tareas de visión.
- Despliegue en servidor con concurrencia: el autor midió 222 tok/s agregados con ocho peticiones simultáneas, lo que permite servir a varios usuarios en un solo equipo.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor se refieren a velocidad de inferencia, no a benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Medición | Configuración | Resultado |
|---|---|---|
| Procesamiento de prompt (11.731 tokens) | Super Roc 0.26.3, ROCm 7.13 | 4.168,9 tok/s |
| Generación, código corto (53 tokens prompt, 512 tokens) | Super Roc 0.26.3 | 157,7 tok/s |
| Generación, prosa corta (42 tokens prompt, hasta 512 tokens) | Super Roc 0.26.3 | 90,6 tok/s |
| Tokens draft aceptados | Super Roc 0.26.3 | 72,0 % |
| Generación con prompts de 1.576 a 26.831 tokens | Super Roc 0.26.0 | 114,3 a 141,3 tok/s |
| Generación en código (media de 6 prompts) | Super Roc 0.26.0 | 126,0 tok/s |
| Ocho peticiones simultáneas | Super Roc 0.26.0 | 222 tok/s agregados |
| Generación en Lemonade (media de 5 peticiones de código) | Super Roc 0.26.6, ROCm 10.2 | 156,4 tok/s |
| Procesamiento de prompt (14.400-22.100 tokens) en Lemonade | Super Roc 0.26.6, ROCm 10.2 | 3.644 tok/s |

Nota del autor: con ROCm 10.2 el procesamiento de prompt es aproximadamente un 9 % inferior que con ROCm 7.13; recomienda usar una build con ROCm 7.13 hasta que se corrija.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 39,1 GB; el autor indica que el modelo está pensado para Ryzen AI Max+ 395 con 128 GiB de memoria unificada. No se publica el tamaño exacto del archivo GGUF individual.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el único con mediciones publicadas. Existe una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU con menos memoria que el modelo: pueden mantener algunas capas en memoria del sistema a menor velocidad.
- Consumer GPU: no se publican mediciones para GPUs de consumo NVIDIA; el modelo está orientado a AMD.
- Opciones de despliegue: Super Roc (motor del autor, con `superroc serve llm --recipe auto`), Lemonade (mediciones publicadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: ver tabla de benchmarks. El autor reporta 157,7 tok/s en generación de código y 4.169 tok/s en procesamiento de prompt como mejores cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparativas directas con otros modelos en la información proporcionada. La model card incluye comparaciones únicamente entre versiones del mismo modelo y del mismo motor (Super Roc 0.25.0 vs 0.26.0 vs 0.26.3, y Super Roc vs Lemonade). No se conocen modelos comparables con datos verificables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFP4-GGUF | 35B totales / ~3B activos | 65.536 tokens (configurado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo derivado de Qwen, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad o tasas de alucinación; las mediciones del autor son exclusivamente de velocidad.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles. La longitud de contexto configurada en el ejemplo es de 65.536 tokens, pero no se especifica si es el máximo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el motor Super Roc es un proyecto del autor (kingjones30/superroc) con builds específicas por versión de ROCm; el autor advierte que con ROCm 10.2 el procesamiento de prompt cae un 9 % respecto a ROCm 7.13. Las rutas de prompt de la versión 0.26.3 redondean valores de forma distinta (RMSE de logits de prompt de 0,45 frente a 0,44/0,41 de la receta 0.26.2), lo que puede afectar a la reproducibilidad exacta.
- El modelo está optimizado para Strix Halo; en otras GPUs AMD solo hay build de vista previa sin mediciones publicadas.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en BF16; no se publican evaluaciones de calidad comparativas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Repositorio del drafter DFlash2: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- Vídeo de demostración: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF/resolve/main/media/qwen4-35b-a3b.mp4
