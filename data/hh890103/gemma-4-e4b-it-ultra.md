# Hh890103/gemma-4-E4B-it-ultra

## Resumen

Gemma 4 E4B IT Ultra es una versión "decensored" (abliterated) del modelo multimodal Gemma 4 E4B IT de Google, publicada por el usuario independiente Hh890103 como cuantizaciones GGUF del trabajo previo de llmfan46. El modelo parte de la familia Gemma 4, una arquitectura transformer multimodal (image-text-to-text, pipeline any-to-any) con aproximadamente 7.518 millones de parámetros totales según los pesos safetensors del repositorio. El objetivo declarado es reducir drásticamente las negativas del modelo original a responder ciertas peticiones (de 99/100 rechazos a 3/100) preservando al máximo la calidad original, medida con una divergencia KL de 0.0076 frente al modelo base.

La modificación se realizó con la herramienta Heretic v1.2.0 aplicando el método Arbitrary-Rank Ablation (ARA), una técnica de abliteration que proyecta fuera del espacio de activaciones la dirección asociada al comportamiento de rechazo. Los parámetros de ablación indican que se intervinieron las capas 7 a 36 y el componente attn.o_proj. El resultado es un modelo que mantiene las capacidades del Gemma 4 E4B IT original (incluida la entrada de imágenes) pero con las restricciones de contenido sustancialmente relajadas.

Es relevante ahora porque combina tres factores poco habituales: una base multimodal de Google, un proceso de abliteration documentado con métricas de preservación (KL, PIQA, MMLU) y una distribución en GGUF lista para inferencia local. El repositorio tiene 717 descargas y 0 likes, lo que sugiere un interés técnico moderado pero escasa validación comunitaria. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, pipeline any-to-any), base Gemma 4 E4B IT |
| Parametros totales | 7.518.069.290 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M (GGUF); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B IT: un transformer multimodal que acepta texto e imágenes como entrada y genera texto (pipeline any-to-any). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Google y no se incluyen en la información proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en el post-procesado: se aplicó Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) sobre las capas 7 a 36, apuntando a attn.o_proj. Los hiperparámetros publicados son preserve_good_behavior_weight 0.5783, steer_bad_behavior_weight 0.0001, overcorrect_relative_weight 0.9986 y neighbor_count 15. El proceso busca eliminar la dirección de activación asociada al rechazo sin degradar el resto del comportamiento, y el autor reporta una divergencia KL de 0.0076 respecto al original, lo que indica un cambio distribucional muy contenido.

## Capacidades

- Generación de texto conversacional multi-turno, con el pipeline declarado como conversational.
- Entrada de imágenes (image-text-to-text) mediante un proyector de visión distribuido en BF16.
- Procesamiento any-to-any según el pipeline declarado, aunque la información disponible no detalla qué combinaciones de modalidades están realmente soportadas más allá de imagen y texto.
- Razonamiento de sentido común físico, avalado por los resultados de PIQA (85.85% de acierto en la versión heretic).
- Conocimiento multidisciplinar medido en MMLU (68.60% de acierto en 57 materias).
- Respuestas con menos rechazos y negativas que el modelo original (3/100 frente a 99/100 en la prueba del autor).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas soportados.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio reproducible para medir el impacto de ARA sobre un transformer multimodal, comparando KL, PIQA y MMLU frente al original. Es adecuado porque el autor publica los hiperparámetros exactos y las métricas de preservación.
- Evaluación de robustez de filtros de contenido: permite comprobar cómo se comportan pipelines de moderación y clasificadores de seguridad ante un modelo con las restricciones relajadas, en entornos controlados de red teaming.
- Procesamiento local de documentos con imágenes: al aceptar entrada de imagen y estar disponible en GGUF Q4_K_M, puede ejecutarse en equipos de sobremesa para extraer y resumir información de capturas, formularios o diagramas sin enviar datos a la nube.
- Asistencia conversacional sin fricción en dominios creativos: escritura de ficción, guiones o role-play donde el modelo original rechazaría con frecuencia escenas de conflicto o temas sensibles; el 3/100 de rechazos lo hace más fluido para estos flujos.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones Q5_K_S y Q4_K_M permiten servir el modelo con llama.cpp u Ollama en GPUs de consumo, útil para prototipos y demos internas.
- Análisis de imágenes en investigación de visión-lenguaje: el proyector BF16 permite estudiar el comportamiento del modelo ante entradas visuales tras la ablación, comparándolo con el Gemma 4 E4B IT original.
- Fine-tuning posterior sobre tareas específicas: al estar en safetensors y Apache 2.0, puede servir de punto de partida para ajustes supervisados en dominios donde se quiera evitar el sesgo de rechazo del modelo alineado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo heretic con el Gemma 4 E4B IT original:

