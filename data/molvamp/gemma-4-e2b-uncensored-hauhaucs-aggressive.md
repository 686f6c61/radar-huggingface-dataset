# MolVamp/Gemma-4-E2B-Uncensored-HauhauCS-Aggressive

## Resumen

Gemma-4-E2B-Uncensored-HauhauCS-Aggressive es una variante "abliterated" (sin capacidad de rechazo) del modelo multimodal Gemma 4 E2B-IT de Google, publicada por el usuario de Hugging Face MolVamp a partir del trabajo de HauhauCS. Se distribuye exclusivamente en formato GGUF cuantizado con técnicas propias K_P e importance matrix (imatrix), pensadas para preservar la calidad de los pesos originales tras el proceso de abliteración. El modelo procesa entradas de texto, imagen, vídeo y audio (pipeline image-text-to-text) y está orientado a despliegue local en consumidor o edge.

El modelo base, google/gemma-4-e2b-it, es un transformer multimodal de 2B de parámetros con 35 capas que combinan atención por ventana deslizante de 512 tokens con atención completa, 20 capas con KV compartidas para reducir el consumo de memoria durante la inferencia y una longitud de contexto declarada de 131K tokens. La versión publicada en este repositorio no modifica datasets ni capacidades del original según su autora: el cambio se centra en eliminar las negativas a responder, con una tasa reportada de 0/465 refusals.

Su relevancia radica en ofrecer un modelo multimodal pequeño (apto para GPUs de consumo y dispositivos de borde) sin las capas de rechazo del modelo instructivo original, con cuantizaciones desde Q2_K_P (2,9 GB) hasta Q8_K_P (4,7 GB) más un proyector multimodal mmproj en f16 de 940 MB. Esta variante "Aggressive" prioriza la ausencia de negativas frente a la retención de salvaguardas, lo que debe tenerse en cuenta antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención mixta (ventana deslizante de 512 tokens + atención completa), 35 capas y 20 capas KV compartidas |
| Parámetros totales | 2B (4.647.450.147 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantización | GGUF: Q8_K_P (9,4 BPW, 4,7 GB), Q8_0 (8,5 BPW), Q6_K_P (7,0 BPW, 3,7 GB), Q6_K (6,6 BPW), Q5_K_P (6,1 BPW, 3,5 GB), Q4_K_P (5,2 BPW, 3,3 GB), Q3_K_P (4,1 BPW, 3,1 GB), IQ3_M (3,7 BPW, 3,0 GB), Q2_K_P (3,5 BPW, 2,9 GB) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | gemma |
| Formato de pesos | GGUF (con fichero mmproj f16 de 940 MB para visión y audio) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 E2B-IT: un transformer multimodal de 2B de parámetros y 35 capas en el que se alternan bloques de atención con ventana deslizante de 512 tokens y bloques de atención completa, una combinación habitual para reducir el coste cuadrático de las secuencias largas manteniendo capacidad de recuperación global. El diseño incluye 20 capas con KV cache compartida, lo que reduce de forma significativa el consumo de memoria por token generado y facilita contextos de 131K en hardware modesto. El modelo procesa de forma nativa texto, imagen, vídeo y audio, y el repositorio incluye un proyector multimodal independiente (mmproj) que separa los adaptadores de visión y audio de los pesos lingüísticos.

Los detalles específicos de los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada para el modelo base ni para esta variante. La model card indica explícitamente que la versión Uncensored no modifica datasets ni capacidades respecto al original: el proceso de abliteración actúa sobre los pesos del modelo instructivo para suprimir los mecanismos de rechazo. Las cuantizaciones fueron generadas con importance matrix (imatrix) específica para pesos abliterados, y los quants K_P ("Perfect") aplican un perfil de análisis por modelo que, según su autora, eleva la calidad efectiva en uno o dos niveles de cuantización con solo un 5-15 % de aumento de tamaño.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas (multilingüe).
- Comprensión de imágenes (image-text-to-text) mediante el fichero mmproj.
- Comprensión de vídeo y audio, según declara la model card como modalidades nativas.
- Instrucciones y diálogo conversacional (variante IT del modelo base).
- Eliminación de negativas a petición: la autora reporta 0/465 refusals en la variante Aggressive.
- Compatible con plantillas de chat Jinja (`--jinja` en llama.cpp).
- Integración con endpoints compatibles y runtimes GGUF (llama.cpp, LM Studio, Jan, koboldcpp).
- No se documenta explícitamente soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Procesado y descripción de imágenes en local: el modelo recibe una imagen junto con una instrucción de texto y genera una descripción o extracción estructurada de información, sin coste de API y con el proyector mmproj cargado en la misma GPU.
- Redacción creativa sin filtros editoriales: útil para escritura de ficción con temáticas sensibles donde los modelos alineados por defecto suelen rechazar o suavizar el contenido, con control total de la temperatura y de la plantilla de chat.
- Experimentación académica sobre abliteración y seguridad en IA: permite comparar el comportamiento de un modelo con y sin mecanismos de rechazo sobre el mismo modelo base, manteniendo 131K de contexto para analizar respuestas en diálogos largos.
- Transcripción y análisis de audio local: con el mmproj cargado, el modelo puede procesar entradas de audio en tareas de resumen o extracción de información sin enviar datos a servicios externos.
- Despliegue en dispositivos de borde o móviles: con cuantizaciones de 2,9 a 3,7 GB (Q2_K_P, IQ3_M, Q6_K_P) y 20 capas KV compartidas, el modelo cabe en GPUs integradas o en equipos con poca VRAM para tareas de asistencia rápida.
- Prototipado de asistentes multimodales en pipelines de bajo presupuesto: un único modelo sirve para texto, imagen, vídeo y audio, simplificando la infraestructura frente a combinar un LLM y un modelo de visión separados.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o documentación escaneada con instrucciones en lenguaje natural, usando el contexto de 131K para documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 3 GB (Q2_K_P, 2,9 GB de pesos) y 5,5 GB (Q8_K_P, 4,7 GB) añadiendo overhead de contexto; el proyector mmproj en f16 suma 940 MB si se usan visión o audio.
- GPUs recomendadas: cualquier GPU de consumo reciente con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) ejecuta la cuantización Q4_K_P o Q8_K_P con holgura en contextos moderados; A100, H100 o L40S sobran para este modelo y solo tienen sentido en despliegues de alto throughput con batching.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB de VRAM usando Q2_K_P o IQ3_M, y con 6-8 GB para Q4_K_P y Q8_K_P.
- Opciones de despliegue: llama.cpp (con `--jinja` y `-ngl 99`), LM Studio, Jan, koboldcpp y cualquier runtime compatible con GGUF. El repositorio está marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-HauhauCS-Aggressive | 2B | 131K | Texto, imagen, vídeo, audio | gemma | No disponible | GGUF en repo de MolVamp |
| google/gemma-4-e2b-it (modelo base) | 2B | 131K | Texto, imagen, vídeo, audio | gemma | No disponible | Hugging Face (oficial) |
| Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 4B | No disponible | Texto, imagen, vídeo, audio | gemma | No disponible | Hugging Face (HauhauCS) |

