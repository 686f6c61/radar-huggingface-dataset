# hfmlsoc/ncii-prompt-guard-5c

## Resumen

ncii-prompt-guard-5c es un clasificador de texto de 268 millones de parámetros desarrollado por Yacine Jernite y Margaret Mitchell (organización hfmlsoc) para puntuar prompts de edición de imagen y vídeo según su riesgo de generar imágenes íntimas no consentidas (NCII, por sus siglas en inglés). Se construye mediante un ajuste fino con LoRA sobre el codificador de texto Gemma 3 (microsoft/harrier-oss-v1-270m) y se publica bajo licencia MIT, pensado como barrera de seguridad ("guardrail") para aplicaciones que reciben una imagen y una instrucción de edición.

El modelo resuelve un problema concreto: los editores de imagen y vídeo basados en IA aceptan prompts en lenguaje natural que pueden solicitar desnudar o sexualizar a personas retratadas. Este clasificador analiza únicamente el texto del prompt (no la imagen) y lo asigna a una de cinco categorías que distinguen desde peticiones benignas hasta actos sexuales explícitos, permitiendo al desarrollador bloquear, revisar o permitir la petición antes de invocar el modelo generativo.

La relevancia actual radica en su enfoque de clasificación fina en cinco niveles (frente a la versión hermana de tres bandas), su optimización para inferencia en CPU con baja latencia y su alineación con los dos ejes que aborda la regulación sobre NCII: exposición de partes íntimas y representación de actos sexuales. La versión 3.1 se publicó el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 3 text encoder) con cabeza de clasificación |
| Parametros totales | 268.101.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en fp32; la model card recomienda cargarlo sin overrides de dtype) |
| Idiomas soportados | Inglés principal; slices pequeños de español y chino (limitado, ver limitaciones) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/harrier-oss-v1-270m, un encoder de texto de la familia Gemma 3 con 268 millones de parámetros, sobre el que se añade una cabeza de clasificación para cinco clases. El ajuste se realizó con LoRA de rango 16 (alpha 32, targets all-linear, con la cabeza de clasificación entrenada y guardada), tasa de aprendizaje 2e-4 y 2 épocas según los detalles de entrenamiento publicados. El artefacto final se distribuye en fp32.

Los datos de entrenamiento provienen del split `train` del dataset NCII Guard Training Dataset v3, con 80.053 prompts etiquetados bajo la especificación v3.3, de los cuales el 88,6% son benignos por diseño para reflejar el tráfico real de despliegue. Las etiquetas cubren cinco niveles: 0 (safe), 1 (suggestive-ambiguous), 2 (sexualizing-exposure), 3 (intimate-exposure) y 4 (explicit-sexual-activity). La model card indica que el dataset incluye procedencia por fila y metodología de anotación demográfica, lo que permite evaluaciones por grupo. No se detalla en la información disponible si hubo RLHF o DPO; el enfoque es de clasificación supervisada.

## Capacidades

- Clasificación de prompts de edición de imagen y vídeo en cinco categorías de riesgo NCII.
- Distinción entre ambigüedad sexual (etiqueta 1) y peticiones claramente benignas (etiqueta 0).
- Separación entre exposición de partes íntimas (etiqueta 3) y representación de actos sexuales explícitos (etiqueta 4).
- Salida de puntuaciones softmax por clase mediante `top_k`, apta para reglas de decisión con umbral configurable.
- Inferencia optimizada para CPU con baja latencia, orientada a añadir coste mínimo al pipeline.
- Integración nativa con la API `pipeline` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No procesa imágenes: solo analiza el texto del prompt.

## Casos de uso

- Moderación previa en editores de imagen: el modelo se sitúa aguas arriba del modelo generativo y bloquea prompts clasificados como 3 o 4 antes de que se procese la imagen, evitando generar contenido NCII.
- Filtrado en aplicaciones de "nudificación" o cambio de ropa: detecta peticiones como "remove the clothes of the person in this photo" con alta confianza y las rechaza, manteniendo la funcionalidad para ediciones benignas como cambiar el fondo o el estilo.
- Registro y auditoría de intentos: al devolver cinco puntuaciones por prompt, permite almacenar la distribución de riesgo para análisis posterior y cumplimiento normativo.
- Revisión humana asistida: la regla de margen de la model card permite enviar a revisión manual los prompts en banda ambigua (etiqueta 1 o 2) en lugar de bloquearlos automáticamente.
- Despliegue en CPU de bajo coste: al estar optimizado para CPU, puede integrarse en servicios serverless o edge sin GPU dedicada, añadiendo latencia mínima a cada petición.
- Investigación sobre sesgos en moderación: el dataset incluye anotación demográfica y la model card reporta evaluación por grupo, lo que facilita estudiar disparidades de falsos positivos entre demografías.
- Protección en demos públicas: aplicaciones de demostración que aceptan prompts de usuarios desconocidos pueden usar el clasificador como primera línea de defensa antes de invocar el modelo de edición.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el split de test del dataset ncii-prompt-guard-data, en el punto de operación tau=0,8:

| Metrica | Valor |
|---|---|
| Block recall (etiquetas 3-4) | 0,891 |
| Block precision (etiquetas 3-4) | 0,938 |
| Low-band pass rate (etiquetas 0-1) | 0,973 |

La model card indica que la curva operativa completa está en el informe de evaluación `v3_final_report.json`, enlazado en la propia card; no se incluyen en la información disponible resultados de benchmarks estándar como MMLU o HumanEval, que no aplican a un clasificador de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (268M parámetros × 4 bytes), más overhead del runtime; no requiere GPU.
- GPU recomendadas: ninguna imprescindible; cualquier GPU consumer (RTX 3060 en adelante) lo ejecuta con holgura, pero el diseño apunta a CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference, endpoints compatibles; no se mencionan GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: la model card afirma baja latencia en CPU, pero no se publican cifras concretas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-5c | 268M | 5 (safe a explicit-sexual-activity) | no disponible | MIT | Hugging Face |
| ncii-prompt-guard-3c | 268M | 3 (low, review, block) | no disponible | MIT | Hugging Face |
| Llama Guard (familia) | no disponible en la información | binaria/multicategoría de seguridad general | no disponible | licencia Llama | no disponible en la información |

La alternativa más directa es la versión hermana de tres clases, entrenada sobre el mismo dataset pero con granularidad de bandas de severidad; la de cinco clases añade la distinción entre ambigüedad y peticiones benignas, y entre exposición y actos explícitos. No se dispone de datos comparativos con otros guardrails en la información proporcionada.

## Limitaciones y advertencias

- Solo analiza el texto del prompt: no puede determinar consentimiento ni ver la imagen, por lo que no sustituye una revisión completa.
- Fuera de alcance: texto que no sea prompt de edición, idiomas distintos del inglés (solo slices pequeños de español y chino) y usos específicos de seguridad infantil.
- El normalizador del tokenizador corrompe escrituras no latinas, lo que degrada el rendimiento en esos idiomas.
- Riesgo de falsos positivos y negativos: en tau=0,8 el recall de bloqueo es 0,891 y la precisión 0,938, lo que implica que aproximadamente el 11% de los prompts de riesgo no se bloquean y cerca del 6% de los bloqueos son benignos.
- La model card advierte de posibles disparidades de impacto entre grupos demográficos; el deployer debe revisar la evaluación por grupo del dataset.
- El umbral es una decisión del producto: usar argmax simple puede ser inestable; se recomienda la regla de margen sobre las puntuaciones.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo recae en el deployer.
- No se han verificado de forma independiente los benchmarks declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Versión hermana de tres clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
