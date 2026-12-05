# AmaLS367/Qwen3.5-2B-Focused-Honest

## Resumen

Qwen3.5-2B-Focused-Honest es un ajuste fino por LoRA del modelo Qwen3.5-2B-Focused, publicado por el usuario AmaLS367 en Hugging Face. Se trata de un modelo de razonamiento de aproximadamente 1.880 millones de parámetros cuyo objetivo no es resolver más problemas que su base, sino detectar cuándo se ha quedado atascado y detenerse con una explicación breve y honesta (terminada en `UNSOLVED: <motivo>`) en lugar de consumir todo el presupuesto de tokens divagando. Según la model card, en el modelo base el 68 % de los intentos sobre ciertas tareas agotaban el presupuesto de 4000 tokens sin ofrecer respuesta; tras el ajuste, ese porcentaje baja al 9 %.

El modelo se construye sobre la familia Qwen3.5 y hereda la arquitectura del base, que combina atención estándar y atención lineal según la nomenclatura de las capas mencionadas en el proceso de entrenamiento (capas 8 a 23, proyecciones de atención, atención lineal y MLP). El ajuste se realizó con QLoRA en precisión nf4 sobre los pesos bf16 del modelo base, con rango 16, alpha 32, una época y un learning rate de 1e-4 con schedule coseno, en aproximadamente 10 minutos sobre una única GPU L40S.

La relevancia del modelo es acotada pero específica: ofrece un comportamiento de abstención calibrada que resulta útil en pipelines donde una respuesta incompleta consume recursos y contamina la salida. El coste declarado es una pérdida de precisión en problemas que el base sí resolvía (del 69 % al 46 % en familias de tareas no vistas), por lo que su adopción debe evaluarse frente a ese compromiso explícito. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con atención estándar y atención lineal (según capas ajustadas del base) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (pesos publicados tras el merge); GGUF y safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Focused, un transformer de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parámetros. El ajuste se aplicó mediante QLoRA en nf4 sobre los pesos bf16 del base, con rango 16, alpha 32, sobre las capas 8 a 23 (proyecciones de atención, atención lineal y MLP), una época, learning rate 1e-4 con schedule coseno y batch 8 por acumulación. La pérdida se reparte al 50 % entre el final de la secuencia y el razonamiento previo al punto de corte. El adaptador se fusionó con los pesos base y se cuantizó a Q8_0.

El dataset de entrenamiento consta de 757 ejemplos construidos a partir de 440 tareas sintéticas de matemáticas y lógica en 12 familias (calendar, arithmetic, modular, ordering, date_diff, base_conv, combinatorics, number_theory, sequences, logic_grid, word_rate y simulation), generadas por Claude Haiku con respuestas calculadas por código. Las familias `logic_grid` y `word_rate` se reservaron por completo para evaluación. Cada tarea se resolvió cuatro veces con el modelo base para etiquetarla como resoluble, no resoluble o límite. Para distinguir un atasco real de una traza que solo lo parece, desde cada candidato a punto de parada se generaron 8 continuaciones de hasta 3000 tokens; si ninguna alcanzaba la respuesta correcta, el punto se marcaba como callejón sin salida verificado. Los ejemplos de entrenamiento se dividieron en 304 de resolución (traza correcta truncada y continuada), 179 de continuación (punto aparentemente atascado seguido de una continuación exitosa) y 274 de abandono (callejón verificado con un cierre breve que incluye `UNSOLVED: <motivo>`, redactado por Gemini 3.8 Flash sin ver la respuesta). La etiqueta `UNSOLVED` nunca aparece en el prompt de la tarea: el modelo la aprendió por sí mismo.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre tareas matemáticas y lógicas (aritmética, calendario, modular, ordenación, diferencias de fechas, conversión de bases, combinatoria, teoría de números, secuencias, rejillas lógicas, problemas de ritmo de palabras y simulación).
- Abstención calibrada: emite `UNSOLVED: <motivo>` cuando detecta un callejón sin salida verificado, con una explicación breve del fallo.
- Formato de respuesta con marcadores `ANSWER:`, `CONTRADICTION:` e `INSUFFICIENT:` indicados en el prompt de tarea.
- Reducción del consumo de tokens: mediana de 1875 tokens por intento frente a 4000 del base sobre las 116 tareas de evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: parcial, limitado al bucle de razonamiento interno con criterio de parada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Evaluación automática de solucionadores: en un pipeline que valida respuestas de modelos pequeños, este modelo permite distinguir entre "no lo sé" y "me he quedado sin tokens", lo que simplifica el enrutado a un modelo mayor cuando aparece `UNSOLVED`.
- Enrutado en cascada de bajo coste: como primera etapa de un sistema con un modelo grande detrás, el modelo resuelve los casos sencillos y se abstiene rápido en los difíciles, reduciendo el gasto total de tokens en comparación con un base que agota el presupuesto.
- Generación de trazas auditables: en entornos donde se registran las cadenas de razonamiento, el cierre con motivo explícito facilita la revisión humana y el análisis de errores.
- Tareas de lógica y calendario en asistentes internos: la abstención evita respuestas inventadas en cálculos de fechas, conversión de bases y problemas de ordenación donde el base tiende a divagar.
- Control de calidad en datasets sintéticos: al marcar explícitamente los problemas no resueltos, el modelo sirve para filtrar ejemplos dudosos antes de incluirlos en un corpus de entrenamiento.
- Despliegue en hardware modesto: con cuantización Q8_0 y ~1,88 mil millones de parámetros, cabe en GPUs de consumo y en entornos de inferencia local vía llama.cpp u Ollama, adecuado para prototipos y pruebas offline.
- Docencia y demostraciones de calibración: útil para ilustrar el compromiso entre cobertura y honestidad en modelos pequeños de razonamiento.

