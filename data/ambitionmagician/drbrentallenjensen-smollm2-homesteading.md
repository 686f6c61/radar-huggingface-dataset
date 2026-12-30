# ambitionmagician/drbrentallenjensen-smollm2-homesteading

## Resumen

`drbrentallenjensen-smollm2-homesteading` es un ajuste fino (LoRA) del modelo base SmolLM2-1.7B de Hugging Face, distribuido en formato GGUF por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) como parte de su linea "Deep Archives". El modelo esta especializado en conocimiento historico de agricultura, ganaderia y autosuficiencia extractado de tres libros de dominio publico con un total de 202.911 palabras: *Three Acres and Liberty* de Bolton Hall, *The First Book of Farming* de Charles L. Goodrich y *Home Vegetable Gardening* de F. F. Rockwell.

Con 1.711.376.384 parametros, el modelo responde preguntas sobre construccion de suelos, estiercol, seleccion de semillas, diseno de huertos, cuidado de arboles frutales y ganado menor, y conservacion de alimentos, empleando la terminologia y el estilo de la literatura agraria de epoca. Es relevante porque demuestra un flujo completo de especializacion de bajo coste (entrenado en una NVIDIA Jetson Orin Nano de 4 GB en 6 horas) con evaluacion anti-fuga sobre un examen retenido del 15% de cada fuente.

El resultado del ajuste es modesto pero verificable: la F1 en el examen sellado de 50 preguntas sube de 0,190 en el modelo base a 0,273 en el checkpoint publicado (paso 225), una mejora de +0,084 que lo convierte, segun el autor, en la mejor puntuacion registrada en su examen de homesteading frente a variantes basadas en Qwen3-1.7B, Phi-2 y LFM2-1.2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); ajuste LoRA sobre proyecciones q/v |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el peso de repo es de 1,1 GB; nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Biblioteca | gguf |
| Pipeline | text-generation |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 297 / 0 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B en su variante cuantizada NF4 (`unsloth/SmolLM2-1.7B-bnb-4bit`) y aplica un ajuste LoRA sobre las proyecciones q y v con rango 8, alpha 16 y adaptador en fp32. La receta consistio en 300 pasos con batch efectivo 8, learning rate 1,5e-4 con decaimiento coseno hasta 1,5e-5 y 20 pasos de warmup, sobre 1.267 filas de entrenamiento (1.139 pares pregunta/respuesta y 128 pasajes en bruto) generadas a partir de los tres libros de dominio publico citados. Todo el entrenamiento se ejecuto en una NVIDIA Jetson Orin Nano de 4 GB durante 6 horas (300 de 300 pasos).

El formato de prompt entrenado es de completado simple, no de chat: `Instruction: {pregunta}` seguido de `Response:`. El autor verifico ausencia de fuga reteniendo el ultimo 15% de cada libro antes de empezar el entrenamiento y fijando de antemano un umbral de aprobacion de base + 0,05 F1, sin permitir que ningun libro bajara de su score base. Se puntuaron cuatro checkpoints (pasos 225, 250, 275 y 300) en el mismo examen, y se publico el de mejor resultado (paso 225 con 0,2734 frente a 0,2726 del paso 300). No se menciona uso de RLHF, DPO ni datos sinteticos adicionales.

## Capacidades

- Generacion de texto en ingles en formato de instruccion (`Instruction: ... / Response: ...`).
- Respuestas sobre construccion de suelos, estiercoles y fertilizacion historica.
- Seleccion de semillas, practicas de siembra y diseno de huertos.
- Cuidado de arboles frutales, ganado menor y granja de pequena escala.
- Conservacion de alimentos y terminologia agraria de epoca.
- Estilo y vocabulario periodisticos de la literatura agraria del siglo XIX y principios del XX.
- Capacidad multilingue: limitada al ingles.
- Tool calling, function calling, uso de agentes y razonamiento multi-paso: no disponibles en la informacion ni indicados en la model card.
- Vision, audio y modo de pensamiento: no disponibles.

## Casos de uso

- Consulta historica sobre tecnicas agrarias: el modelo puede responder preguntas sobre practicas de la agricultura tradicional (preparacion de suelos, rotaciones, abonos) usando el formato `Instruction: ... / Response: ...`, util para investigadores de historia agraria que quieran interrogar las fuentes en lenguaje natural.
- Museos y exposiciones de historia rural: generar descripciones o respuestas guionizadas sobre utillaje, aperos y metodos de la granja tradicional a partir de las fuentes de dominio publico.
- Base de datos pedagogica para divulgacion: alimentar fichas divulgativas sobre jardineria historica y vida de granja, revisando previamente los datos peligrosos que el modelo pueda reproducir.
- Proyectos educativos de recuperacion cultural: crear cuadernillos o material didactico sobre la tradicion agraria en ingles, con revision humana obligatoria.
- Experimentos de ajuste fino en hardware de borde: servir como caso reproducible de especializacion LoRA en 4 GB de VRAM (Jetson Orin Nano), interesante para quienes investigan pipelines low-cost.
- Prototipos de asistentes tematicos offline via Ollama: el modelo se distribuye como GGUF y el autor publica un comando `ollama run`; puede usarse como nucleo de un asistente local sobre homesteading sin conexion, en ingles y con disclaimer de contenido historico.
- Estudio de evaluacion de modelos de nicho: util para investigar metodologias de examen sellado y anti-leakage en ajustes finos sobre corpus pequenos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a su examen propio sellado de 50 preguntas (no son benchmarks estandar como MMLU, HumanEval o GSM8K). Resultados del checkpoint publicado (paso 225):

