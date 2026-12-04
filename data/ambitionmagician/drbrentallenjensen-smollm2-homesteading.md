# ambitionmagician/drbrentallenjensen-smollm2-homesteading

## Resumen

drbrentallenjensen-smollm2-homesteading es un ajuste fino de tipo LoRA sobre SmolLM2-1.7B, desarrollado por el Dr. Brent Allen Jensen dentro de su linea de investigacion "Radical Blueprinting Research" y su catalogo "Deep Archives". El modelo esta especializado en conocimiento practico historico de homesteading, agricultura de pequena escala, jardineria y autosuficiencia, destilado a partir de tres libros de dominio publico que suman 202.911 palabras. Su proposito es responder preguntas sobre tecnicas agricolas y de vida rural en el registro linguistico de la literatura agraria de principios del siglo XX.

La relevancia de este modelo es acotada y muy especifica: no compite en capacidades generales, sino que sirve como demostracion de un flujo de trabajo de ajuste fino reproducible sobre hardware de borde. Segun la model card, el entrenamiento completo (300 pasos) se ejecuto en una NVIDIA Jetson Orin Nano de 4 GB de VRAM en 6 horas, partiendo de una base cuantizada en NF4. El modelo se distribuye en formato GGUF y esta pensado para su uso con Ollama.

Se trata de un modelo de 1.700 millones de parametros con una ventana de contexto heredada de SmolLM2 (no declarada en la informacion disponible) y entrenado exclusivamente en ingles. Su valor reside en la curacion del corpus y en el protocolo de evaluacion con preguntas selladas, no en un rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (el modelo se publica en este formato); el entrenamiento uso NF4 de 4 bits sobre la base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); adaptador LoRA en fp32 durante el entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de HuggingFaceTB, y se ajusta mediante LoRA sobre las proyecciones q/v con rango 8 y alpha 16, con adaptador en fp32. La base de entrenamiento fue `unsloth/SmolLM2-1.7B-bnb-4bit` en cuantizacion NF4. La receta consistio en 300 pasos con batch efectivo de 8, learning rate 1.5e-4 con decaimiento coseno hasta 1.5e-5 y 20 pasos de warmup, sobre 1.267 filas de entrenamiento (1.139 pares pregunta/respuesta y 128 pasajes en bruto) generadas a partir de los tres libros fuente.

