# harness-hub/Qwen3.8-27B-hermes-adapted-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-GGUF es la conversión a formato GGUF de un adaptador LoRA entrenado mediante aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.8-27B. Lo publica el usuario harness-hub y está pensado para su uso con llama.cpp. El adaptador se entrenó dentro del entorno Hermes Agent, un harness de agentes de NousResearch, con el objetivo de mejorar el comportamiento del modelo en tareas de ingeniería de software y uso de terminal.

El problema que aborda es concreto: mejorar la tasa de éxito de un agente autónomo en tareas de resolución de bugs (SWE-bench Pro) y operación de terminal (Terminal-Bench 2.1), reduciendo además el número de turnos y de tokens generados por tarea. Según la model card, el adaptador pasa del 29,4% al 43,1% en SWE-bench Pro (hard 51) y del 44,7% al 58,8% en Terminal-Bench 2.1 respecto al modelo base, con menos del 40% de los turnos del base en las tareas que ambos resuelven.

Es relevante ahora porque permite ejecutar localmente, vía llama.cpp, un agente especializado en tareas de código y terminal con una ventana de contexto de 131.072 tokens en evaluación (64.000 tokens mínimos recomendados para Hermes Agent). Conviene señalar una discrepancia importante: la model card describe un modelo de 27B, pero el campo de parámetros reales en safetensors del repositorio indica 159.383.552 parámetros, coherente con un adaptador LoRA (unos 319 MB en F16), no con un modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | 159.383.552 (según safetensors del repo; corresponde al adaptador, no al modelo completo de 27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la evaluación; mínimo 64.000 tokens requeridos por Hermes Agent; ejemplo de servicio con `-c 65536` |
| Tipos de cuantización | Adaptador en F16; base recomendado Q8_0 (por defecto) o Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en F16, ~319 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA convertido a GGUF con `convert_lora_to_gguf.py` de llama.cpp, en precisión F16. Se aplica sobre los pesos del modelo base Qwen3.8-27B, que debe descargarse por separado (por ejemplo `Qwen3.8-27B-Q8_0.gguf` desde ggml-org). El adaptador se entrenó sobre los pesos BF16 del base, por lo que cuanto más se acerque la cuantización del base a BF16, más fiel será el comportamiento aprendido; la model card recomienda Q8_0 como opción por defecto y advierte que Q4_K_M se aleja más de lo aprendido.

El entrenamiento se realizó con aprendizaje por refuerzo dentro de Hermes Agent, no con un pipeline clásico de SFT + RLHF/DPO descrito en detalle. La evaluación se hizo con el adaptador en BF16 servido por vLLM bajo el harness de Hermes Agent: un intento por tarea, presupuesto de 100 pasos, ventana de 131.072 tokens, thinking desactivado y temperatura 0,8. El adaptador se entrenó sin modo thinking; con thinking activado no es significativamente más preciso y genera aproximadamente 3 veces más tokens. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Resolución de bugs en repositorios reales (evaluado en SWE-bench Pro).
- Operación de terminal y ejecución de comandos en entornos de agente (evaluado en Terminal-Bench 2.1).
- Integración con el harness Hermes Agent mediante API compatible con OpenAI (`/v1`).
- Ejecución local con llama.cpp y soporte de LoRA en tiempo de servicio (`llama serve --lora`).
- Eficiencia en número de turnos y tokens generados: menos del 40% de los turnos del base y aproximadamente la mitad de tokens en tareas que ambos resuelven.
- Modo thinking desactivable mediante `--chat-template-kwargs '{"enable_thinking": false}'`; no recomendado activarlo.
- Capacidades multilingües: no disponible.
- Soporte de visión o audio: no disponible.

## Casos de uso

- Resolución automática de bugs en CI: el agente recibe un fallo de tests y el modelo propone y aplica el parche, con un 43,1% de éxito en SWE-bench Pro (hard 51) bajo el harness evaluado.
- Automatización de tareas de terminal: ejecución de comandos de diagnóstico, inspección de logs y reparación de entornos, con un 58,8% en Terminal-Bench 2.1.
- Asistente de desarrollo en local: despliegue con llama.cpp en una máquina propia y conexión de Hermes Agent a `http://localhost:8080/v1`, sin dependencia de APIs externas.
- Mantenimiento de repositorios: tareas multi-paso de lectura de código, localización de la causa raíz y edición, aprovechando la ventana de 64.000-131.072 tokens para incluir contexto amplio del repositorio.
- Reducción de coste por tarea: al generar 3,5-4,4 veces menos tokens que el base con thinking en `xhigh` y mantener precisión similar con thinking desactivado, es adecuado para pipelines con muchas tareas donde el coste por token importa.
- Evaluación de agentes y experimentación con RL: útil como referencia para comparar harness, cuantizaciones y estrategias de agente sobre el mismo base.
- Prototipado de agentes de código en estaciones de trabajo con GPU de consumo, usando el base en Q4_K_M o Q8_0 según la VRAM disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card (adaptador BF16 servido por vLLM bajo Hermes Agent; un intento por tarea, 100 pasos, contexto de 131.072 tokens, thinking off, temperatura 0,8). No son comparables con los del card de Qwen3.8-27B, que usa otros harness y thinking a máximo esfuerzo.

| Benchmark | Modelo base | Adaptador hermes | Delta |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% | +13,7 puntos (10 tareas nuevas resueltas, 3 perdidas) |
| Terminal-Bench 2.1 | 44,7% | 58,8% | +14,1 puntos (19 nuevas resueltas, 7 perdidas; p = 0,029) |
| Turnos por tarea (tareas resueltas por ambos) | referencia | <40% del base | reducción |
| Tokens generados por tarea | referencia | ~2× menos | reducción |

Además, con thinking desactivado el adaptador iguala al base con thinking en `xhigh` bajo la misma configuración, generando 3,5-4,4 veces menos tokens por tarea. Estos resultados no se han re-evaluado a través de llama.cpp ni con el base cuantizado, por lo que pueden desplazarse en el GGUF.

## Requisitos de hardware

- El adaptador pesa unos 319 MB en F16; el requisito real lo marca el modelo base Qwen3.8-27B.
- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia de orden de magnitud para un base de 27B, Q8_0 requiere del orden de 27-30 GB y Q4_K_M del orden de 15-17 GB, más overhead de contexto; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, encajan GPU de 24 GB o más para cuantizaciones bajas y GPU de 40-80 GB (A100, H100) para Q8_0 con contexto largo.
- GPU de consumo: viable en principio con Q4_K_M en tarjetas de 24 GB (por ejemplo RTX 4090) o con offload a CPU/RAM; no confirmado por el autor.
- Despliegue: llama.cpp (`llama serve`) con `--lora`, y vLLM para la variante BF16 del adaptador (usada en la evaluación). Ollama y TGI no se mencionan.
- Contexto de servicio: al menos 64.000 tokens para Hermes Agent; el ejemplo usa `-c 65536`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted (este, GGUF) | Adaptador sobre 27B | 131.072 en evaluación | SWE-bench Pro 43,1%; Terminal-Bench 2.1 58,8% | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | SWE-bench Pro 29,4%; Terminal-Bench 2.1 44,7% (bajo el mismo harness) | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No re-evaluado en GGUF: las métricas proceden de vLLM en BF16; el rendimiento real con llama.cpp y base cuantizado puede diferir.
- Thinking desactivado: con thinking activo no es significativamente más preciso y genera unas 3 veces más tokens; el adaptador se entrenó sin thinking.
- Ventana de contexto: muchas sesiones con thinking agotaron los 131.072 tokens; la comparación con thinking solo es válida bajo esa configuración, no necesariamente con ventanas mayores o compactación.
- Discrepancia de tamaño: la model card habla de 27B, pero el repositorio declara 159.383.552 parámetros; es un adaptador, no un modelo completo, y requiere descargar el base por separado.
- Dependencia del harness: los resultados están ligados a Hermes Agent (un intento, 100 pasos, temperatura 0,8); otros harness pueden dar cifras distintas.
- Idiomas soportados no declarados: no hay garantía documentada de calidad multilingüe.
- Sesgos y alucinaciones: no documentados por el autor; como agente de código, existe riesgo de parches incorrectos o comandos destructivos, por lo que se recomienda sandbox y revisión humana.
- Licencia Apache 2.0 para el adaptador; la licencia del modelo base debe verificarse en su propio repositorio antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del base: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Card del base con sus propios benchmarks: https://huggingface.co/Qwen/Qwen3.8-27B
