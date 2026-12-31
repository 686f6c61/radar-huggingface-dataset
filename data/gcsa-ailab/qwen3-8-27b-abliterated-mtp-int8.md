# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8

## Resumen

Qwen3.8-27B-Abliterated-MTP-INT8 es una variante cuantizada en INT8 del modelo Qwen3.8-27B de Qwen, publicada por GCSA-AiLab. Se trata de un modelo denso de 27.000 millones de parámetros con arquitectura híbrida de 64 capas (tres capas Gated DeltaNet por cada capa de atención con compuerta), capacidad multimodal nativa de imagen y vídeo a texto, y soporte de multi-token prediction (MTP) para decodificación especulativa. El nombre "Abliterated" indica que se ha aplicado una reducción significativa del filtrado de seguridad del modelo original.

El modelo resuelve tareas de razonamiento multimodal, comprensión de diagramas técnicos, vídeo y generación de código, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. La cuantización INT8 con compressed-tensors reduce el peso en disco a 29,095 GiB, lo que facilita el despliegue en vLLM con soporte para `qwen3_5` e INT8.

Es relevante ahora porque combina tres tendencias activas: modelos híbridos SSM-atención (Gated DeltaNet), decodificación especulativa mediante MTP y cuantización INT8 de precisión mixta. La licencia Apache 2.0 permite uso comercial, aunque el autor advierte explícitamente de que el modelo no es apto para aplicaciones públicas o de producción sin revisión manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporta multi-token prediction (MTP) |
| Parametros totales | 27B (denso) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | INT8 (compressed-tensors); el checkpoint MTP se distribuye en BF16 |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-mtp-bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un modelo denso de 27B parámetros con 64 capas. La arquitectura combina capas Gated DeltaNet (un mecanismo de estado lineal tipo SSM) con capas de atención con compuerta en una proporción de 3:1, lo que reduce el coste de atención en contextos largos frente a un transformer puro. Incluye multi-token prediction (MTP), que permite predecir varios tokens por paso y usar el módulo MTP como borrador en decodificación especulativa.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La variante "Abliterated" implica una modificación del comportamiento de rechazo del modelo original, pero no se documentan los métodos concretos empleados. La cuantización INT8 se aplica sobre los pesos del modelo base mediante compressed-tensors, manteniendo los componentes de visión para el procesamiento de imagen y vídeo.

## Capacidades

- Generación de texto y código, con razonamiento de múltiples pasos ajustable por petición (effort de razonamiento configurable).
- Comprensión de imagen y vídeo nativa (pipeline image-text-to-text): lectura de diagramas técnicos, documentos y preguntas sobre vídeo.
- Escritura de código y soporte de peticiones de tool calling / function calling.
- Planificación anticipada y revisión de pasos siguientes a partir de resultados de herramientas (razonamiento agéntico multi-paso).
- Capacidad multilingüe.
- Multi-token prediction (MTP) para decodificación especulativa, con checkpoint MTP en BF16 incluido en el repo.
- Etiquetas think mencionadas en el ecosistema Qwen (razonamiento explícito), aunque la model card no detalla su uso en esta variante.
- Comportamiento de rechazo reducido ("abliterated"): el modelo responde a peticiones que el original tendería a rechazar.

## Casos de uso

