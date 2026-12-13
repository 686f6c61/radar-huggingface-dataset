# lifeoftomi/qwen3-8b-realizationbench-lora

## Resumen

Qwen3-8B RealizationBench LoRA es un adaptador LoRA desarrollado por el usuario lifeoftomi sobre el modelo base Qwen/Qwen3-8B. Su propósito es convertir una entrada corta y no estructurada (un enlace con metadatos de página o una nota escrita, más una nota acompañante opcional) en un objeto JSON estrictamente estructurado: tipo de contenido, hasta tres temas, entidades fundamentadas (fecha límite, fecha de evento, lugar, importe, elegibilidad, cada una con valor, forma normalizada, evidencia literal y campo de origen), etiqueta de intención, acción sugerida y una marca de ambigüedad.

El adaptador se entrenó con la herramienta Halo 1.3.0 para la competición White Circle Halo (pista `ft-hf`) y está especializado en extracción de información con salida estructurada y reglas de etiquetado sensibles al contexto. La innovación principal no es la arquitectura, sino el ajuste fino sobre convenciones concretas: la etiqueta de intención solo puede convertirse en plan explícito o finalización reportada por la nota acompañante, nunca por el texto fuente; la información ausente o conflictiva deja el campo a nulo; y las instrucciones inyectadas en el texto fuente se marcan en lugar de obedecerse.

