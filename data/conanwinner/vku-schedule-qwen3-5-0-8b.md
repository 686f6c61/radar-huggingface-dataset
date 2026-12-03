# conanWinner/vku-schedule-qwen3.5-0.8b

## Resumen

VKU Schedule – Qwen3.5-0.8B es un ajuste fino de Qwen/Qwen3.5-0.8B desarrollado por el usuario conanWinner para una tarea muy concreta: convertir peticiones de horario académico escritas en vietnamita por estudiantes de la universidad VKU en objetos JSON v2 que consume un motor de generación automática de horarios. No es un modelo de propósito general, sino un extractor de restricciones de dominio restringido, entrenado con LoRA de rango 32 fusionado sobre el modelo base.

El modelo parte de la arquitectura Qwen3.5 de 0,8 mil millones de parámetros (852.985.920 parámetros reales según los pesos en safetensors) y se distribuye bajo licencia Apache 2.0. Su interés práctico reside en que demuestra cómo un modelo de menos de mil millones de parámetros, ajustado con un conjunto sintético de 38 tipos de restricciones, puede alcanzar un 82 % de acierto exacto de conjunto en un test gold de 50 frases y un Atom F1 de 0,968, con latencias de 7,4 segundos en una GTX 1650.

La relevancia actual es doble: por un lado, ejemplifica el patrón de destilación de tareas estructuradas hacia modelos pequeños desplegables en hardware de consumo; por otro, ofrece una comparativa controlada con otros cuatro modelos del mismo proyecto (Qwen3-0.6B, Qwen2.5-0.5B, Qwen2.5-1.5B y ViT5-base) entrenados con los mismos datos y receta, lo que permite evaluar el compromiso entre tamaño y precisión en una tarea de salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA r=32 fusionado en los pesos base |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el autor menciona entrenamiento en fp16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,4 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Fecha de creacion | 2026-11-29 |
| Ultima actualizacion | 2026-12-03 |
| Descargas | 421 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen, y se obtiene mediante un ajuste fino supervisado con LoRA de rango 32 que posteriormente se fusiona en los pesos del modelo base. La receta indicada en la model card es: learning rate 0,0002, 3 épocas y precisión fp16. No se documenta el uso de RLHF ni DPO; el entrenamiento es exclusivamente de imitación sobre pares entrada-salida con formato JSON v2.

El conjunto de entrenamiento es sintético y no se publica. Se generó a partir de un libro de trabajo con 38 tipos de restricciones, con frases naturales producidas por script y frases reescritas por un LLM. La versión R4, correspondiente a la rama `main`, añade frases reescritas por LLM, jerga de mensajería (teencode), abreviaturas de nombres de asignaturas y nombres sin diacríticos. Las frases gold de test se mantuvieron fuera del proceso de generación de datos. La decodificación recomendada es greedy, con parada en el token de fin de turno y `enable_thinking=False`, lo que evita el modo de razonamiento extendido del modelo base.

## Capacidades

- Conversión de lenguaje natural vietnamita a JSON estructurado con esquema v2 de restricciones de horario.
- Extracción de restricciones de tipo `prefer` y `avoid` sobre sesión (mañana/tarde), día de la semana, profesor, zona y franja horaria.
- Extracción de límites cuantitativos (`limit`) como número de días, asignaturas por día o sesiones consecutivas.
- Extracción de relaciones de orden entre asignaturas (`relation`: `before`).
- Aplicación de ámbitos (`scope`) que restringen una restricción a un día o asignatura concretos.
- Asignación de niveles de prioridad (`must`, `high`) a cada restricción.
- Volcado literal en el campo `unsupported` de peticiones que no se pueden representar en el esquema.
- Transcripción literal de nombres de asignaturas y profesores tal como los escribe el estudiante, incluyendo abreviaturas, ausencia de diacríticos y apodos.
- Manejo de jerga de mensajería (teencode) en la entrada.
- Generación de un único objeto JSON válido, sin markdown ni explicaciones, cuando se usa el system prompt previsto.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Automatización del alta de restricciones en el planificador de horarios de VKU: el modelo recibe la frase del estudiante y devuelve el JSON v2 que consume el motor de scheduling, eliminando la necesidad de un formulario manual con 38 campos de restricciones.
- Chatbot de secretaría académica: integrado detrás de un validador de esquema, permite al estudiante expresar sus preferencias en lenguaje coloquial y obtener una propuesta de horario coherente con sus restricciones.
- Preprocesado por lotes de encuestas de preferencias: dado un CSV con cientos de respuestas abiertas, el modelo las normaliza a JSON para su análisis agregado y detección de patrones de demanda por franja y asignatura.
- Migración de datos históricos: conversión de solicitudes de cambio de horario archivadas en texto libre a un formato estructurado consultable, aprovechando la capacidad de transcripción literal de nombres.
- Sistema de sugerencias en el portal del estudiante: dado que el modelo corre en una GTX 1650 con 7,4 segundos por petición, puede desplegarse en un servicio interno de baja concurrencia sin GPU de datacenter.
- Filtro de peticiones no soportadas: el campo `unsupported` permite derivar a atención humana las solicitudes que el motor de scheduling no puede representar (por ejemplo, requisitos de infraestructura del aula), actuando como triaje automático.
- Base para ajustes en otros dominios de extracción estructurada: la receta LoRA r=32 con 3 épocas y lr 0,0002 sobre un modelo de 0,8B sirve como plantilla reproducible para tareas de normalización de texto a JSON en universidades con esquemas propios.

