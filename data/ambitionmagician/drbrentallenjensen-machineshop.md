# ambitionmagician/drbrentallenjensen-machineshop

## Resumen

drbrentallenjensen-machineshop es un ajuste fino (LoRA) del modelo Qwen2.5-1.5B-Instruct orientado a conocimiento histórico de taller mecánico: torno, cepillo, fresado, engranajes, correas, medición y organización de un taller en funcionamiento, tal y como se documentaba entre 1887 y 1911. Lo publica Dr. Brent Allen Jensen (Radical Blueprinting Research) dentro de su línea "Deep Archives / Forgotten Crafts", siendo el número 5 de la colección.

El modelo se entrenó sobre 1.010.103 palabras procedentes de tres libros de dominio público verificados (Rose, *Modern Machine-Shop Practice*, 1887; Brookes, *20th Century Machine Shop Practice*, 1906; Kaup, *Machine Shop Practice*, 1911). El objetivo es responder preguntas técnicas concretas con la terminología y el estilo de la época, con respuestas mucho más breves que las del modelo base (~108 caracteres de media frente a ~653).

Es relevante por su enfoque metodológico: el autor afirma haber validado el ajuste con un examen sellado de 50 preguntas (el 15 % final de cada libro se reservó antes del entrenamiento), donde el modelo pasa de F1 0,165 (base) a 0,340 (ajustado) y gana 42 de 50 comparaciones cara a cara. Se distribuye en formato GGUF, ejecutable directamente con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct), ajuste fino LoRA sobre proyecciones q/v (r=8, alpha=16) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el repo se distribuye en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

Modelo denso basado en Qwen2.5-1.5B-Instruct, ajustado mediante LoRA sobre las proyecciones query y value con rango 8 y alpha 16. El entrenamiento consistió en 364 actualizaciones (updates) sobre 1.010.103 palabras extraídas de tres libros de dominio público: Rose (*Modern Machine-Shop Practice*, 1887), Brookes (*20th Century Machine Shop Practice*, 1906) y Kaup (*Machine Shop Practice*, 1911). La model card indica "trained on Q" sin completar la frase, por lo que no se especifica con precision el dataset de instrucciones o el formato de pares pregunta-respuesta.

La innovacion metodologica destacable es la validacion con examen sellado: antes de iniciar el entrenamiento se reservó el 15 % final de cada libro como conjunto de evaluación (50 preguntas retenidas), de modo que ninguna respuesta del examen estuviera en los datos de entrenamiento. El autor afirma cero fuga de datos verificada y publicación condicionada a superar ese examen frente al modelo base. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas breves y directas.
- Conocimiento tecnico especializado en taller mecanico historico: torno, cepillo, fresadora, engranajes, correas, herramientas de corte, medicion y organizacion de taller.
- Terminologia arcaica y vocabulario tecnico de la epoca (1887-1911): el examen muestra mejora especifica en la categoria de "archaic terms" (0,121 -> 0,209).
- Respuesta a preguntas sobre cantidades (pitch de remaches, relaciones de velocidad), procesos y nombres de piezas y operaciones.
- No consta soporte de tool calling / function calling en la model card.
- No consta soporte de agentes ni razonamiento multi-paso explicito.
- No consta soporte de vision ni audio.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Reconstruccion documental de talleres historicos: generar fichas descriptivas de procesos y piezas segun la practica de 1887-1911 para proyectos de recreacion historica o museos industriales; el modelo reproduce terminologia y contexto de epoca.
- Preguntas y respuestas sobre torno y fresado antiguo: consultas sobre fijacion de platos circulares, seleccion de engranajes, paso de rosca o tensionado de correas con respuestas concisas, adecuadas para audiencias tecnicas.
- Asistente de lectura de literatura tecnica de dominio publico: aclarar pasajes oscuros o terminologia arcaica de libros de taller escaneados, aprovechando la mejora medida en la categoria "archaic terms".
- Generacion de material didactico divulgativo: redactar explicaciones de procesos antiguos para articulos, fichas de catalogo o guiones, con la cautela de revisar contenidos de seguridad.
- Base para ajustes mas especializados en mecanica historica: al ser un GGUF pequeno (1.5B, repo de 1.0 GB) con licencia Apache-2.0, sirve como punto de partida en entornos con recursos limitados.
- Laboratorio de investigacion sobre validacion de ajustes finos: su protocolo de examen sellado y los resultados F1 base vs ajustado lo convierten en un caso reproducible para estudiar fuentes de mejora en fine-tuning especializado.
- Demostraciones locales con Ollama: ejecutable con `ollama run ambitionmagician/drbrentallenjensen-machineshop` en equipos de escritorio sin GPU dedicada o con GPUs modestas, para pruebas de concepto y estudio de dominio.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al examen sellado de 50 preguntas retenidas:

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | drbrentallenjensen-machineshop |
|---|---|---|
| F1 global | 0,165 | 0,340 |
| F1 en cantidades | 0,163 | 0,378 |
| F1 en procesos | 0,193 | 0,370 |
| F1 en nombres | 0,154 | 0,315 |
| F1 en terminos arcaicos | 0,121 | 0,209 |
| Longitud media de respuesta | ~653 caracteres | ~108 caracteres |

