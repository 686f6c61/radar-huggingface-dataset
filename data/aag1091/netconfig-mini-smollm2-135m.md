# aag1091/netconfig-mini-smollm2-135m

## Resumen

NetConfig Mini · SmolLM2-135M es un adaptador LoRA de rango 16 entrenado sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por Avinash Gosavi (aag1091) como parte del proyecto NetConfig. Su propósito es estudiar la planificación de VLAN sobre una simulación sintética de cuatro puertos, generando planes en JSON a partir de una petición, instrucciones y el estado de los puertos. No es un modelo de propósito general, sino un experimento de investigación en automatización de redes con modelos de lenguaje pequeños (SLM).

El adaptador se entrenó con Unsloth durante una época sobre 768 prompts sintéticos. El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parámetros. La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con resultados publicados por el propio autor que muestran un rendimiento bajo (16,7 % de planes correctos en 192 casos de desarrollo), por lo que debe interpretarse como material de estudio y no como una herramienta lista para producción.

El autor declara explícitamente que el adaptador es solo para investigación offline y que nunca deben aplicarse sus predicciones a un dispositivo real. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 135 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion GGUF/AWQ segun su propia documentacion) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) via PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. El adaptador es un LoRA de rango 16 entrenado con Unsloth durante una época sobre 768 prompts sintéticos. Cada prompt incluye una petición, instrucciones y el estado de los puertos; la salida esperada es un plan JSON con códigos numéricos: 0 significa sin cambios, 8 significa pedir aclaración, y el resto de códigos suman las acciones requeridas (1 datos, 2 voz, 4 troncal). El software que envuelve al modelo enlaza los valores y comprueba la autorización por separado.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que los prompts tienen un atajo de redacción "voice-first" y que el modelo base sin ajustar no tiene puntuación verificada. Los archivos de configuración y predicciones están en `run_manifest.json` y `eval-unsloth-smollm2-135m.json`.

## Capacidades

- Generación de texto en formato JSON estructurado para planes de configuración de red (VLAN sobre simulación de cuatro puertos).
- Emisión de códigos de acción numéricos (0 sin cambios, 8 pedir aclaración, suma de 1/2/4 según acciones).
- Detección de casos que requieren aclaración (aunque con una tasa muy alta de falsos positivos: 160 de 192 casos innecesarios).
- Capacidad multilingüe: no disponible (los idiomas no están documentados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación académica sobre planificación de VLAN con SLM: el adaptador sirve como punto de partida para estudiar cómo modelos de 135 M parámetros abordan tareas de configuración de red estructurada, comparando resultados con el modelo base sin ajustar.
- Evaluación de estrategias de aclaración: el autor publica una tasa de 160/192 aclaraciones innecesarias, lo que convierte al adaptador en un caso de estudio sobre cuándo un modelo debe pedir más información en lugar de actuar.
- Reproducción de experimentos de LoRA con Unsloth: el repositorio incluye `run_manifest.json` y `eval-unsloth-smollm2-135m.json`, útiles para replicar el entrenamiento y las predicciones greedy.
- Benchmark de agentes de red en entornos simulados: el proyecto NetConfig publica un estudio de incidentes con cuatro modelos y un repositorio `netconfig-openenv` para compartir resultados de agentes.
- Desarrollo de pipelines de validación offline: el adaptador puede integrarse en un entorno de pruebas que verifique JSON válido (192/192 en el conjunto de desarrollo) antes de pasar a un modelo mayor.
- Estudio de alucinación y sobre-aclaración en modelos pequeños: la brecha entre 192/192 JSON válido y 32/192 planes correctos es un ejemplo medible de coherencia sintáctica sin corrección semántica.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 192 casos de desarrollo (predicciones greedy verificadas por replay independiente):

| Check | Resultado |
|---|---:|
| JSON plan válido | 192/192 |
| Plan correcto | 32/192 (16,7 %) |
| Aclaración innecesaria | 160/192 |
| Planes de edición propuestos | 0/192 |

El autor señala que solo 32 peticiones necesitaban aclaración y que el modelo nunca intentó una edición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

La model card incluye además una tabla comparativa de resultados de NetConfig YANG · Inkling 2 Mini (modelo distinto, no este adaptador) sobre 648 casos públicos de Stateful Bench v0.2.0, con checkpoints v71, v98, v143, v247-control, v247-blend, v270 y v371. Esos datos corresponden a otro modelo y no deben atribuirse a NetConfig Mini · SmolLM2-135M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135 M parámetros en fp16 el modelo base ocupa aproximadamente 270 MB, más el adaptador LoRA de rango 16 (tamaño exacto no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por el tamaño del modelo; también cabe en CPU.
- Cabe en consumer GPU: sí, con margen amplio; incluso en GPUs integradas o en CPU.
- Opciones de despliegue: PEFT + Transformers (código de carga publicado en la model card), llama.cpp/Ollama para el modelo base con el adaptador fusionado, vLLM y TGI para el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig Mini · SmolLM2-135M | 135 M (base) + LoRA r16 | No disponible | 32/192 planes correctos (16,7 %) | Apache-2.0 | Hugging Face (PEFT) |
| SmolLM2-135M-Instruct (base) | 135 M | No disponible en esta ficha | Sin puntuación verificada según el autor | Apache-2.0 | Hugging Face |
| NetConfig YANG · Inkling 2 Mini | No disponible | No disponible | 83,3 %–94,3 % en YANG (300 casos) según checkpoint | No disponible | Resultados publicados en GitHub |
| Modelos SLM comparables (p. ej. Qwen2.5-0.5B-Instruct) | 500 M | No disponible en esta ficha | No evaluado en esta tarea | Apache-2.0 | Hugging Face |

La comparación con modelos de propósito general no es directa porque NetConfig Mini está especializado en una tarea sintética de VLAN y no se ha evaluado en benchmarks estándar. El propio autor advierte que el modelo base sin ajustar no tiene puntuación verificada, por lo que no se puede afirmar que el adaptador mejore al base.

## Limitaciones y advertencias

- El autor declara explícitamente: "Offline research only. Never apply predictions to a device." No debe usarse para configurar dispositivos reales.
- Tasa de aclaración innecesaria muy alta (160/192), lo que indica sobre-conservadurismo del adaptador.
- Nunca propuso planes de edición (0/192), pese a que el formato de códigos lo permite.
- Solo 32/192 planes correctos (16,7 %), lo que limita su utilidad práctica incluso en simulación.
- El modelo base sin ajustar no tiene puntuación verificada, por lo que no hay evidencia publicada de que el LoRA mejore al base.
- Los prompts de entrenamiento tienen un atajo de redacción "voice-first" que puede sesgar el comportamiento.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no documentada en esta ficha.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base y el contexto de investigación offline deben respetarse.
- Los resultados de la tabla de NetConfig YANG · Inkling 2 Mini corresponden a otro modelo y no son aplicables a este adaptador.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Autor: https://www.avinashgosavi.com/about/
- Perfil en Hugging Face: https://huggingface.co/aag1091
- Estudio de incidentes con cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Repositorio netconfig-openenv (issues): https://github.com/aag1091-alt/netconfig-openenv/issues/1
- Repositorio netconfig-slm (estudio edge): https://github.com/aag1091-alt/netconfig-slm
- Evaluación completa y limitaciones (README en commit): https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/blob/0a6521f65309e6f8db540394b8f4c32525ae2758/README.md
- Resultados y método de Stateful Bench: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md
- Tabla de puntuaciones CSV: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv
