# ambitionmagician/drbrentallenjensen-homesteading

## Resumen

drbrentallenjensen-homesteading es un ajuste fino de tipo LoRA sobre el modelo base Qwen3-1.7B (1.720.574.976 parametros), publicado por el autor ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" de Brent Allen Jensen. Su objetivo es responder preguntas sobre agricultura historica, huertos, granjas de pequena escala y autosuficiencia a partir de tres libros de dominio publico: *Three Acres and Liberty* de Bolton Hall, *The First Book of Farming* de Charles L. Goodrich y *Home Vegetable Gardening* de F. F. Rockwell (202.911 palabras en total).

El modelo se distribuye en formato GGUF listo para ejecutarse con Ollama, con un tamano de repositorio de 1,1 GB y una licencia Apache-2.0. Su relevancia es acotada pero concreta: demuestra un flujo completo de especializacion de un modelo pequeno de 1,7B entrenado integramente (300 pasos, LoRA r8 sobre proyecciones q/v, base NF4) en una NVIDIA Jetson Orin Nano de 4 GB, con un examen sellado de 50 preguntas que mejora el F1 del modelo base de 0,181 a 0,256.

El uso previsto es la generacion de texto en ingles con un formato de completado especifico (`Instruction:` / `Response:`), no un formato de chat convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA sobre proyecciones q/v |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no indicadas en la informacion disponible) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B en su variante cuantizada a 4 bits NF4 (`unsloth/Qwen3-1.7B-bnb-4bit`) y aplica un ajuste fino LoRA sobre las proyecciones q/v con rango 8, alpha 16 y adaptador en fp32. La receta consistio en 300 pasos, batch efectivo de 8, tasa de aprendizaje 1,5e-4 con decaimiento coseno hasta 1,5e-5 y 20 pasos de calentamiento, sobre 1.267 filas de entrenamiento (1.139 pares pregunta-respuesta y 128 pasajes en bruto) generadas a partir de los tres libros de dominio publico citados.

No se indica uso de RLHF ni DPO. La evaluacion empleo un examen sellado de 50 preguntas: el ultimo 15% de cada libro se retuvo antes de empezar el entrenamiento para evitar fuga de datos. Se puntuaron cuatro checkpoints y se selecciono el de paso 225 (F1 0,256). Todo el entrenamiento y la evaluacion se ejecutaron en diciembre de 2026 sobre una NVIDIA Jetson Orin Nano de 4 GB. El formato de entrenamiento es de completado plano (`Instruction: {pregunta}` seguido de `Response:`), no un formato de chat.

## Capacidades

- Generacion de texto en ingles especializada en conocimiento agricola historico: suelos, abonos, seleccion de semillas, diseno de huertos, arboles frutales, ganado menor y conservacion de alimentos.
- Recuperacion de terminologia y practicas de epoca, con el registro linguistico de la literatura agraria de finales del siglo XIX y principios del XX.
- Formato de completado con plantilla `Instruction: ...` / `Response:` (no es un formato de chat).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles; no se indica soporte de otros idiomas.
- No se documenta vision, audio ni modo de pensamiento.

## Casos de uso

- Consulta historica de tecnicas de cultivo: el modelo responde preguntas sobre preparacion del suelo, rotacion de cultivos o drenaje segun la practica descrita en Goodrich y Rockwell, util para investigadores de historia agraria que necesitan reconstruir practicas de epoca con su vocabulario original.
- Recuperacion de vocabulario y terminologia periodica: sirve para localizar nombres de herramientas, variedades de semilla o remedios tal y como aparecian en los manuales, con fines de documentacion y transcripcion de archivos.
- Apoyo en proyectos de huerto educativo con enfoque historico: permite comparar metodos contemporaneos con los descritos en manuales de dominio publico, siempre como material de referencia y no como recomendacion actual.
- Generacion de contenido divulgativo sobre autosuficiencia: el modelo puede redactar pasajes en el estilo de la literatura de granja de epoca, util para blogs o publicaciones que quieran recrear ese registro.
- Base para experimentos de especializacion en edge: al haberse entrenado en una Jetson Orin Nano de 4 GB y distribuirse en GGUF de 1,1 GB, sirve como referencia reproducible para quienes quieran replicar el proceso de ajuste de un modelo de 1,7B en hardware de bajo consumo.
- Evaluacion de tecnicas de filtrado de fuga en exámenes: el metodo de retencion del ultimo 15% de cada fuente y la seleccion de checkpoint por examen sellado son aplicables como plantilla metodologica en proyectos similares de ajuste con corpus pequenos.
- Punto de partida para experimentos de comparacion entre arquitecturas: el autor documenta una comparacion directa contra un ajuste de LFM2-1.2B sobre el mismo examen, lo que permite reutilizar el modelo como una de las ramas de un experimento de evaluacion.

