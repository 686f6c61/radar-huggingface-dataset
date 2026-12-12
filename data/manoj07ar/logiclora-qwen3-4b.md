# manoj07ar/LogicLoRA-Qwen3-4B

## Resumen

LogicLoRA-Qwen3-4B es un ajuste fino mediante QLoRA del modelo Qwen3-4B de Alibaba, desarrollado por el autor independiente manoj07ar. El modelo está especializado en la resolución de puzles de rejilla lógica, también conocidos como puzles "zebra", un tipo de problema de satisfacción de restricciones en el que hay que asignar atributos a entidades a partir de un conjunto de pistas. El ajuste se realizó sobre el modo no-thinking de Qwen3-4B y se evaluó con un solver de restricciones exacto que verifica cada respuesta.

La relevancia del modelo es acotada pero clara: demuestra que un ajuste LoRA pequeño (r=16) sobre un modelo de 4.000 millones de parámetros puede multiplicar por más de ocho la tasa de puzles resueltos por completo (del 2,67% al 22,33%) y elevar la precisión por celda del 3,44% al 57,23% en un conjunto de test sellado de 300 puzles. Además, el ajuste elimina por completo el problema de truncamiento: el modelo base agotaba el límite de 1.024 tokens en 289 de 300 puzles, mientras que la versión ajustada no lo agota en ninguno.