## Benchmarks y rendimiento

Resultados publicados por el autor para la versión R4 (rama `main`):

| Metrica | Resultado |
|---|---|
| Gold dev (30 frases) | 93 % |
| Gold test (50 frases) | 82 % (IC 95 %: 72–92 %) |
| Frases largas en test | 14/19 |
| Atom F1 | 0,968 |
| Test de 2.867 frases (set-exact) | 0,959 |
| Frases con teencode, abreviaturas y sin diacríticos (40 frases propias), entrada original | 85 % |
| Mismas 40 frases, teencode normalizado antes de la entrada | 90 % |
| Latencia (GTX 1650, medida en R2) | 7,4 s (T4) |

Advertencias del propio autor: las métricas gold se calculan tras un postprocesado del JSON (corte tras el primer objeto y normalización de valores); el test de 50 frases es pequeño, de ahí la amplitud del intervalo de confianza; y el conjunto de 40 frases con teencode es pequeño y parte de sus errores se examinaron antes de construir los datos de R4, por lo que los porcentajes del 85 % y 90 % son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para secuencias cortas con `max_new_tokens=640`.
- Cabe en GPU de consumo: el autor reporta ejecución en una GTX 1650, y también se menciona una T4 en la medición de latencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; para cuantización a 8 o 4 bits, GPUs integradas o incluso CPU son viables, aunque no se publican recetas de cuantización específicas.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`. No se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI; al ser un modelo de 0,8B en safetensors, es compatible con las herramientas estándar de `transformers`, pero la disponibilidad de GGUF no está confirmada.
- Latencia observada: 7,4 segundos por petición en GTX 1650 (medición de R2), con decodificación greedy y hasta 640 tokens nuevos. No se publica throughput agregado ni latencia en T4 más allá de la mención en la tabla.

## Comparativa con modelos similares

El autor entrena cinco modelos con los mismos datos y receta, lo que permite una comparación directa dentro del proyecto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vku-schedule-qwen3.5-0.8b (este) | 852.985.920 | no disponible | Apache 2.0 | Hugging Face |
| vku-schedule-qwen3-0.6b | no disponible | no disponible | no disponible | Hugging Face |
| vku-schedule-qwen2.5-0.5b | no disponible | no disponible | no disponible | Hugging Face |
| vku-schedule-qwen2.5-1.5b | no disponible | no disponible | no disponible | Hugging Face |
| vku-schedule-vit5-base | no disponible | no disponible | no disponible | Hugging Face |

No se publican en la información disponible los resultados comparativos de los otros cuatro modelos, por lo que no es posible establecer qué variante ofrece mejor relación precisión/tamaño. Tampoco se dispone de comparación con modelos de extracción estructurada de propósito general (por ejemplo, variantes de Qwen o Llama ajustadas para JSON) en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo está entrenado para el contexto de horarios de VKU (nombres de asignaturas, zonas, sesiones, franjas). Frases fuera de ese ámbito pueden producir JSON incorrecto.
- Idiomas: únicamente vietnamita. No se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Alucinación estructural: aunque el autor indica que el JSON malformado es raro, recomienda validar la salida contra un esquema y disponer de un plan de contingencia cuando el JSON sea inválido.
- Errores conocidos: el fallo más frecuente es omitir restricciones por asignatura en frases largas, así como delimitar incorrectamente el contenido del campo `unsupported`.
- Sesgo de datos sintéticos: el entrenamiento usa frases generadas por script y reescritas por LLM; la distribución puede no cubrir expresiones reales de estudiantes fuera de los 38 tipos de restricciones contemplados.
- Evaluación limitada: el test gold tiene solo 50 frases, con un intervalo de confianza del 72–92 %, y el conjunto de 40 frases con teencode es pequeño y parcialmente visto durante el diseño de R4.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que conviene verificar; la model card no detalla obligaciones adicionales de atribución.
- Producción: no se documentan pruebas de concurrencia, throughput ni estabilidad en despliegues de alta carga; la latencia de 7,4 s en GTX 1650 limita su uso a servicios de baja concurrencia o procesamiento por lotes.
- El campo `enable_thinking=False` es necesario para evitar el modo de razonamiento del modelo base; usarlo con thinking activado puede romper el formato JSON esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante Qwen3-0.6B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Variante Qwen2.5-0.5B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Variante Qwen2.5-1.5B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Variante ViT5-base del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-vit5-base
