# harness-hub/Inkling-2-Mini-codex-adapted

## Resumen

Inkling-2-Mini-codex-adapted es un adaptador LoRA (PEFT) sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `harness-hub`. No es un modelo base nuevo, sino un ajuste fino mediante aprendizaje por refuerzo (GRPO asíncrono con TRL) para que el modelo funcione como motor de razonamiento detrás de Codex CLI de OpenAI, con esfuerzo de razonamiento `high` por defecto. El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador en safetensors.

El objetivo del adaptador es doble: mejorar la precisión en tareas de ingeniería de software agéntica y reducir drásticamente el coste computacional por tarea resuelta. Según la model card, en SWE-bench Pro (hard 51) el adaptador eleva el pass@3 del 66,0 % al 74,0 % y reduce un 33 % los tokens de salida y un 42 % los tokens de razonamiento por tarea resuelta bajo Codex CLI. En Terminal-Bench 2.1 mantiene la precisión (65,8 % frente a 64,6 %) con la mitad de tokens de razonamiento.

Es relevante ahora porque demuestra que un adaptador pequeño entrenado con RL puede hacer que un modelo agéntico sea más preciso y mucho más eficiente en tokens, lo que se traduce directamente en menor latencia y menor coste por tarea en pipelines de agentes de código. La licencia Apache 2.0 facilita su uso comercial, aunque hereda las limitaciones del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal del modelo base Inkling-2-Mini |
| Parámetros totales | No disponible (el adaptador ocupa 0,1 GB en safetensors) |
| Parámetros activos | No disponible |
| Longitud de contexto | 131 000 tokens (configuración de evaluación bajo Codex CLI) |
| Tipos de cuantización | No disponible en el repositorio (existe una versión GGUF separada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe variante GGUF publicada aparte |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Librería | peft |
| Pipeline | image-text-to-text |
| Técnica de entrenamiento | GRPO asíncrono con TRL |
| Tamaño del repositorio | 0,1 GB |
| Salida máxima por turno (evaluación) | 32 000 tokens |

## Arquitectura y entrenamiento

El adaptador se monta sobre `thinkingmachines/Inkling-2-Mini`, un modelo multimodal (pipeline `image-text-to-text`) cuyo detalle arquitectónico interno no se especifica en la información disponible. El adaptador en sí es un LoRA de bajo rango entrenado con aprendizaje por refuerzo, concretamente GRPO asíncrono mediante la librería TRL. Los tags del repositorio indican `async-grpo`, `lora`, `agents`, `codex` y `harness-adapter`, lo que confirma que el entrenamiento se orientó a comportamiento agéntico dentro del arnés Codex.

La innovación principal no está en la arquitectura, sino en el procedimiento de optimización: se entrena al modelo para resolver tareas de software con menos pasos y menos razonamiento, penalizando implícitamente la verbosidad. Según la model card, el adaptador logra un 16 % menos de llamadas a herramientas y un 16 % menos de turnos del modelo por tarea resuelta, además de reducir el tiempo por tarea de 22,7 a 17,7 minutos (−22 %). Todos los resultados se obtuvieron con Codex CLI 0.172.0, esfuerzo `high`, temperatura 1,0, contexto de 131k tokens y hasta 32k tokens de salida por turno, servido con vLLM nightly cargando el LoRA en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento de varios pasos orientado a tareas de ingeniería de software.
- Ejecución de tareas agénticas en terminal: el modelo emite comandos (`exec_command`), gestiona entrada estándar (`write_stdin`) y edita ficheros mediante `apply_patch`.
- Tool calling / function calling dentro del arnés Codex CLI.
- Uso eficiente de razonamiento: menos tokens de pensamiento por tarea resuelta que el modelo base.
- Capacidad multimodal heredada del modelo base (pipeline `image-text-to-text`), aunque no se documenta su uso en la evaluación.
- Soporte de contexto largo de hasta 131 000 tokens en la configuración evaluada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de resolución de issues en repositorios: el adaptador puede conectarse a Codex CLI para leer el repositorio, aplicar parches y ejecutar tests, resolviendo tareas de SWE-bench Pro con un 74,0 % de pass@3 y menos turnos que el modelo base.
- Automatización de tareas en terminal: gracias a su entrenamiento específico con `exec_command` y `write_stdin`, es adecuado para flujos que requieren inspeccionar sistemas, ejecutar scripts y corregir errores de forma iterativa.
- Reducción de coste en pipelines de CI/CD: al generar un 33 % menos de tokens de salida y un 42 % menos de razonamiento por tarea resuelta, disminuye el coste por ejecución en entornos con facturación por token.
- Asistente de parcheo de código en producción: integrable como motor de un agente que recibe una descripción de bug, localiza el fichero afectado y propone un parche verificable mediante tests.
- Migración y refactorización guiada por tests: el modelo puede iterar sobre fallos de test en Terminal-Bench 2.1 con la misma precisión que el base pero la mitad de razonamiento, lo que acelera ciclos de corrección.
- Evaluación comparativa de agentes: sirve como referencia para medir mejoras de eficiencia agéntica (tokens, turnos, llamadas a herramientas) frente al modelo base en el mismo arnés.
- Despliegue con vLLM como LoRA en tiempo de ejecución: permite servir el adaptador junto al modelo base sin duplicar pesos, útil en plataformas que atienden múltiples adaptadores.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo Codex CLI 0.172.0, esfuerzo `high`, temperatura 1,0, tres intentos por tarea:

| SWE-bench Pro (hard 51), 2 h por tarea | Inkling-2-Mini | Inkling-2-Mini-codex-adapted | Cambio |
|---|---|---|---|
| pass@3 (50 tareas) | 66,0 % | 74,0 % | +8,0 ± 12,3 puntos |
| avg@3 (50 tareas) | 46,7 % | 60,7 % | +14,0 ± 9,9 puntos |
| Tokens de salida por tarea resuelta (13 tareas) | 34,7k | 23,4k | −33 % [−39, −26] |
| Tokens de razonamiento por tarea resuelta | 23,5k | 13,7k | −42 % [−49, −35] |
| Tokens de salida visibles por tarea resuelta | 11,2k | 9,7k | −14 % [−25, −1] |
| Llamadas a herramientas por tarea resuelta | 55,5 | 46,4 | −16 % [−23, −9] |
| Turnos del modelo por tarea resuelta | 53,5 | 44,7 | −16 % [−23, −9] |
| Minutos por tarea resuelta (10 tareas) | 22,7 | 17,7 | −22 % [−30, −15] |

| Terminal-Bench 2.1, 1 h por tarea | Inkling-2-Mini | Inkling-2-Mini-codex-adapted | Cambio |
|---|---|---|---|
| pass@3 (79 tareas) | 64,6 % | 65,8 % | +1,3 ± 8,3 puntos |
| avg@3 (79 tareas) | 54,0 % | 55,3 % | +1,3 ± 5,2 puntos |
| Tokens de salida por tarea resuelta (31 tareas) | 14,9k | 8,3k | −44 % [−53, −36] |
| Tokens de razonamiento por tarea resuelta | 10,4k | 5,2k | −50 % [−60, −40] |
| Tokens de salida visibles por tarea resuelta | 4,5k | 3,1k | −31 % [−37, −24] |
| Llamadas a herramientas por tarea resuelta | 20,8 | 15,2 | −27 % [−36, −16] |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini, cuyos parámetros no se especifican en la información proporcionada.
- GPU recomendadas: no disponibles. La evaluación se sirvió con vLLM nightly, sin especificar el hardware utilizado.
- Compatibilidad con GPU de consumo: no disponible. Existe una variante GGUF publicada aparte, lo que sugiere viabilidad de ejecución con llama.cpp, pero no se confirman requisitos concretos.
- Opciones de despliegue: vLLM (LoRA en tiempo de ejecución, configuración usada en la evaluación), llama.cpp (vía la versión GGUF) y fusión del adaptador con PEFT para generar pesos completos.
- Latencia y throughput: la model card reporta 17,7 minutos por tarea resuelta en SWE-bench Pro (frente a 22,7 del base) bajo Codex CLI, incluyendo configuración del sandbox y calificación. No se publican métricas de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro pass@3 | Terminal-Bench 2.1 pass@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted | No disponible (adaptador LoRA de 0,1 GB) | 131k (evaluación) | 74,0 % | 65,8 % | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Inkling-2-Mini (base) | No disponible | 131k (evaluación) | 66,0 % | 64,6 % | No disponible en la información | Hugging Face |
| Otros adaptadores agénticos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base. No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado específicamente para Codex CLI 0.172.0 con esfuerzo `high`, temperatura 1,0 y un conjunto concreto de herramientas (`exec_command`, `write_stdin`, `request_user_input`, `apply_patch`); su comportamiento fuera de ese arnés no está validado.
- Los resultados tienen intervalos de confianza amplios: ±12,3 puntos en pass@3 de SWE-bench Pro y ±8,3 en Terminal-Bench 2.1, por lo que la mejora en precisión debe interpretarse con cautela.
- La mejora en Terminal-Bench 2.1 es pequeña (+1,3 puntos) y podría no ser significativa; la ganancia principal allí es de eficiencia, no de precisión.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni cobertura idiomática; estos aspectos dependen del modelo base y no están detallados.
- La comparación de tiempos en Terminal-Bench 2.1 se descarta por el autor debido a reintentos de streaming del modelo base, lo que indica sensibilidad del arnés a problemas de conexión.
- El repositorio tiene 0 descargas y solo 2 likes, por lo que no hay evidencia de uso en producción ni validación independiente.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se especifica en la información disponible.
- El adaptador no incluye los pesos completos; requiere cargar el modelo base y aplicar el LoRA, lo que añade complejidad operativa frente a un modelo fusionado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Versión GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Codex CLI: https://github.com/openai/codex
- TRL (librería de entrenamiento): no disponible enlace específico en la información proporcionada
- Paper o blog técnico: no disponible
- Demo: no disponible
