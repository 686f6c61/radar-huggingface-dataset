# EryriLabs/Nev-2B-GGUF

## Resumen

Nev es un modelo de decisión tipada de 2B parámetros desarrollado por EryriLabs, obtenido mediante fine-tuning de Qwen/Qwen3.5-2B-Base. A diferencia de un modelo conversacional, Nev no genera texto: lee un prompt que enumera opciones etiquetadas con letras y devuelve una distribución de probabilidad sobre cada opción, además de un valor esperado cuando las opciones son niveles ordenados de una escala. Está orientado a tareas de clasificación, evaluación y decisión estructurada donde se requiere una probabilidad calibrada en lugar de una respuesta en lenguaje natural.

El modelo se distribuye únicamente en formato GGUF para su uso con llama.cpp y Ollama, e incluye una calibración de temperaturas ajustada por archivo (almacenada en los metadatos bajo la clave `nev.calibration`) y una corrección del sesgo de preferencia por letras de respuesta basada en PriDe. El repositorio incorpora un endpoint compatible con el estilo Jev (`/v1/systemone`) que devuelve, junto a cada respuesta, una banda de confianza que indica si aceptarla, revisarla o escalarla a un modelo mayor.

Con 1.881.825.088 parámetros en los pesos y un tamaño de repositorio de 12,5 GB (múltiples cuantizaciones), Nev se posiciona como una pieza ligera para pipelines de evaluación automatizada, enrutamiento y moderación donde la latencia y el coste importan más que la generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-2B-Base) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de Ollama con `num_ctx 8192`) |
| Tipos de cuantizacion | Múltiples cuantizaciones GGUF; se menciona explícitamente Q8_0 y Q4; dos archivos por cuantización en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

Nev parte de Qwen/Qwen3.5-2B-Base, un transformer decoder-only de 2B parámetros, y se somete a un fine-tuning especializado para una única tarea: dado un prompt con opciones etiquetadas por letras, colocar la probabilidad del siguiente token sobre la letra correcta. El modelo no está entrenado para generar texto libre, sino para producir distribuciones de probabilidad sobre opciones discretas.

El entrenamiento presenta varias innovaciones destacables según la model card. En primer lugar, Nev se entrenó con las distribuciones completas de opciones de otros modelos de decisión abiertos (Mapika/decider-4b v2 y crh225/Plumb-4B), no solo con sus respuestas top-1. En segundo lugar, las preguntas de tipo escala se entrenan como niveles ordenados, de modo que el modelo devuelve tanto el nivel más probable como un valor esperado. En tercer lugar, se aplica un término de consistencia entre dos órdenes de opciones para reducir el sesgo de preferencia por letras, y el endpoint puede promediar sobre varios órdenes tras dividir por un prior de letras ajustado en validación (siguiendo PriDe, arXiv 2309.03882). Finalmente, cada archivo GGUF incluye temperaturas de calibración ajustadas sobre sus propias log-probabilidades leídas a través de llama-server, ya que un archivo Q4 y un Q8 no producen los mismos valores.

## Capacidades

- Clasificación y decisión tipada: devuelve una probabilidad por cada opción etiquetada con letras en el prompt.
- Preguntas de sí/no: devuelve la probabilidad de "sí" (campo `noul` en el endpoint de Ollama).
- Preguntas de escala: devuelve el nivel más probable y un valor esperado (`score` con `legend` en Ollama).
- Calibración por archivo: temperaturas ajustadas e incrustadas en los metadatos GGUF.
- Corrección de sesgo posicional: término de consistencia entre órdenes de opciones y corrección de prior de letras.
- Bandas de confianza: el endpoint Jev-style añade una banda que indica aceptar, revisar o escalar a un modelo mayor.
- Compatibilidad con endpoints: `/v1/systemone` en Ollama 0.35+, llama.cpp (b11365 y posteriores) y mediante un shim local.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso conversacional.

## Casos de uso

- Evaluación automatizada de respuestas: Nev puede puntuar la calidad de una respuesta generada por otro modelo presentando criterios como opciones ordenadas (por ejemplo, "mala / aceptable / buena / excelente") y devolviendo el valor esperado, lo que permite construir métricas numéricas reproducibles sin un LLM juez completo.
- Enrutamiento de consultas: dado un prompt con categorías etiquetadas (soporte, ventas, incidencias, etc.), Nev devuelve la probabilidad de cada categoría, permitiendo dirigir cada solicitud al agente o pipeline adecuado con un coste de inferencia mínimo.
- Moderación y filtrado de contenido: con preguntas de sí/no del tipo "¿este texto contiene lenguaje ofensivo?", Nev proporciona una probabilidad calibrada que puede umbralizarse para decidir si se bloquea o se escala a revisión humana.
- Clasificación de documentos en pipelines de datos: etiquetar documentos por tema, sentimiento o prioridad usando las opciones como letras; la banda de confianza indica qué casos requieren revisión manual.
- Sistemas de decisión con abstención: la banda (aceptar / revisar / escalar) permite construir un sistema de tres niveles donde los casos dudosos se derivan a un modelo mayor, reduciendo coste en los casos claros.
- Investigación sobre calibración y sesgo posicional: al incluir calibración por archivo y corrección de prior de letras, Nev sirve como referencia para estudiar y comparar técnicas de calibración en modelos de decisión abiertos.
- Evaluación de modelos en benchmarks internos: usar Nev como juez ligero para comparar salidas de modelos en tareas con rúbricas ordinales, aprovechando su entrenamiento sobre niveles ordenados.

