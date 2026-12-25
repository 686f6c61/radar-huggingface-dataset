# ambitionmagician/drbrentallenjensen-smollm2-homesteading

## Resumen

drbrentallenjensen-smollm2-homesteading es un ajuste fino (fine-tune) de tipo LoRA sobre HuggingFaceTB/SmolLM2-1.7B, publicado por ambitionmagician dentro de la linea "Deep Archives" de Dr. Brent Allen Jensen (Radical Blueprinting Research). El modelo esta especializado en conocimiento historico de homesteading, agricultura de pequena escala y horticultura, y se distribuye unicamente en formato GGUF cuantizado para inferencia local ligera.

El problema que aborda es la recuperacion de practicas agricolas de dominio publico en el lenguaje original de los autores que las escribieron, de modo que el modelo responda con el vocabulario y los procedimientos de la tradicion agricola de finales del siglo XIX y principios del XX. Se entreno sobre 202.911 palabras procedentes de tres libros de dominio publico (Bolton Hall, Charles L. Goodrich y F. F. Rockwell) y se valido con un examen sellado de 50 preguntas con F1 final de 0,273 frente a 0,190 del modelo base.

Su relevancia actual es acotada pero concreta: demuestra que un ajuste fino de 300 pasos es posible en un modulo NVIDIA Jetson Orin Nano de 4 GB (6 horas de entrenamiento) y que un modelo de 1,7 mil millones de parametros puede especializarse en un dominio estrecho manteniendo un formato de prompt de completacion simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B), ajuste fino LoRA sobre proyecciones q/v, rango 8, alpha 16, adaptador fp32 |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes exactas no disponibles; el repositorio ocupa 1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer denso de decodificacion con 1.711.376.384 parametros. El ajuste fue un LoRA sobre las proyecciones de query y value (rango 8, alpha 16, adaptador en fp32) aplicado sobre la version cuantizada en NF4 `unsloth/SmolLM2-1.7B-bnb-4bit`. La receta de entrenamiento consta de 300 pasos, batch efectivo de 8, tasa de aprendizaje 1.5e-4 con decaimiento coseno hasta 1.5e-5 y warmup de 20 pasos, sobre 1.267 filas de entrenamiento (1.139 pares pregunta-respuesta y 128 pasajes en bruto) generadas a partir de los tres libros fuente.

