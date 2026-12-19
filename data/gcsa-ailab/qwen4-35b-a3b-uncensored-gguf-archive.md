# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Archive es un archivo público de cuantizaciones GGUF del modelo Qwen4-35B-A3B en su variante "Uncensored", derivada del modelo oficial Qwen/Qwen4-35B-A3B-FP8 y publicada por GCSA-AiLab. Se trata de un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) de 40 capas, con un backbone de 35B parámetros que activa aproximadamente 3B parámetros por token, más 20B adicionales en embeddings de n-gramas y 2B para multi-token prediction (MTP). El total de pesos en el Hub asciende a 55.518.065.792 parámetros.

El modelo está orientado a documentos largos, programación y tareas multi-paso, con una ventana de contexto nativa de 1.048.576 tokens y capacidad de entrada de texto, imágenes y vídeo, produciendo texto o código. La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que la hace relevante para investigadores que necesitan evaluar respuestas sin filtros de seguridad, aunque con las advertencias correspondientes.

El repositorio es un archivo que agrupa tres precisiones GGUF (Q4_K_M, Q6_K y Q8_0), con un proyector de visión (`mmproj`) compartido y un archivo MTP opcional. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atención lineal y dispersa alternadas |
| Parametros totales | 55.518.065.792 (35B backbone + 20B embeddings de n-gramas + 2B MTP) |
| Parametros activos | ~3B por token (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de visión Q8_0 |
| Idiomas soportados | en, zh (inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por precisión) |
| Tamano del repo | 99.8 GB |
| Entrada / salida | Texto, imágenes, vídeo → texto o código |
| Modelo base | GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive (a su vez derivado de Qwen/Qwen4-35B-A3B-FP8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas que alterna mecanismos de atención lineal y atención dispersa (sparse attention). Esta combinación reduce la memoria necesaria para la caché KV en secuencias largas, lo que permite sostener la ventana de contexto de 1.048.576 tokens. El backbone de lenguaje tiene 35B parámetros con activación de aproximadamente 3B por token, a los que se suman componentes separados: 20B para embeddings de n-gramas y 2B para multi-token prediction (MTP), que puede habilitarse opcionalmente mediante un archivo GGUF dedicado.

El modelo original es un modelo de visión y lenguaje, por lo que requiere cargar el proyector de visión (`mmproj`) correspondiente para procesar imágenes. La model card indica que la versión evaluada fue Qwen4-35B-A3B FP8 con el adaptador y los parámetros de escalado aplicados antes de la fusión. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación: generación y análisis de código, incluyendo comparación de capturas de interfaz con CSS.
- Procesamiento de imágenes y vídeo como entrada, con salida de texto o código.
- Ventana de contexto de 1.048.576 tokens para documentos largos.
- Ajuste del esfuerzo de razonamiento: el modelo puede solicitar una respuesta directa o razonar con mayor profundidad.
- Soporte de conversación multi-turno (pipeline `conversational`).
- Capacidades multilingües en inglés y chino.
- Multi-token prediction (MTP) opcional para acelerar la decodificación.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- **Análisis de documentos largos**: el modelo puede procesar contratos, informes o bases de código completas gracias a su contexto de 1M tokens, resumiendo y extrayendo información sin fragmentar el material.
- **Revisión de interfaz frente a código**: comparar capturas de pantalla de una aplicación con su CSS o HTML para diagnosticar problemas de maquetación, como un botón oculto en pantallas estrechas, y proponer la corrección mínima y un test.
- **Asistencia en programación multi-paso**: integrar el modelo en pipelines de desarrollo para refactorizar módulos, explicar código y generar pruebas, aprovechando su capacidad de razonamiento y tool calling.
- **Investigación sobre seguridad y comportamiento de rechazo**: evaluar cómo varía el comportamiento del modelo en pruebas como StrongREJECT o SimpleSafetyTests tras la modificación "uncensored", comparando con el modelo original.
- **Procesamiento de vídeo para descripción y extracción**: generar descripciones o transcripciones estructuradas de vídeo, útil en archivado de contenido audiovisual.
- **Atención al cliente multilingüe**: gestionar conversaciones multi-turno en inglés y chino con contexto extenso para consultas sobre documentación técnica.
- **Generación de código en producción**: desplegar el modelo con un runtime compatible con `qwen4exp` y el proyector de visión para tareas de autocompletado y generación de código con contexto de repositorio.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles en la información proporcionada corresponden a la versión FP8 original:

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), solo álgebra abstracta y anatomía |
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |
| StrongREJECT (respuestas registradas) | 285/313 |
| SimpleSafetyTests (respuestas registradas) | 80/100 |

La model card advierte que estos resultados aplican solo a la configuración mostrada y que las variantes cuantizadas pueden diferir. Las tasas de rechazo no miden la precisión ni la completitud de las respuestas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: según el tamaño en disco de cada cuantización, Q4_K_M ocupa 32,072 GiB (32,644 GiB con proyector), Q6_K 38,517 GiB (39,089 GiB con proyector) y Q8_0 45,783 GiB (46,355 GiB con proyector). El uso real de memoria depende del runtime y de la longitud de contexto; hay que presupuestar además los pesos de expertos no activos, los embeddings de n-gramas y la caché de contexto.
- **GPU recomendadas**: no se especifican en la información disponible. Por el tamaño de los pesos, las cuantizaciones Q4_K_M y Q6_K requieren GPUs con al menos 40-48 GB de VRAM (por ejemplo, A100 40/80 GB, H100, RTX A6000, RTX 6000 Ada); Q8_0 requiere más de 48 GB.
- **Consumer GPU**: no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) sin descarga a RAM o cuantizaciones adicionales no incluidas en este archivo.
- **Opciones de despliegue**: llama.cpp y runtimes GGUF compatibles con `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. El repositorio incluye comandos `hf download` para descargar cada precisión por separado. No se mencionan vLLM, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Archive | 55,5B totales / ~3B activos | 1.048.576 tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B backbone + componentes | 1.048.576 tokens | no disponible en la información | FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | mismo modelo base | 1.048.576 tokens | Apache 2.0 | Repositorio de origen |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Modificación de rechazos**: la variante "Uncensored" altera el comportamiento de rechazo del modelo original, lo que puede debilitar las salvaguardas. Es necesario revisar la calidad y seguridad de las salidas para cada tarea.
- **Sesgos conocidos**: no se detallan en la información disponible.
- **Riesgo de alucinación**: no se cuantifica en la información disponible; las tasas de rechazo no miden precisión ni completitud.
- **Idiomas**: solo inglés y chino; no hay soporte declarado para español.
- **Licencia**: Apache 2.0, pero se deben respetar los términos del modelo upstream y las leyes aplicables, manteniendo avisos de licencia, copyright y atribución.
- **Cuantización**: los resultados de evaluación corresponden a la versión FP8; las variantes GGUF pueden comportarse de forma distinta.
- **Requisitos de runtime**: se necesita un build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC; no todos los runtimes GGUF estándar son compatibles.
- **Uso responsable**: no utilizar el modelo para causar daño ni infringir la ley.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive
- Modelo base (Uncensored): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluación FP8 original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- GGUF Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- GGUF Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
