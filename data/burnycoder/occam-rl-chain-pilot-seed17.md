# BurnyCoder/occam-rl-chain-pilot-seed17

## Resumen

`occam-rl-chain-pilot-seed17` es un adaptador LoRA de aprendizaje por refuerzo publicado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un experimento piloto ("Chain Sum · Pilot", semilla 17) dentro de una línea de investigación sobre entrenamiento por RL con un juez LLM que evalúa no solo la corrección de la respuesta, sino también la parsimonia de la cadena de razonamiento (la "navaja de Occam" aplicada al razonamiento paso a paso).

El adaptador se entrenó durante 8 actualizaciones en 10,6 minutos sobre un único tipo de tarea de suma encadenada (`24 + 29 - 66 + 98`), con un mínimo de 3848 MiB de VRAM libre muestreada. Los resultados del piloto muestran 29/32 respuestas correctas, 24/32 con bonus pagado, recompensa variable en 3/8 grupos y 192 tensores modificados.

Su interés no es el rendimiento en producción, sino su valor como artefacto reproducible de investigación: documenta de forma transparente el protocolo, las métricas del juez, las limitaciones del juez (1/8 llamadas inválidas) y los propios resultados negativos. No debe confundirse con un modelo listo para uso general: es un checkpoint experimental de bajo alcance.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B; entrenado con RL |
| Parametros totales | 0,8B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B, cargado con la librería `peft`. El entrenamiento consistió en un piloto de 8 actualizaciones (10,6 minutos) con una tarea de "chain sum": dada una expresión aritmética encadenada, el modelo debe producir los pasos intermedios y la respuesta etiquetada con `<answer>...</answer>`.

La innovación técnica del proyecto es el uso de un juez LLM que asigna crédito no solo por la corrección final, sino por la economía de pasos en la cadena de razonamiento ("filosofía de la navaja de Occam"). El piloto registró 3/8 grupos con recompensa variable, 1/8 grupos donde el bonus variaba entre respuestas correctas, 8/8 con gradiente distinto de cero y 192 tensores modificados. Sin embargo, 1/8 llamadas al juez resultaron inválidas (afectando a 4/28 muestras candidatas elegibles), y el propio autor indica que "el juez de entrenamiento no calificó". No se especifica el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO convencional; el método es RL con recompensa del juez.

## Capacidades

- Generación de texto y razonamiento aritmético básico en el dominio acotado de sumas encadenadas con pasos intermedios.
- Producción de cadenas de paso a paso en formato LaTeX (`$a + b = c$`) con etiqueta final `<answer>`.
- Capacidad de mostrar razonamiento intermedio estructurado (pasos explícitos).
- No hay evidencia de soporte de tool calling, function calling ni modo agente en la información disponible.
- Capacidades multilingües: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Modo de razonamiento extendido o "thinking mode": no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Investigación en RL con juez LLM: reproducir el protocolo de la navaja de Occam sobre sumas encadenadas y comparar el crédito otorgado por corrección frente a corrección más parsimonia, usando los informes y registros del repositorio del autor.
- Estudio de fiabilidad de jueces LLM: analizar los fallos de parseo del juez (solo 1 de 4 pares que difieren por una línea en blanco se parseó) como caso práctico de sesgos de evaluación automática.
- Prototipado de adaptadores LoRA sobre modelos pequeños (0,8B) con presupuesto de VRAM reducido (menos de 4 GiB libres durante el entrenamiento) para validar pipelines de RL.
- Auditoría de experimentos reproducibles: utilizar los registros por adaptador (`results/chain/pilot`) para verificar trazabilidad de métricas y detección de artefactos de evaluación.
- Enseñanza de técnicas PEFT: ejemplo didáctico de cómo un adaptador sobre un modelo base compacto modifica 192 tensores en pocas actualizaciones.
- Validación de infraestructura de entrenamiento: dado que el piloto ocupa un mínimo de 3848 MiB, sirve como prueba de carga de una GPU concreta antes de lanzar experimentos mayores.

No se recomienda su uso en atención al cliente, generación de código, despliegue en producción ni tareas abiertas fuera del dominio de sumas encadenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son del propio piloto:

| Metrica | Valor |
|---|---|
| Respuestas correctas | 29/32 |
| Bonus pagado | 24/32 |
| Recompensa variable (grupos) | 3/8 |
| Bonus variable (grupos) | 3/8 |
| Entre correctas (grupos) | 1/8 |
| Gradiente > 0 | 8/8 |
| Tensores modificados | 192 |
| Llamadas al juez invalidas | 1/8 |
| Muestras elegibles afectadas | 4/28 |
| Respuestas con submission valida | 31/32 |
| Ultimo entero correcto (diagnostico laxo) | 30/32 |
| Minimo de VRAM libre muestreada | 3848 MiB |
| Duracion de entrenamiento | 10,6 minutos (8 actualizaciones) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia, un modelo base de 0,8B en float16 requiere aproximadamente 1,6 GB de pesos, más overhead de contexto y activaciones; el adaptador LoRA añade un tamaño mínimo (repositorio total de 0,1 GB).
- GPU recomendadas: no especificadas. El entrenamiento del piloto dejó un mínimo de 3848 MiB de VRAM libre, lo que sugiere un entorno con al menos 4-6 GB de VRAM disponibles.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12GB, RTX 4060 8GB o superiores; no se especifica una GPU concreta.
- Opciones de despliegue: PEFT/vLLM/TGI/llama.cpp/Ollama no se confirman en la información; el adaptador se carga con la librería `peft` sobre el modelo base. Para GGUF u Ollama habría que convertir el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-pilot-seed17 | 0,8B base + LoRA | No disponible | 29/32 en tarea piloto de chain sum | Apache-2.0 | Hugging Face, 55 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Adapters PEFT genéricos sobre Qwen 0,8B | 0,8B + LoRA | No disponible | No disponible | Variable | Hugging Face |

No se dispone de otros pilotos comparables con métricas publicadas en la información proporcionada. El propio autor menciona una comparación entre entrenamiento con bonus de parsimonia y entrenamiento solo por corrección (diferencia de 18,21 puntos porcentuales, que se reduce a 10,60 al aceptar dos formas exactas adicionales de escribir los pasos), pero sin modelos alternativos concretos.

## Limitaciones y advertencias

- Es un checkpoint piloto experimental (8 actualizaciones, 10,6 minutos), no un modelo pulido para uso general.
- El propio autor indica que "el juez de entrenamiento no calificó": 1/8 llamadas al juez fueron inválidas y el juez no parseó correctamente variantes que difieren por una línea en blanco (solo 1 de 4 pares).
- El juez puede cambiar el crédito de entrenamiento para aritmética idéntica, lo que introduce ruido en la señal de recompensa.
- El dominio es exclusivamente aritmético y de sumas encadenadas; no hay evidencia de capacidades generales de lenguaje, código o razonamiento abierto.
- Riesgo de alucinación: no evaluado; no hay métricas de calibración ni de robustez fuera de distribución.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingües.
- Licencia Apache-2.0: permite uso comercial del adaptador, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Los resultados negativos del estudio (fallos del juez, variabilidad de recompensa) deben tenerse en cuenta antes de reutilizar el método en producción.
- No se han publicado datos de benchmarks estándar ni requisitos de hardware detallados.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-pilot-seed17
- Protocolo del piloto: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/pilot
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión de límites del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
