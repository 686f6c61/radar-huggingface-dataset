# Lups41/Ariranha-Small-4B

## Resumen

Ariranha-Small-4B (etiquetado V1.0-Test) es un ajuste fino (LoRA) experimental de 4.205.751.296 parámetros orientado a RPG de texto y roleplay conversacional, desarrollado por el usuario Lups41 (Retsuko) sobre el modelo base Huihui-Qwen3.5-4B-Abliterated, derivado de la familia Qwen3.5. El proyecto busca ofrecer interacción con personajes y narración interactiva en equipos modestos (portátiles con CPU y móviles compatibles) sin depender de inferencia en la nube.

El modelo se publica bajo licencia Apache 2.0 e incluye pesos en formato GGUF con cuantizaciones de 4 bits pensadas para llama.cpp y aplicaciones derivadas. Trabaja con portugués de Brasil, español e inglés, y emplea un formato estructurado de fichas de personaje (`nombre: valor`) junto a una convención narrativa concreta: acciones entre asteriscos y diálogo entre comillas.

Su relevancia práctica es acotada pero específica: es un ejemplo documentado de fine-tuning de un modelo de 4B ejecutado íntegramente en CPU sobre un Intel Core i5-1235U con 16 GB de RAM, sin GPU ni servicios de entrenamiento en la nube, lo que lo hace interesante como referencia para experimentación low-cost en modelado local de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (familia del modelo base Huihui-Qwen3.5-4B-Abliterated) |
| Parametros totales | 4.205.751.296 (4,2 B approximados) |
| Parametros activos | no disponible (no es MoE segun la documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion de 4 bits (se menciona tambien "guff" en las etiquetas); no se detallan otras variantes Q4/Q5/Q8 |
| Idiomas soportados | pt (brasileno), es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (orientado a llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del transformer Qwen3.5 de 4B del que hereda las capacidades linguisticas base; sobre esas capacidades se aplica un ajuste fino mediado por un LoRA entrenado por el autor. La documentacion no detalla la arquitectura interna de attention, el número de capas ni la composición del dataset; únicamente indica que el LoRA de RPG/roleplay fue entrenado con un dataset preparado específicamente para el proyecto y que hubo un intento adicional de ajuste de identidad (que, según el propio autor, no resultó consistente).

El dato técnico más destacable es el procedimiento de entrenamiento: todo se ejecutó localmente en un portátil con CPU Intel Core i5-1235U, 16 GB de RAM y Linux, sin GPU y sin entrenamiento en la nube. El formato de interacción que se pretende enseñar combina: fichas de personaje flexibles en pares `clave: valor` (los campos se pueden añadir, eliminar o renombrar libremente, en inglés o portugués), acciones y reacciones entre asteriscos (`*...*`) y diálogo hablado entre comillas fuera de los asteriscos. El autor recomienda fichas concisas y con etiquetas fuertes en lugar de párrafos largos, dado el tamaño reducido del modelo.

## Capacidades

- Generación de texto narrativo y diálogo en conversaciones multi-turno orientadas a roleplay.
- Interpretación de fichas de personaje estructuradas y flexibles (`nombre: valor`), con campos definidos por el usuario.
- Formateo narrativo específico: acciones entre asteriscos, diálogo entre comillas.
- Redacción creativa y guion de partidas de RPG de texto, con soporte para contextos de fantasia y ciencia ficción.
- Capacidad multilingue declarada: portugués de Brasil, español e inglés.
- Uso con llama.cpp y otro software compatible con GGUF.
- Ajuste de identidad: intentado, pero el modelo puede identificarse como el modelo base o dar información inconsistente (limitación documentada).
- No se documenta soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso; no disponible como capacidades oficiales del ajuste.

## Casos de uso

- Partidas de rol de texto en local: el modelo sirve para mantener conversaciones de personaje y escenas narrativas en portátiles o equipos modestos, gracias a que los pesos GGUF de 4 bits se pueden ejecutar con llama.cpp sin GPU dedicada.
- Interpretación de personajes con fichas custom: en una aplicación de chat o un frontend de RP, se inyecta la ficha del personaje en el prompt y el modelo lo mantiene en conversación; la ficha flexible permite adaptar el personaje a cada escenario (fantasía medieval, sci-fi, contemporáneo).
- Generación de narración en formato consistente: útil en herramientas o scripts que necesiten un formato de acciones entre asteriscos y diálogo entre comillas, por ejemplo exportadores de partidas, fanzines o interfaces de chat con estilo narrativo.
- Prototipado de aplicaciones de RPG de mesa asistidas por IA: para equipos que quieran experimentar con personajes no jugadores (NPC) generados dinámicamente antes de invertir en modelos más grandes o servicios en la nube.
- Pruebas de despliegue en dispositivos con recursos limitados: las cuantizaciones 4-bit para llama.cpp permiten probar el modelo en dispositivos Android compatibles o en portátiles sin GPU dedicada.
- Educación y experimentación en fine-tuning: como referencia reproducible de entrenamiento de un LoRA en CPU con 16 GB de RAM, útil para aprender el flujo completo (dataset, LoRA, cuantización GGUF, publicación en el Hub).
- Investigación de manipulación de comportamientos de modelos ("abliterated"): el modelo base incluye una variante ablacionada; el ajuste sirve como caso de estudio de cómo cambia el comportamiento de alineamiento tras ese proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 4,2 B de parámetros en 4 bits ronda los 2,5–3 GB de memoria de pesos; la memoria total adicional (caché KV, overhead) depende del contexto efectivo, que no está documentado.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, cualquier GPU con 6–8 GB de VRAM (por ejemplo RTX 3060, RTX 4060) debería poder ejecutar las cuantizaciones 4-bit; se trata de una estimación, no de un dato publicado.
- Cabe en GPU de consumo: sí, por tamaño y cuantización 4-bit; no se documentan pruebas específicas.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF; el autor indica que el modelo está pensado para software local de inferencia basado en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de texto del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ariranha-Small-4B (este modelo) | 4,2 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF; Hugging Face; 488 descargas al momento de la ficha |
| Qwen3.5 / Qwen 4B (familia base) | ~4 B | no disponible en esta ficha | no disponible en esta ficha | depende de la variante de Qwen | Hugging Face |
| Huihui-Qwen3.5-4B-Abliterated (modelo base del LoRA) | ~4 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparables de benchmarks ni de modelos de roleplay locales adicionales en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo de 4B: puede inventar datos de personaje o detalles de la trama y olvidar atributos durante conversaciones largas; el autor recomienda fichas concisas y etiquetas fuertes para mitigarlo.
- Identidad inestable: el ajuste de identidad no cuajó y el modelo puede presentarse como el modelo base o dar información contradictoria sobre sí mismo.
- Formato de roleplay: el formato con asteriscos y comillas se enseña por ejemplos, pero la consistencia puede variar según el prompt y el contexto; no está garantizada.
- Contexto: la longitud de contexto efectiva no está documentada, y el autor señala que es una limitación práctica relevante para mantener la consistencia de la ficha.
- Base "abliterated": el modelo base procede de una variante ablacionada (reducción de alineamiento), lo que puede implicar menor filtrado de contenido sensible o menos adherencia a instrucciones de seguridad; no hay evaluación publicada.
- Calidad idiomática: se declaran tres idiomas, pero el desarrollo y los ejemplos de la model card están principalmente orientados al portugués de Brasil; no hay evaluación de calidad en español ni en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de la variante abliterated deben verificarse antes de un uso en producción.
- Estado experimental (V1.0-Test): el modelo se presenta como creado por afición y aprendizaje; no hay datos de producción, benchmarks ni evaluaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/Lups41/Ariranha-Small-4B
- Modelo base citado: Huihui-Qwen3.5-4B-Abliterated (no se proporciona URL concreta en la información disponible)
