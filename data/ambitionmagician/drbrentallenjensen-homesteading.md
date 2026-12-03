# ambitionmagician/drbrentallenjensen-homesteading

## Resumen

drbrentallenjensen-homesteading es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen3-1.7B, publicado por el autor ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a Dr. Brent Allen Jensen. El modelo esta especializado en conocimiento practico de homesteading historico: agricultura de pequena escala, jardineria, ganaderia menor, conservacion de alimentos y gestion de la granja, todo extraido de tres libros de dominio publico estadounidenses de finales del siglo XIX y principios del XX.

El modelo resuelve un problema concreto: recuperar y poner a disposicion en formato conversacional el conocimiento practico de la tradicion agricola historica, en el lenguaje y los terminos de la epoca. Se distribuye unicamente en formato GGUF y con licencia Apache 2.0, lo que lo hace directamente desplegable en herramientas como Ollama incluso en hardware de gama baja.

La relevancia actual es doble: por un lado, demuestra un flujo de trabajo de ajuste fino reproducible en hardware de borde (se entreno integramente en una NVIDIA Jetson Orin Nano de 4 GB); por otro, aplica una metodologia de evaluacion con preguntas selladas (el 15% final de cada libro se reservo antes del entrenamiento) que permite verificar la mejora real sobre el modelo base. Con 1.720.574.976 parametros y una ventana de contexto heredada de Qwen3-1.7B, es un especialista de nicho, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF (repo de 1,1 GB; cuantizaciones especificas no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de 1.720 millones de parametros. El ajuste fino se realizo con LoRA sobre las proyecciones q/v, con rango 8, alpha 16 y adaptador en fp32, partiendo de la version cuantizada en NF4 de Unsloth (`unsloth/Qwen3-1.7B-bnb-4bit`). La receta consistio en 300 pasos con batch efectivo de 8, learning rate 1.5e-4 con decaimiento coseno hasta 1.5e-5 y 20 pasos de warmup, sobre 1.267 filas de entrenamiento (1.139 pares pregunta/respuesta y 128 pasajes en crudo) generadas a partir de los tres libros fuente.

El corpus de entrenamiento son tres obras de dominio publico: *Three Acres and Liberty* de Bolton Hall (81.216 palabras), *The First Book of Farming* de Charles L. Goodrich (63.346 palabras) y *Home Vegetable Gardening* de F. F. Rockwell (58.349 palabras), sumando 202.911 palabras. El formato de entrenamiento es de completacion plana, no de chat: la entrada se estructura como `Instruction: {pregunta}` seguido de `Response:`. Todo el entrenamiento se ejecuto en una NVIDIA Jetson Orin Nano de 4 GB, lo que constituye la innovacion tecnica mas destacable del proyecto: un pipeline completo de ajuste fino y evaluacion en un modulo de borde.

## Capacidades

- Generacion de texto especializada en conocimiento historico de homesteading: construccion de suelo, estiercol y abonos, seleccion de semillas, practicas de plantacion, diseno de huerto, cuidado de arboles frutales y ganado menor.
- Conservacion de alimentos y terminos y practicas agricolas de la epoca.
- Respuesta a preguntas en formato de completacion con la plantilla `Instruction:` / `Response:`.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.
- Hereda del modelo base la capacidad general de generacion de texto en ingles, aunque el ajuste la sesga hacia el dominio agricola historico.

## Casos de uso

- Consulta de referencia agricola historica: un investigador o divulgador puede preguntar al modelo por practicas concretas de cultivo descritas en los tres libros y obtener respuestas en el registro y la terminologia originales, util para reconstruir tecnicas de agricultura de principios del siglo XX.
- Asistente educativo para horticultura de subsistencia: el modelo responde sobre preparacion de suelo, diseno de huerto y rotacion de cultivos siguiendo la tradicion de Goodrich y Rockwell, adecuado para talleres o materiales didacticos sobre agricultura historica.
- Generacion de contenido para blogs o podcasts de historia agraria: permite redactar pasajes que reproducen el estilo y el vocabulario de la literatura de granja de la epoca, a partir de la plantilla de completacion.
- Prototipado en hardware de borde: al ser un GGUF de 1,1 GB entrenado y desplegable en 4 GB, sirve como banco de pruebas para pipelines de inferencia local en dispositivos con recursos limitados (Jetson, Raspberry Pi con suficiente RAM, mini-PC).
- Base para nuevos ajustes de dominio: su receta LoRA documentada paso a paso (rango, alpha, learning rate, numero de pasos, composicion del dataset) sirve de plantilla reproducible para especializar Qwen3-1.7B en otros corpus de dominio publico.
- Analisis de fuentes primarias: el modelo puede ayudar a localizar y parafrasear pasajes sobre un tema concreto dentro de las tres obras, como apoyo a la lectura y catalogacion de textos de dominio publico de Project Gutenberg.
- Demostracion de evaluacion con preguntas selladas: util como caso de estudio metodologico para equipos que quieran replicar un protocolo de evaluacion sin fuga de datos (reserva del 15% final de cada fuente antes del entrenamiento).

## Benchmarks y rendimiento

Los unicos datos publicados son los de un examen sellado de 50 preguntas reservadas, con F1 como metrica:

| Fuente | F1 base | F1 ajustado |
|---|---|---|
| Goodrich — *The First Book of Farming* | 0.197 | 0.264 |
| Hall — *Three Acres and Liberty* | 0.183 | 0.277 |
| Rockwell — *Home Vegetable Gardening* | 0.162 | 0.220 |
| Global | 0.181 | 0.256 |

Evolucion por checkpoint en el mismo examen: paso 200 → 0.239; paso 225 → 0.256 (version publicada); paso 275 → 0.248; paso 300 → 0.242. En una comparacion directa con otra rama del mismo experimento (LFM2-1.2B entrenado en la nube, base 0.164 → ajustado 0.217), este modelo obtiene una mejora absoluta mayor (+0.075 frente a +0.053). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs consumer con 4 GB o mas, dependiendo de la cuantizacion concreta y de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU. En el extremo inferior, se entreno en una NVIDIA Jetson Orin Nano de 4 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: Ollama (comando documentado: `ollama run ambitionmagician/drbrentallenjensen-homesteading`), llama.cpp y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-homesteading | 1,72 B | No disponible | Homesteading historico (ingles) | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1,72 B | No disponible en la informacion | Proposito general multilingue | Apache 2.0 | Safetensors, GGUF |
| LFM2-1.2B (rama alternativa del mismo experimento) | 1,2 B | No disponible | Homesteading historico (ingles) | No disponible | No disponible |

La comparacion con el modelo base es la mas directa: el ajuste mejora el F1 del examen sellado de 0.181 a 0.256, a costa de sesgar el modelo hacia el dominio agricola historico y el ingles. Frente a la rama LFM2-1.2B del mismo experimento, este modelo obtiene mejor puntuacion absoluta (0.256 frente a 0.217) y mayor ganancia sobre su base. No se dispone de datos para comparar con otros especialistas de dominio publico de tamano similar.

## Limitaciones y advertencias

- El modelo solo responde en ingles y esta entrenado exclusivamente sobre literatura agraria estadounidense de finales del siglo XIX y principios del XX; su conocimiento fuera de ese dominio es limitado y poco fiable.
- Riesgo de alucinacion: como todo modelo de 1,7 B ajustado con LoRA sobre un corpus pequeno, puede generar respuestas plausibles pero no respaldadas por las fuentes, especialmente ante preguntas fuera del alcance de los tres libros.
- Advertencia de seguridad explicita del autor: las obras fuente incluyen remedios y plaguicidas de la epoca (emulsion de keroseno, arseniato de plomo, verde de Paris y similares) que hoy son peligrosos o estan prohibidos. El modelo los reproduce como registro historico, nunca como consejo vigente; no deben aplicarse.
- El formato de interaccion es de completacion plana (`Instruction:` / `Response:`), no de chat; usarlo con plantillas conversacionales puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede reproducir material historico con implicaciones de seguridad si se usa sin supervision.
- El examen de evaluacion es propio y de solo 50 preguntas, con F1 global de 0.256; no es comparable con benchmarks estandar y no garantiza calidad en produccion.
- No se documentan sesgos especificos, pero al derivar de textos de una epoca y region concretas, puede reflejar perspectivas y terminologia desactualizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-homesteading
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Base de entrenamiento cuantizada: https://huggingface.co/unsloth/Qwen3-1.7B-bnb-4bit
- *Three Acres and Liberty* (Project Gutenberg #4509): https://www.gutenberg.org/ebooks/4509
- *The First Book of Farming* (Project Gutenberg #16900): https://www.gutenberg.org/ebooks/16900
- *Home Vegetable Gardening* (Project Gutenberg #7123): https://www.gutenberg.org/ebooks/7123