## Benchmarks y rendimiento

El autor publica resultados de un examen sellado de 50 preguntas de retencion (ultimo 15% de cada libro excluido del entrenamiento), medidos con F1:

| Fuente / modelo | F1 base | F1 ajustado |
|---|---|---|
| Global (examen completo) | 0,181 | 0,256 |
| Goodrich — *The First Book of Farming* | 0,197 | 0,264 |
| Hall — *Three Acres and Liberty* | 0,183 | 0,277 |
| Rockwell — *Home Vegetable Gardening* | 0,162 | 0,220 |
| LFM2-1.2B (otra rama, mismo examen) | 0,164 | 0,217 |

Evolucion de checkpoints en el mismo examen: paso 200 → 0,239; paso 225 → 0,256 (publicado); paso 275 → 0,248; paso 300 → 0,242.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 1,1 GB, coherente con un modelo de 1,7B en cuantizacion de 4-5 bits; la VRAM necesaria para inferencia sera del orden de 1,5-2 GB segun la cuantizacion y la longitud de contexto, aunque el autor no publica cifras de VRAM.
- El propio ajuste fino se realizo en una NVIDIA Jetson Orin Nano de 4 GB, lo que indica que el modelo cabe en hardware edge de gama baja.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o cualquier tarjeta con 4 GB o mas de VRAM; no requiere GPU de centro de datos.
- Despliegue: el autor documenta explicitamente Ollama (`ollama run ambitionmagician/drbrentallenjensen-homesteading`). Al estar en formato GGUF, tambien es compatible con llama.cpp y otras herramientas que consuman GGUF (vLLM o TGI con GGUF no se mencionan en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen sellado (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-homesteading | 1,7B | no disponible | 0,256 (base 0,181) | Apache-2.0 | GGUF, Ollama |
| LFM2-1.2B (rama alternativa del mismo estudio) | 1,2B | no disponible | 0,217 (base 0,164) | no disponible | no disponible |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | no disponible | 0,181 en el mismo examen | no disponible | Hugging Face |
| Otros modelos de la linea Deep Archives (`drbrentallenjensen-woodwork`, `-metalwork`, `-sewing`, etc.) | no disponible | no disponible | no disponible (evaluados contra su propia base) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo reproduce practicas y remedios de epoca que hoy no cumplen normas de seguridad: el propio autor cita emulsiones de queroseno, arsenato de plomo y verde de Paris como ejemplos presentes en los libros. El contenido debe tratarse como registro historico y nunca como recomendacion vigente.
- Es un especialista pequeno (base de 1,7B) con F1 de 0,256 en su propio examen; el riesgo de alucinacion en detalles factuales es alto y no debe usarse como fuente sin contrastar.
- Solo esta entrenado en ingles y en el registro de tres libros concretos; fuera de ese dominio (agricultura historica estadounidense) su fiabilidad sera baja.
- El formato de entrada es de completado plano (`Instruction:` / `Response:`), no de chat; usarlo con plantillas conversacionales puede degradar la calidad de las respuestas.
- La licencia es Apache-2.0, permisiva para uso comercial, pero el contenido generado puede incluir afirmaciones historicas falsas o inseguras; el autor no ofrece garantia alguna.
- La informacion disponible no detalla cuantizaciones publicadas ni longitud de contexto soportada, por lo que hay que verificar estos parametros en los archivos del repositorio antes de planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-homesteading
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-1.7B-bnb-4bit
- *Three Acres and Liberty*, Bolton Hall (Project Gutenberg #4509): https://www.gutenberg.org/ebooks/4509
- *The First Book of Farming*, Charles L. Goodrich (Project Gutenberg #16900): https://www.gutenberg.org/ebooks/16900
- *Home Vegetable Gardening*, F. F. Rockwell (Project Gutenberg #7123): https://www.gutenberg.org/ebooks/7123
- Modelos relacionados de la linea Deep Archives: `ambitionmagician/drbrentallenjensen-chocolate`, `ambitionmagician/drbrentallenjensen-candy`, `ambitionmagician/drbrentallenjensen-old-recipes`, `ambitionmagician/drbrentallenjensen-chocolate-granite`, `ambitionmagician/drbrentallenjensen-woodwork`, `ambitionmagician/drbrentallenjensen-metalwork`, `ambitionmagician/drbrentallenjensen-sewing`
