# BurnyCoder/occam-rl-chain-occam-seed17

## Resumen

`BurnyCoder/occam-rl-chain-occam-seed17` es un adaptador LoRA de aprendizaje por refuerzo (RL) entrenado sobre el modelo base `Qwen/Qwen3.5-0.8B`, publicado por el usuario BurnyCoder. No es un modelo independiente, sino un adaptador PEFT en formato safetensors que modifica los pesos del modelo base para mejorar tareas de cálculo encadenado simple (sumas y restas de varios términos con salida en etiquetas `answer`).

El problema que aborda es el razonamiento aritmético paso a paso con verificación de respuesta en formato estructurado: el adaptador se entrenó con un juez (LLM-as-a-judge) y recompensas definidas por protocolo de experimentación, lo que permite estudiar cómo varía el comportamiento del modelo bajo señal de RL. La model card documenta métricas de entrenamiento (229/256 respuestas correctas, 252/256 de precisión estricta en cuatro términos) y advertencias sobre la validez del juez.

Su relevancia es metodológica y experimental, no de producción: se trata de un "seed" exploratorio (seed 17) con fines de reproducibilidad de un protocolo de RL publicado en GitHub. El modelo base Qwen3.5-0.8B tiene 0,8B parámetros, y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B en el modelo base; adaptador LoRA adicional (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el transformer denso `Qwen/Qwen3.5-0.8B`. El entrenamiento es de RL con un juez LLM-as-a-judge: la model card indica que Occam completó 64 actualizaciones en 60,2 minutos de entrenamiento, con un mínimo de 4124 MiB de memoria libre de GPU muestreada, 0 respuestas agotaron el contexto y 192 tensores modificados con gradiente positivo en 64/64 pasos. El protocolo completo y las comparativas están publicados en el repositorio de GitHub del autor (`occams-razor-reinforcement-learning-llm-as-a-judge`), con amendement 005 dedicado a esta variante de cadena.

Los datos de entrenamiento son 256 muestras del benchmark interno "Chain Sum"; 229/256 respuestas fueron correctas, 174/256 recibieron bonus, 12/64 grupos tuvieron recompensa variable y 10/64 tuvieron variación del bonus. El autor advierte de que el juez de entrenamiento no calificó (15/63 llamadas al juez inválidas, afectando a 52/226 muestras elegibles) y de que la señal de recompensa fue casi constante (puntuaciones pagadas idénticas en 0/64 grupos entre respuestas correctas elegibles), lo que limita el valor de la señal RL.

## Capacidades

- Generación de texto con razonamiento aritmético encadenado: suma y resta de cuatro términos con pasos intermedios entre `$...$` y respuesta final en etiquetas `answer`.
- Formato de salida estructurado: `<answer>91</answer><|im_end|>`.
- Precisión estricta reportada de 252/256 en problemas de cuatro términos.
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el multi-paso se limita a la cadena aritmética del prompt.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: adaptador experimental de RL para reproducibilidad de protocolo, no orientado a uso general.

## Casos de uso

- Reproducción de experimentos de RL con juez LLM: el adaptador permite reentrenar o comparar la variante "Occam" del protocolo 005 con los pesos y métricas publicados.
- Estudio de señal de recompensa en RL: los indicadores de recompensa varían en solo 12/64 grupos, lo que lo convierte en un caso práctico para analizar colapso de señal de recompensa y ruido del juez.
- Evaluación de précisión aritmética de bajo coste: ejecutar los 256 problemas de "Chain Sum" en una GPU de consumo (el entrenamiento usó ~4 GB de VRAM) para medir tasas de acierto con diferentes LoRA seeds.
- Investigación sobre formato de salida: útil para medir cómo el entrenamiento RL modifica la adherencia a plantillas de respuesta estructurada (<answer>...</answer>).
- Docencia de PEFT y LoRA: ejemplo completo y reproducible de adaptador pequeño (0,1 GB) con métricas de entrenamiento trazables.
- Prototipado de pipelines de evaluación automática: el ejemplo held-out (`51 - 11 + 37 + 14 → 91`) permite construir tests unitarios mínimos para validar inferencia de adaptadores PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son del benchmark interno "Chain Sum":

| Métrica | Resultado |
|---|---|
| Correctas (Occam) | 229/256 |
| Bonus pagado | 174/256 |
| Grupos con recompensa variable | 12/64 |
| Grupos con bonus variable | 10/64 |
| Grupos con bonus variable entre respuestas correctas | 1/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Precisión estricta de cuatro términos | 252/256 |
| Respuestas con envío válido | 253/256 |
| Último entero correcto (diagnóstico laxo) | 231/256 |
| Llamadas al juez inválidas | 15/63 |
| Grupos con éxito y fallo estricto | 11 (9 con entero erróneo etiquetado junto a uno correcto) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,1 GB; sumado al modelo base de 0,8B en bf16, aproximadamente 1,6–2 GB de pesos más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; el entrenamiento reportó un mínimo de 4124 MiB libres.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070, RTX 4090 y similares.
- Opciones de despliegue: PEFT sobre Transformers; conversión a GGUF/llama.cpp u Ollama no documentada para este adaptador; vLLM con soporte de adaptadores LoRA (no verificado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/occam-rl-chain-occam-seed17` | 0,8B base + LoRA | no disponible | 252/256 estricta en Chain Sum | apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8B | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otros seeds Occam del mismo protocolo | 0,8B base + LoRA | no disponible | no disponibles aquí | apache-2.0 | GitHub del autor / Hugging Face |

## Limitaciones y advertencias

- El juez de entrenamiento no calificó según el propio autor: 15/63 llamadas al juez inválidas afectando a 52/226 muestras elegibles. La señal RL puede estar sesgada.
- Entre respuestas correctas elegibles, las puntuaciones pagadas no variaron en 0/64 grupos; la señal de ventaja es prácticamente nula en la mayoría de grupos.
- No está diseñado para uso general: es un adaptador experimental de seed único (17) con 256 muestras de entrenamiento.
- Riesgo de alucinación en tareas fuera de la distribución de sumas y restas encadenadas de cuatro términos; no se documenta comportamiento en otro tipo de prompt.
- Longitud de contexto e idiomas no documentados; no asumir capacidades multilingües.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar además la licencia del modelo base Qwen3.5-0.8B.
- El tamaño del repo (0,1 GB) y los tags indican un artefacto de investigación; no existe histórico de descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta).
- No se documentan formatos cuantizados del adaptador ni roadmap de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed17
- Protocolo (amendement 005, Chain Sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
