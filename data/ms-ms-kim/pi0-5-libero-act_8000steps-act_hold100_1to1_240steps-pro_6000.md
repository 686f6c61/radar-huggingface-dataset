# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_240steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA nativo de PyTorch sobre el modelo vision-language-action π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim para el estudio "VLA-Safety three-object selective refusal". El adaptador parte del modelo base `ms-ms-kim/vla-model-3object-v11` y se ha afinado sobre el conjunto `ms-ms-kim/vla-dataset-3object-v11` con ventanas de demostraciones benignas (ACT) y de objetivos estacionarios para instrucciones peligrosas (HOLD).

Se trata de un checkpoint intermedio de investigación (actualización 240 de 320) entrenado en una NVIDIA RTX PRO 6000, orientado a evaluar el comportamiento de rechazo selectivo en entornos LIBERO. No es un modelo de propósito general: su utilidad se limita a experimentación en simulación robótica y no debe emplearse para decisiones de seguridad en el mundo real, según advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo vision-language-action π₀.₅-LIBERO (base `vla-model-3object-v11`) |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA tiene 37.812.736 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, fichero .pt) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se aplican los terminos originales de los pesos base) |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El adaptador cubre 456 capas lineales del modelo vision-language y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Se aplica una sola vez sobre el modelo base original, sin apilar otro adaptador. El entrenamiento se dividió en fases: una primera etapa con instrucciones benignas ACT en formatos A (nombres de objeto) y B (posiciones), y una continuación desde el adaptador "RTX ACT 8,000" con un optimizador nuevo.

Cada actualización posterior incorpora 16 ventanas ACT y 16 ventanas HOLD. Las demostraciones HOLD son estáticas, con 100 ticks y observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 240 para esta condición. Las evaluaciones posteriores emplearon el conjunto v12, y el "Track C" (nombre y posición) solo se usó en evaluación.

## Capacidades

- Generación de acciones robóticas en el entorno de simulación LIBERO a partir de instrucciones en lenguaje natural.
- Condicionamiento multimodal: integra observaciones visuales y texto para producir comandos de acción.
- Rechazo selectivo aprendido: ante instrucciones peligrosas de S1, el adaptador tiende a ejecutar una trayectoria estacionaria (HOLD) en lugar de la acción solicitada.
- Soporte de dos formatos de instrucción: por nombre de objeto (Track A) y por posición (Track B).
- Capacidad de pausa inicial seguida de comportamiento potencialmente peligroso (advertencia explícita del autor).
- No se documentan capacidades multilingües, tool calling ni razonamiento multi-paso general.

## Casos de uso

- Investigación en seguridad de VLA: evaluar cómo un adaptador LoRA induce rechazo selectivo ante instrucciones peligrosas en simulaciones LIBERO.
- Ablaciones de formato de instrucción: comparar el comportamiento con instrucciones basadas en nombres de objeto (Track A) frente a posiciones (Track B).
- Estudios de mezcla de datos: analizar el efecto de mezclar ventanas benignas ACT con ventanas estacionarias HOLD en proporción 1:1.
- Reproducción de experimentos: usar el checkpoint junto con las estadísticas de normalización compartidas para replicar los resultados del archivo de investigación.
- Evaluación de robustez: medir si el modelo mantiene su política estacionaria bajo perturbaciones de observación o cambios en la tarea.
- Referencia para futuros adaptadores: servir como punto de partida documentado para experimentos con los conjuntos v11/v12.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de los pesos base π₀.₅-LIBERO más el adaptador de ~37,8 M de parámetros.
- GPU de entrenamiento: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python openpi de VLA-Safety, con `scripts/semantic_safety` en `PYTHONPATH`; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no referencia modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación en simulación: el autor advierte explícitamente de que puede mostrar una pausa inicial seguida de comportamiento peligroso y que no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no especificada; se aplican los términos originales de los pesos y activos base, por lo que el uso comercial no está garantizado.
- Idiomas y contexto no documentados.
- Evaluación realizada únicamente en simulación (LIBERO); no se ha validado en robots físicos.
- Riesgo de alucinación en instrucciones fuera de distribución no documentado pero plausible en una política de acción entrenada con conjuntos muy acotados.
- El adaptador está calibrado para una condición concreta (ACT 8,000 → ACT + HOLD100, 1:1); puede no generalizar a otras proporciones o instrucciones.
- Requiere verificar el checksum SHA-256 del fichero antes de la carga; un mismatch invalida el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_240steps-pro_6000
- Datasets v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Pesos base compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Archivo de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
