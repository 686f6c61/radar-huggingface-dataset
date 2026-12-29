# BurnyCoder/occam-rl-chain-steps-seed43

## Resumen
occam-rl-chain-steps-seed43 es un adaptador LoRA de aprendizaje por refuerzo publicado por el usuario BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de una semilla exploratoria (seed 43) de un experimento de RL con recompensas por pasos (step bonus) orientado a la resolución de cadenas aritméticas de suma y resta con formato de respuesta etiquetado. El adaptador completo ocupa 0.1 GB en el repositorio y se distribuye en formato PEFT/safetensors.

El modelo no es un modelo fundacional, sino un artefacto de investigación: un checkpoint intermedio de un pipeline de RL documentado en el repositorio público del autor, con 64 actualizaciones completadas en 4.8 minutos de entrenamiento y un mínimo de 5615 MiB de VRAM libre muestreada. Su relevancia es metodológica: sirve para auditar cómo las recompensas por pasos afectan a la precisión estricta en tareas de cadena aritmética y para reproducir el experimento con la semilla 43.

Al estar construido sobre Qwen3.5-0.8B, hereda la arquitectura transformer y la ventana de contexto del modelo base, aunque la model card no documenta explícitamente longitud de contexto, idiomas ni cuantizaciones específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0.8B en el modelo base; adaptador LoRA de 0.1 GB en el repo (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-0.8B, no documentada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen3.5-0.8B mediante PEFT con LoRA. El entrenamiento es de aprendizaje por refuerzo con una recompensa compuesta: un bonus por paso ("step bonus") más una recompensa por corrección. Según la model card, el step bonus 43 completó 64 actualizaciones en 4.8 minutos de entrenamiento, con un mínimo de 5615 MiB de memoria GPU libre muestreada. El entrenamiento modificó 192 tensores del adaptador, y el gradiente fue no nulo en 64/64 actualizaciones.

El protocolo experimental se publica en el repositorio `occams-razor-reinforcement-learning-llm-as-a-judge` (ramal `reports/amendment-005-chain-sum.md`), que incluye comparaciones entre semillas y comprobaciones independientes. En la evaluación de la propia semilla, 245/256 respuestas fueron correctas, 245/256 recibieron el bonus, la recompensa varió en 8/64 actualizaciones y entre las respuestas correctas el bonus varió en 0/64. La precisión estricta en cadenas de cuatro términos fue de 255/256. El ejemplo retenido de la model card (`51 - 11 + 37 + 14 = 91`) muestra el formato esperado: pasos con notación LaTeX intermedia y una etiqueta `answer` con el entero final, terminada con token de fin de turno de chat.

## Capacidades
- Resolución de cadenas aritméticas de suma y resta de cuatro términos con razonamiento paso a paso.
- Emisión de una etiqueta numérica final (`answer`) tras el razonamiento, lo que permite evaluar automáticamente la respuesta.
- Formato de conversación estilo chat con token de fin de turno.
- Capacidad multilingüe: no documentada en la model card; se asume la del modelo base Qwen3.5-0.8B.
- Tool calling y function calling: no documentado para este adaptador.
- Agentes y razonamiento multi-paso: no documentado; el adaptador está especializado en una tarea concreta y no se ha evaluado en tareas generales.
- Modo de razonamiento extendido (etiquetas think): no documentado para este adaptador.

## Casos de uso
- Investigación reproducible de RL: permite reproducir con la semilla 43 el experimento de "step bonus" sobre cadenas aritméticas y auditar las métricas publicadas (correctas, bonus pagado, recompensa variable) contra las propias.
- Evaluación de recompensas por pasos: útil para estudiar si el bonus por paso introduce sesgos hacia respuestas con razonamiento intermedio incorrecto pero entero final correcto (la model card reporta 6/8 grupos con un entero etiquetado erróneo junto a uno correcto).
- Diagnóstico de formato y alucinación de etiquetas: el adaptador sirve para medir cuántas respuestas emiten una etiqueta `answer` válida (252/256 en la evaluación) frente a las que terminan con el entero correcto (248/256 en diagnóstico laxo).
- Prototipado de modelos pequeños para cálculo de cadena aritmética en entornos con poca VRAM: el entrenamiento cabe con 5615 MiB libres, lo que permite reproducir o afinar el adaptador en GPUs de consumo como una RTX 4090 o una RTX 3090.
- Docencia técnica sobre LoRA y RLHF/RL con recompensa por pasos: el repositorio y los registros (`results/chain/steps_43`) proporcionan un ejemplo completo de trazabilidad de experimentos.
- Verificación de formatos de salida para pipelines de evaluación: el estilo de respuesta con pasos LaTeX y etiqueta `answer` puede usarse como ejemplo para diseñar parsers y evaluadores automáticos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card sí aporta métricas internas de entrenamiento y evaluación de la tarea, que no equivalen a benchmarks estándar:

| Metrica | Valor |
|---|---|
| Correctas (bonus pagado) | 245/256 |
| Recompensa variable | 8/64 |
| Bonus variable | 8/64 |
| Bonus variable entre las correctas | 0/64 |
| Gradiente no nulo | 64/64 |
| Tensores modificados | 192 |
| Respuestas con envio valido | 252/256 |
| Entero final correcto (diagnostico laxo) | 248/256 |
| Precision estricta en cadenas de cuatro terminos | 255/256 |

## Requisitos de hardware
- VRAM estimada: el entrenamiento se realizó con un mínimo de 5615 MiB de memoria GPU libre, lo que implica al menos ~5.5 GB de VRAM disponibles. La inferencia con el modelo base de 0.8B en precisión FP16 está en el rango aproximado de 2 GB más la sobrecarga del runtime; no hay cifra oficial publicada en la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (p. ej. RTX 2060, RTX 3060), y con margen amplio en RTX 4090, A100 o H100.
- Caber en consumer GPU: sí, en GPUs de consumo de 6 GB o más, dada la contención del experimento documentada.
- Opciones de despliegue: el repo es PEFT/safetensors, por lo que se carga con la librería PEFT sobre el modelo base; no se aportan scripts para vLLM, llama.cpp, Ollama o TGI, y no hay versión GGUF publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| occam-rl-chain-steps-seed43 | 0.8B base + LoRA (0.1 GB) | No disponible | Apache 2.0 | Adaptador RL para cadenas aritmeticas |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible | Apache 2.0 (según modelo base) | Modelo fundacional de propósito general |
| Otros adaptadores de la serie `chain` del mismo autor | No disponible | No disponible | Apache 2.0 | Variantes por semilla del mismo experimento |

No hay información de modelos de la misma categoría (adaptadores RL para cadena aritmética) fuera de la serie del propio autor; el resto de la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Es un adaptador especializado y exploratorio: no se ha evaluado en tareas generales (razonamiento abierto, código, conversación) ni se han publicado resultados de benchmarks estándar.
- La model card advierte de que "no se juzgaron muestras": la evaluación se apoya en diagnósticos automáticos y no en juicio humano.
- Se detectaron 6 de 8 grupos con una etiqueta entera errónea junto a una correcta, lo que indica que el adaptador puede mostrar cadenas de razonamiento internamente inconsistentes pese a acertar el entero final.
- 248/256 respuestas terminaron con el entero correcto en diagnóstico laxo, pero solo 245/256 recibieron el bonus; existe una brecha entre corrección observada y recompensa pagada.
- Sesgos y alucinaciones: no documentados explícitamente; riesgo de alucinación no evaluado.
- Idiomas: no disponibles; no consta soporte multilingüe evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse individualmente para confirmar condiciones de atribución.
- Es un artefacto de investigación con 38 descargas y 0 likes: no hay garantía de mantenimiento ni de compatibilidad futura con versiones de PEFT o del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed43
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativa completa: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps_43
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
