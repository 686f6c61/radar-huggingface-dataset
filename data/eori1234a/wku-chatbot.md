# eori1234a/wku-chatbot

## Resumen

`eori1234a/wku-chatbot` (nombre interno de ejecución: wku-run-11) es un ajuste fino mediante LoRA de `Qwen/Qwen2.5-0.5B-Instruct` desarrollado por el usuario eori1234a en el contexto de un proyecto académico de la Universidad de Wonkwang (Corea del Sur). No es un modelo de conversación generalista: es un adaptador especializado en responder preguntas sobre la Universidad de Wonkwang devolviendo un JSON corto con tres claves (`answers`, `sources`, `abstain`) a partir de documentos de referencia que el arnés de evaluación le pasa en el prompt.

El modelo se distribuye como GGUF en precisión f16 (994 MB) tras fusionar el adaptador LoRA con el modelo base y convertir el resultado, y está pensado para ejecutarse en Ollama (versión 0.40.24 documentada). Su relevancia es limitada fuera del contexto del curso: se trata de una prueba de concepto de ajuste fino con LoRA sobre un modelo de 0,5B parámetros, con 95 ejemplos de entrenamiento y una evaluación interna de 20 preguntas de validación y 20 públicas.

El idioma de trabajo es exclusivamente coreano (`ko`), y la licencia heredada del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | No disponible (heredados del modelo base Qwen2.5-0.5B-Instruct; el autor no publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF f16 (única variante publicada) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`wku-run-11.gguf`, 994 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae557604adf67be50417f59c2c2f167def9a775`) y aplica un ajuste fino con LoRA de rango 16 sobre 7 capas lineales. Posteriormente el adaptador se fusiona con el modelo base y el resultado se convierte a GGUF en precisión f16. El entrenamiento se realizó durante 5 épocas (120 pasos) con tasa de aprendizaje 0,0002 en una GPU CUDA, con una duración total de 217,3 segundos y una pérdida media de 0,0519.

El conjunto de entrenamiento consta de 95 preguntas (50 de tipo `fact`, 14 `composite` y 31 `unknown`), extraídas de los 40 ejemplos de la plantilla del curso más 55 preguntas adicionales generadas con ayuda de Claude a partir de cinco documentos del corpus de referencia (`wku-location`, `wku-values`, `wku-symbols`, `wku-history`, `wku-services`). Las preguntas de validación y las 20 públicas se excluyeron explícitamente del conjunto de entrenamiento mediante comprobaciones automáticas (`uv run check`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de respuestas en coreano sobre contenidos factuales de la Universidad de Wonkwang.
- Producción de salida estructurada en JSON con las claves `answers`, `sources` y `abstain`.
- Abstención explícita (`abstain: true`) cuando la pregunta queda fuera de los documentos de referencia.
- Citado de fuentes (`sources`) a partir de los identificadores de documento proporcionados en el prompt.
- Resolución de preguntas compuestas que requieren combinar varios hechos y varias fuentes.
- No dispone de tool calling, razonamiento multi-paso autónomo, visión, audio ni modo de pensamiento.
- No es un modelo de conversación general: requiere el arnés (`src/student_bot`) que inyecta las instrucciones de sistema y los documentos de referencia.

## Casos de uso

- Evaluación académica de ajuste fino con LoRA: el modelo sirve como referencia reproducible para comparar configuraciones de rango, épocas y datos en un modelo de 0,5B parámetros, dado que el autor documenta pérdida, duración y puntuación por ejecución.
- Chatbot de preguntas frecuentes institucionales sobre la Universidad de Wonkwang: responde con hechos extraídos de un corpus cerrado y cita el documento de origen, lo que permite auditar cada respuesta.
- Sistemas de respuesta con abstención controlada: el campo `abstain` permite filtrar preguntas fuera de dominio antes de mostrarlas al usuario, reduciendo alucinaciones en dominios acotados.
- Arnés de pruebas para pipelines RAG: el contrato JSON (`answers`, `sources`, `abstain`) facilita la integración en evaluaciones automáticas de recuperación y generación.
- Despliegue en entornos con recursos muy limitados: al ser un GGUF f16 de 994 MB, puede ejecutarse en CPU o en GPU de gama baja mediante Ollama, útil para prototipos sin infraestructura dedicada.
- Docencia y demostración de ajuste fino: el repositorio documenta el flujo completo (LoRA, fusión, conversión a GGUF, evaluación con 20+20 preguntas) y sirve como material didáctico para cursos de IA aplicada.
- Generación de fichas estructuradas a partir de documentos: el patrón de salida JSON con citas es reutilizable en otros dominios cerrados si se reentrena con el corpus correspondiente.

## Benchmarks y rendimiento

El autor publica una evaluación interna con un sistema de puntuación propio (100 puntos máximos) sobre 20 preguntas de validación y 20 públicas. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no son comparables con resultados de terceros.

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 92,97 | 100,00 | 89,83 | 75,00 |
| public | 20 | 99,30 | 100,00 | 96,50 | 100,00 |

Desglose de fallos en validación: 1 pregunta `unknown` respondida cuando debía abstenerse (`valid-20`, penalización de 100 puntos), 1 pregunta `composite` con omisión de hecho (`valid-15`, -26,67) y 2 preguntas con fuentes incorrectas o incompletas (`valid-14` y `valid-15`). En el conjunto público solo hubo 2 fallos, ambos por fuentes incorrectas (`public-14` y `public-16`). No se registraron tiempos agotados, errores de ejecución ni errores de formato.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en f16 (el archivo GGUF pesa 994 MB); con cuantizaciones menores no publicadas podría reducirse, pero el autor solo distribuye f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (versión 0.40.24 documentada por el autor); llama.cpp y otros runners compatibles con GGUF son opciones naturales, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (217,3 segundos para 120 pasos), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eori1234a/wku-chatbot | No disponible (base 0,5B) | No disponible | 92,97 valid / 99,30 public (evaluación interna propia) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion proporcionada | No comparable (evaluación distinta) | Apache-2.0 | Pesos originales en Hugging Face |
| Modelos de 0,5B ajustados para QA cerrado | No disponible | No disponible | No disponible | Variable | No disponible |

La comparación directa con el modelo base no es significativa porque la evaluación del ajuste usa un sistema de puntuación propio del curso y no benchmarks estándar. No se han identificado alternativas públicas equivalentes con el mismo contrato JSON y el mismo dominio.

## Limitaciones y advertencias

- El modelo no es de conversación general: sin el arnés que inyecta instrucciones de sistema y documentos de referencia, no respeta el contrato JSON esperado.
- Idioma único: solo coreano. No se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación documentado: en validación respondió `1967` a una pregunta sobre el año de instalación del doctorado cuando la respuesta correcta era abstenerse (`valid-20`).
- Sesgo de dominio: entrenado exclusivamente con 95 preguntas sobre cinco documentos de la Universidad de Wonkwang; cualquier consulta fuera de ese corpus debería abstenerse, pero el modelo falla ocasionalmente en esa decisión.
- Confusión de fuentes: en 2 de 20 preguntas públicas y 2 de 20 de validación citó documentos incorrectos o incompletos, lo que afecta a la trazabilidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propios términos; conviene revisar la licencia del modelo base antes de un uso productivo.
- Conjunto de entrenamiento muy pequeño (95 ejemplos) y sin validación externa más allá de las 40 preguntas del curso: la generalización a preguntas nuevas del mismo dominio no está garantizada.
- El autor advierte explícitamente de que el modelo puede equivocarse aunque se le haya entrenado para no responder hechos ausentes en la referencia.
- Sin datos de contexto máximo, cuantizaciones alternativas ni métricas de latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eori1234a/wku-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Revisión del modelo base citada por el autor: `7ae557604adf67be50417f59c2c2f167def9a775`