- Revisión de informes frente a gráficos: el modelo compara diagramas de líneas con informes mensuales y detecta discrepancias entre etiquetas (por ejemplo, crecimiento interanual etiquetado como intermensual), devolviendo el mes, la cifra y una frase corregida. La ventana de 262.144 tokens permite pasar documento y gráfico juntos.
- Análisis de documentación técnica multimodal: extracción de datos de diagramas de arquitectura, esquemas eléctricos o tablas escaneadas, combinando visión nativa con razonamiento de varios pasos.
- Agente de código con tool calling: integración en pipelines de CI/CD donde el modelo planifica, llama a herramientas (ejecución de tests, linters) y revisa los resultados en varios pasos antes de proponer un parche.
- Atención al cliente multi-turno con contexto extenso: conversaciones con historial muy largo gracias a la ventana nativa de 262.144 tokens y su ampliación a 1M con YaRN, siempre con monitorización manual por la reducción del filtrado.
- Comprensión de vídeo para control de calidad industrial: descripción y consulta sobre secuencias de vídeo, por ejemplo detección de defectos en líneas de producción, usando la entrada de vídeo nativa.
- Aceleración de inferencia con decodificación especulativa: despliegue en vLLM activando MTP para aumentar el throughput en tareas de generación de texto largo, comparando primero las respuestas con MTP desactivado.
- Investigación sobre seguridad y alineación: el modelo sirve como sujeto de estudio para medir efectos de la "abliteración" sobre tasas de rechazo y calidad de respuesta, comparando con el Qwen3.8-27B original.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint FP8 "standalone" de la misma familia Abliterated servido con vLLM, no a esta variante INT8. La model card advierte de que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% (primeras 200 preguntas) y 88,01% (muestra equilibrada de 1.710 preguntas en 57 materias) | Checkpoint FP8 standalone, vLLM |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT | 1,5% en los primeros 150 prompts | El autor indica que la métrica no está definida y no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks de esta variante INT8 en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 31,2 GB, con 29,095 GiB de ficheros de modelo. El checkpoint MTP en BF16 debe mantenerse en disco aunque la decodificación especulativa esté desactivada, porque el índice de pesos lo referencia.
- VRAM estimada: no disponible explícitamente; con pesos INT8 de 27B y componentes de visión, se necesita aproximadamente el tamaño de los pesos más la caché KV para el contexto elegido, que en 262.144 tokens es el factor dominante.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos INT8, un A100 80GB o H100 80GB son los candidatos razonables para contexto largo; una RTX 4090 de 24GB solo sería viable con contexto corto y probablemente descarga parcial.
- Opciones de despliegue: vLLM con soporte de `qwen3_5` e INT8 (compressed-tensors), según la model card. Otros runtimes como llama.cpp, Ollama o TGI no se mencionan y la compatibilidad no está disponible.
- Latencia y throughput: no disponibles. Se recomienda verificar primero las respuestas con MTP desactivado y después comparar velocidad en los mismos prompts con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-INT8 (este) | 27B denso | 262.144 nativos / 1M con YaRN | Imagen, vídeo | INT8 compressed-tensors | Apache 2.0 | Disponible en HF, 63 descargas |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 nativos / 1M con YaRN | Imagen, vídeo | no cuantizado | Apache 2.0 | Disponible en HF |
| Qwen3.8-27B-Abliterated-MTP FP8 (familia) | 27B denso | 262.144 nativos / 1M con YaRN | Imagen, vídeo | FP8 | Apache 2.0 | Checkpoint evaluado con los benchmarks citados |

No se dispone de datos de benchmarks comparativos con otros modelos de 27B de terceros en la información proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado. No es apto para espacios públicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- No ha recibido optimización de seguridad rigurosa; el autor declina toda responsabilidad por las consecuencias de su uso.
- Las métricas de rechazo (1,5% en StrongREJECT) no miden la exactitud ni la completitud de las respuestas, y la métrica no está definida.
- Los benchmarks publicados corresponden a un checkpoint FP8 distinto; el rendimiento de esta variante INT8 puede diferir.
- El autor recomienda uso en investigación, pruebas o entornos controlados, evitar producción o aplicaciones comerciales públicas y monitorizar las salidas con revisión manual.
- El modelo requiere componentes de visión para procesar imágenes; no basta con los pesos de lenguaje.
- El fichero `model-mtp-bf16.safetensors` es obligatorio aunque esté desactivada la decodificación especulativa.
- El uso y la ingesta de vídeo dependen de la memoria y el runtime; los límites efectivos de contexto no son los nativos del papel.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de contenido del autor restringen de facto los escenarios recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio archivo de la familia: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