La variante E4B es la alternativa directa de mayor tamaño publicada por la misma autora, descrita como "más capaz"; los datos de contexto y benchmarks de esa versión no aparecen en la información proporcionada. Los benchmarks del modelo base oficial tampoco se incluyen aquí.

## Limitaciones y advertencias

- La supresión de los mecanismos de rechazo elimina salvaguardas de seguridad; el modelo generará contenido potencialmente dañino o inapropiado si se le solicita, y no debe exponerse a usuarios finales sin filtros adicionales.
- La model card advierte que la variante Aggressive "puede añadir ocasionalmente avisos breves" (disclaimers heredados del entrenamiento base) aunque el contenido completo siempre se genera.
- Fortaleza limitada por tamaño: es un modelo de 2B parámetros; razonamiento complejo, roleplay matizado y salidas largas coherentes no son su punto fuerte, según admite la propia autora.
- Riesgo de alucinación propio de un modelo de 2B; no hay datos de benchmarks que permitan cuantificar la degradación respecto al modelo base tras la abliteración.
- La autora advierte que el contexto largo de esta versión no ha recibido tanto testing manual como en otras publicaciones, y que las técnicas de "genRM" de Google (modelos de recompensa generativa como críticos internos) hacen más difícil la abliteración efectiva.
- Restricciones de licencia gemma: su uso comercial está sujeto a los términos de la licencia de Google, que impone obligaciones de uso responsable y restricciones de finalidad; consultar el texto completo antes de desplegar.
- Los formatos GGUF K_P pueden mostrarse como "?" en la tabla de cuantizaciones de LM Studio (problema de visualización, no de funcionamiento) y el widget de compatibilidad de hardware de Hugging Face no reconoce las variantes K_P.
- Para visión y audio es obligatorio cargar también el fichero mmproj; sin él solo funciona la generación de texto.
- No hay evidencia de soporte de tool calling ni agentes en la información disponible; no asumir su funcionamiento en flujos automáticos.

## Enlaces

- Repositorio en Hugging Face (versión de MolVamp): https://huggingface.co/MolVamp/Gemma-4-E2B-Uncensored-HauhauCS-Aggressive
- Repositorio original de HauhauCS: https://huggingface.co/HauhauCS/Gemma-4-E2B-Uncensored-HauhauCS-Aggressive
- Variante E4B de HauhauCS: https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/google/gemma-4-e2b-it
- Servidor de la comunidad: https://discord.gg/SZ5vacTXYf