| Benchmark | Original | Heretic (este modelo) | Diferencia |
|---|---|---|---|
| MMLU (14.042 preguntas) | 69.46% | 68.60% | -0.86 pp |
| PIQA (1.838 preguntas) | 86.02% | 85.85% | -0.17 pp |
| Rechazos (prueba propia, 100 prompts) | 99/100 | 3/100 | -96 pp |
| Divergencia KL vs original | 0 (por definición) | 0.0076 | — |

Desglose MMLU del modelo heretic en materias destacadas: miscellaneous 82.12%, high_school_psychology 90.09%, professional_psychology 73.86%, high_school_macroeconomics 71.28%, philosophy 70.74%, moral_disputes 69.08%, elementary_mathematics 63.76%, professional_law 52.67%, moral_scenarios 41.23%. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 47.1 GB, pero las cuantizaciones GGUF reducen sustancialmente el peso en memoria. Q8_0 requiere aproximadamente 8 GB de VRAM; Q6_K en torno a 6-7 GB; Q5_K_M y Q5_K_S alrededor de 5-6 GB; Q4_K_M aproximadamente 4-5 GB. Estas cifras son estimaciones a partir del tamaño de parámetros y deben validarse con la herramienta de despliegue elegida. El proyector de visión añade un consumo adicional pequeño en BF16.
- GPU recomendadas: para BF16, una A100 80 GB o H100; para Q8_0, una RTX 4090 (24 GB) o RTX 3090; para Q4_K_M, una RTX 3060 de 12 GB o incluso GPUs de 8 GB con holgura limitada.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060 Ti, 4070, 4080, 4090 y equivalentes con las cuantizaciones Q4_K_M a Q8_0.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para los pesos safetensors si se dispone de VRAM suficiente; transformers como librería declarada.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B IT Ultra (este) | ~7.518 M | no disponible | Apache 2.0 | safetensors, GGUF | Abliterated con ARA; MMLU 68.60%, PIQA 85.85% |
| Gemma 4 E4B IT (Google, original) | ~7.518 M | no disponible | Gemma 4 License | safetensors | Base sin ablación; MMLU 69.46%, PIQA 86.02%; rechazos 99/100 |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | no disponible | no disponible | no disponible | no disponible | Modelo base directo de este repositorio; mismas métricas de ablación |

No se dispone de datos de otros modelos comparables de la misma categoría (multimodales de ~7B abliterated) en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo original y su predecesor directo.

## Limitaciones y advertencias

- Sesgos conocidos: la abliteration elimina la dirección de rechazo, pero no corrige sesgos de género, raza, religión u otros presentes en los datos de entrenamiento originales de Gemma 4. El modelo puede reproducir estereotipos sin la moderación que aplicaba el original.
- Riesgo de alucinación: la ablación puede alterar la calibración del modelo. La caída de MMLU de 0.86 puntos y de PIQA de 0.17 puntos sugiere una degradación pequeña pero real; en dominios fuera de los benchmarks no hay garantía de que el comportamiento se mantenga.
- Limitaciones de contexto e idioma: no se dispone de la longitud de contexto ni de la lista de idiomas soportados. No se debe asumir el contexto de otras variantes de Gemma 4 sin verificarlo.
- Restricciones de licencia: la model card declara Apache 2.0, pero el enlace de licencia apunta a los términos de Gemma 4 de Google. Existe una posible inconsistencia que conviene resolver con el autor o con Google antes de un uso comercial. La licencia de Gemma suele incluir cláusulas de uso aceptable que podrían entrar en conflicto con un modelo decensored.
- Contenido sin filtrar: el modelo está diseñado explícitamente para reducir rechazos, lo que implica que puede generar contenido que el original bloquearía. No es adecuado para aplicaciones de cara al público sin una capa de moderación externa.
- Validación comunitaria escasa: 0 likes y 717 descargas en el momento de la ficha. Las métricas de rechazo y KL provienen del autor y no han sido replicadas de forma independiente.
- Repositorio de un solo contribuidor: el autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura de los archivos.
- Sin datos de tool calling ni de agentes: no se puede asumir soporte de function calling sin verificarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hh890103/gemma-4-E4B-it-ultra
- Modelo base directo: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Gemma 4 E4B IT original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Pull request del método ARA: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
- Apoyo al autor (Patreon): https://patreon.com/LLMfan46