El modelo se distribuye como adaptador PEFT (safetensors) y como GGUF cuantizado en Q8_0 fusionado con el modelo base, lo que permite ejecución en CPU. La licencia es Apache 2.0, heredada del modelo base. Conviene subrayar que el alcance es estrecho: se trata de un especialista en un dominio muy concreto y en inglés, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA sobre las proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 4.022.468.096 (modelo base fusionado); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la evaluacion usa n_ctx=4096 y un limite de 1.024 tokens de respuesta |
| Tipos de cuantizacion | Q8_0 (GGUF); adaptador en safetensors (float16 en la fusion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q8_0 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros, y le aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento se hizo con QLoRA, es decir, con el modelo base cuantizado durante el ajuste. Se empleó el modo no-thinking del modelo base, y la evaluación se realizó con decodificación greedy, prompt fijo y un límite de 1.024 tokens de respuesta.

El proceso de entrenamiento es iterativo y acumulativo: cada ronda entrena un LoRA nuevo desde el modelo base sobre todas las trazas verificadas por el solver que se han aceptado hasta ese momento, incluidas correcciones de puzles que la ronda anterior falló. La ronda 1 usó 3.000 filas de entrenamiento, la ronda 2 4.198, la ronda 3 6.386 y la ronda 4 (final) 8.012. La ronda 5 reescribió todos los datos en un formato de traza más explícito, obtuvo un 17,0% de puzles resueltos y fue rechazada por la puerta de aceptación condicional (solo se acepta si mejora), por lo que la ronda 4 permanece como modelo final. La innovación técnica principal es el bucle de entrenamiento guiado por un solver de restricciones exacto que genera trazas verificadas y filtra las rondas por rendimiento medido.

## Capacidades

- Resolución de puzles de rejilla lógica (zebra) en inglés, con rejillas de 3x3, 4x4, 5x5, 6x6 y una categoría "hard".
- Generación de una rejilla final completa a partir de un prompt de pistas, sin agotar el límite de 1.024 tokens (0 de 300 casos en el test sellado).
- Razonamiento paso a paso implícito en el formato de traza aprendido durante el ajuste.
- Modo no-thinking del modelo base; no se documenta soporte de modo thinking en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el modelo está especializado en un único tipo de tarea.
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponibles.
- Ejecución en CPU mediante el GGUF Q8_0 con llama.cpp.

## Casos de uso

- Evaluación de razonamiento simbólico: el modelo sirve como banco de pruebas para medir hasta qué punto un ajuste LoRA pequeño mejora la resolución de problemas de satisfacción de restricciones en modelos de 4.000 millones de parámetros, comparando contra el modelo base con el mismo prompt y el mismo solver.
- Generación de datos sintéticos de puzles lógicos: combinado con el generador de puzles y el solver del repositorio, se pueden producir trazas verificadas para entrenar o evaluar otros modelos, ya que el solver solo usa la biblioteca estándar de Python.
- Investigación en ajuste iterativo con verificación automática: el esquema de rondas con puerta de aceptación (solo se acepta una ronda si mejora la métrica) es replicable y el modelo final documenta cada ronda con sus cifras, lo que facilita estudiar la dinámica de entrenamiento.
- Demostraciones educativas de razonamiento restringido: al resolver rejillas 3x3 con un 73,33% de acierto y 4x4 con un 26,67%, es útil para ilustrar en clase o en artículos cómo un modelo pequeño aborda problemas combinatorios y dónde falla.
- Inferencia en entornos sin GPU: el GGUF Q8_0 de 4,28 GB se ejecuta en CPU con llama.cpp, lo que permite desplegar el modelo en portátiles o servidores sin acelerador para pruebas de integración.
- Prototipado de asistentes de puzles: se puede integrar en una aplicación que reciba un puzle del usuario, lo formatee con el prompt del repositorio y devuelva la rejilla resuelta, aceptando que la tasa de éxito cae drásticamente en rejillas de 6x6 o en la categoría hard.
- Verificación de pipelines de evaluación: el conjunto de test sellado con hash SHA-256 permite reproducir la medición y validar que un despliegue concreto (llama.cpp, PEFT, vLLM) produce los resultados esperados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el conjunto de test sellado (300 puzles, 60 por nivel, SHA-256 `e736e58788b7095dfe9e0b79efe00a8bb3224afecf6a945d13ae5742b1c111ea`), decodificación greedy, prompt fijo, modo no-thinking y límite de 1.024 tokens:

| Modelo | Puzles resueltos (%) | Precisión por celda (%) | Agota el límite de 1.024 tokens |
|---|---|---|---|
| Qwen3-4B base | 2,67 | 3,44 | 289 / 300 |
| LogicLoRA ronda 4 (final) | 22,33 | 57,23 | 0 / 300 |

Desglose por tamano de rejilla (puzles resueltos, %):

| Modelo | 3x3 | 4x4 | 5x5 | 6x6 | hard |
|---|---|---|---|---|---|
| Qwen3-4B base | 13,33 | 0,0 | 0,0 | 0,0 | 0,0 |
| LogicLoRA ronda 4 (final) | 73,33 | 26,67 | 10,0 | 1,67 | 0,0 |

Evolución por rondas de entrenamiento:

| Ronda | Filas de entrenamiento | Puzles resueltos (%) | Precisión por celda (%) | Decisión |
|---|---|---|---|---|
| Base | – | 2,67 | 3,44 | referencia |
| Ronda 1 | 3.000 | 13,0 | 50,08 | aceptada |
| Ronda 2 | 4.198 | 13,33 | 50,6 | aceptada |
| Ronda 3 | 6.386 | 16,0 | 52,71 | aceptada |
| Ronda 4 (final) | 8.012 | 22,33 | 57,23 | aceptada |
| Ronda 5 | 7.600 | 17,0 | 52,01 | rechazada |

Las métricas del model-index figuran como no verificadas (`verified: false`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT requiere cargar Qwen3-4B en float16 (unos 8 GB) más el adaptador; el GGUF Q8_0 fusionado ocupa 4,28 GB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: para el adaptador en float16, una GPU con al menos 8-10 GB de VRAM (RTX 3080/4080/4090, A10, L4); para cuantizaciones menores del GGUF, cabría en GPUs consumer de 6-8 GB, aunque no se documentan otras cuantizaciones en la información disponible.
- Cabe en GPU consumer: sí, tanto el adaptador en float16 en tarjetas de 8 GB o más como el GGUF Q8_0 en CPU.
- Opciones de despliegue: llama.cpp y llama-cpp-python para el GGUF; PEFT con Transformers para el adaptador sobre Qwen/Qwen3-4B. No se documenta compatibilidad explícita con vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modelo resuelve puzles 3x3, 4x4 y 5x5 en 154, 236 y 331 tokens respectivamente en los ejemplos ilustrativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puzles resueltos (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogicLoRA-Qwen3-4B | 4.022 M (adaptador LoRA) | no disponible | 22,33 (test sellado propio) | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B base | 4.022 M | no disponible | 2,67 (mismo test) | apache-2.0 | Hugging Face |
| Otros especialistas en puzles lógicos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos especializados en puzles de rejilla lógica en la información proporcionada; la comparación directa más fiable es contra el propio modelo base, que se incluye en la tabla.

## Limitaciones y advertencias

- Especialización muy estrecha: solo resuelve puzles de rejilla lógica en inglés; no es un modelo de propósito general.
- Rendimiento bajo en rejillas grandes: 1,67% en 6x6 y 0% en la categoría hard, por lo que no es fiable para problemas de mayor complejidad.
- Riesgo de alucinación: puede generar rejillas parcialmente incorrectas; la precisión por celda es del 57,23%, lo que implica que muchas respuestas contienen celdas erróneas aunque el formato sea correcto.
- Solo inglés: no se documenta soporte de otros idiomas.
- El conjunto de evaluación es propio del autor y las métricas del model-index figuran como no verificadas; los resultados no son directamente comparables con benchmarks estándar.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3-4B y conviene revisar las condiciones de este último.
- El adaptador requiere cargar el modelo base Qwen/Qwen3-4B con PEFT; no es un modelo autónomo en formato safetensors.
- La ronda 5 fue rechazada y no se distribuye; solo está disponible la ronda 4 como modelo final.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manoj07ar/LogicLoRA-Qwen3-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub del proyecto: https://github.com/Manoj7ar/LogicLoRA
- Resultados detallados (RESULTS.md): https://github.com/Manoj7ar/LogicLoRA/blob/main/RESULTS.md
- Vídeo comparativo base vs ronda 4: https://github.com/Manoj7ar/LogicLoRA/blob/main/visuals/logiclora_base_vs_round4.mp4
- Imagen comparativa base vs ronda 4: https://raw.githubusercontent.com/Manoj7ar/LogicLoRA/main/visuals/hero_base_vs_round4.png
