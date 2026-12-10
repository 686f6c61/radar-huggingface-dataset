# d-michail/Mitos-Qwen3-1.7B-Process-LoRA

## Resumen

Mitos-Qwen3-1.7B-Process-LoRA es un adaptador LoRA desarrollado por d-michail sobre el modelo base Qwen3-1.7B de Alibaba, especializado en respuesta a preguntas sobre procedimientos administrativos del Registro Nacional de Procedimientos Administrativos griego (ΕΜΔΔ / Mitos). El modelo resuelve el problema de acceder y comprender información burocrática estructurada en griego, un dominio con escasa representación en los corpus de entrenamiento habituales. Se trata de un ajuste fino supervisado sobre 90.145 registros de pregunta-respuesta generados mediante plantillas a partir de los 4.407 procedimientos del registro, sin intervención de un LLM generador en la creación de los datos.

El adaptador emplea LoRA de rango 16 sobre todas las proyecciones de atención y MLP del transformer Qwen3, con una longitud máxima de secuencia de 4.096 tokens y entrenamiento en bfloat16. El repositorio incluye dos versiones de los pesos: el adaptador final entrenado con todos los procedimientos y un adaptador de validación (en la subcarpeta `holdout/`) entrenado sin los 220 procedimientos reservados para evaluación, que es el que respalda las cifras del artículo asociado.

Su relevancia actual radica en que demuestra un enfoque de ajuste fino de bajo coste (0,2 GB de pesos) para dominios administrativos muy específicos y en un idioma de recursos limitados como el griego, con métricas de recuperación de hechos clave que alcanzan 0,565 en el escenario RAG con chunks a nivel de campo, frente a 0,422 del modelo base. La licencia CC BY-SA 4.0 refleja la licencia del contenido del registro griego sobre el que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16 sobre proyecciones de atención y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base Qwen3-1.7B no especificado en la información disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors bfloat16; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Griego (el) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste LoRA utiliza rango 16, alpha 32, sobre todas las proyecciones de atención y MLP, con optimización a tasa de aprendizaje 2e-4, schedule coseno, 2 épocas, batch efectivo de 32 y precisión bfloat16. La pérdida se calcula únicamente sobre los tokens del asistente, empleando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (`enable_thinking=False`) y entropía cruzada estándar.

Los datos de entrenamiento provienen del dataset d-michail/mitos-qa, generado a partir del texto estructurado de los 4.407 procedimientos del registro Mitos mediante plantillas, sin uso de un LLM para la generación. El conjunto completo comprende 90.145 registros de pregunta-respuesta. La instantánea de datos se descargó el 1-2 de octubre de 2026, con registros actualizados entre el 26 de junio y el 1 de octubre de 2026. El adaptador de la subcarpeta `holdout/` se entrenó sobre 4.187 procedimientos, excluyendo los 220 reservados para evaluación.

## Capacidades

- Generación de texto y respuesta a preguntas en griego sobre procedimientos administrativos.
- Respuesta con estructura y registro propios de las entradas del registro Mitos (respuestas más largas y formateadas).
- Funcionamiento en modo closed-book (sin contexto) y con recuperación aumentada (RAG).
- Comprensión de preguntas ciudadanas sobre trámites, plazos, documentos y requisitos.
- Integración con pipelines de recuperación mediante prompt específico en griego.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de capacidades de visión ni audio.
- Modo de razonamiento desactivado durante el entrenamiento; no se documenta soporte de modo thinking.

## Casos de uso

