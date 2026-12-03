# Christim/Inkling-2-Mini-Wordle-Low-Effort-LoRA

## Resumen

Inkling 2 Mini Wordle Low Effort LoRA es un adaptador LoRA de bajo rango (rank 32) publicado por Christim (Chrispine Kambimbi) sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador se ha entrenado mediante aprendizaje por refuerzo con ventajas relativas al grupo para jugar a Wordle con un esfuerzo de razonamiento bajo (0,2), igualando el rendimiento que el modelo sin entrenar alcanza con esfuerzo alto (0,9), y generando aproximadamente un 39% de los tokens.

El problema que aborda es concreto: reducir el coste computacional del razonamiento en una tarea de juego de palabras sin degradar la calidad de la solución. En lugar de aumentar el esfuerzo de pensamiento del modelo, el adaptador internaliza estrategias de juego mediante RL sobre un conjunto de 739 palabras inglesas de cinco letras, con 519 reservadas para entrenamiento y 150 para test ciego.

Es relevante como caso de estudio de ajuste fino eficiente con RL sobre modelos pequeños, y como ejemplo de cómo un adaptador de 1,5 GB puede modificar el comportamiento de razonamiento de un modelo base sin tocar sus pesos. No es una mejora general del modelo: es un adaptador especializado en una única tarea y un único formato de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre modelo base transformer multimodal Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 1,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens por turno (límite de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 32 y alpha 32 aplicado a todas las capas lineales del modelo base, con pesos en float32. Los pesos originales de Inkling 2 Mini no se modifican; el adaptador se carga por encima mediante PEFT. El modelo base es un transformer multimodal (la model card usa AutoModelForImageTextToText), aunque el adaptador solo se ha entrenado y evaluado para generación de texto en la tarea Wordle.

El entrenamiento usó aprendizaje por refuerzo con ventajas relativas al grupo: 32 palabras de entrenamiento por paso, 8 partidas por palabra, ventaja calculada como recompensa menos la media de las 8 partidas sobre la misma palabra, y pérdida de gradiente de política con muestreo por importancia sobre Tinker. La recompensa fue (7 − intentos) / 6 por victoria y 0 por derrota, menos un cargo solo de entrenamiento de 0,05 por cada 1.000 tokens por encima de 4.000 en un turno, con tope de 0,5 por partida. Se ejecutaron 32 pasos (unos 8.000 juegos), tasa de aprendizaje 1e-4, temperatura 1,0 y esfuerzo de pensamiento 0,2 en todas las partidas. El conjunto de datos fue una lista de 739 palabras comunes de cinco letras, dividida una sola vez en 519 de entrenamiento, 70 de comprobación de progreso y 150 de test; el adaptador nunca vio las palabras de test durante el entrenamiento.

## Capacidades

- Juego de Wordle en inglés con formato de prompt fijo: responde exactamente con una línea `Guess: <palabra>` de cinco letras.
- Razonamiento de bajo esfuerzo: alcanza el rendimiento del modelo sin entrenar a esfuerzo alto generando un 39% de los tokens.
- Interpretación de retroalimentación por letra (verde, amarillo, gris) y uso del historial de intentos previos.
- Generación de texto general: hereda las capacidades del modelo base Inkling 2 Mini, aunque el adaptador no las mejora.
- No se ha validado soporte de tool calling, function calling, agentes multi-paso ni capacidades multimodales con este adaptador.
- Capacidad multilingüe: no disponible (entrenado y evaluado solo en inglés).

## Casos de uso

- Investigación en RL para modelos pequeños: reproducir el experimento de reducir el esfuerzo de razonamiento mediante RL y comparar curvas de recompensa y uso de tokens en Tinker.
- Estudio de eficiencia de tokens: medir cómo un adaptador LoRA reduce el coste de inferencia en una tarea acotada y comparar con el modelo base a distintos niveles de esfuerzo.
- Benchmark de juego de palabras: usar el adaptador como referencia en evaluaciones de Wordle con 150 palabras de test y protocolo de 10 partidas por palabra.
- Docencia y divulgación: demostrar en un blog o curso cómo se entrena un adaptador con recompensas basadas en intentos y penalización de tokens.
- Pruebas de integración PEFT: validar la carga del adaptador con `PeftModel.from_pretrained` y comprobar la fidelidad del formato de prompt en pipelines propios.
- Análisis de robustez de formato: evaluar cómo el modelo respeta el contrato de salida `Guess: <palabra>` bajo distintos templates de chat y niveles de esfuerzo.

## Benchmarks y rendimiento

Resultados medidos sobre 150 palabras de test retenidas, 10 partidas por palabra (1.500 partidas por fila). La media de intentos cuenta una partida perdida como 7; menor es mejor. Intervalos del 95% sobre palabras.

| Modelo | Esfuerzo | Media de intentos | Resueltas | Tokens por partida |
|---|---|---|---|---|
| Inkling 2 Mini sin entrenar | 0,2 (bajo) | 4,38 (4,26–4,49) | 94,0% | 4.434 |
| Este adaptador | 0,2 (bajo) | 4,08 (3,96–4,19) | 97,2% | 5.356 |
| Inkling 2 Mini sin entrenar | 0,9 (alto) | 4,08 (3,96–4,20) | 95,3% | 13.746 |
| Este adaptador | 0,9 (alto) | 3,98 (3,86–4,10) | 96,3% | 15.051 |

A esfuerzo bajo el adaptador necesita 0,30 intentos menos que el modelo sin entrenar (intervalo pareado de 0,23 a 0,37 menos). Frente al modelo sin entrenar a esfuerzo alto, la diferencia pareada es de 0,00 intentos (−0,07 a +0,06), dentro del margen de 0,10 fijado antes del entrenamiento. Los tokens incluyen el razonamiento privado del modelo y cada turno se limitó a 16.384 tokens.

## Requisitos de hardware

- El adaptador pesa 1,5 GB en el repositorio; la VRAM total depende del modelo base Inkling 2 Mini, cuyas especificaciones no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible para el modelo base; el adaptador en sí es ligero y puede cargarse junto al base en GPU con memoria suficiente para este.
- Cabida en GPU de consumo: no disponible, condicionada al tamaño y cuantización del modelo base.
- Despliegue: PEFT con transformers (carga mediante `PeftModel.from_pretrained`); el autor advierte que el adaptador solo se ha probado en Tinker y no con PEFT, por lo que conviene validar las salidas. No hay datos de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor reporta 5.356 tokens por partida a esfuerzo bajo y 15.051 a esfuerzo alto, útil para estimar coste, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Wordle (esfuerzo bajo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Inkling 2 Mini) | LoRA rank 32, repo 1,5 GB | 16.384 tokens/turno | 4,08 intentos, 97,2% resueltas | Apache 2.0 | Hugging Face |
| Inkling 2 Mini sin entrenar | no disponible | no disponible | 4,38 intentos, 94,0% resueltas | Apache 2.0 | Hugging Face |
| Claude Fable 5.2 | no disponible | no disponible | mencionado en la model card sin cifras | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | mencionado en la model card sin cifras | propietaria | API |

No se dispone de cifras de los modelos Claude en la información proporcionada; la model card solo indica que aparecen en los vídeos de partidas de test sin publicar resultados numéricos.

## Limitaciones y advertencias

- Una sola tarea: el adaptador está ajustado al formato de Wordle descrito y no es una mejora general de Inkling 2 Mini.
- Una sola lista de palabras: entrenamiento y test provienen de las mismas 739 palabras; no se ha probado con secretos fuera de esa lista.
- Más tokens por turno: a esfuerzo bajo usa 1,21 veces los tokens por partida del modelo sin entrenar (intervalo 1,16–1,26, con el extremo superior por encima del límite de 1,25 fijado) y 1,29 veces por turno.
- El empate con esfuerzo alto depende del límite de 16.384 tokens por turno, que truncó el 3,8% de los turnos del modelo sin entrenar a esfuerzo alto.
- Una sola semilla de entrenamiento y una sola ejecución de test.
- Solo se ha probado en Tinker; el autor recomienda verificar las salidas antes de confiar en el adaptador vía PEFT.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Licencia Apache 2.0 con sujeción adicional a la Model Acceptable Use Policy de Thinking Machines; revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Christim/Inkling-2-Mini-Wordle-Low-Effort-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog del autor: https://chriskambimbi.github.io/low-effort-wordle/
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
