# code-and-canvas/d1-2B-oQ8e-mlx-fp16

## Resumen

d1-2B-oQ8e-mlx-fp16 es una cuantización de 8 bits del modelo LiquidAI/d1-2B, desarrollada por el usuario code-and-canvas mediante la herramienta oMLX. El modelo base, creado por Liquid AI, no es un modelo conversacional al uso: se trata de un "decision model" construido sobre LFM3-VL-2B que recibe un estado (texto e imágenes) junto con un conjunto de preguntas nombradas y devuelve respuestas calibradas en un único forward pass, sin generar tokens. Esta variante cuantizada está pensada para ejecutarse en Apple Silicon a través de la librería MLX.

La relevancia de esta ficha radica en que documenta una conversión de precisión concreta con un informe de deriva (drift) medido sobre 1.900 ítems, lo que permite evaluar con rigor el coste de cuantizar a 8 bits frente al modelo original en bf16. El resultado principal es que la cuantización oQ8e es indistinguible del modelo base en precisión, con una deriva equivalente al ruido entre motores de inferencia.

El modelo conserva la arquitectura y capacidades del original (visión-lenguaje, preguntas de tipo sí/no, elección múltiple y puntuación), pero pierde las preguntas de extracción de texto, números, fechas y cajas en la versión de oMLX probada. La licencia es LFM Open License v1.0, que impone restricciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer vision-lenguaje, decision model system-one) |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, grupo 64, affine, imatrix mejorada); tensores no cuantizados en fp16; torre de visión y proyector en F32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (MLX), 2,4 GB en disco (fuente bf16: 3,8 GB) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B se construye sobre LFM3-VL-2B, un transformer multimodal de visión y lenguaje. Su particularidad es que funciona como modelo de decisión de "system one": en lugar de generar texto token a token, procesa un estado junto con preguntas nombradas en un único forward pass y emite probabilidades calibradas para cada respuesta. Esto lo aleja de los modelos de chat convencionales y lo acerca a un clasificador o evaluador de decisiones.

Esta variante concreta aplica una cuantización oQ8e mediante `omlx.oq.quantize_oq_streaming` en nivel 8, con calibración de imatrix mejorada usando 1.024 muestras de 512 tokens, grupo de 64 y esquema affine. Todas las capas lineales cuantizables y el embedding se almacenan a 8 bits, mientras que la torre de visión y el proyector permanecen en F32. Un aspecto crítico es que el archivo `calibration.json` (que contiene el escalado de temperatura y las tablas de probabilidad de d1) debe copiarse manualmente, ya que la herramienta oQ no lo incluye por defecto; sin él, las probabilidades servidas quedan sin calibrar aunque las respuestas argmax no cambien. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Respuesta a preguntas de tipo sí/no ("noul") sobre texto e imágenes.
- Preguntas de elección múltiple ("choice") con un número configurable de opciones.
- Preguntas de puntuación ("score") en escalas discretas, por ejemplo de 5 niveles.
- Procesamiento multimodal de imágenes (entrada image-text-to-text).
- Razonamiento de decisión en un único forward pass, sin generación de tokens ni parámetros de muestreo.
- Respuestas con probabilidades calibradas, aptas para umbrales y comparaciones de confianza.
- Soporte de múltiples preguntas nombradas en una misma petición (atención sobre el conjunto de preguntas), aunque no ejercitado en las pruebas de esta variante.
- No soporta tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Clasificación de textos cortos: el modelo puede usarse para tareas de clasificación (por ejemplo, categorías de noticias tipo AG News) formulando una pregunta de elección múltiple, con una precisión del 90 % medida en el conjunto de prueba.
- Filtrado y moderación de contenido: preguntas de sí/no sobre pasajes permiten construir un filtro binario con probabilidades calibradas, útil para umbrales ajustables en producción.
- Análisis de sentimiento: las preguntas de puntuación en 5 niveles permiten obtener una valoración granular del tono de un texto, con resultados medidos del 57,5 % de acierto en SST-5.
- Respuesta a preguntas sobre documentos (BoolQ): el modelo responde sí/no sobre un pasaje largo, con un 88,5 % de acierto; adecuado para verificación de afirmaciones contra fuentes.
- Clasificación de imágenes: con la torre de visión, puede etiquetar imágenes en categorías predefinidas (96 % en CIFAR-10 a 224 px), útil para triaje visual o etiquetado automático.
- Evaluación de decisiones en pipelines: al devolver una distribución de probabilidad en un solo paso, encaja como componente de scoring en sistemas de decisión automatizada donde la latencia importa (mediana de 0,23-0,35 s por petición).
- Despliegue local en Apple Silicon: gracias a MLX y al tamaño de 2,4 GB, permite ejecutar el modelo en un Mac para prototipado y pruebas sin GPU dedicada.

