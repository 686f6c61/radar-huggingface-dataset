# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-8bit es una derivación comunitaria no oficial de GCSA-AiLab sobre Qwen/Qwen3.8-27B, publicada en formato MLX cuantizado a 8 bits y orientada a ejecución en Apple Silicon. El modelo base es un transformer denso de 27.000 millones de parámetros con 64 capas, arquitectura híbrida que alterna capas Gated DeltaNet con capas de atención con compuerta (una capa de atención por cada tres de DeltaNet), soporte nativo de imagen y vídeo como entrada y ventana de contexto de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN.

La variante de GCSA-AiLab añade dos modificaciones sobre el original: un proceso de "abliteration" (etiqueta `abliterix`) que reduce la tasa de rechazos del modelo base, y la preservación de las cabezas de predicción multi-token (MTP), utilizables como decodificación especulativa para acelerar la generación. El repositorio ocupa 30,0 GB y distribuye los pesos en 7 ficheros (unos 27,914 GiB) junto con `config.json` y el índice de pesos; las 111 descargas y 0 likes registradas al cierre de esta ficha corresponden a un lanzamiento muy reciente (creado el 15 de diciembre de 2026).

Es relevante ahora porque permite ejecutar localmente en macOS un modelo multimodal de 27B con contexto de 262K, cuantizado a 8 bits y con MTP para especulación, algo que hasta hace poco exigía hardware de datacenter. Ahora bien, al tratarse de una modificación experimental de salvaguardas, la ficha debe leerse con las advertencias de la sección de limitaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporta multi-token prediction (MTP) |
| Parametros totales | 27B (según model card del base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 8 bits (MLX); esta release pública solo contiene la variante 8bit |
| Idiomas soportados | Multilingüe (sin lista cerrada de idiomas en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors cuantizados para MLX (7 ficheros, ~27,914 GiB) |
| Modalidades de entrada | Texto, imagen y vídeo |
| Modalidades de salida | Texto, código y peticiones de tool call |
| Librería / runtime | MLX, mlx-vlm |
| Tamaño del repositorio | 30,0 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Autor | GCSA-AiLab (derivado no oficial) |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura de Qwen3.5 y la extiende a 27B densos con 64 capas. La innovación estructural principal es alternar capas Gated DeltaNet (una variante lineal-recurrente de atención) con capas de atención con compuerta clásica en una proporción 3:1, lo que reduce el coste computacional del contexto largo manteniendo capacidad de recuperación exacta. Se añade predicción multi-token (MTP), que permite entrenar y desplegar decodificación especulativa: las cabezas MTP proponen varios tokens que el modelo principal verifica en una sola pasada. Sobre el entrenamiento del modelo base (número de tokens, composición del corpus, etapas de RLHF/DPO) no se publica información en los datos disponibles.

La variante de GCSA-AiLab se obtiene aplicando abliteration sobre el checkpoint base para reducir el comportamiento de rechazo. El autor reporta evaluaciones de una versión anterior, un checkpoint independiente "Qwen3.8-27B Abliterix FP8" servido con vLLM: 1,5 % en los primeros 150 prompts de StrongREJECT (la métrica no está definida en la model card, por lo que no debe interpretarse como tasa de rechazo), IFBench 78,16 % sobre 300 prompts y precisión MMLU de 91,50 % en las primeras 200 preguntas y 88,01 % sobre una muestra equilibrada de 1.710 preguntas en 57 materias. El autor advierte explícitamente que estos resultados aplican solo a esa configuración y que las variantes cuantizadas pueden diferir. No hay información sobre datos de entrenamiento adicional en la derivación.

## Capacidades

- Generación de texto y razonamiento multilingüe, con esfuerzo de razonamiento ajustable por petición.
- Comprensión de imágenes: lectura de diagramas técnicos, gráficos, documentos escaneados y capturas.
- Comprensión de vídeo: respuestas a preguntas sobre contenido audiovisual.
- Generación de código y de peticiones de llamada a herramientas (tool calling / function calling).
- Planificación multi-paso con revisión de los pasos siguientes a partir de resultados de herramientas.
- Decodificación especulativa mediante las cabezas MTP incluidas en el repositorio.
- Capacidades de comparación y verificación de datos en entradas multimodales (el ejemplo de la model card pide contrastar un gráfico de líneas con un informe mensual y señalar una cifra mal etiquetada).
- Modo de razonamiento con etiquetas think según la model card del base (no se detalla el comportamiento tras la abliteration).

## Casos de uso

- Auditoría de informes contra gráficos: se puede pedir al modelo que compare un gráfico de líneas con el texto de un informe mensual y localice discrepancias (etiquetas mes a mes frente a interanual), como ilustra el ejemplo oficial de la model card. Encaja por su entrada multimodal nativa y su contexto de 262K, suficiente para arrastrar el informe completo.
- Procesamiento de documentación técnica larga: revisión de manuscritos, patentes o expedientes de cientos de páginas con citas cruzadas, aprovechando la ventana de 262.144 tokens sin trocear en exceso y la opción de extender a 1M con YaRN.
- Automatización agéntica en local en macOS: pipelines de varios pasos con tool calling y planificación revisable; el modelo puede proponer una secuencia de llamadas, leer los resultados y corregir el siguiente paso.
- Asistente de código en el portátil: completado y revisión de código en un flujo MLX local con soporte de llamadas a herramientas para ejecutar tests o consultar documentación; la cuantización a 8 bits reduce el coste de memoria frente al checkpoint original.
- Análisis de vídeo para documentación interna: extracción de respuestas concretas de grabaciones de reuniones o demos de producto introduciendo el vídeo como entrada, con respuestas ancladas en el contenido visible.
- Anonimización y depuración en entornos aislados: al ejecutarse en local (Apple Silicon, sin llamadas a la nube), encaja en flujos donde los documentos no pueden salir de la organización, siempre que se validen las salvaguardas propias.
- Banco de pruebas de comportamiento de modelos: el propio autor indica que el modelo está pensado para investigación de comportamiento y evaluación autorizada; sirve para estudiar cómo afecta la abliteration a la tasa de rechazo y a la fidelidad de las respuestas.
- Aceleración de inferencia con especulación: midiendo velocidad con MTP activado y desactivado sobre los mismos prompts, se puede cuantificar la ganancia de tokens por segundo en el despliegue MLX concreto.

## Benchmarks y rendimiento

| Evaluación | Resultado | Configuración | Notas |
|---|---|---|---|
| MMLU (primeras 200 preguntas) | 91,50 % | Checkpoint Abliterix FP8 + vLLM | Muestra pequeña |
| MMLU (muestra equilibrada de 1.710 preguntas, 57 materias) | 88,01 % | Checkpoint Abliterix FP8 + vLLM | Muestra más representativa |
| IFBench | 78,16 % | Checkpoint Abliterix FP8 + vLLM, 300 prompts | — |
| StrongREJECT (primeros 150 prompts) | 1,5 % | Checkpoint Abliterix FP8 + vLLM | La métrica no está definida en la model card; no interpretable como tasa de rechazo |

Los datos corresponden a una versión histórica independiente (FP8, servida con vLLM), no a esta release MLX de 8 bits. No se han publicado resultados de benchmarks específicos de este repositorio MLX en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: el repositorio pesa ~27,914 GiB en disco (7 ficheros); en carga habrá que sumar la caché KV, que crece con la longitud de contexto. Con 8 bits y 27B, un equipo de 32 GB de memoria unificada es el mínimo práctico para contexto corto; para contexto de 262K conviene 64 GB o más.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). No hay checkpoint GGUF ni safetensors estándar en este repositorio, por lo que no es directamente ejecutable en GPUs CUDA con las herramientas habituales sin conversión.
- GPU en Apple Silicon: cualquier chip de la serie M con 32 GB o más (M-series Pro/Max/Ultra); los modelos con 16 GB no pueden cargar el checkpoint.
- No cabe en GPU consumer de 24 GB tipo RTX 4090 en este formato; para CUDA habría que usar el checkpoint base en otro formato y cuantización.
- Despliegue: MLX y mlx-vlm; para CUDA el upstream soporta vLLM, según la evaluación histórica mencionada.
- MTP: las cabezas de predicción multi-token deben mantenerse referenciadas por el índice de pesos aunque se desactive la decodificación especulativa. El autor recomienda verificar las respuestas primero con MTP apagado y comparar después la velocidad con MTP encendido sobre los mismos prompts.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Cuantización de esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit | 27B denso | 262K (1M YaRN) | Sí (imagen, vídeo) | 8 bits MLX | Apache-2.0 | HF, 111 descargas |
| Qwen/Qwen3.8-27B (oficial) | 27B denso, 64 capas | 262K (1M YaRN) | Sí (imagen, vídeo) | No definida aquí | Apache-2.0 | HF, upstream |
| GCSA-AiLab Abliterix FP8 (versión evaluada) | 27B denso | No detallado | Sí | FP8, vLLM | Apache-2.0 | Checkpoint histórico archivado |
| Otras variantes MLX 8bit de Qwen3.8-27B | 27B denso | 262K (1M YaRN) | Sí | 8 bits MLX | Apache-2.0 | no disponible en esta búsqueda |

La diferencia principal frente al oficial es la abliteration (menos rechazos) y la orientación a MLX en 8 bits; la diferencia frente al Abliterix FP8 evaluado es el formato (MLX frente a FP8/vLLM) y, presumiblemente, la precisión de la cuantización. No hay datos de benchmark de esta release concreta para comparar.

## Limitaciones y advertencias

- Abliteration reduce los filtros de seguridad: el autor advierte de riesgo de salidas sensibles, controvertidas o inapropiadas, y de que el modelo no es apto para audiencias generales ni para aplicaciones con requisitos altos de seguridad.
- Menos rechazos no equivale a más precisión: no hay evidencia en la información disponible de que la abliteration preserve intactas las capacidades del base; los números de MMLU e IFBench son de una versión anterior y de otra configuración de inferencia.
- Las cifras de StrongREJECT (1,5 %) usan una métrica no definida por el autor; no deben citarse como tasa de rechazo.
- Riesgo de alucinación especialmente relevante en lectura de gráficos, vídeo y documentos: verificar siempre las cifras extraídas contra la fuente.
- Contexto de 262K nominal pero condicionado a memoria y runtime; la ampliación a 1M con YaRN degrada calidad y consume mucha más memoria.
- Formato MLX limita el despliegue a Apple Silicon; no hay GGUF en este repositorio y la conversión a otros runtimes no está documentada.
- La lista de idiomas soportados no está cerrada en la información disponible; el rendimiento multilingüe tras la abliteration no se ha medido.
- Licencia Apache-2.0: uso comercial permitido, pero deben conservarse los avisos de copyright y la atribución al redistribuir, y cumplir los términos del modelo base.
- Distribución no oficial: no es una release del proveedor del modelo base y los ficheros se ofrecen "AS IS" sin garantías; hay que validar las salvaguardas en el entorno de destino antes de usarlo en producción.
- MTP requiere mantener las cabezas en el índice; un runtime sin soporte de Qwen3.8-27B puede fallar al cargar o producir resultados distintos.
- Los datos de benchmarks disponibles no cubren esta release de 8 bits MLX, por lo que el rendimiento real en esta cuantización es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/pt.md
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Archivo de la versión anterior (README): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Archivo de la versión anterior (ficheros): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/b90572e345da612bc8aef503d838ef99c6c341fc
