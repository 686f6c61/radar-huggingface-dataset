# martrix987/schuif

## Resumen

Schuif es un modelo de generación de texto de 752 millones de parámetros, derivado de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA (fusionado posteriormente) y cuantizado a 4 bits en formato GGUF (Q4_K_M). Lo desarrolla el usuario martrix987 y forma parte de Schuif, una herramienta de presentaciones autoalojada que convierte un texto breve en una diapositiva estructurada en JSON con título, puntos y notas. El modelo está especializado en generar contenido para diapositivas, acortar líneas y traducir, y está pensado para ejecutarse en dispositivos con recursos limitados, como un teléfono o una pestaña del navegador, sin conexión.

Su relevancia radica en su enfoque de especialización estrecha: en lugar de competir en capacidad general, el modelo se optimiza para una tarea concreta dentro de un pipeline que fuerza la salida mediante una gramática y valida el resultado con reglas fijas. El ajuste se realizó sobre solo 538 ejemplos sintéticos generados por Ministral 3 3B Instruct 2512 y revisados por Qwen3 4B Instruct, sin datos de personas reales. El checkpoint ocupa 535 MB en disco y requiere aproximadamente 1,1 GB de memoria.

Con licencia Apache-2.0 y soporte para inglés, neerlandés, alemán y francés, Schuif se presenta como una pieza de infraestructura local para herramientas de productividad, no como un asistente conversacional general. Su evaluación preliminar es limitada (95 de 100 puntos en 17 tareas de práctica y 88 en 5 artículos reales, según el propio autor), lo que el autor reconoce como insuficiente para compararlo con otros modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B); no se detalla si es densa o MoE en la información disponible |
| Parámetros totales | 752.393.024 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (4 bits); el autor indica que el archivo GGUF ocupa 535 MB |
| Idiomas soportados | Inglés, neerlandés, alemán, francés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`schuif.gguf`), para llama.cpp |

## Arquitectura y entrenamiento

Schuif parte de Qwen/Qwen3.5-0.8B (revisión `2fc0636471`), un modelo base de alrededor de 0,75 mil millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA que se fusionó posteriormente a los pesos, y después se cuantizó a 4 bits en el formato Q4_K_M para llama.cpp. El autor no detalla la arquitectura interna del modelo base (por ejemplo, si emplea atención lineal, decodificación especulativa o mecanismos híbridos), por lo que esos aspectos quedan como no disponibles.

El conjunto de entrenamiento consta de 538 ejemplos escritos íntegramente por Ministral 3 3B Instruct 2512 (licencia Apache-2.0) y revisados por Qwen3 4B Instruct (Apacha-2.0 en la información proporcionada). No se emplearon documentos, diapositivas ni mensajes de personas reales; los textos son inventados, aunque nombres, empresas, direcciones y números pueden parecer reales. El autor no especifica si hubo etapas de RLHF o DPO, ni el número de tokens de entrenamiento. La inferencia está diseñada para ser guiada por una gramática que fuerza la estructura JSON (`title`, `points`, `notes`) y por reglas de validación fijas; sin ese andamiaje, según el autor, el modelo falla con más frecuencia.

## Capacidades

- Generación de texto estructurado en JSON con los campos `title`, `points` y `notes` a partir de un texto breve.
- Acortamiento de líneas existentes.
- Traducción de líneas entre los idiomas soportados (inglés, neerlandés, alemán y francés).
- Generación de contenido para diapositivas de presentaciones, con instrucciones de sistema específicas: usar solo hechos del texto, copiar números en dígitos y redactar frases cortas y completas.
- No está entrenado para conversación, asesoramiento ni preguntas sobre el mundo, según la model card.
- No se indica soporte de tool calling, function calling, agentes, razonamiento de múltiples pasos ni capacidades multimodales (visión, audio).

## Casos de uso

- Creación automática de diapositivas en herramientas autoalojadas: el modelo convierte un párrafo de notas en un título, tres o cuatro puntos y notas del orador, en el formato JSON que exige la aplicación. Es adecuado porque su entrenamiento y su gramática de salida están diseñados exactamente para esa tarea.
- Generación de presentaciones sin conexión en dispositivos móviles: con 535 MB de archivo y unos 1,1 GB de memoria, puede ejecutarse en un teléfono mediante llama.cpp y producir diapositivas aunque no haya red.
- Acortamiento de líneas en editores de texto o herramientas de documentación: el modelo reduce frases largas a versiones breves, útil en plantillas y guiones donde se requiere concisión.
- Traducción de contenido de diapositivas entre inglés, neerlandés, alemán y francés: permite adaptar un mismo material a varios idiomas sin depender de un servicio externo.
- Integración en el navegador como asistente de redacción de diapositivas: el autor indica que el modelo cabe en una pestaña del navegador, por lo que puede usarse en una aplicación web local que no envíe datos a terceros.
- Prototipado de pipelines de generación estructurada con validación por gramática: sirve como componente pequeño para probar salidas JSON forzadas y comprobar la robustez de un esquema antes de escalar a modelos mayores.
- Revisión preliminar de notas para crear guiones de presentación: a partir de un documento breve, el modelo produce puntos clave que un humano revisa antes de mostrar las diapositivas, dado que el propio autor advierte que puede omitir o alterar hechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una evaluación propia en 17 tareas de práctica (95 de 100 puntos) y 5 artículos reales (88 de 100 puntos), pero señala explícitamente que es demasiado pequeña para comparar el modelo con otros.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: aproximadamente 1,1 GB según el autor, con el archivo GGUF Q4_K_M de 535 MB.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con al menos 1,5 GB de memoria libre debería ser suficiente, aunque el autor no da una lista concreta.
- Cabe en GPU de consumo: sí, dados los requisitos de memoria, en GPU como RTX 3060, RTX 4060 o superiores, así como en hardware integrado y teléfonos.
- Opciones de despliegue: llama.cpp es el runtime indicado (formato GGUF); no se mencionan vLLM, Ollama, TGI ni otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Schuif (martrix987) | 752.393.024 | No disponible | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B (no detallado) | No disponible | No disponible en la información proporcionada | Hugging Face |
| Ministral 3 3B Instruct 2512 (generador de datos) | 3B (aproximado, no detallado) | No disponible | Apache-2.0 (según la model card) | No detallado en la información |
| Qwen3 4B Instruct (revisor de datos) | 4B (aproximado, no detallado) | No disponible | No disponible en la información | No detallado en la información |

La comparativa con alternativas de la misma categoría (modelos pequeños especializados en generación de diapositivas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Puede omitir o cambiar hechos del texto de entrada; el autor recomienda leer la salida antes de mostrarla.
- Está diseñado para textos breves, no para conversación, asesoramiento ni preguntas sobre el mundo.
- La evaluación propia es insuficiente (17 tareas de práctica y 5 artículos reales) para compararlo con otros modelos.
- Su rendimiento depende de que la aplicación fuerce el formato JSON mediante gramática y valide la respuesta con reglas fijas; sin ese andamiaje falla más a menudo.
- Los datos de entrenamiento son sintéticos: nombres, empresas, direcciones y números inventados pueden parecer reales, lo que puede introducir sesgos o artefactos no controlados.
- No se detallan sesgos conocidos ni el impacto de la cuantización Q4_K_M en la calidad de la salida.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar los términos del archivo `LICENSE` incluido en el repositorio.
- No hay información sobre la longitud de contexto efectiva, lo que limita saber cuánto texto de entrada puede manejar sin truncamiento.

## Enlaces

- Hugging Face: https://huggingface.co/martrix987/schuif
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revisión `2fc0636471`)