| Modelo / variante | F1 base | F1 ajustada | Delta |
|---|---|---|---|
| SmolLM2-1.7B homesteading (esta ficha) | 0,190 | 0,273 | +0,084 |
| Qwen3-1.7B homesteading | 0,181 | 0,256 | +0,075 |
| Phi-2 homesteading | 0,205 | 0,241 | +0,036 (no alcanza el umbral +0,05) |
| LFM2-1.2B homesteading | 0,164 | 0,217 | +0,053 |

Desglose por libro del checkpoint publicado:

| Libro | F1 base | F1 ajustada |
|---|---|---|
| Goodrich — *The First Book of Farming* | 0,176 | 0,300 |
| Hall — *Three Acres and Liberty* | 0,210 | 0,279 |
| Rockwell — *Home Vegetable Gardening* | 0,175 | 0,240 |

Evolucion por checkpoint en el mismo examen: paso 225 = 0,273 (publicado), paso 250 = 0,262, paso 275 = 0,263, paso 300 = 0,273. No se publican resultados en benchmarks estandar de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia (inferencia aproximada, calculada a partir del tamano de repo de 1,1 GB en GGUF): en torno a 1,5-2 GB para cuantizacion 4-5 bits, 2-3 GB en 8 bits y ~3,5 GB en fp16; el nivel exacto de cuantizacion del repositorio no esta indicado.
- GPU recomendadas: por tamano, cualquier GPU de 4 GB o mas puede ejecutarlo; el propio autor lo entreno en una NVIDIA Jetson Orin Nano de 4 GB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, RTX 4060, RTX 3060) con cuantizacion GGUF.
- Despliegue: Ollama directamente (`ollama run ambitionmagician/drbrentallenjensen-smollm2-homesteading`); compatible con endpoints (tag `endpoints_compatible`); tambien desplegable con llama.cpp y, dado que usa formato GGUF, con vLLM o TGI como opciones teoricas no confirmadas para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en examen propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-smollm2-homesteading | 1,7 B | No disponible | 0,273 F1 | Apache-2.0 | Hugging Face (GGUF), Ollama |
| drbrentallenjensen-homesteading (Qwen edition) | ~1,7 B | No disponible | 0,256 F1 | No disponible | Hugging Face |
| Homesteading sobre LFM2-1.2B | 1,2 B | No disponible | 0,217 F1 | No disponible | Linea Deep Archives (cloud) |
| Homesteading sobre Phi-2 | ~2,7 B | No disponible | 0,241 F1 (no pasa umbral) | No disponible | No disponible |

Las comparaciones son validas solo dentro del examen propio del autor (50 preguntas retenidas sobre los tres libros de homesteading); no equivalen a benchmarks publicos de proposito general.

## Limitaciones y advertencias

- Corpus muy pequeno (202.911 palabras de tres libros); el conocimiento queda limitado a esos tres titulos y a su terminologia de epoca.
- Sesgos historicos: los libros predatan las normas modernas, incluidos remedios y pesticidas hoy inseguros como emulsiones de queroseno, arseniato de plomo o verde de Paris. Todo lo que el modelo repita sobre estos temas es registro historico, no consejo vigente.
- Riesgo de alucinacion: el autor declara explicitamente que no es asesoramiento profesional actual y que los datos que se usen como base deben verificarse contra fuentes primarias modernas.
- Formato: el modelo esta entrenado para completado `Instruction: ... / Response: ...`, no para chat conversacional; usarlo como chat puede degradar la calidad.
- Idioma: solo ingles.
- Contexto: no se especifica la longitud de contexto efectiva del modelo publicado.
- Licencia Apache-2.0: uso comercial permitido; la model card invita a extraer y usar sin coste, pero persisten las advertencias de seguridad sobre contenido historico.
- Resultados modestos en terminos absolutos (F1 0,273): el modelo es adecuado para consulta historica y experimentacion, no para tareas de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-smollm2-homesteading
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Fuentes de dominio publico (Proyecto Gutenberg): #4509 (*Three Acres and Liberty*), #16900 (*The First Book of Farming*), #7123 (*Home Vegetable Gardening*)
- Otros modelos de la linea Deep Archives citados: drbrentallenjensen-homesteading, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite, drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing (todos en Hugging Face)
