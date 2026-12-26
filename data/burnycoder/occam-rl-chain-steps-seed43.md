# BurnyCoder/occam-rl-chain-steps-seed43

## Resumen

`BurnyCoder/occam-rl-chain-steps-seed43` es un adaptador LoRA de refuerzo (PEFT) obtenido por ajuste fino del modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba. Lo publica la cuenta BurnyCoder como parte de una línea de trabajo exploratoria denominada Occam's Razor, que investiga el entrenamiento por refuerzo (RL) con jueces LLM y recompensas por pasos en tareas de aritmética encadenada.

El adaptador se ha entrenado con 64 actualizaciones en 4,8 minutos de tiempo de cómputo, con una memoria libre mínima de 5615 MiB en la GPU empleada, y ocupa 0,1 GB en el repositorio. Su utilidad principal no es la producción generalista, sino el análisis experimental: permite reproducir y comparar variantes de recompensa ("step bonus") en una tarea concreta de "chain sum" (sumas y restas secuenciales con respuesta final etiquetada) sobre un modelo pequeño y ligero.

Es relevante ahora porque documenta, con métricas detalladas y protocolo abierto, cómo cambia la distribución de recompensas en RL cuando se introduce un bonus por paso frente a recompensas variables, un tema activo en investigación sobre razonamiento y verificación de cadenas de pensamiento. La licencia Apache 2.0 y el formato PEFT/safetensors facilitan su reutilización.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parámetros totales | 0,8 B en el modelo base; adaptador LoRA (parámetros del adaptador no disponibles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamaño del repo: 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, un transformer denso de 0,8 B de parámetros. Sobre él se aplica un adaptador LoRA (`library_name: peft`, etiquetas `reinforcement-learning` y `lora`), entrenado con técnicas de aprendizaje por refuerzo. La tarjeta indica 64 actualizaciones de entrenamiento en 4,8 minutos, un pico mínimo de memoria libre de 5615 MiB y 192 tensores modificados.

La configuración experimental se denomina "chain sum · step bonus 43". Las métricas reportadas incluyen: 245/256 respuestas correctas, bonus pagado en 245/256, recompensa variable en 8/64 muestras, bonus variable en 8/64, 0/64 "among correct" y gradiente positivo en 64/64 pasos. Además, de 8 grupos con éxito y fallo estricto coexistente, en 6 aparecía un entero etiquetado incorrecto junto a uno correcto. Con el diagnóstico laxo, 252/256 respuestas tuvieron envío válido y 248/256 terminaron con el entero final correcto. El ejemplo de entrenamiento muestra una cadena de sumas/restas con respuesta etiquetada en formato de etiquetas de respuesta.

## Capacidades

- Generación de texto y razonamiento aritmético básico en cadenas de sumas y restas secuenciales.
- Producción de soluciones paso a paso con formato etiquetado (etiquetas de respuesta y fin de turno estilo chat).
- Comportamiento aprendido mediante RL para alinear la respuesta final con el entero de referencia en la tarea de chain sum.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no documentado; el entrenamiento se limita a cadenas aritméticas.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL: el adaptador se carga sobre Qwen3.5-0.8B con PEFT para replicar el experimento de "step bonus 43" y comparar curvas de recompensa con otras semillas.
- Evaluación de estrategias de recompensa por pasos: sirve como punto de referencia para medir cómo un bonus por paso afecta a la corrección final en tareas aritméticas encadenadas.
- Investigación sobre verificadores y jueces LLM: al separar éxito estricto, fracaso estricto e entidades incorrectas, el adaptador permite estudiar casos límite en la evaluación automática.
- Educación y demostración de razonamiento paso a paso: el modelo genera descomposiciones explícitas de operaciones aritméticas con resultado etiquetado, útil para ilustrar formatos de cadena de respuesta.
- Análisis de seguridad de formato: su tasa de envíos válidos (252/256) y de enteros finales correctos (248/256) permite auditar la fiabilidad del formato antes de integrar modelos similares en pipelines.
- Banco de pruebas para ajuste fino con LoRA en GPU de gama media: con 0,1 GB de adaptador y un modelo base de 0,8 B, se puede montar un entorno de experimentación en una única GPU con unos 5-6 GiB de memoria libre, como confirma el mínimo observado de 5615 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única información cuantitativa procede de las métricas de entrenamiento de la tarea chain sum:

| Métrica | Valor |
|---|---:|
| Respuestas correctas | 245/256 |
| Bonus pagado | 245/256 |
| Recompensa variable | 8/64 |
| Bonus variable | 8/64 |
| Among correct | 0/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 4,8 minutos |
| Memoria libre mínima en GPU | 5615 MiB |
| Envíos válidos (diagnóstico laxo) | 252/256 |
| Entero final correcto (diagnóstico laxo) | 248/256 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,8 B de parámetros; el adaptador ocupa 0,1 GB. En cuantización de 16 bits, el modelo base ronda los 1,6 GB de pesos más overhead de contexto; con cuantización de 4-8 bits se reduce sustancialmente (cifra exacta no disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM para inferencia cómoda; el entrenamiento reportado usó una GPU con al menos 5615 MiB libres.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares (no verificado en la información proporcionada).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no están documentadas específicamente para este adaptador en la información disponible; al ser PEFT/LoRA sobre Qwen3.5-0.8B, la carga mediante la librería `peft` y el ecosistema Hugging Face Transformers es la vía natural.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-steps-seed43 | 0,8 B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Adaptador RL exploratorio para chain sum |
| Qwen/Qwen3.5-0.8B | 0,8 B | No disponible | No disponible | Hugging Face | Modelo base sin adaptador RL |
| Alternativas de adaptadores LoRA RL de 0,8 B | No disponible | No disponible | No disponible | No disponible | No se identifican comparables en la información |

No se dispone de comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy nuevo y sin tracción: 0 descargas y 0 likes en el momento de la ficha; no hay validación de terceros.
- Entrenamiento extremadamente corto (64 actualizaciones, 4,8 minutos): las mejoras pueden ser inestables y dependientes de la semilla (seed 43).
- Tarea restringida: el ajuste se centra en cadenas de sumas y restas; no hay evidencia de generalización a otras tareas.
- Riesgo de alucinación y de errores de formato: aunque 248/256 terminaron con el entero final correcto, existen casos de envíos inválidos y de enteros incorrectos coexistiendo con correctos.
- Idiomas no declarados: no se puede asumir soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye "tal cual", sin garantías y como experimento exploratorio.
- No apto para producción sin evaluación adicional: la model card no documenta evaluación externa, ni latencia, ni robustez ante entradas fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del proyecto: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