Comparacion cara a cara con su modelo base: 42 victorias de 50, con 4 derrotas y 4 empates. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Con 1.543.714.304 parametros, la inferencia en FP16 requiere aproximadamente 3,1 GB de VRAM solo para pesos, mas overhead de contexto; en cuantizacion de 4 bits bajaría a alrededor de 0,9-1,2 GB (estimacion orientativa a partir del tamano; no se publican cuantizaciones concretas).
- Cabe en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090, e incluso GPUs con 4-6 GB en cuantizacion 4 bits.
- Opciones de despliegue: Ollama (comando oficial publicado), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` del repo indica compatibilidad con endpoints alojados.
- Latencia y throughput estimados: no disponibles.
- Para CPU sola: al ser un modelo de 1.5B en GGUF, es viable en CPU; no se ofrece cifra de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-machineshop | 1,54B | No disponible (heredado de Qwen2.5-1.5B) | F1 0,340 en examen propio de dominio (50 preguntas) | Apache-2.0 | GGUF en HF; Ollama |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible en esta ficha | F1 0,165 en el mismo examen; robusto en tareas generales | Apache-2.0 | Hugging Face, Ollama |
| drbrentallenjensen-metalwork (Forgotten Crafts #2) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Repos de la misma coleccion |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Repos de la misma coleccion |

Los modelos de la misma coleccion se citan en la model card pero sin especificaciones tecnicas detalladas. No hay modelos comparables publicados con examen equivalente en dominio de taller mecanico historico.

## Limitaciones y advertencias

- Contenido historico potencialmente peligroso: los libros de 1887-1911 describen maquinaria sin protecciones, correas abiertas, ejes de transmision, ausencia de bloqueo (lockout) y lubricantes, soldaduras y quimicos de epoca. El propio autor advierte que todo lo que replique sobre esas materias es "registro historico, nunca consejo actual".
- Nunca debe usarse como asesoria profesional: metodos, ingredientes y supuestos de epoca pueden incumplir las normas de seguridad actuales.
- Solo ingles: el modelo no esta entrenado ni validado para otros idiomas.
- Riesgo de alucinacion: es un ajuste LoRA sobre un modelo pequeno de 1.5B; los datos de dominio son limitados (1.010.103 palabras en 3 libros) y la model card no reporta tasas de alucinacion. Cualquier dato tecnico critico debe verificarse contra fuentes primarias modernas, como recomienda el propio autor.
- Sesgo de epoca: refleja las practicas, el vocabulario y las perspectivas de los autores britanicos y estadounidenses de 1887-1911.
- Contexto: no se documenta la longitud maxima de contexto soportada tras el ajuste; el uso con conversaciones largas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado es historico y no debe presentarse como consejo tecnico actual fuera de contexto divulgativo.
- Calidad y trazabilidad del extremo pequeño: el examen sellado consta de 50 preguntas del propio autor; no es un benchmark independiente ni replicado.
- Trazabilidad del entrenamiento incompleta: la model card menciona "trained on Q" sin desarrollar, por lo que la composicion exacta del dato de instrucciones no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-machineshop
- Tienda de kits Pro del autor: https://drbrentallenjensen.gumroad.com
- Ollama: `ollama run ambitionmagician/drbrentallenjensen-machineshop`
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repos de la coleccion Forgotten Crafts (citados en la model card): drbrentallenjensen-woodwork (#1), drbrentallenjensen-metalwork (#2), drbrentallenjensen-sewing (#3), drbrentallenjensen-leather (#4), drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite (en el espacio de ambitionmagician)
