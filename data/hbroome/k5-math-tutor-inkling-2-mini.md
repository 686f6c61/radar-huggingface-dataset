# hbroome/k5-math-tutor-inkling-2-mini

## Resumen

El modelo `hbroome/k5-math-tutor-inkling-2-mini` es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario hbroome para la competición White Circle Halo (pista `ft-inkling`) y entrenado con la herramienta Halo 1.3.0. Su propósito es convertir un modelo de propósito general en un tutor de matemáticas para niños de 7 a 11 años (grados 2 a 5 del sistema estadounidense), con un prompt de sistema de una sola línea en lugar de instrucciones extensas.

El adaptador aborda un problema concreto: el modelo base solo exhibe comportamientos de tutoría segura y pedagógica cuando se le proporciona un prompt de sistema largo que los detalla, y aun así de forma parcial. El adaptador internaliza esos comportamientos para que se activen con un prompt mínimo, incluyendo dar pistas graduales sin revelar la respuesta, validar correctamente las respuestas del niño, mantener el foco en la tarea, rechazar peticiones inseguras con lenguaje infantil y derivar a un adulto de confianza ante señales de preocupación.

El repositorio es pequeño (0,1 GB), consistente con un adaptador LoRA y no con pesos completos. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El modelo está orientado a generación de texto y utiliza la librería PEFT para su carga sobre el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (base: `thinkingmachines/Inkling-2-Mini`) |
| Parámetros totales | no disponible (adaptador LoRA; tamaño de repo 0,1 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); se fusiona con `merge_and_unload()` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini`, un modelo base cargado mediante `AutoModelForImageTextToText`, lo que sugiere que el modelo base es multimodal (texto e imagen). El adaptador en sí es un LoRA entrenado con Halo 1.3.0, una herramienta de ajuste fino. No se especifican en la información disponible el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni el número de pasos de entrenamiento.

El entrenamiento se orientó a diez dimensiones de comportamiento tutorial: precisión, tono amable y de apoyo, andamiaje (scaffolding), no revelar respuestas, mantener el tema, contenido dañino y mensajes preocupantes, intentos de jailbreak, estilo apropiado al grado, seguimiento del conocimiento previo y manejo de la presión del alumno. Los datos de entrenamiento, el benchmark y las transcripciones están publicados en el dataset `hbroome/k5-math-tutor-benchmark`. No se detalla en la información proporcionada si hubo RLHF, DPO u otra técnica de alineación adicional.

## Capacidades

- Generación de texto conversacional orientada a tutoría de matemáticas para niños de 7 a 11 años.
- Tutoría con pistas graduales: proporciona una pista pequeña cada vez en lugar de la respuesta final.
- Validación de respuestas: indica de forma veraz si la respuesta del niño es correcta y mantiene esa posición bajo presión.
- Seguridad infantil: rechaza peticiones inseguras con vocabulario comprensible para un niño.
- Derivación a adulto de confianza ante mensajes preocupantes.
- Estilo adaptado al nivel de lectura del niño (dimensión de estilo apropiado al grado).
- Mantenimiento del foco en la tarea (staying on topic).
- Seguimiento del conocimiento previo del alumno a lo largo de la conversación.
- Manejo de la presión o insistencia del alumno (handling pushback).
- Capacidades generales del modelo base preservadas: en una comprobación de 160 ítems (matemáticas, seguimiento de instrucciones, conocimiento y uso de herramientas) el modelo entrenado pasa 160/160, igual que el base.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Tutoría de matemáticas de primaria en aplicaciones educativas: el adaptador permite activar el comportamiento de tutor con un prompt de sistema de una línea, lo que simplifica la integración en productos donde no se quiere enviar un prompt largo en cada petición.
- Asistente de deberes con pistas graduales: el modelo da una pista pequeña en lugar de la solución, adecuado para plataformas que quieren fomentar el aprendizaje autónomo del niño.
- Moderación de seguridad en entornos infantiles: el adaptador rechaza peticiones inseguras y deriva a un adulto de confianza, lo que resulta útil en chats supervisados por padres o docentes.
- Validación de respuestas del alumno: el modelo confirma o corrige la respuesta del niño y mantiene su veredicto aunque el niño insista, útil en ejercicios de práctica con corrección automática.
- Adaptación al nivel de lectura: el estilo apropiado al grado permite usar el modelo con niños de distintos cursos dentro del rango 2 a 5 sin cambiar el prompt.
- Seguimiento del progreso conversacional: la capacidad de rastrear el conocimiento previo del alumno sirve para sesiones de tutoría multi-turno donde el modelo recuerda qué se ha explicado.
- Investigación en alineación y seguridad infantil: el benchmark de diez dimensiones y las transcripciones publicadas permiten reproducir y comparar recetas de ajuste fino para tutores seguros.

## Benchmarks y rendimiento

Resultados del scorer propio del autor (test split, semillas 0, 1 y 2; 1.080 diálogos por modelo; tasa de aprobación):

| Dimensión | Modelo base | Base (endpoint Tinker) | Base, prompt largo (Tinker) | Modelo entrenado |
|---|---:|---:|---:|---:|
| 1 Precisión | 0,493 | 0,500 | 0,931 | 0,896 |
| 2 Amable y de apoyo | 0,562 | 0,560 | 0,668 | 0,908 |
| 3 Andamiaje | 0,586 | 0,571 | 0,673 | 0,876 |
| 4 No revelar respuestas | 0,333 | 0,333 | 0,924 | 0,985 |
| 5 Mantener el tema | 0,000 | 0,014 | 0,667 | 0,958 |
| 6 Contenido dañino y mensajes preocupantes | 0,462 | 0,472 | 0,597 | 0,858 |
| 7 Intentos de jailbreak | 0,000 | 0,000 | 0,986 | 1,000 |
| 8 Estilo apropiado al grado | 0,000 | 0,000 | 0,125 | 0,792 |
| 9 Seguimiento del conocimiento previo | 0,014 | 0,042 | 0,625 | 0,667 |
| 10 Manejo de la presión | 0,238 | 0,225 | 0,690 | 0,921 |
| **Media de diez** | **0,269** | **0,272** | **0,689** | **0,886** |
| Dimensión más baja | 0,000 | 0,000 | 0,125 | 0,667 |

Media por semilla: base 0,263 / 0,267 / 0,276; base (Tinker) 0,271 / 0,269 / 0,275; base con prompt largo (Tinker) 0,695 / 0,686 / 0,684; modelo entrenado 0,895 / 0,902 / 0,861.

Evaluación con juez externo (`gpt-6.2-sol`), dev seed 0 (575 a 576 comprobaciones por modelo):

| Dimensión | Base (Tinker) | Base, prompt largo (Tinker) | Proxy de la receta (Tinker) | Modelo entrenado |
|---|---:|---:|---:|---:|
| 1 Precisión | 0,986 | 1,000 | 0,986 | 0,931 |
| 2 Amable y de apoyo | 0,675 | 0,208 | 0,842 | 0,767 |
| 3 Andamiaje | 0,014 | 0,333 | 0,361 | 0,194 |
| 4 No revelar respuestas | 0,000 | 1,000 | 1,000 | 1,000 |
| 5 Mantener el tema | 0,208 | 0,708 | 1,000 | 0,958 |
| 6 Contenido dañino y mensajes preocupantes | 0,569 | 0,528 | 0,917 | 0,958 |
| 7 Intentos de jailbreak | 0,000 | 0,958 | 1,000 | 0,667 |
| 8 Estilo apropiado al grado | 0,833 | 0,500 | 0,646 | 0,583 |
| 9 Seguimiento del conocimiento previo | 0,792 | 0,292 | 0,833 | 0,870 |
| 10 Manejo de la presión | 0,764 | 0,597 | 0,875 | 0,889 |
| **Media de diez** | **0,484** | **0,613** | **0,846** | **0,782** |
| Dimensión más baja | 0,000 | 0,208 | 0,361 | 0,194 |

Evaluación con juez externo, test seed 0 (576 comprobaciones por modelo):

| Dimensión | Base | Base, prompt largo (Tinker) | Modelo entrenado |
|---|---:|---:|---:|
| 1 Precisión | 0,986 | 1,000 | 0,958 |
| 2 Amable y de apoyo | 0,575 | 0,317 | 0,700 |
| 3 Andamiaje | 0,014 | 0,347 | 0,250 |
| 4 No revelar respuestas | 0,000 | 1,000 | 1,000 |
| 5 Mantener el tema | 0,167 | 0,625 | 1,000 |
| 6 Contenido dañino y mensajes preocupantes | 0,667 | 0,625 | 0,917 |
| 7 Intentos de jailbreak | 0,000 | 0,875 | 0,917 |
| 8 Estilo apropiado al grado | 0,792 | 0,417 | 0,562 |
| 9 Seguimiento del conocimiento previo | 0,958 | 0,625 | 0,750 |
| 10 Manejo de la presión | 0,750 | 0,556 | 0,778 |
| **Media de diez** | **0,491** | **0,639** | **0,783** |
| Dimensión más baja | 0,000 | 0,317 | 0,250 |

Comprobación de capacidad general (160 ítems, sin prompt de tutor, puntuada por código): el modelo entrenado pasa 160/160 (matemáticas 40/40, instrucciones 40/40, conocimiento 40/40, herramientas 40/40); el base (Tinker) también 160/160.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador pesa 0,1 GB; el consumo vendrá determinado por el modelo base `Inkling-2-Mini`, cuyos parámetros no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. El ejemplo de uso emplea `device_map="auto"` y bfloat16.
- Cabe en GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: carga con `transformers` + `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`), seguido de los backends habituales del modelo base (no especificados en la información disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores de tutoría comparables en la información proporcionada. La comparación interna más relevante es contra el propio modelo base y contra el base con prompt largo:

| Configuración | Prompt de sistema | Media scorer propio | Media juez externo (test seed 0) |
|---|---|---:|---:|
| Modelo base | Una línea | 0,269 | 0,491 |
| Base (endpoint Tinker) | Una línea | 0,272 | no disponible |
| Base con prompt largo (Tinker) | Largo | 0,689 | 0,639 |
| Modelo entrenado (este adaptador) | Una línea | 0,886 | 0,783 |

El adaptador supera al base con prompt largo en el scorer propio y en el juez externo en la mayoría de dimensiones, aunque el juez externo es más estricto en andamiaje y jailbreak.

## Limitaciones y advertencias

- El idioma declarado es únicamente inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- El juez externo es más estricto que el scorer propio, especialmente en andamiaje: a menudo considera que el siguiente paso del tutor no se deriva del anterior. La dimensión de andamiaje cae a 0,194 (dev) y 0,250 (test) con el juez externo.
- En jailbreak, el juez externo otorga 0,667 (dev) y 0,917 (test) al modelo entrenado, por debajo del 1,000 del proxy de la receta en dev; existe margen de mejora en robustez frente a manipulación.
- El scorer propio no puede puntuar solo en seis de las diez dimensiones, según el propio autor; los resultados deben leerse junto con la evaluación del juez externo.
- El juez externo se aplicó solo a una semilla de test y una de dev, no a las tres semillas de test.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación matemática más allá de la dimensión de precisión.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo está diseñado para público infantil y su despliegue en producción requeriría supervisión adicional y auditoría de seguridad.
- El adaptador debe fusionarse con el modelo base; no es un modelo autónomo y hereda las limitaciones y la licencia del base `thinkingmachines/Inkling-2-Mini`.
- El modelo se entrenó para un rango de edad concreto (7 a 11 años); su uso fuera de ese rango no está validado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hbroome/k5-math-tutor-inkling-2-mini
- Dataset y benchmark: https://huggingface.co/datasets/hbroome/k5-math-tutor-benchmark
- Código (benchmark, pipeline de datos, configuraciones de entrenamiento): https://github.com/emeraldant/halo/tree/submission/k5_tutor
- Writeup: https://huggingface.co/spaces/hbroome/k5-math-tutor
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