El corpus de entrenamiento son tres obras de dominio publico de Project Gutenberg: *Three Acres and Liberty* de Bolton Hall (81.216 palabras, #4509), *The First Book of Farming* de Charles L. Goodrich (63.346 palabras, #16900) y *Home Vegetable Gardening* de F. F. Rockwell (58.349 palabras, #7123). El protocolo de evaluacion reservo el ultimo 15% de cada libro antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuvo presente en los datos. El formato de entrenamiento es de completado plano, con el prompt `Instruction: {pregunta}` seguido de `Response:`, no un formato de chat conversacional. El entrenamiento se ejecuto integramente en una Jetson Orin Nano de 4 GB.

## Capacidades

- Generacion de texto especializada en agricultura historica: construccion de suelo, estiercoles y abonos, seleccion de semillas, practicas de plantacion, diseno de huertos y cuidado de arboles frutales y ganado menor.
- Conservacion de alimentos y tecnicas de despensa domestica segun la tradicion de la epoca.
- Recuperacion de nomenclatura historica y terminologia agraria de principios del siglo XX.
- Respuestas en el registro linguistico directo y llano de las obras fuente.
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso declaradas.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Consulta de referencia sobre tecnicas de agricultura historica: el modelo responde preguntas sobre practicas de cultivo descritas en los tres libros, util para investigadores que estudian la evolucion de las tecnicas agrarias y necesitan localizar y reformular pasajes concretos.
- Generacion de material divulgativo sobre homesteading: permite redactar fichas o resumenes en el estilo de la literatura agraria clasica, aprovechando que el ajuste preserva el registro de las fuentes.
- Asistente educativo para huertos escolares o comunitarios: responde dudas sobre preparacion de suelo, siembra y cuidado del huerto con el vocabulario de los manuales originales, adecuado para contextos donde se quiere ensenar la tradicion historica.
- Prototipado de especialistas de dominio en hardware de borde: sirve como caso de referencia reproducible para equipos que quieran ajustar un modelo de 1,7B en una GPU de 4 GB y desplegarlo con Ollama.
- Demostracion de evaluacion con preguntas selladas: el modelo documenta un protocolo de retencion del 15% de cada fuente y una comparacion entre cuatro bases, util como plantilla metodologica para proyectos de ajuste fino de bajo presupuesto.
- Base para experimentos de destilacion de corpus pequenos: con 1.267 filas de entrenamiento y 300 pasos, es un punto de partida barato para probar recetas de LoRA sobre corpus de dominio publico.
- Consulta de terminologia agricola historica: ayuda a identificar nombres de aperos, remedios y variedades citados en la literatura de la epoca, con la advertencia de que las practicas quimicas descritas no deben aplicarse.

## Benchmarks y rendimiento

La model card reporta resultados sobre un examen sellado de 50 preguntas con el ultimo 15% de cada libro reservado. La metrica es F1.

| Modelo / checkpoint | F1 base | F1 ajustado |
|---|---|---|
| SmolLM2-1.7B (este modelo, step 225) | 0.190 | 0.273 |
| Qwen3-1.7B (edicion homesteading) | 0.181 | 0.256 |
| Phi-2 (misma prueba) | 0.205 | 0.241 |
| LFM2-1.2B (en la nube) | 0.164 | 0.217 |

Desglose por libro del modelo publicado:

| Libro | F1 base | F1 ajustado |
|---|---|---|
| Goodrich — *The First Book of Farming* | 0.176 | 0.300 |
| Hall — *Three Acres and Liberty* | 0.210 | 0.279 |
| Rockwell — *Home Vegetable Gardening* | 0.175 | 0.240 |

Checkpoints evaluados: step 225 → 0.273 (publicado), step 250 → 0.262, step 275 → 0.263, step 300 → 0.273. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB en cuantizacion Q4_K_M para un modelo de 1,7B; aproximadamente 2-2,5 GB en Q8; el entrenamiento se realizo en 4 GB con base NF4.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para inferencia; el propio entrenamiento se completo en una Jetson Orin Nano de 4 GB. Para despliegue de mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, e incluso modulos de borde).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-smollm2-homesteading`), llama.cpp por el formato GGUF; vLLM y TGI requeririan conversion a otro formato no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en examen sellado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-smollm2-homesteading (este) | 1,7B | No disponible | 0.273 | Apache 2.0 | Hugging Face, GGUF |
| drbrentallenjensen-homesteading (edicion Qwen3) | 1,7B | No disponible | 0.256 | No disponible | Hugging Face |
| Edicion Phi-2 del mismo corpus | 2,7B aprox. | No disponible | 0.241 | No disponible | No disponible |
| Edicion LFM2-1.2B (en la nube) | 1,2B | No disponible | 0.217 | No disponible | No disponible |

La comparacion se limita a las variantes del mismo corpus evaluadas en el mismo examen sellado, segun la model card. No se dispone de comparaciones con modelos generalistas en benchmarks estandar.

## Limitaciones y advertencias

- El modelo solo responde en ingles y esta entrenado sobre un corpus de 202.911 palabras de tres libros; su cobertura tematica es estrecha y no debe esperarse conocimiento fuera de ese dominio.
- Riesgo alto de alucinacion fuera del dominio: al ser un ajuste de 300 pasos sobre 1.267 filas, el modelo puede generar respuestas plausibles pero no respaldadas por las fuentes.
- Advertencia de seguridad explicita del autor: los libros incluyen remedios y pesticidas de la epoca (emulsion de keroseno, arseniato de plomo, verde de Paris y similares) que son peligrosos y estan prohibidos en la actualidad. Cualquier mencion de estas practicas es registro historico, nunca consejo vigente.
- El formato de prompt es de completado plano (`Instruction: ...` / `Response:`); usarlo como modelo de chat puede degradar la calidad de las respuestas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede reproducir practicas agricolas obsoletas o peligrosas; se recomienda revision humana antes de cualquier uso publico.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- No se documentan sesgos especificos mas alla de los inherentes a la literatura agraria anglosajona de principios del siglo XX, que refleja las condiciones y prejuicios de su epoca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-smollm2-homesteading
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- *Three Acres and Liberty*, Bolton Hall (Project Gutenberg #4509): https://www.gutenberg.org/ebooks/4509
- *The First Book of Farming*, Charles L. Goodrich (Project Gutenberg #16900): https://www.gutenberg.org/ebooks/16900
- *Home Vegetable Gardening*, F. F. Rockwell (Project Gutenberg #7123): https://www.gutenberg.org/ebooks/7123
- Edicion Qwen del mismo corpus: https://huggingface.co/ambitionmagician/drbrentallenjensen-homesteading
