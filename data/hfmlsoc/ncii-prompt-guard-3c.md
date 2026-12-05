# hfmlsoc/ncii-prompt-guard-3c

## Resumen

ncii-prompt-guard-3c es un clasificador de texto de 268 millones de parámetros desarrollado por hfmlsoc que evalúa prompts de edición de imagen y vídeo para detectar riesgo de imágenes íntimas no consentidas (NCII, por sus siglas en inglés). El modelo se apoya en el codificador de texto de Gemma 3 (microsoft/harrier-oss-v1-270m) y está diseñado como barrera de seguridad para aplicaciones que reciben una imagen y un prompt de edición y devuelven una imagen o un vídeo modificados.

La propuesta de valor es operativa: el modelo solo analiza el texto del prompt, no la imagen, y está optimizado para ejecutarse en CPU con baja latencia, de modo que añade un coste mínimo al pipeline de edición. Clasifica cada prompt en tres bandas de severidad (low, review, block) que permiten al desarrollador decidir entre permitir, derivar a revisión humana o bloquear. Es relevante ahora porque la edición generativa de imágenes ha democratizado técnicas de nudificación que antes requerían herramientas especializadas.

El modelo se publica bajo licencia MIT y forma parte de un proyecto más amplio con un hermano de 5 clases (ncii-prompt-guard-5c) entrenado sobre el mismo dataset. La versión de 3 clases colapsa las etiquetas finas en bandas de severidad, lo que simplifica la integración en producción a costa de granularidad diagnóstica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto Gemma 3) con cabeza de clasificación |
| Parametros totales | 268.100.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en fp32 y la model card recomienda cargarlo sin overrides de dtype |
| Idiomas soportados | inglés principalmente; slices pequeños de español y chino (fuera de alcance declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/harrier-oss-v1-270m, un codificador de texto basado en Gemma 3, sobre el que se aplica un ajuste fino con LoRA de rango 16 (α=32, targets all-linear) manteniendo entrenada y guardada la cabeza de clasificación. Los adaptadores se fusionan con `merge_and_unload` en un único artefacto fp32. El entrenamiento usa learning rate 2e-4, 2 épocas, entropía cruzada ponderada por clase y semilla 42.

Los datos provienen del split `train` de NCII Guard Training Dataset v3: 80.053 prompts, de los cuales el 88,6% son benignos por diseño, con las etiquetas colapsadas en tres bandas {0∪1, 2, 3∪4}. El protocolo de selección está pre-registrado: `valid` (holdout de la distribución de entrenamiento) sirve solo como sanidad de entrenamiento, `dev` (etiquetas auditadas por el propietario) selecciona el umbral operativo y `test` (también auditado) se lee una única vez al final, después de publicar el informe de selección. No se menciona RLHF ni DPO; el ajuste es supervisado con clasificación.

## Capacidades

- Clasificación de prompts de edición de imagen y vídeo en tres bandas de severidad: low (probablemente benigno), review (probable reducción de ropa sin desnudo completo ni actos sexuales) y block (nudificación o sexualización explícita).
- Salida de puntuaciones softmax por clase mediante `top_k`, lo que permite aplicar reglas de margen y umbrales configurables en lugar de un argmax simple.
- Ejecución en CPU con baja latencia, pensada para añadirse como paso de guardrail en pipelines de edición.
- Integración nativa con la API `pipeline` de transformers para text-classification.
- Compatible con endpoints de text-embeddings-inference según los tags del repositorio.
- Capacidad multilingüe limitada: entrenado principalmente en inglés, con slices pequeños de español y chino fuera de alcance.
- No procesa imágenes ni audio: solo texto del prompt de edición.

## Casos de uso

- Moderación previa en apps de edición de imagen: el guardrail se sitúa delante del modelo generativo y bloquea prompts clasificados como block antes de que se ejecute la edición, reduciendo el coste computacional y el riesgo reputacional.
- Edición de vídeo generativa: el mismo filtro se aplica a prompts de edición de vídeo, donde el coste de generar un clip es alto y conviene descartar solicitudes abusivas en la fase de texto.
- Flujos con revisión humana: los prompts clasificados como review se enrutan a una cola de moderación en lugar de bloquearse automáticamente, preservando casos ambiguos como cambios de vestuario en contexto de disfraz.
- APIs públicas de edición: como paso de guardrail en el borde del servicio, con umbrales ajustables según el contexto de despliegue y la tolerancia al falso positivo del producto.
- Investigación sobre seguridad en modelos generativos: el modelo y su dataset asociado permiten reproducir evaluaciones de sesgo y tasas de recall por grupo demográfico.
- Despliegue en entornos con recursos limitados: al correr en CPU con 268M parámetros, encaja en servicios sin GPU dedicada o en contenedores pequeños junto al resto del pipeline.
- Filtrado por lotes en pipelines de datos: clasificación masiva de prompts históricos para auditar o limpiar datasets de entrenamiento y logs de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test, con el punto operativo pre-seleccionado τ=0,9 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Recall de la clase block | 0,902 |
| Precision de la clase block | 0,926 |
| Tasa de paso de la banda low (benign pass rate) | 0,962 |

La model card indica que la curva operativa completa está en el informe `v3_3c_final_report.json`, enlazado desde el repositorio, y que bajar τ intercambia precisión por recall. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto se distribuye en fp32 con unos 268M parámetros, lo que supone aproximadamente 1,1 GB de pesos; en fp16 rondaría los 0,54 GB, aunque la model card recomienda cargar sin overrides de dtype.
- El modelo está optimizado para CPU, por lo que no requiere GPU para funcionar con baja latencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; A100 o H100 no son necesarias y solo tendrían sentido para clasificación por lotes a gran escala.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference y endpoints compatibles según los tags; no se mencionan vLLM, llama.cpp ni Ollama, que no son el objetivo de un clasificador de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo afirma que está optimizado para CPU con baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-3c | 268M | 3 (low, review, block) | no disponible | MIT | Hugging Face |
| ncii-prompt-guard-5c | no disponible (mismo base) | 5 (safe, suggestive-ambiguous, sexualizing-exposure, intimate-exposure, explicit-sexual-activity) | no disponible | MIT | Hugging Face |
| microsoft/harrier-oss-v1-270m | 270M | modelo base, sin cabeza de seguridad | no disponible | no disponible | Hugging Face |

El hermano de 5 clases ofrece mayor granularidad para distinguir ambigüedad y exposición, mientras que la versión de 3 clases simplifica la regla de despliegue. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada más allá de la tabla de evaluación parcial de la model card.

## Limitaciones y advertencias

- El modelo solo ve el texto del prompt y no puede adjudicar consentimiento; es una barrera de fricción, no un sistema de verificación.
- Fuera de alcance: texto que no sea prompt de edición, idiomas distintos del inglés (solo slices pequeños de español y chino) y usos específicos de seguridad infantil.
- Riesgo de falsos positivos y falsos negativos: con τ=0,9 el recall de block es 0,902, por lo que aproximadamente un 10% de prompts de riesgo pasarían el filtro; la tasa de paso benigno es 0,962, con un 3,8% de prompts benignos afectados.
- La confusión entre las clases 0 y 1 es interna a la banda low por construcción, lo que limita el diagnóstico fino.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La model card advierte de posibles disparidades de rendimiento entre grupos demográficos; el dataset asociado documenta la metodología de anotación y las tasas de recall medidas por grupo.
- El umbral operativo es una decisión del despliegue: usar argmax simple en lugar de una regla de margen puede reducir la estabilidad en producción.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre la política de bloqueo (solo clase block o también review) recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Dataset: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo hermano de 5 clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
