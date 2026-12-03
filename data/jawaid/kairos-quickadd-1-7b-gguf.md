# jawaid/kairos-quickadd-1.7b-GGUF

## Resumen

Kairos quick-add 1.7B es un modelo de lenguaje especializado en una única tarea: convertir notas breves en lenguaje natural (por ejemplo, "pay rent on the 1st of every month, remind me a day before") en tareas estructuradas en formato JSON compacto. Lo desarrolla el usuario jawaid como componente interno de la aplicación Kairos, y se distribuye en formato GGUF cuantizado a 4 bits para ejecutarse en dispositivos móviles mediante llama.cpp. No es un modelo conversacional general, sino un extractor de tareas entrenado por ajuste fino con LoRA sobre Qwen3-1.7B.

El modelo parte de Qwen3-1.7B (1.720.574.976 parámetros reales según safetensors) y aplica un LoRA con rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP, fusionado posteriormente en los pesos base y comprimido a Q4_K_M, lo que deja un único archivo de 1,1 GB. La relevancia práctica está en su relación entre tamaño y precisión: con 1,1 GB iguala o supera en su tarea concreta a un Qwen3-4B de 2,5 GB guiado con un prompt largo, lo que lo hace viable en un teléfono.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face. No hay información sobre benchmarks generales (MMLU, HumanEval, GSM8K) ni sobre evaluación multilingüe, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo contiene un único archivo de 1,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Configuracion LoRA | rango 16, alpha 32, todas las proyecciones de atención y MLP |
| Formato de prompt | ChatML con etiquetas think desactivadas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre él se aplicó un ajuste fino con LoRA (rango 16, alpha 32, cubriendo todas las proyecciones de atención y MLP) durante 3 épocas en una GPU T4 gratuita de Colab. El adaptador se fusionó en los pesos base y el resultado se cuantizó a Q4_K_M para su distribución en GGUF.

El conjunto de entrenamiento se generó de forma sintética: 1.700 notas fueron etiquetadas por un profesor mayor (Qwen3-4B con un prompt de instrucciones largo) y cada respuesta se validó mediante código; las 1.584 que pasaron el filtro constituyeron el conjunto de entrenamiento y el resto se descartó. No se menciona uso de RLHF ni DPO. La innovación principal no es arquitectónica sino de destilación práctica: sustituir un modelo de 4B con prompt largo por un 1.7B afinado que produce JSON compacto en una sola línea, apto para inferencia en móvil.

## Capacidades

- Extracción de tareas: convierte una nota corta en un objeto JSON con los campos title, date, time, repeat y reminder.
- Normalización temporal relativa: el campo date describe el día de forma relativa (mañana, un día de la semana, el día 10 del mes, dentro de 3 días) y la aplicación calcula la fecha de calendario.
- Salida JSON compacta en una sola línea, entrenada específicamente con ese formato.
- Repetición y recordatorios: codifica patrones recurrentes y avisos previos dentro del mismo JSON.
- Ejecución local en dispositivo: pensado para llama.cpp en un teléfono.
- No soporta tool calling ni function calling más allá del contrato JSON fijo de la tarea.
- No es un modelo de agentes ni de razonamiento multi-paso.
- Sin capacidades de visión ni audio.
- Sin capacidades multilingües: solo inglés.

## Casos de uso

- Aplicación de productividad móvil: integración en la app Kairos para que el usuario escriba una nota rápida y obtenga una tarea estructurada sin conexión, gracias a que el modelo de 1,1 GB cabe en el almacenamiento y la memoria de un teléfono.
- Procesamiento de lenguaje natural en el borde: despliegue con llama.cpp en dispositivos sin GPU dedicada, evitando enviar notas personales a un servidor y reduciendo costes de inferencia a cero por consulta.
- Asistentes de voz o dictado: transcripción a texto seguida de extracción de tarea en una sola pasada, ya que el modelo acepta entradas cortas e informales típicas del habla.
- Recordatorios recurrentes: notas como "pagar el alquiler el día 1 de cada mes, avísame un día antes" se convierten en tareas con repeat y reminder definidos, útiles en gestores de tareas personales.
- Automatización de bandejas de entrada de notas: un pipeline que procese lotes de notas cortas y las convierta en JSON para insertarlas en una base de datos de tareas, aprovechando que la salida es compacta y parseable.
- Prototipado de extracción de entidades temporales: sirve como referencia para equipos que quieran construir un extractor de fechas y horas con un modelo pequeño afinado, en lugar de usar expresiones regulares o un LLM grande.
- Filtrado previo en pipelines híbridos: usar este modelo como primer paso barato y derivar al Qwen3-4B con prompt largo solo los casos ambiguos, reduciendo el coste medio del sistema.

## Benchmarks y rendimiento

Los únicos datos publicados son de precisión exacta (título, fecha, hora, repetición y recordatorio todos correctos) sobre notas no vistas en entrenamiento ni en el ajuste de prompts:

| Modelo | Tamano | Holdout (42) | Holdout2 (36) |
|---|---|---|---|
| Qwen3-1.7B sin entrenar | 1,4 GB | 64% | No disponible |
| Qwen3-4B Q4_K_M con prompt largo | 2,5 GB | 98% | 100% |
| Kairos quick-add 1.7B | 1,1 GB | 100% | 100% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de holdout proceden de conjuntos muy pequenos (42 y 36 ejemplos), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo Q4_K_M ocupa 1,1 GB y la inferencia en llama.cpp requiere cargarlo completo en memoria, por lo que se necesita al menos ~1,5 GB de RAM libre para el modelo más el contexto.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una T4 de Colab y la inferencia objetivo es CPU móvil.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp (principal), y por extensión cualquier runtime compatible con GGUF; los tags del repo indican endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos quick-add 1.7B | 1,72B (Q4_K_M, 1,1 GB) | No disponible | 100% en holdout (42) y holdout2 (36) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B sin entrenar | 1,72B (1,4 GB) | No disponible | 64% en holdout (42) | Apache 2.0 | Pesos completos y GGUF en Hugging Face |
| Qwen3-4B Q4_K_M con prompt largo | 4B (2,5 GB) | No disponible | 98% en holdout (42), 100% en holdout2 (36) | Apache 2.0 | Pesos completos y GGUF en Hugging Face |

La comparación es válida solo para la tarea de extracción de tareas: los modelos base Qwen3 son conversacionales generales y no están especializados en este formato JSON.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Monotarea: no es un modelo de chat y no debe usarse como asistente general.
- Sensible al formato de salida: fue entrenado con JSON compacto en una línea; una gramática que introduzca espacios o saltos de línea reduce mucho la precisión.
- Los conjuntos de evaluación son muy pequenos (42 y 36 ejemplos), por lo que el 100% reportado tiene un margen de error amplio y no garantiza el mismo rendimiento en producción.
- Riesgo de alucinación en fechas y horas: al describir fechas de forma relativa, errores en el campo date se propagan al cálculo del calendario en la aplicación.
- Entrenado con datos sintéticos generados por un profesor (Qwen3-4B) y filtrados por código; puede heredar sesgos o errores sistemáticos del profesor que el filtro no detectó.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen3-1.7B, también Apache 2.0 según los metadatos.
- No hay información sobre longitud de contexto soportada, por lo que no se recomienda para notas largas.
- El repo tiene muy poca tracción (181 descargas, 0 likes) y una única versión publicada; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jawaid/kairos-quickadd-1.7b-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
