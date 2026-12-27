# ifogph/rlcl-gemma-3-4b-it-igbo-s124

## Resumen

rlcl-gemma-3-4b-it-igbo-s124 es un modelo de investigacion derivado de google/gemma-3-4b-it, publicado por el usuario ifogph en Hugging Face. Consiste en un ajuste fino con LoRA (r=128, alpha=256) sobre la tarea de traduccion de ingles a igbo, posteriormente fusionado en los pesos base en bfloat16, con semilla 124.

El proposito declarado del modelo no es la produccion, sino el estudio del olvido catastrofico (catastrophic forgetting): segun su model card, mejora en su propia tarea (puntuacion 0.200 a 0.374 antes y despues del ajuste) a costa de degradar otras capacidades del modelo base. Es relevante precisamente como artefacto de investigacion reproducible, ya que publica los adaptadores LoRA, los resultados y el commit de codigo empleado.

El modelo hereda la arquitectura multimodal image-text-to-text de Gemma 3 4B IT, con 4.300.079.472 parametros segun los metadatos del Hub, y se distribuye en formato safetensors bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles (tarea de ajuste: traduccion de ingles a igbo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it y aplica un ajuste fino supervisado con LoRA de rango 128 y alpha 256, en lotes de 32, durante 3 epocas, con tasa de aprendizaje 1e-4 y optimizador AdamW con decaimiento de peso de 0.1. Los adaptadores se fusionaron despues en los pesos base en bfloat16, de modo que el modelo resultante no requiere cargar LoRA por separado.

El conjunto de datos empleado es una tarea de traduccion de ingles a igbo, semilla 124. La model card indica que no se anadio token de fin de turno a las respuestas de entrenamiento, un detalle relevante para el comportamiento conversacional. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El codigo del ajuste esta versionado en el commit c277b85d31a9686cb60859f817f45529731db40a y los adaptadores originales se conservan en la carpeta checkpoints del repositorio.

## Capacidades

- Generacion de texto conversacional multilingue, heredada del modelo base Gemma 3 4B IT.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Traduccion de ingles a igbo mejorada respecto al modelo base dentro de su tarea especifica.
- Razonamiento, codigo y matematicas heredadas del modelo base, previsiblemente degradadas por el olvido catastrofico.
- Compatibilidad con text-generation-inference y endpoints, segun las etiquetas del Hub.
- Modelo de investigacion: su uso previsto es el analisis del olvido catastrofico y la reproducibilidad, no la asistencia general.

## Casos de uso

- Estudio del olvido catastrofico: el modelo permite medir la caida de rendimiento en tareas generales al fusionar un LoRA de tarea especifica, comparando con el modelo base.
- Traduccion ingles-igbo experimental: puede utilizarse como punto de referencia de una mejora localizada (0.200 a 0.374 en su tarea) en investigacion sobre lenguas de baja presencia digital.
- Reproduccion de experimentos: los adaptadores en checkpoints y el commit de codigo permiten reconstruir o continuar el ajuste para validar resultados.
- Evaluacion de tecnicas de mitigacion: sirve como linea base degradada sobre la que probar metodos de regularizacion, replay de datos o mezcla de tareas.
- Analisis de fusion de LoRA: permite comparar la calidad del modelo tras fusionar adaptadores en bfloat16 frente a mantener el adaptador separado.
- Docencia y formacion: util como ejemplo practico de ajuste fino y de los compromisos entre especializacion y generalidad en modelos de 4B.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la puntuacion de la propia tarea de traduccion ingles-igbo: 0.200 antes del ajuste y 0.374 despues. No se especifica la metrica exacta empleada. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion de vision.

| Evaluacion | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Traduccion ingles-igbo (metricа no especificada) | 0.200 | 0.374 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en tomo 4,3B parametros, en bfloat16 se estiman aproximadamente 8-9 GB de pesos, mas memoria para el cache KV (no disponible el contexto exacto). En cuantizacion de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100, H100 o H200 para investigacion y lotes grandes; RTX 4090 o A6000 para inferencia de un solo usuario en bfloat16.
- GPU de consumo: cabe en GPUs con 16 GB o mas (RTX 4080, RX 7900) en bfloat16; con cuantizacion 4-bit cabria en tarjetas de 8 GB, aunque los repositorios GGUF no estan disponibles.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles segun las etiquetas; no se confirma soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ifogph/rlcl-gemma-3-4b-it-igbo-s124 | 4,3B | no disponible | 0.374 en traduccion ingles-igbo; degradado fuera de tarea | Gemma | Hugging Face (0 descargas, 1 like) |
| google/gemma-3-4b-it | 4,3B | no disponible | Base de referencia para todas las tareas | Gemma | Hugging Face, ampliamente disponible |
| Otros LoRA de investigacion sobre Gemma 3 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base; el ajuste con datos de traduccion en igbo puede introducir sesgos especificos del conjunto de datos, no documentados.
- Riesgo de alucinacion: probablemente elevado fuera de la tarea de traduccion, dado que el olvido catastrofico es el fenomeno estudiado por el autor.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni el rendimiento en otros idiomas; no se anadio token de fin de turno a las respuestas de entrenamiento, lo que puede afectar a la delimitacion de turnos en uso conversacional.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use (ai.google.dev/gemma/terms); es necesario revisar las condiciones de redistribucion y uso comercial.
- Uso en produccion: el autor lo describe explicitamente como modelo de investigacion para estudiar el olvido catastrofico, no como modelo generalista.
- Trazabilidad: solo 1 like y 0 descargas, creado y actualizado el mismo dia, sin resultados de benchmark completos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-igbo-s124
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
