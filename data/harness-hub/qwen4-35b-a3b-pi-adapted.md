# harness-hub/Qwen4-35B-A3B-pi-adapted

## Resumen

`harness-hub/Qwen4-35B-A3B-pi-adapted` es un adaptador LoRA publicado por harness-hub sobre el modelo base `Qwen/Qwen4-35B-A3B`, diseñado para funcionar como modelo motor del agente de programación `pi` (earendil-works) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). El adaptador se entrenó con aprendizaje por refuerzo en TRL (GRPO y async-GRPO) sobre los tres niveles de esfuerzo a la vez, con una penalización de longitud escalada según el esfuerzo.

El objetivo del adaptador no es aumentar la precisión bruta, sino reducir el coste de resolución de tareas: mantiene la precisión del modelo base dentro del ruido estadístico en todos los niveles de esfuerzo y reduce el número de tokens de salida y de llamadas a herramientas por intento resuelto (entre un 9 y un 11 % menos de tokens en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro).

Es relevante ahora porque los agentes de código autónomos consumen volúmenes muy altos de tokens por tarea, y un adaptador específico de arnés (harness) que recorta el coste sin degradar la precisión permite ejecutar agentes de larga duración con ventanas de contexto de 256k tokens de forma más económica, sin cambiar el modelo base ni el flujo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen4-35B-A3B; arquitectura del base no detallada en la información disponible (el nombre indica MoE con 35B totales y 3B activos) |
| Parametros totales | No disponible (el adaptador es LoRA; el base se identifica como 35B-A3B) |
| Parametros activos | No disponible (el sufijo A3B del base sugiere 3B activos, sin confirmación en la ficha) |
| Longitud de contexto | 262 144 tokens (256k), según la configuración de evaluación y de servicio |
| Tipos de cuantizacion | GGUF Q8_0 (versión fusionada publicada en `harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF`); el adaptador LoRA se sirve en BF16 y se fusiona en float32 antes de convertir a BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q8_0 en el repositorio fusionado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (rango máximo 32 en la configuración de servicio de vLLM) que se aplica sobre `Qwen/Qwen4-35B-A3B` (revisión `849378c8`). El adaptador es único y sirve para los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`), que se seleccionan por petición mediante `chat_template_kwargs.reasoning_effort` con el pensamiento activado.

El entrenamiento se realizó con aprendizaje por refuerzo en TRL usando GRPO y async-GRPO, optimizando los tres niveles de esfuerzo simultáneamente con una penalización de longitud escalada a cada nivel. En la evaluación, el adaptador se fusiona en los pesos base mediante `W + (alpha / r) · B·A` en float32 y se vuelve a convertir a BF16, la misma fusión empleada en la publicación GGUF. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto orientada a tareas de agente de programación (edición de código, ejecución de comandos, resolución de incidencias en repositorios).
- Razonamiento con nivel de esfuerzo configurable (`low`, `high`, `xhigh`) mediante etiquetas think y el parámetro `reasoning_effort`.
- Soporte de tool calling y function calling: la configuración de servicio usa `--enable-auto-tool-choice`, parser de llamadas `qwen3_xml` y parser de razonamiento `qwen3`.
- Ejecución de agentes multi-paso: las evaluaciones permiten hasta 100 pasos de agente por intento.
- Ventana de contexto larga de 256k tokens, con hasta 64k tokens de salida por llamada al modelo.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agente de programación autónomo en terminal: el adaptador está entrenado específicamente para el arnés `pi` y reduce el número de llamadas a herramientas por tarea resuelta (7-8 % menos en Terminal-Bench 2.1 y 9-17 % menos en SWE-bench Pro), lo que abarata la ejecución de tareas de larga duración con hasta 100 pasos.
- Resolución de incidencias en repositorios grandes: con 256k tokens de contexto puede cargar árboles de proyecto extensos y ficheros relacionados; en SWE-bench Pro (hard 51) mantiene la precisión del base (69,3 % en `high`, 84,3 % en `xhigh`) usando entre un 19 y un 33 % menos de tokens de salida.
- Integración en pipelines de CI/CD para corrección automática de fallos: el soporte de tool calling y de parser `qwen3_xml` permite invocar comandos y aplicar parches dentro de un flujo automatizado, con el nivel de esfuerzo ajustable según el presupuesto de cómputo.
- Servicio multi-nivel de razonamiento con un solo adaptador: un único despliegue en vLLM con `--enable-lora` y `--max-lora-rank 32` atiende peticiones en `low`, `high` y `xhigh`, de modo que se puede enrutar por dificultad sin mantener tres adaptadores distintos.
- Evaluación comparativa de coste por tarea resuelta: el adaptador está pensado para medir precisión frente a tokens y llamadas a herramientas; sirve como referencia en estudios de eficiencia de agentes con el mismo arnés y la misma configuración.
- Despliegue local con llama.cpp: la versión fusionada Q8_0 en GGUF permite ejecutar el modelo fuera de un clúster con GPU, útil para pruebas de integración del arnés `pi` en máquinas de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card, bajo `pi` 1.8.0, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada y límite de 100 pasos, en HF Sandboxes con acceso a internet. Base y adaptador se ejecutaron con las mismas condiciones, 3 ejecuciones por tarea y emparejamiento por tarea.

| Benchmark | Esfuerzo | avg@3: base → adaptador | Diferencia [IC 95 %] | Tokens de salida por intento resuelto | Llamadas a herramientas por intento resuelto | Tareas (calificadas / ambos resuelven) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 66,9 % → 62,4 % | −4,5 [−10,7; +1,9] | 13,7k → 12,5k (0,91×) | 26 → 24 (0,93×) | 86 / 63 |
| Terminal-Bench 2.1 | high | 67,2 % → 68,6 % | +1,4 [−4,3; +6,8] | 14,3k → 12,9k (0,90×) | 27 → 24 (0,92×) | 86 / 67 |
| Terminal-Bench 2.1 | xhigh | 74,8 % → 76,4 % | +1,6 [−3,7; +6,8] | 37,4k → 33,4k (0,89×) | 43 → 40 (0,92×) | 86 / 71 |
| SWE-bench Pro (hard 51) | low | 66,0 % → 65,0 % | −1,0 [−8,5; +6,9] | 25,2k → 16,9k (0,67×) | 52 → 46 (0,87×) | 51 / 42 |
| SWE-bench Pro (hard 51) | high | 69,3 % → 69,3 % | ±0,0 [−7,8; +8,5] | 26,0k → 18,8k (0,72×) | 54 → 45 (0,83×) | 51 / 42 |
| SWE-bench Pro (hard 51) | xhigh | 84,3 % → 84,3 % | ±0,0 [−5,2; +5,2] | 47,7k → 38,7k (0,81×) | 84 → 76 (0,91×) | 51 / 45 |

Notas de la evaluación: `avg@3` es la tasa media de resolución sobre las 3 ejecuciones en las tareas calificadas para ambos modelos; el intervalo es un bootstrap sobre tareas. Los tokens de salida y las llamadas a herramientas son medias sobre intentos resueltos en las tareas que ambos modelos resuelven en ese esfuerzo; los tokens de salida incluyen el razonamiento. Los fallos de infraestructura se repitieron y los que no se completaron se excluyeron en ambos lados; los timeouts del agente cuentan como fallo.

Dato destacado de la model card: en SWE-bench Pro (hard 51), el adaptador en esfuerzo `high` usa un 21 % menos de tokens de salida que el modelo base en `low` y mantiene la precisión del base en `high` (69,3 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base se identifica como 35B-A3B; con cuantización Q8_0 (GGUF publicado) el peso rondaría decenas de GB, pero no se publica una cifra de VRAM.
- GPU recomendadas: no especificadas por el autor. La evaluación se realizó con vLLM 0.35.0rc1.dev384 y transformers 5.25.1 sobre el modelo base en BF16, lo que requiere GPU de clase centro de datos (A100/H100) para pesos sin cuantizar; no se detalla el hardware exacto.
- GPU de consumo: no confirmado. La existencia de una versión GGUF Q8_0 fusionada sugiere despliegue con llama.cpp, pero el tamaño de 35B en Q8_0 excede la VRAM de tarjetas de consumo habituales.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules qwen4-pi=./qwen4-pi`, `--tokenizer-mode hf`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3` y `--max-model-len 262144`; llama.cpp mediante el GGUF Q8_0 fusionado de `harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF`.
- Latencia y throughput estimados: no disponible. Solo se publican métricas de coste por tarea resuelta (tokens de salida y llamadas a herramientas), no latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `harness-hub/Qwen4-35B-A3B-pi-adapted` (este) | Adaptador LoRA sobre base 35B-A3B | 256k tokens | SWE-bench Pro hard 51: 65,0 / 69,3 / 84,3 % en low/high/xhigh; Terminal-Bench 2.1: 62,4 / 68,6 / 76,4 % | Apache 2.0 | Hugging Face, repositorio LoRA y GGUF Q8_0 |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales, sufijo A3B | 256k tokens en la evaluación | SWE-bench Pro hard 51: 66,0 / 69,3 / 84,3 %; Terminal-Bench 2.1: 66,9 / 67,2 / 74,8 % | No disponible en la información proporcionada | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa publicada es con el modelo base: la precisión es equivalente dentro de los intervalos de confianza en los tres niveles de esfuerzo, y la diferencia está en el coste (tokens de salida y llamadas a herramientas por intento resuelto). No se han publicado comparaciones frente a otros agentes o adaptadores en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado específicamente con el arnés `pi` 1.8.0; su comportamiento fuera de ese arnés o con otras versiones no está verificado.
- La evaluación exige `--tokenizer-mode hf` en vLLM: sin esa opción, las versiones recientes de vLLM seleccionan su propio renderizador de Qwen4, con el que el adaptador no fue evaluado.
- En Terminal-Bench 2.1 con esfuerzo `low` la precisión baja 4,5 puntos (66,9 % → 62,4 %), aunque el intervalo de confianza incluye cero; conviene no asumir ganancia de precisión en ese nivel.
- Las métricas de coste se calculan sobre las tareas que ambos modelos resuelven, no sobre el total de tareas, por lo que la reducción de tokens no es directamente extrapolable a todos los escenarios.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- La licencia Apache 2.0 del adaptador no aclara en la información disponible las condiciones del modelo base sobre el que se aplica; es necesario revisar la licencia de `Qwen/Qwen4-35B-A3B` antes de uso comercial.
- El repositorio del adaptador tiene un tamaño de 0,0 GB, coherente con un LoRA de bajo rango; no incluye los pesos base y requiere descargar `Qwen/Qwen4-35B-A3B` por separado.
- La fusión del adaptador en los pesos base debe hacerse en float32 antes de convertir a BF16, tal como se describe, para reproducir los resultados publicados.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF Q8_0 fusionada: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF
- Blog post del autor: https://huggingface.co/blog/qwen4-harness-adapters
- Visualización interactiva de precisión frente a coste: https://harness-hub-harness-adapters-figures.static.hf.space/pareto-anim.html
- Arnés `pi`: https://github.com/earendil-works/pi