Los datos de entrenamiento provienen de tres textos de dominio publico: *Three Acres and Liberty* de Bolton Hall (81.216 palabras), *The First Book of Farming* de Charles L. Goodrich (63.346 palabras) y *Home Vegetable Gardening* de F. F. Rockwell (58.349 palabras), totalizando 202.911 palabras (Project Gutenberg #4509, #16900 y #7123). Antes del entrenamiento se retuvo el 15% final de cada libro para construir un examen sellado de 50 preguntas, de modo que ninguna respuesta de evaluacion estuvo presente en los datos de entrenamiento. El formato de entrenamiento es de completacion simple con `Instruction: {question}` seguido de `Response:`, no un formato de chat con roles. Teniendo en cuenta las etiquetas de plantilla, el modelo no emplea senales de razonamiento interno. Se entrenó y evaluó en diciembre de 2026 sobre un NVIDIA Jetson Orin Nano de 4 GB en 6,0 horas (300 de 300 pasos).

## Capacidades

- Generacion de texto en ingles sobre temas de homesteading, agricultura de pequena escala y horticultura domestica.
- Respuestas sobre construccion de suelo y abonos, seleccion de semillas, practicas de siembra, diseno del huerto, cuidado de frutales y ganado menor, y conservacion de alimentos.
- Reproduccion de la terminologia y el voz historica de los libros fuente, incluidos nombres de variedades y utillaje de epoca.
- Formato de completacion de una sola vuelta con plantilla `Instruction: ... / Response: ...`.
- Sin soporte documentado de tool calling, function calling, agentes, multimodalidad, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no disponible: el modelo se entreno y evalua exclusivamente en ingles.

## Casos de uso

- Consulta de referencia agricola historica: el modelo responde preguntas sobre preparacion de suelo, estiercolado y rotacion de cultivos con el vocabulario de los manuales de epoca, util para investigadores que estudian la evolucion de las practicas agrarias.
- Reconstruccion de tecnicas olvidadas: util para proyectos de recreacion historica o museos agricolas que necesitan descripciones fieles de metodos de cultivo, conservacion y utillaje anteriores a la mecanizacion.
- Asistencia en huertos de autoconsumo: dado su tamano de 1,7B y su distribucion GGUF, puede ejecutarse en portatiles y dispositivos de 4-8 GB de RAM para consultas puntuales sin conexion en entornos rurales.
- Base para despliegue en el borde: al haberse entrenado en un Jetson Orin Nano de 4 GB, es un candidato directo para inferencia en dispositivos de bajo consumo con Ollama o llama.cpp en granjas o escuelas rurales.
- Generacion de material divulgativo: el tono verboso y periodista del modelo permite redactar fichas y guiones con terminologiahistorica a partir de los pasajes aprendidos, siempre con revision humana.
- Correccion y continuacion de textos historicos: por su formato de completacion, puede usarse para completar fragmentos o reescribir pasajes en el estilo de los manuales de dominio publico.
- Evaluacion comparativa de metodos de ajuste fino: su examen sellado y sus resultados publicados lo convierten en referencia metodologica para comparar estrategias de especializacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion proceden del examen sellado de 50 preguntas del propio autor (no es un benchmark estandar como MMLU, HellaSwag o TruthfulQA):

| Evaluacion (examen sellado, 50 preguntas) | Base F1 | Fine-tuned F1 |
|---|---|---|
| Global (checkpoint 225, distribuido) | 0,190 | 0,273 |
| Goodrich — *The First Book of Farming* | 0,176 | 0,300 |
| Hall — *Three Acres and Liberty* | 0,210 | 0,279 |
| Rockwell — *Home Vegetable Gardening* | 0,175 | 0,240 |

Checkpoints puntuados en el mismo examen: paso 225 → 0,273 (distribuido), paso 250 → 0,262, paso 275 → 0,263, paso 300 → 0,273. Comparativa del autor con otros brazos entrenados sobre el mismo paquete y el mismo examen: Qwen3-1.7B (base 0,181 → 0,256), Phi-2 (base 0,205 → 0,241) y LFM2-1.2B en la nube (base 0,164 → 0,217).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 1,1 GB, por lo que una cuantizacion de 4 bits ronda los 1-1,5 GB de memoria; variantes de 8 bits quedarian en torno a 2 GB. La cuantizacion exacta no esta disponible.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier NVIDIA moderna (RTX 3060 o superior) es mas que suficiente, y tambien se uso el propio entrenamiento en un NVIDIA Jetson Orin Nano de 4 GB.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas de VRAM, y en placas integradas con 4-8 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-smollm2-homesteading`), llama.cpp y cualquier runtime compatible con GGUF; etiqueta `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles. El unico dato temporal es de entrenamiento (300 pasos en 6,0 horas en Jetson Orin Nano 4 GB). La longitud de contexto no esta documentada, lo que limita estimar el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el examen sellado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-smollm2-homesteading | 1,7B | No disponible | F1 0,273 (base 0,190) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| drbrentallenjensen-homesteading (edicion Qwen3-1.7B) | 1,7B | No disponible | F1 0,256 (base 0,181) | No disponible en la informacion | Distribuido por el mismo autor |
| Arm Phi-2 del mismo paquete | No disponible | No disponible | F1 0,241 (base 0,205) | No disponible en la informacion | Arm de evaluacion del autor |
| Arm LFM2-1.2B del mismo paquete | 1,2B | No disponible | F1 0,217 (base 0,164) | No disponible en la informacion | Arm de evaluacion en la nube |

Los modelos comparables externos de la misma categoria (especialistas en dominio de 1-2B ajustados sobre corpus historicos) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las practicas descritas provienen de libros anteriores a las normas modernas: el propio autor advierte que aparecen productos como emulsion de queroseno, arseniato de plomo o Paris green como practica historica, nunca como consejo actual. No deben aplicarse.
- Riesgo de alucinacion: con 1,7B de parametros y solo 1.267 filas de entrenamiento, la probabilidad de mezclar procedencias o inventar detalles concretos (dosis, proporciones, nombres) es alta; cualquier dato operativo debe verificarse contra fuentes primarias modernas.
- Idioma: exclusivamente ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Formato: es un modelo de completacion con plantilla fija `Instruction: ...` / `Response:`. El uso como modelo conversacional con roles de chat puede degradar la calidad.
- Contexto: la longitud de ventana no esta documentada, lo que impide garantizar el manejo de entradas largas o conversaciones multi-turno.
- Evaluacion limitada: el unico soporte de rendimiento es un examen propio de 50 preguntas con F1 absoluto bajo (0,273), sin resultados en benchmarks publicos estandar.
- Licencia Apache-2.0: permite uso comercial siempre que se conserve el aviso de atribucion; el modelo base SmolLM2-1.7B tambien es Apache-2.0.
- Advertencia de seguridad: no usar el modelo para asesoramiento profesional de agricultura, alimentacion ni sanidad animal sin revision humana y contraste con normativa vigente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-smollm2-homesteading
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Base del ajuste (cuantizada): https://huggingface.co/unsloth/SmolLM2-1.7B-bnb-4bit
- Fuente 1: *Three Acres and Liberty*, Bolton Hall — Project Gutenberg #4509 (https://www.gutenberg.org/ebooks/4509)
- Fuente 2: *The First Book of Farming*, Charles L. Goodrich — Project Gutenberg #16900 (https://www.gutenberg.org/ebooks/16900)
- Fuente 3: *Home Vegetable Gardening*, F. F. Rockwell — Project Gutenberg #7123 (https://www.gutenberg.org/ebooks/7123)
