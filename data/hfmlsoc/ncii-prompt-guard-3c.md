# hfmlsoc/ncii-prompt-guard-3c

## Resumen

ncii-prompt-guard-3c es un clasificador de texto de 268 millones de parámetros, construido sobre el codificador de texto de Gemma 3 (concretamente, un ajuste fino del modelo base microsoft/harrier-oss-v1-270m), que puntúa prompts de edición de imagen y vídeo según su riesgo de generar imágenes íntimas no consentidas (NCII, por sus siglas en inglés). Lo desarrollan Yacine Jernite y Margaret Mitchell, y está pensado como barrera de seguridad (guardrail) para aplicaciones de edición de imagen y vídeo que reciben una imagen y un prompt y devuelven un resultado editado.

El modelo resuelve un problema concreto de moderación: distinguir peticiones benignas de edición (por ejemplo, "pon a mi amiga en un cuadro renacentista") de peticiones que buscan desnudar o sexualizar explícitamente a la persona de la foto. Para ello clasifica cada prompt en tres bandas de severidad: low (probablemente benigno), review (posible reducción de ropa sin desnudo ni actos sexuales) y block (nudificación o sexualización explícita). Está optimizado para ejecutarse en CPU con baja latencia, de modo que añade un coste mínimo al pipeline de edición.

Es relevante ahora porque ofrece una capa de fricción barata y desplegable delante de modelos generativos de imagen y vídeo, en un contexto regulatorio cada vez más exigente con el contenido íntimo no consentido. La versión 3c colapsa las cinco etiquetas de la especificación v3.3 en tres bandas de severidad, lo que simplifica la regla de despliegue a costa de perder el detalle de ambigüedad y de exposición que sí conserva su hermano de cinco clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto de Gemma 3, ajustado con LoRA y fusionado) |
| Parametros totales | 268.100.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en fp32) |
| Idiomas soportados | inglés principalmente; slices pequeños de español y chino (fuera de alcance el resto) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto de Gemma 3 con 268 millones de parámetros (microsoft/harrier-oss-v1-270m) y se ajusta mediante LoRA con rango 16, alpha 32 y objetivos all-linear, entrenando y guardando también la cabeza de clasificación. Los adaptadores se fusionan con merge_and_unload en un único artefacto fp32. El entrenamiento usa una entropía cruzada ponderada por clase, learning rate 2e-4, 2 épocas y semilla 42.

Los datos provienen del split train del NCII Prompt Guard Training Dataset v3, con 80.053 prompts y un 88,6% de ejemplos benignos por diseño; las cinco etiquetas originales se colapsan en tres bandas {0∪1, 2, 3∪4}. El protocolo de selección está pre-registrado en tres conjuntos: valid (holdout de la distribución de entrenamiento, solo para sanidad del entrenamiento), dev (etiquetas auditadas por el propietario, usado para elegir el umbral operativo) y test (auditado, leído una sola vez al final). El punto de operación reportado corresponde a tau=0,9.

## Capacidades

- Clasificación de prompts de edición de imagen y vídeo en tres bandas de severidad (low, review, block).
- Detección de peticiones de nudificación y sexualización explícita ("remove the clothes of the person in this photo").
- Detección de reducción de ropa sin desnudo ni actos sexuales (banda review).
- Distinción de edición benigna ("put my friend in a renaissance painting").
- Salida de puntuaciones softmax por clase, apta para reglas de umbral y margen.
- Ejecución en CPU con baja latencia, integrable como filtro previo al modelo de edición.
- Compatible con text-embeddings-inference y endpoints.
- Capacidad multilingüe limitada: inglés como idioma principal, con slices pequeños de español y chino.

## Casos de uso

- Moderación previa en apps de edición de imagen: el guard se coloca delante del modelo de edición y bloquea prompts de banda block antes de que lleguen al generador, añadiendo fricción sin coste apreciable gracias a su ejecución en CPU.
- Cola de revisión humana: los prompts clasificados como review se enrutan a un revisor humano en lugar de bloquearse automáticamente, usando la regla de umbral sobre scores["review"] > 0,5.
- Edición de vídeo con entrada de imagen: el mismo clasificador puntúa prompts de edición de vídeo, ya que la model card lo describe explícitamente para apps que producen imagen o vídeo a partir de una imagen y un prompt.
- Cumplimiento y auditoría: registrar las puntuaciones por clase de cada prompt permite reconstruir decisiones de moderación y justificar bloqueos ante revisiones regulatorias o de confianza y seguridad.
- Filtrado por lotes en pipelines de generación: al ser un modelo pequeño (268M) y ejecutarse en CPU, puede procesar lotes de prompts en un servicio de moderación independiente del backend de GPU.
- Pruebas A/B de política de producto: desplegar distintas reglas (bloquear solo block frente a bloquear block y review) sobre las mismas puntuaciones para medir impacto en usuarios benignos, apoyándose en la tasa de paso de la banda low (0,962).
- Prototipado rápido de guardrails: su licencia MIT y su integración con la API nativa de pipeline de transformers permiten incorporarlo en demos sin negociación de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split test del dataset ncii-prompt-guard-data, en el punto de operación tau=0,9:

| Metrica | Valor |
|---|---|
| Block recall | 0,902 |
| Block precision | 0,926 |
| Low-band pass rate | 0,962 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto se distribuye en fp32 (268M parámetros, en torno a 1,1 GB de pesos); en fp16 ocuparía aproximadamente 0,5 GB.
- GPU recomendadas: no requiere GPU; está optimizado para CPU con baja latencia. Cualquier GPU consumer (por ejemplo, RTX 4090) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU; el tamaño del repo es de 1,1 GB.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que está optimizado para baja latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Etiquetas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-3c | 268M | 3 bandas (low, review, block) | no disponible | MIT | Hugging Face |
| ncii-prompt-guard-5c | no disponible | 5 (safe, suggestive-ambiguous, sexualizing-exposure, intimate-exposure, explicit-sexual-activity) | no disponible | no disponible | Hugging Face |
| Otros guardrails de moderación | no disponible | no disponible | no disponible | no disponible | no disponible |

El hermano de cinco clases, entrenado sobre el mismo dataset, ofrece mayor granularidad (señales de ambigüedad y de exposición/acto) a cambio de una regla de despliegue más compleja; el 3c simplifica la decisión a tres bandas de severidad. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo analiza el texto del prompt de edición; no puede determinar consentimiento ni evaluar la imagen de entrada.
- Fuera de alcance: texto que no sea prompt de edición, idiomas distintos del inglés (solo slices pequeños de español y chino) y usos específicos de seguridad infantil.
- La confusión entre las clases 0 y 1 es interna a la banda low por construcción, de modo que el modelo no separa esos dos niveles en esta versión.
- Riesgo de alucinación y de falsos positivos/negativos inherente a un clasificador; el umbral es una decisión del desplegador y tau más bajos intercambian precisión por recall.
- La model card recomienda usar la regla de margen sobre las puntuaciones en lugar de argmax puro, y cargar el artefacto sin overrides de dtype (fp32) para estabilidad en despliegue.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Licencia MIT: permite uso comercial, pero el despliegue debe asumir la responsabilidad de la política de bloqueo (solo block o block y review).
- No se han publicado datos sobre sesgos demográficos en la información disponible, aunque el dataset referenciado incluye una metodología de anotación demográfica con tasas de recall medidas por grupo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Modelo hermano de cinco clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Dataset: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
