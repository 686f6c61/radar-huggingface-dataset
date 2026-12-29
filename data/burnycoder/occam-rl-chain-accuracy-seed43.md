# BurnyCoder/occam-rl-chain-accuracy-seed43

## Resumen

occam-rl-chain-accuracy-seed43 es un adaptador LoRA de refuerzo (PEFT) entrenado por el usuario BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a tareas de cadena aritmética de suma y resta. No es un modelo independiente, sino un parche de pesos que debe aplicarse sobre Qwen3.5-0.8B para su uso. Se enmarca en un proyecto de investigación del autor sobre razonamiento con juicio automático (LLM-as-a-judge) bajo el nombre "occams-razor-reinforcement-learning".

La relevancia de esta ficha es doble: por un lado, documenta qué es exactamente este artefacto (un adaptador de 0,1 GB para un modelo de 0,8 B con licencia Apache 2.0); por otro, expone que su "rendimiento" en las métricas publicadas se refiere a la evaluación durante el entrenamiento sobre datos propios (256 muestras), no a benchmarks estandarizados ni a un conjunto de validación independiente.

El adaptador concreto corresponde a la semilla 43 ("seed43") de una serie de experimentos comparativos, por lo que debe considerarse un artefacto exploratorio y reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; repo de 0,1 GB). Modelo base: 0,8 B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Pipeline | reinforcement-learning |
| Semilla de entrenamiento | 43 |
| Tensores modificados | 192 |
| Descargas | 42 (a fecha de la ficha) |
| Likes | 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B. La model card indica que el experimento "Correctness 43" completó 64 actualizaciones en 4,9 minutos de entrenamiento, con un mínimo de memoria libre de GPU de 5.613 MiB, y que modificó 192 tensores. No se especifica el rango LoRA, los módulos objetivo ni el optimizador.

El protocolo de entrenamiento declara que el juicio de recompensa no utilizó muestras etiquetadas ("No samples were judged") y que de 8 grupos donde coexistían éxito y fallo estricto, en 6 aparecía un entero etiquetado incorrecto junto a uno correcto. En la tabla de entrenamiento se reporta: 245/256 respuestas correctas, 0/256 con bono pagado, recompensa variable en 8/64 pasos, bono variable en 0/64, bono entre las correctas en 0/64 y gradiente positivo en 64/64 pasos. La precisión estricta en cuatro términos se sitúa en 255/256. El autor remite a un protocolo y a revisiones independientes en su repositorio de GitHub, que conviene consultar para interpretar estas cifras.

## Capacidades

- Resolución de expresiones aritméticas de suma y resta en cadena (por ejemplo, `51 - 11 + 37 + 14`), con razonamiento paso a paso en formato de líneas `$paso$` y respuesta final etiquetada con `<answer>...</answer>`.
- Formato de salida con marcadores de chat (`<|im_end|>`) heredado del modelo base.
- En la evaluación publicada, 252/256 respuestas contienen una entrega válida y 248/256 terminan con el último entero correcto según el diagnóstico laxo.
- Al estar entrenado sobre Qwen3.5-0.8B, hereda las capacidades generales del modelo base (multilingüismo, generación de código, seguimiento de instrucciones), aunque el adaptador está especializado en la tarea de cadena aritmética y no se han documentado estas capacidades.
- Soporte de tool calling, function calling, modo agente, visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de robustez de razonamiento aritmético: usar el adaptador para comparar cómo varía la tasa de acierto en cadenas de suma y resta frente al modelo base sin adaptar, como paso previo a entrenar modelos de mayor tamaño.
- Reproducción de experimentos de RL con juicio automático: el adaptador incluye semilla, protocolo y registros, por lo que sirve para verificar resultados de aprendizaje por refuerzo sobre Qwen3.5-0.8B en una GPU de consumo.
- Evaluación de formato de salida estructurado: comprobar la adherencia a plantillas con `<answer>` y pasos intermedios, útil para diseñar evaluadores automáticos.
- Educación en investigación sobre LoRA: su tamaño pequeño (0,1 GB) y su licencia Apache 2.0 permiten inspeccionar los tensores modificados y estudiar el efecto de adaptadores de bajo rango.
- Experimentos de bajo coste en local: con 0,8 B de parámetros, puede ejecutarse en GPUs de gama media o incluso en CPU para prototipado, con tiempos de entrenamiento documentados de 4,9 minutos.
- Generación de datos de benchmarking interno: usar las 256 muestras de evaluación y sus diagnósticos como base para construir un conjunto de pruebas propio de aritmética en cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas son las de evaluación durante el entrenamiento del propio experimento:

| Metrica | Correctness 43 |
|---|---|
| Respuestas correctas | 245/256 |
| Precisión estricta en 4 términos | 255/256 |
| Entrega válida | 252/256 |
| Último entero correcto (diagnóstico laxo) | 248/256 |
| Bono pagado | 0/256 |
| Recompensa variable | 8/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Actualizaciones | 64 |
| Tiempo de entrenamiento | 4,9 min |
| Memoria libre mínima de GPU | 5.613 MiB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card informa de 5.613 MiB de memoria libre mínima durante el entrenamiento. Para inferencia en fp16 con Qwen3.5-0.8B se necesita aproximadamente 1,6 GB de pesos más overhead, y en int8/int4 alrededor de 0,8-0,4 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cualquier GPU con 8 GB o más (RTX 3070, RTX 4060 Ti, RTX 4090, A100, H100) es suficiente; modelos consumer más pequeños pueden funcionar con cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4-8 GB o CPU, aunque no se documenta.
- Opciones de despliegue: el adaptador está en formato PEFT, por lo que debe cargarse con la librería `peft` sobre Qwen3.5-0.8B; no se informa de conversiones a GGUF ni de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-accuracy-seed43 | Adaptador LoRA sobre 0,8 B | No disponible | 245/256 correcto en evaluación propia | Apache 2.0 | Hugging Face |
| BurnyCoder (otras semillas "accuracy_XX") | Adaptadores LoRA sobre 0,8 B | No disponible | No disponible en esta ficha | Apache 2.0 | En el repositorio de GitHub del autor |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8 B | No disponible | No disponible en la información | No disponible en la información | Hugging Face |

No hay comparaciones públicas frente a modelos de tamaño similar (por ejemplo, otros modelos de 0,5-1 B) en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3.5-0.8B y la librería `peft`.
- Las métricas presentadas no provienen de un conjunto de validación independiente, sino de la evaluación interna del experimento, y el propio autor indica que "no se juzgaron muestras" (no se etiquetaron por un juez externo).
- El entrenamiento solo cubre 64 actualizaciones y tareas de suma/resta en cadena; no se ha evaluado su transferencia a otras tareas o dominios.
- Riesgo de alucinación: al ser un modelo de 0,8 B entrenado con RL de bajo presupuesto, puede producir pasos aritméticos incorrectos aunque el último entero sea correcto; la brecha entre "entrega válida" (252/256) y "correcto" (245/256) es un indicador de esta limitación.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingües más allá de las del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones del propio modelo base deben consultarse en su model card.
- Artefacto exploratorio de investigación: no se recomienda su uso en producción sin evaluación propia en el dominio objetivo.
- Los enlaces de verificación independiente están en un repositorio de GitHub del autor; conviene revisar la fecha y el alcance de esas revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Todas las comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy_43
- Revisiones y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Repositorio principal: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