## Benchmarks y rendimiento

La model card reporta resultados en JevBench (231 ítems públicos):

| Endpoint | Puntuación global | Fácil | Original | Difícil |
|---|---|---|---|---|
| Shim (llama-server) | 0.810 | no disponible | no disponible | no disponible |
| Ollama 0.35.0 | 0.797 | 1.000 | 0.861 | 0.667 |

Además, en los ítems de sí/no de JevBench, Nev obtuvo 0.838 cuando ambos lados de la pregunta se describen en `criteria`, frente a 0.797 con las opciones desnudas "Yes" y "No" de Ollama.

En cuanto a latencia, en una CPU de escritorio de 32 hilos sin GPU, Nev tardó aproximadamente 3,5 segundos por decisión a través de Ollama, frente a unos 1,4 segundos mediante el shim y llama-server.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.881.825.088 parámetros, un archivo Q8_0 ocupa aproximadamente 2 GB y un Q4 aproximadamente 1,1-1,3 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para las cuantizaciones Q4 y Q8; en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer actuales.
- Opciones de despliegue: llama.cpp (server b11365 o posterior con `/v1/systemone`), Ollama 0.35.0 o posterior, LM Studio (a través del shim), y un shim local que expone `/v1/systemone` y aplica la calibración almacenada en el archivo.
- Latencia y throughput: ~3,5 s por decisión en CPU de 32 hilos con Ollama y ~1,4 s con el shim sobre llama-server; no se han publicado cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nev-2B | 1.881.825.088 | 8192 | Decisión tipada con calibración por archivo y corrección de prior de letras | Apache 2.0 | GGUF en Hugging Face |
| Mapika/decider-4b v2 | no disponible | no disponible | Modelo de decisión; usado como profesor para Nev | no disponible | no disponible |
| crh225/Plumb-4B | no disponible | no disponible | Modelo de decisión; usado como profesor para Nev | no disponible | no disponible |
| JevK5 | no disponible | no disponible | Destilado de modelos de chat generales | no disponible | no disponible |
| JEV-9B | no disponible | no disponible | Destilado del Jev cerrado | no disponible | no disponible |

La model card destaca que, a fecha de 2026-09-27, ningún otro modelo de decisión abierto encontrado se entrenó con las distribuciones completas de opciones de otros modelos, ni trató los niveles de escala como clases ordenadas, ni almacenó su calibración como datos en el GGUF, ni corrigió el sesgo de preferencia por letras. No se dispone de datos comparativos de rendimiento con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: no es adecuado para tareas conversacionales, resumen, traducción ni generación de código; solo devuelve probabilidades sobre opciones predefinidas.
- Formato de prompt sensible: Ollama construye un formato de prompt único para todos los modelos de decisión, de modo que Nev lee una disposición para la que no fue entrenado; esto explica la caída de 0.810 a 0.797 en JevBench.
- Calibración no aplicada en Ollama: las temperaturas almacenadas en el archivo y la corrección de orden de letras solo las aplica el shim; Ollama no aplica calibración propia.
- Descripción de opciones: en preguntas de sí/no conviene describir ambos lados en `criteria` para obtener mejores resultados (0.838 frente a 0.797).
- Compatibilidad de Ollama: versiones posteriores a 0.35.0 pueden requerir una línea `CAPABILITY decision` en el Modelfile, que la propia 0.35.0 rechaza; es necesario ajustar según la versión.
- Idiomas soportados no disponibles: no se especifica cobertura multilingüe; el entrenamiento y las evaluaciones reportadas son en inglés.
- Riesgo de alucinación: al ser un modelo de clasificación, el riesgo se manifiesta como asignación de probabilidad alta a opciones incorrectas; la banda de confianza mitiga pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B-Base debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- Rendimiento en el nivel difícil de JevBench: 0.667, lo que indica margen de mejora en ítems complejos.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/Nev-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- PriDe (corrección de sesgo posicional): https://arxiv.org/abs/2309.03882
- Ollama (versión 0.35.0 con soporte de `/v1/systemone`): https://ollama.com
- llama.cpp (server b11365 y posteriores): https://github.com/ggml-org/llama.cpp
