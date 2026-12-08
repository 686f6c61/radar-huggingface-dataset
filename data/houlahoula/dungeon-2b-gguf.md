# houlahoula/dungeon-2b-GGUF

## Resumen

dungeon-2b es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, publicado por el usuario houlahoula en Hugging Face. El modelo está especializado en una tarea muy concreta: convertir una petición en inglés en una mazmorra de estilo rolero, incluyendo la lista de habitaciones y sus salidas, los monstruos, PNJ y objetos con su habitación y posición, y un mapa en ASCII. Si la petición termina con la frase "Answer in JSON.", devuelve la misma estructura en formato JSON, sin el mapa.

El modelo parte de una base de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y se distribuye únicamente como GGUF cuantizado en Q4_K_M, con un tamaño de repositorio de 1,3 GB. El entrenamiento se realizó con LoRA de rango 32 durante 2 épocas sobre 3000 ejemplos generados por un programa en Go a partir de una librería de mazmorras, sin modelo profesor y con respuestas exactas por construcción.

Su relevancia es acotada pero clara: demuestra cómo un ajuste fino pequeño y con datos sintéticos verificables puede llevar a un modelo base de 2B de un 0 % de respuestas válidas a un 39,3 % en una tarea estructurada y verificable automáticamente. No es un modelo de propósito general, sino una herramienta de generación procedural de contenido para juegos de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B), ajuste fino con LoRA rango 32 |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según el ejemplo de ejecución con `--ctx-size 4096`; no se especifica el máximo nativo) |
| Tipos de cuantizacion | Q4_K_M (única publicada); el formato GGUF permite otras cuantizaciones, pero no se ofrecen en el repo |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de rango 32 sobre Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros. El entrenamiento se realizó durante 2 épocas sobre 3000 ejemplos generados automáticamente por un programa escrito en Go a partir de una librería de mazmorras. No se utilizó modelo profesor: cada respuesta del dataset es exacta por construcción, lo que elimina el ruido típico de la destilación y garantiza consistencia interna entre habitaciones, salidas, contenidos y mapa ASCII.

La innovación técnica principal es el control del modo de razonamiento: la plantilla de chat del modelo nunca abre un bloque de etiquetas think, de modo que el razonamiento queda desactivado y la salida es directamente la mazmorra solicitada. El modelo se entrenó para rangos concretos: de 3 a 14 habitaciones, tamaños pequeño, mediano y grande, hasta 8 monstruos, 3 PNJ y 9 objetos. La exportación es únicamente de texto, en GGUF Q4_K_M.

## Capacidades

- Generación de mazmorras completas a partir de una petición en inglés: habitaciones, salidas, monstruos, PNJ y objetos con habitación y posición.
- Generación de mapas ASCII coherentes con la estructura de habitaciones y salidas.
- Salida en JSON cuando la petición termina con "Answer in JSON.", con las mismas habitaciones, salidas y contenidos pero sin mapa.
- Cumplimiento de restricciones numéricas explícitas en la petición (número de habitaciones, tipos y cantidades de monstruos, número de objetos).
- Razonamiento desactivado por diseño: no genera bloques de etiquetas think.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación procedural de niveles para videojuegos de rol: el modelo produce en una sola pasada la estructura de habitaciones, salidas y contenidos, que un motor de juego puede parsear y convertir en geometría jugable. Es adecuado porque la salida es consistente y verificable.
- Pruebas automatizadas de motores de mazmorras: al devolver JSON estructurado, se puede usar como generador de casos de prueba para validadores de mapas y sistemas de colisiones.
- Prototipado rápido de aventuras de rol de mesa: un máster puede pedir una mazmorra con restricciones concretas ("6 habitaciones con un dragón, 3 esfinges y un trol, más 5 objetos") y obtener el esquema listo para describir a los jugadores.
- Generación de contenido para demos técnicas de IA local: al ser un GGUF de 1,3 GB, se puede ejecutar en portátiles y máquinas sin GPU dedicada para demostrar ajuste fino especializado.
- Herramienta de autoría asistida en editores de mapas: el JSON generado puede importarse en un editor para que un diseñador humano retoque la mazmorra en lugar de crearla desde cero.
- Evaluación de pipelines de validación estructurada: sirve como banco de pruebas para medir la tasa de respuestas exactas de un modelo pequeño en tareas con verificación automática.

## Benchmarks y rendimiento

Evaluación del autor sobre 300 peticiones generadas, temperatura 0, con validación mediante programa en Go (consistencia exacta de habitaciones, salidas, contenidos y mapa completo, y cumplimiento de la petición):

| Modelo | Respuestas válidas | Pequeñas | Medianas | Grandes | Texto | JSON |
|---|---|---|---|---|---|---|
| Qwen3.5-2B sin ajustar | 0 / 300 (0,0 %) | 0 / 121 (0,0 %) | 0 / 120 (0,0 %) | 0 / 59 (0,0 %) | 0 / 193 (0,0 %) | 0 / 107 (0,0 %) |
| dungeon-2b (LoRA) | 118 / 300 (39,3 %) | 59 / 121 (48,8 %) | 43 / 120 (35,8 %) | 16 / 59 (27,1 %) | 78 / 193 (40,4 %) | 40 / 107 (37,4 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB de pesos en Q4_K_M más overhead de contexto; en la práctica cabe en torno a 2-3 GB de memoria total con contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en todas las gamas actuales con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-server, según el ejemplo del autor), Ollama, y cualquier runtime compatible con GGUF; los endpoints son compatibles con la API de OpenAI según los tags del repo.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 1,88 B en Q4_K_M, la generación en CPU moderna es viable para uso interactivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en generación de mazmorras con verificación automática. Como referencia de categoría (modelos pequeños de propósito general que podrían ajustarse a la misma tarea):

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dungeon-2b | ~1,88 B | 4096 (uso indicado) | Mazmorras ASCII/JSON | no disponible | GGUF Q4_K_M |
| Qwen3.5-2B (base) | ~1,88 B | no disponible | Propósito general | no disponible | Múltiples formatos |
| Alternativas de 2B especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeño: los mapas pueden desviarse en un carácter, y los elementos pueden solaparse o desbordar una habitación; el autor recomienda revisar cada respuesta antes de confiar en ella.
- Tasa de validez del 39,3 % en la evaluación del autor: más de la mitad de las respuestas no superan la verificación exacta, especialmente en mazmorras grandes (27,1 %).
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Dominio muy restringido: rangos entrenados de 3 a 14 habitaciones, hasta 8 monstruos, 3 PNJ y 9 objetos; fuera de esos rangos el comportamiento no está garantizado.
- Riesgo de alucinación estructural: aunque el formato es fijo, la consistencia interna puede fallar, por lo que se recomienda validación programática en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- Razonamiento desactivado por diseño: no es adecuado para tareas que requieran cadenas de razonamiento largas.
- Sin soporte de tool calling, agentes, visión ni audio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni comunidad que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/houlahoula/dungeon-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