- Atención al ciudadano sobre trámites: el modelo responde preguntas sobre procedimientos administrativos griegos con el formato del registro, adecuado para asistentes virtuales de administraciones públicas que necesiten citar requisitos y documentos.
- Sistemas RAG de documentación administrativa: combinado con recuperación a nivel de campo, alcanza 0,565 de recall de hechos clave, por lo que es adecuado como generador final en pipelines de búsqueda documental sobre el registro Mitos.
- Investigación en PLN para griego: sirve como base para estudiar ajuste fino de bajo coste en dominios administrativos y lenguas de recursos limitados, con adaptadores separados de entrenamiento y validación para reproducibilidad.
- Prototipado de asistentes de e-government: su tamaño reducido (1.700 millones de parámetros) permite desplegarlo en infraestructura modesta para demostradores y pruebas de concepto.
- Extracción y resumen de procedimientos: puede reformular el contenido estructurado del registro en respuestas conversacionales para portales de información al ciudadano.
- Evaluación comparativa de estrategias de recuperación: el adaptador `holdout/` permite reproducir los experimentos del artículo comparando closed-book, RAG por chunks, RAG por ventanas y RAG por procedimiento completo.

## Benchmarks y rendimiento

Evaluación del adaptador `holdout/` con métricas sin juez sobre 1.933 preguntas:

| Sistema | Recall de hechos clave (base) | Recall de hechos clave (modelo) | F1 de tokens (modelo) | Palabras (modelo) |
|---|---|---|---|---|
| Closed-book | 0,031 | 0,061 | 0,108 | 207 |
| RAG (chunks a nivel de campo) | 0,422 | 0,565 | 0,294 | 116 |
| RAG-split (ventanas) | 0,234 | 0,317 | 0,182 | 183 |
| RAG-process (procedimientos completos) | 0,202 | 0,187 | 0,113 | 250 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bfloat16 para el modelo base de 1.700 millones de parámetros, más el adaptador LoRA (0,2 GB en disco).
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y superiores, con margen amplio para contexto de 4.096 tokens.
- GPU de centro de datos: A100, H100 y L40S sobredimensionadas para este tamaño; útiles para servir muchas peticiones concurrentes.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp y Ollama tras fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mitos-Qwen3-1.7B-Process-LoRA | 1.700 M + LoRA | 4.096 | Griego | CC BY-SA 4.0 | QA administrativa griega |
| Qwen3-1.7B (base) | 1.700 M | No disponible | Multilingüe | Apache-2.0 | Propósito general |
| Mitos-Qwen3-1.7B-Process (fusionado) | 1.700 M | 4.096 | Griego | CC BY-SA 4.0 | QA administrativa griega (pesos fusionados) |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no tienen autoridad jurídica y el registro cambia con el tiempo, por lo que el modelo queda desactualizado respecto a la instantánea de octubre de 2026.
- En modo closed-book el modelo aprende el registro y formato del dominio pero apenas los hechos: el recall de hechos clave se mantiene bajo (0,061) y puede afirmar datos concretos erróneos (importes, plazos, documentos).
- Puede entrar en bucles de repetición que agotan el límite de tokens; se recomienda penalización de repetición o regla de parada en producción.
- Los datos de entrenamiento son sintéticos o generados por plantillas a partir de una única instantánea del registro y pueden reproducir errores y fraseos del generador.
- El propio registro no garantiza la exhaustividad ni corrección de su contenido (condiciones de uso de mitos.gov.gr, A.6), por lo que el modelo tampoco puede hacerlo; debe verificarse cada respuesta contra el procedimiento en vivo en `https://id.mitos.gov.gr/<Mitos ID>`.
- Entrenado sin system prompt y con razonamiento desactivado; debe usarse la plantilla de chat de Qwen3 con la pregunta o el prompt de recuperación en el mensaje de usuario.
- No debe evaluarse el adaptador raíz sobre el split `unseen` del benchmark, ya que ha visto esos procedimientos; para reproducción debe usarse `holdout/`.
- La licencia CC BY-SA 4.0 impone condición de compartir igual para obras derivadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-1.7B-Process-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-1.7B-Process
- Dataset de entrenamiento: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Registro Mitos: https://mitos.gov.gr
- API de datos abiertos: https://api.mitos.gov.gr/info
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
