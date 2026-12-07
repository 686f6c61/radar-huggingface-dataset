# cetusian/corvex-0.8b

## Resumen

corvex-0.8b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su iniciativa "action fleet". El modelo está especializado en una única tarea: resolver puzles aritméticos tipo Countdown, en los que hay que alcanzar un número objetivo combinando un conjunto de números dados mediante sumas, restas, multiplicaciones y divisiones, usando cada número exactamente una vez. El autor lo presenta como una demostración mínima y honesta de que el aprendizaje por refuerzo puede enseñar a razonar a un modelo muy pequeño.

El interés del modelo reside en su economía: partiendo de un 1,0% de acierto en el modelo base, el adaptador alcanza un 69,5% de puzles resueltos en un conjunto de 200 pruebas retenidas, tras solo 80 pasos de GRPO, 67 minutos de entrenamiento y una única GPU L40S. El adaptador tiene un rango LoRA de 16 y se distribuye en formato safetensors sobre la librería PEFT, con licencia Apache 2.0.

Arquitectónicamente hereda el diseño híbrido del modelo base, con 24 capas organizadas en un ritmo 3:1 (18 capas Gated DeltaNet y 6 capas de atención completa) y una anchura de 1024. No es un modelo de propósito general: es una herramienta acotada, pensada como banco de pruebas de ideas de RL y como oponente o tutor de puzles aritméticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16) sobre base híbrida Qwen3.5: 24 capas, 18 Gated DeltaNet + 6 de atención completa, anchura 1024 |
| Parámetros totales | 0,8B en el modelo base (adaptador LoRA adicional, tamaño no especificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa respuestas de hasta 1.536 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer híbrido que combina 18 capas Gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, distribuidas en un patrón 3:1 sobre 24 capas y con dimensión oculta de 1024. El entrenamiento se realizó con GRPO, un algoritmo de optimización de política sin crítico que estima ventajas relativas dentro de un grupo de rollouts, usando el motor surogate (Apache 2.0) en modo `grpo-colocate`, con entrenador e inferencia compartiendo la misma GPU L40S.

La receta concreta: 80 pasos de GRPO, lotes de 16 puzles con 8 rollouts cada uno, respuestas de hasta 1.536 tokens y modo de pensamiento desactivado (`enable_thinking=False`). No se usaron datasets externos: los puzles se generan por construcción y todos son resolubles. La función de recompensa es binaria: vale 1 cuando la expresión dentro de `<answer>` usa exactamente los números dados y alcanza el objetivo, y 0 en caso contrario. El autor documenta un hallazgo relevante: con un presupuesto de 1.024 tokens el modelo alcanzó un 61% y luego cayó al 48,5%, porque los intentos largos se truncaban, puntuaban 0 y el modelo aprendía que pensar no compensa; con 1.536 tokens la curva siguió subiendo.

## Capacidades

- Resolución de puzles aritméticos Countdown: alcanzar un objetivo con cuatro números dados usando +, −, ×, ÷ y cada número una sola vez.
- Razonamiento aritmético explícito: escribe los pasos intermedios de forma legible antes de dar la respuesta final.
- Autoverificación del cálculo: comprueba el resultado de sus propias operaciones (según los ejemplos de la model card).
- Generación de texto en inglés con formato de respuesta delimitado por etiquetas `<answer>`.
- Modo de pensamiento desactivado por diseño: no dispone de etiquetas think activas; todo el razonamiento se emite como texto plano.
- No soporta tool calling ni function calling de forma nativa.
- No está orientado a agentes multi-paso generales ni a tareas fuera de Countdown.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Demostración didáctica de RL: reproducir el salto del 1,0% al 69,5% en una sola GPU en una hora sirve para ilustrar en clase o en un artículo cómo GRPO enseña a razonar a un modelo diminuto, con la receta completa publicada.
- Oponente o tutor de puzles aritméticos: al escribir cada paso, un estudiante puede seguir (y detectar) su razonamiento, lo que lo hace útil en aplicaciones educativas de cálculo mental.
- Banco de pruebas de ideas de RL: cambiar la recompensa, el presupuesto de tokens o el esquema de entrenamiento y observar qué rompe, aprovechando que el kit completo (configuraciones, entorno, recompensa) es abierto.
- Generación de ejercicios Countdown verificables: el modelo puede producir expresiones solución que un script comprueba automáticamente, útil para generar bancos de puzles con solución.
- Evaluación de infraestructura de entrenamiento en local: sirve como carga de trabajo mínima y realista para validar pipelines de GRPO con surogate en GPUs consumer o de gama profesional.
- Investigación sobre presupuesto de tokens y truncamiento: el "token-budget scar" documentado convierte al modelo en un caso de estudio reproducible sobre cómo el truncamiento penaliza el razonamiento largo.
- Prototipado de asistentes aritméticos offline: al ejecutarse sobre un modelo de 0,8B, puede desplegarse en entornos con recursos muy limitados para tareas acotadas de cálculo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / paso | Puzles resueltos (200 retenidos) |
|---|---|
| Qwen3.5-0.8B base | 1,0% |
| corvex-0.8b, paso 20 | 61,5% |
| corvex-0.8b, paso 40 | 54,0% |
| corvex-0.8b, paso 60 | 62,0% |
| corvex-0.8b, paso 80 (versión publicada) | 69,5% |

Comprobación externa con `transformers` + `peft` sobre los primeros 24 puzles retenidos: 0% → 66,7%. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. El autor señala además que los puzles de cuatro números siguen siendo difíciles: 5 de 12 resueltos frente a 11 de 12 en los de tres números dentro de la comprobación de 24 puzles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (0,8B) es previsible que quepa en GPUs consumer con cuantización, aunque el autor no publica cifras.
- GPU de entrenamiento documentada: una NVIDIA L40S, con entrenador e inferencia compartiendo la tarjeta (modo `grpo-colocate`).
- GPU recomendadas: cualquier GPU con suficiente memoria para un modelo de 0,8B; el autor solo cita la L40S para el entrenamiento.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; el tamaño del modelo base lo hace plausible, pero no hay datos publicados.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); el servidor de surogate ya gestiona las secuencias de parada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Secuencias de parada: `<|endoftext|>` y `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Resultado | Licencia |
|---|---|---|---|---|
| corvex-0.8b (ct-08) | 0,8B | Countdown aritmético | 1,0% → 69,5% | Apache 2.0 |
| mantix-0.8b (ct-08) | 0,8B | Peticiones de teléfono → llamadas a función | 74,2% → 85,3% | No disponible |
| sentrikat-0.8b (ct-08) | 0,8B | Guardia de política de contenido | 54,4% → 78,1% | No disponible |
| spinnex-0.8b (ct-08) | 0,8B | Documentos → JSON | 67,6% → 87,8% | No disponible |

Los tres comparables pertenecen a la misma "action fleet" del autor y comparten el modelo base Qwen3.5-0.8B, por lo que la comparación es directa en tamaño y metodología, aunque cubren tareas distintas. No se dispone de comparación con modelos de propósito general de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo resuelve puzles Countdown; no es un modelo matemático general ni un asistente de propósito general.
- Los puzles de cuatro números siguen siendo difíciles (5 de 12 frente a 11 de 12 en los de tres números en la comprobación de 24 puzles).
- Resultados de una sola ejecución y una sola semilla; no hay validación independiente de los benchmarks (marcados como no verificados).
- El presupuesto de tokens es crítico: con 1.024 tokens el rendimiento se degradó (61% → 48,5%) por truncamiento de intentos largos; debe usarse el mismo presupuesto de 1.536 tokens que en entrenamiento.
- Requiere el prompt de sistema específico del entorno Countdown y `enable_thinking=False`; desviarse de esa configuración puede degradar el comportamiento.
- Idiomas: solo inglés según la model card.
- Riesgo de alucinación aritmética fuera de la distribución de entrenamiento (puzles con más números, operaciones distintas o formatos no vistos).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan evaluaciones de sesgo ni de seguridad.
- El adaptador debe combinarse con el modelo base Qwen/Qwen3.5-0.8B; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/corvex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno Countdown (prompt de sistema): https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Documentación del kit Countdown: https://docs.surogate.ai/engine/examples/kits/countdown/
- Perfil del autor: https://huggingface.co/cetusian
- Unidades relacionadas: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