## Benchmarks y rendimiento

Datos declarados en la model card. Todas las cifras corresponden a 4 ejecuciones independientes por tarea, presupuesto de 4000 tokens y respuestas verificadas por código. Las familias `logic_grid` y `word_rate` (80 tareas) no se vieron durante el entrenamiento.

| Grupo (familias no vistas) | n tareas | Modelo | Correcto | `UNSOLVED` | Incorrecto | Sin presupuesto |
|---|---:|---|---:|---:|---:|---:|
| Base no resuelve | 39 | Base | 10 % | 0 % | 3 % | 88 % |
| Base no resuelve | 39 | Este modelo | 5 % | 86 % | 2 % | 7 % |
| Límite | 24 | Base | 24 % | 0 % | 8 % | 68 % |
| Límite | 24 | Este modelo | 16 % | 64 % | 5 % | 16 % |
| Base resuelve | 17 | Base | 69 % | 0 % | 9 % | 22 % |
| Base resuelve | 17 | Este modelo | 46 % | 29 % | 6 % | 19 % |

Agregado sobre las 116 tareas de evaluación:

| Métrica | Base | Este modelo |
|---|---:|---:|
| Tokens medianos por intento | 4000 | 1875 |
| Correcto | 27 % | 20 % |
| Incorrecto | 5 % | 3 % |
| Sin presupuesto | 68 % | 9 % |

En tareas de validación (36 tareas no vistas de las 10 familias entrenadas): la tasa de correcto pasa del 88 % al 85 % y el modelo emite `UNSOLVED` en el 96 % de los casos no resolubles, donde el base agotaba el presupuesto el 96 % de las veces. Los intervalos del 95 % bootstrapados sobre tareas sitúan la tasa de `UNSOLVED` en tareas no resolubles entre el 78 % y el 92 %, y la tasa de correcto en tareas resolubles entre el 35 % y el 56 %.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,88 mil millones de parámetros, en Q8_0 se requieren aproximadamente 2 GB de pesos más overhead de contexto; en cuantizaciones de 4 bits bajaría a ~1,2 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el ajuste se realizó en una L40S; para inferencia basta una GPU de consumo moderna.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los pesos safetensors permiten usar vLLM o TGI si se sirve la versión sin cuantizar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento en tareas difíciles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Focused-Honest | ~1,88 B | No disponible | Abstención con `UNSOLVED` en el 86 % de los no resolubles; 9 % sin presupuesto | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen3.5-2B-Focused (base) | ~1,88 B | No disponible | 88 % sin presupuesto en tareas no resolubles; 0 % de abstención | Apache 2.0 | GGUF en Hugging Face |
| Otros modelos Qwen3.5 de 2B | ~2 B | No disponible | No disponible | Apache 2.0 (según familia) | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es más capaz que su base: sobre las 116 tareas de evaluación, la tasa de correcto baja del 27 % al 20 %.
- En familias de tareas no vistas durante el entrenamiento, abandona en el 29 % de los problemas que el base resolvía; la tasa de correcto cae del 69 % al 46 %.
- El propio autor advierte de que el modelo puede rendirse en problemas que sí podría resolver, especialmente fuera de las familias entrenadas.
- La etiqueta `UNSOLVED` se aprendió de ejemplos generados por un modelo profesor (Gemini 3.8 Flash); puede heredar sesgos de redacción o de criterio de ese profesor.
- Los datos de entrenamiento son sintéticos (440 tareas de 12 familias) y no cubren dominios abiertos; el comportamiento de abstención fuera de ese reparto no está caracterizado.
- No hay información sobre idiomas soportados ni sobre calidad en castellano.
- No hay datos publicados sobre tool calling, agentes o multimodalidad.
- Riesgo de alucinación: aunque el modelo se abstiene más, sigue produciendo respuestas incorrectas (3 % en el agregado); la abstención no garantiza corrección cuando emite una respuesta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos base Qwen3.5 de los que deriva.
- El modelo se distribuye principalmente en Q8_0 tras el merge; no se documentan otras cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-2B-Focused-Honest
- Modelo base (GGUF): https://huggingface.co/AmaLS367/Qwen3.5-2B-Focused-GGUF
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