## Benchmarks y rendimiento

Los datos proceden del test de deriva de cuantización del propio autor, sobre 1.900 ítems fijos (seed 0), una pregunta por petición y puntuación sobre el vector completo de probabilidades.

| Arm | Macro acc % | Pooled acc % | Log-loss | Top-1 agree vs base % | JS vs base (bits) |
|---|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a |
| oQ8e-fp16 | 85,05 | 84,47 | 0,4088 | 99,6 | <0,0001 |
| oQ4e-fp16 | 84,63 | 84,05 | 0,4138 | 98,5 | 0,0012 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 |

Precisión por tarea (%):

| Arm | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 95,7 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Hallazgos principales: oQ8e es indistinguible del base bf16 (diferencia en solo 5 de 1.900 ítems), mientras que oQ4e deriva de forma comparable al GGUF Q4_K_M oficial. La ganancia de oQ8e frente a oQ4e se concentra en BoolQ (pasajes largos), con +1,50 pp. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,4 GB de pesos en disco; en memoria, aproximadamente 2,5-3 GB con overhead de ejecución en MLX.
- Aceleración: diseñado para Apple Silicon mediante MLX (probado con oMLX 0.8.6rc1, mlx-vlm 0.8.1, MLX 0.32.5).
- GPU dedicadas: no se documenta soporte para A100, H100 o RTX 4090 en esta variante MLX; el motor oMLX está orientado a Apple Silicon.
- Cabe en cualquier Mac con Apple Silicon (memoria unificada de 8 GB en adelante es suficiente por tamaño de pesos).
- Opciones de despliegue: oMLX sirviendo en el endpoint `/v1/systemone`; para el modelo base existen GGUF (Q4_K_M, Q8_0, BF16) ejecutables con llama.cpp.
- Latencia: mediana de 0,23-0,35 s por petición en todas las variantes probadas, sin benchmark de throughput publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (pooled) | Licencia | Formato |
|---|---|---|---|---|---|
| d1-2B-oQ8e (esta ficha) | 1,92 B | no disponible | 84,47 % | LFM 1.0 | safetensors MLX |
| LiquidAI/d1-2B (bf16) | 1,92 B | no disponible | 84,42 % | LFM 1.0 | safetensors |
| d1-2B GGUF Q4_K_M | 1,92 B | no disponible | 84,89 % | LFM 1.0 | GGUF |
| d1-2B GGUF Q8_0 | 1,92 B | no disponible | 84,53 % | LFM 1.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de decisión o clasificación multimodal comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre, solo responde preguntas estructuradas en un forward pass.
- En oMLX 0.8.6rc1 fallan las preguntas de extracción de texto, números, fechas y cajas, incluso con el modelo bf16 sin cuantizar; no se probaron en esta variante.
- El archivo `calibration.json` es imprescindible; sin él las probabilidades quedan sin calibrar (deriva de 0,004-0,006 bits y desplazamiento medio de probabilidad de 0,04).
- La torre de visión y el proyector no están cuantizados (F32), lo que limita el ahorro de memoria en la parte multimodal.
- Los benchmarks se limitaron a 1.900 ítems de clasificación, con una pregunta por petición; no se ejercitó la atención multi-pregunta ni tareas de extracción.
- La licencia LFM Open License v1.0 (sección 4b) impone obligaciones de notificación de modificaciones y restricciones para uso comercial; debe revisarse antes de producción.
- Posible riesgo de alucinación y sesgos heredados del modelo base, no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Repositorio sin descargas ni likes en el momento de la consulta, y no afiliado a Liquid AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ8e-mlx-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