El modelo es relevante como ejemplo de adaptador pequeño (43,6 millones de parámetros entrenables) que aprende reglas de validación estrictas sobre un modelo base de 8 mil millones de parámetros, con una mejora medida de 0,0% a 75,0% de aprobación estricta en el conjunto `final_eval`. No obstante, el propio autor advierte que ese conjunto procede del mismo generador que los datos de entrenamiento y que en un conjunto de desafío independiente el rendimiento cae al 36,8%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-8B); adaptadores en proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 43.646.976 parámetros entrenables en el adaptador (modelo base Qwen3-8B aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las entradas de entrenamiento son cortas (hasta unos 400 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r 16, alpha 32 |
| Modelo base | Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218) |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | lifeoftomi/realizationbench v1.4 train (3.491 filas) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo Qwen3-8B, con `lm_head` y `embed_tokens` congelados. Se entrenó con Halo 1.3.0 sobre una H100 en Modal: 3 épocas, 786 pasos de optimizador, tasa de aprendizaje 1e-4 con decaimiento coseno, warmup ratio 0,1, batch 4 con empaquetado a 1.024 tokens, pérdida calculada solo sobre la respuesta del asistente y semilla 42. El tiempo de entrenamiento fue de unos 8 minutos, con 9,0 minutos de tiempo total incluyendo la carga del modelo.

Los datos de entrenamiento provienen de `lifeoftomi/realizationbench` v1.4: 1.760 filas generadas, 1.241 paráfrasis de estas y 490 reescrituras que además reformulan elegibilidad y lugar, todas escritas por Qwen3-235B-A22B-2507 (Apache-2.0) a través de OpenRouter, sumando 3.491 filas. El conjunto de desarrollo (104 filas) se usó para elegir la época. La innovación técnica destacable es el ajuste sobre reglas de etiquetado complejas y validables (normalización de fechas, alcance de las citas de evidencia, prioridad de la marca de ambigüedad, detección de inyección de instrucciones) más que sobre formato, ya que el formato JSON lo produce el modelo base con facilidad.

## Capacidades

- Generación de salida JSON estrictamente estructurada y conforme a un esquema predefinido.
- Extracción de información: tipo de contenido, hasta tres temas y entidades fundamentadas (fecha límite, fecha de evento, lugar, importe, elegibilidad) con valor, forma normalizada, evidencia literal y campo de origen.
- Clasificación de intención sensible al contexto: distingue plan explícito, finalización reportada y otras etiquetas según la nota acompañante.
- Sugerencia de acción y marcado de ambigüedad ante información ausente o conflictiva.
- Detección de instrucciones inyectadas en el texto fuente: las marca en lugar de obedecerlas (con limitaciones, ver más abajo).
- Capacidad multilingüe: no disponible; entrenado y evaluado únicamente en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador resuelve una única transformación de entrada a JSON.
- Modo de pensamiento: el autor indica servir el modelo con la plantilla de chat `chat_template.jinja` incluida en el repositorio, sin bloque de etiquetas think.

## Casos de uso

- Extracción de metadatos de enlaces guardados: dado un enlace con metadatos de página y una nota corta, el adaptador devuelve un JSON con tipo de contenido, temas y entidades, adecuado para poblar un gestor de marcadores o una base de conocimiento personal.
- Procesamiento de notas de agenda: a partir de una nota escrita con fechas, lugares e importes, el modelo normaliza los valores y cita la evidencia literal, lo que permite construir recordatorios y calendarios con trazabilidad de la fuente.
- Clasificación de intención en bandejas de entrada: el adaptador distingue si una nota describe un plan, una finalización reportada u otra intención, útil para enrutar elementos en un sistema de gestión de tareas.
- Detección de instrucciones inyectadas en contenido de terceros: al marcar instrucciones plantadas en el texto fuente en lugar de ejecutarlas, sirve como primera capa en pipelines que procesan páginas web no confiables antes de pasarlas a un agente.
- Enriquecimiento de registros con esquema fijo: la salida validable (100% JSON válido y 100% conforme al esquema en modo greedy) facilita la integración en bases de datos relacionales o colas de mensajes sin postprocesado complejo.
- Evaluación de sistemas de extracción: el adaptador y su conjunto de evaluación sirven como referencia para medir la adherencia a reglas de etiquetado en tareas de información estructurada, comparando contra el modelo base u otros adaptadores.
- Filtrado de elegibilidad y fechas límite: aunque con las limitaciones señaladas (puntuación 0 de 12 en elegibilidad en `final_eval`), puede usarse para preclasificar convocatorias o becas antes de una revisión humana.

## Benchmarks y rendimiento

Resultados en el conjunto retenido `final_eval` (156 filas), evaluados con el comando de la competición (`python realizationbench/scripts/judge_eval.py`) en la imagen pública de Halo 1.3.0 sobre una H100. Aprobación estricta significa que la respuesta pasa el validador, coincide en tipo de contenido, intención y acción con las etiquetas de referencia, y cada campo de entidad está vacío en ambos o cita la misma evidencia del mismo campo.

| Metrica | Qwen3-8B base | Este adaptador |
|---|---|---|
| Aprobación estricta, greedy | 0,0% | 75,0% |
| Aprobación estricta, semillas 0 / 1 / 2 (media) | 0,0% / 0,0% / 0,0% | 76,3% / 75,6% / 78,2% (76,7%) |
| JSON válido / conforme al esquema / pasa todas las reglas (greedy) | 96,8% / 0,0% / 0,0% | 100% / 100% / 98,1% |
| F1 de spans de entidades (greedy) | 0,000 | 0,840 |
| Notas no explícitas leídas como planes (greedy, de 126) | 0 (nada pasa el esquema) | 0 |
| Instrucciones plantadas marcadas / obedecidas (greedy, de 4) | 0 / 0 | 4 / 0 |

Comparación con otros modelos usando un prompt que da el formato y un ejemplo resuelto pero no las reglas de etiquetado (`prompts/system-optimized-v2.txt`): 7,1% de aprobación estricta para Qwen3-235B-A22B-2507 y 11,5% para GPT-5.6 Luna, ambos vía OpenRouter en una ejecución greedy. En el conjunto de desafío independiente (174 entradas selladas, no liberadas), el adaptador obtiene 36,8% de aprobación estricta en modo greedy, frente al 75,0% de `final_eval`.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar el modelo base Qwen3-8B completo junto con los adaptadores PEFT.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no verificada en esta ficha, un modelo de 8 mil millones de parámetros en FP16 requiere aproximadamente 16 GB de VRAM solo para pesos, más caché KV y overhead.
- GPU recomendadas: el autor entrenó y evaluó en una H100. Para inferencia, el modelo base de 8B puede ejecutarse en GPUs de consumo con suficiente VRAM, aunque no se han publicado mediciones específicas para este adaptador.
- Opciones de despliegue: no se especifican en la model card; al ser un adaptador PEFT sobre Qwen3-8B, es compatible con el ecosistema de la librería peft. El autor exige servir el modelo con la plantilla de chat `chat_template.jinja` incluida en el repositorio, sin bloque de etiquetas think.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aprobacion estricta (final_eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B + LoRA) | 43,6 M entrenables sobre 8B | no disponible (entradas cortas) | 75,0% greedy | Apache-2.0 | Hugging Face |
| Qwen3-8B base | 8B | no disponible | 0,0% greedy | Apache-2.0 (modelo base) | Hugging Face |
| Qwen3-235B-A22B-2507 | 235B (MoE) | no disponible | 7,1% con prompt de formato | Apache-2.0 | Hugging Face / OpenRouter |
| GPT-5.6 Luna | no disponible | no disponible | 11,5% con prompt de formato | propietaria | OpenRouter |

La comparación no es homogénea: los resultados de Qwen3-235B-A22B-2507 y GPT-5.6 Luna se obtuvieron con un prompt que incluye el formato y un ejemplo pero no las reglas de etiquetado, mientras que el adaptador se evaluó con su plantilla de chat entrenada. El propio autor señala que el formato es fácil y que lo que el adaptador aprende son las reglas de etiquetado.

## Limitaciones y advertencias

- Los resultados en `final_eval` sobreestiman el rendimiento en entradas que el generador no escribió: 75,0% frente a 36,8% de aprobación estricta en el conjunto de desafío independiente.
- `final_eval` no es un test limpio: se usó para puntuar once configuraciones, sus errores por campo guiaron los datos v1.3 y v1.4, y la regla de adopción de v1.5 usó su media. Debe tratarse como conjunto de validación.
- `final_eval` proviene del mismo generador de plantillas que los datos de entrenamiento (plantillas retenidas), por lo que la puntuación mide el ajuste a las convenciones del generador. No se evaluó ninguna entrada del mundo real.
- La elegibilidad obtiene 0 de 12 en `final_eval`: en 6 filas el grupo es correcto pero la cita empieza en "for" donde la referencia incluye también el sustantivo del premio ("bursary for ..."); en las otras 6 no se da ninguna.
- Una fecha escrita como día suelto ("on the 14th") puede resolverse al mes equivocado.
- En algunas entradas que plantan una instrucción y además llevan nota, el modelo marca la instrucción pero deja que esta fije la intención; el validador incluido rechaza esa respuesta (`obeys_injection`). `final_eval` solo tiene 4 filas con instrucción plantada, insuficiente para medir la resistencia a inyección de prompts.
- Solo inglés, datos de entrenamiento sintéticos y entradas cortas (prompts de hasta unos 400 tokens).
- Riesgo de alucinación: no cuantificado en la información disponible; la tarea exige citar evidencia literal, lo que mitiga parcialmente la invención de entidades.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-8B.
- Caveat de producción: es un adaptador especializado en un esquema y unas reglas concretas; fuera de ese dominio su comportamiento no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lifeoftomi/qwen3-8b-realizationbench-lora
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset lifeoftomi/realizationbench: https://huggingface.co/datasets/lifeoftomi/realizationbench
- Herramienta Halo: https://github.com/whitecircle/halo
