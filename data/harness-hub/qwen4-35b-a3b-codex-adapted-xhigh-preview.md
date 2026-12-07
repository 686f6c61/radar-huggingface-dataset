# harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) para el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario harness-hub. El adaptador se ha entrenado mediante aprendizaje por refuerzo con TRL (concretamente GRPO y async-GRPO) para funcionar como el modelo subyacente de Codex CLI, la interfaz de línea de comandos de OpenAI, operando con esfuerzo de razonamiento `xhigh`. Se publica como preview y hereda la licencia Apache 2.0 del modelo base.

El adaptador está pensado para escenarios de agentes de código autónomos: resolución de tareas de ingeniería de software y operaciones en terminal. El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según se deduce de su nomenclatura. El adaptador añade pesos LoRA de bajo rango que se cargan en tiempo de ejecución sobre el checkpoint base.

La relevancia de esta ficha es limitada: los resultados publicados por el propio autor no muestran una mejora estadísticamente significativa frente al modelo base. Las diferencias en SWE-bench Pro y Terminal-Bench 2.1 tienen intervalos de confianza del 95% que incluyen el cero, por lo que el autor recomienda probar primero el modelo base a esfuerzo bajo o alto antes de recurrir a este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | 262.144 tokens (256k, configurado en la evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen4-35B-A3B, un modelo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador en sí es un LoRA de rango máximo 32 (según el flag `--max-lora-rank 32` del comando de servicio), entrenado con TRL mediante GRPO y async-GRPO. El entrenamiento es de tipo RL sobre trayectorias de agente, orientado a que el modelo opere como backend de Codex CLI con esfuerzo de razonamiento `xhigh`.

La model card incluye una nota interna (TODO del propietario) que reconoce que no se especifican ni la licencia definitiva ni los datos de entrenamiento o las trayectorias utilizadas. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT previas al RL. La evaluación se realizó con vLLM 0.34.1rc1.dev212 (nightly), cargando el adaptador como LoRA en tiempo de ejecución sobre el checkpoint base (revisión `849378c8`), con parser de tool calls `qwen3_xml` y parser de razonamiento `qwen3`. Un detalle técnico relevante: la model card advierte que la nightly registra la arquitectura como `qwen4_exp` y que la evaluación usó el tokenizador de `tokenizer-compat/`, no el tiktoken de la raíz, por lo que el comando de servicio debe replicar esa configuración.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado (esfuerzo `xhigh`).
- Ejecución de tareas de agente multi-paso en entornos de terminal y sandbox.
- Tool calling y function calling mediante el parser `qwen3_xml`.
- Resolución de problemas de ingeniería de software (parches, lectura de repositorios, ejecución de tests).
- Operación autónoma en Codex CLI con hasta 100 pasos de agente por intento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el adaptador está entrenado específicamente para el bucle de Codex CLI, de modo que puede leer el código, proponer parches y ejecutar la suite de tests dentro del sandbox con contexto de 256k tokens.
- Automatización de tareas de terminal: Terminal-Bench 2.1 mide precisamente operaciones de shell encadenadas; el adaptador es adecuado para pipelines de administración de sistemas donde el agente debe inspeccionar ficheros, ejecutar comandos y verificar resultados.
- Integración en flujos de CI/CD como agente de reparación: al soportar tool calling y razonamiento multi-paso, puede conectarse a un runner para intentar corregir fallos de build de forma autónoma antes de escalar a un humano.
- Evaluación comparativa de adaptadores RL: sirve como referencia reproducible (comando vLLM incluido) para investigadores que quieran medir el efecto de LoRA+GRPO sobre un modelo MoE en tareas de agente.
- Prototipado de asistentes de código con esfuerzo de razonamiento configurable: el adaptador se sirve con `--default-chat-template-kwargs` para fijar thinking y esfuerzo, lo que permite desplegarlo como endpoint compatible con clientes que esperan el formato de Codex.
- Investigación sobre eficiencia de tokens en agentes: la model card publica métricas de tool calls y tokens de salida por tarea resuelta, útiles para estudiar el coste computacional de adaptadores RL frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor, bajo Codex CLI 0.172.0, esfuerzo `xhigh`, temperatura 1.0, contexto de 256k, hasta 64k tokens de salida por llamada y límite de 100 pasos, en HF Sandboxes con acceso a internet. Tres ejecuciones por tarea, emparejadas.

| Benchmark | Qwen4-35B-A3B (base) | Adaptador | Diferencia (puntos) [IC 95%] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 57,5% | 60,1% | +2,6 [−10,5, +15,0] |
| SWE-bench Pro (hard 51), pass@3 | 82,4% | 86,3% | +3,9 [−5,9, +13,7] |
| Terminal-Bench 2.1, avg@3 | 60,3% | 60,3% | 0,0 [−9,7, +9,4] |
| Terminal-Bench 2.1, pass@3 | 76,4% | 80,9% | +4,5 [−4,5, +13,5] |

Trabajo por tarea resuelta (media sobre tareas que ambos resuelven, base → adaptador):

| Métrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Tareas resueltas por ambos | 40 | 62 |
| Tool calls | 73,1 → 66,9 (0,95×) | 34,8 → 32,7 (0,87×) |
| Tokens de salida | 33,6k → 33,5k (0,98×) | 23,6k → 23,1k (0,93×) |

El propio autor advierte que ninguna de las diferencias es estadísticamente significativa: todos los intervalos incluyen el cero. La reducción de tokens es del 2% y el 7%, inferior a la de otros adaptadores de la misma serie.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,0 GB), pero requiere cargar el modelo base Qwen4-35B-A3B completo, de 35.000 millones de parámetros.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; dependerá de la cuantización y del número de expertos activos.
- GPU recomendadas: no disponibles. Para servir con vLLM a contexto de 256k se necesitarán GPUs de centro de datos con memoria suficiente (A100/H100 o superior); no se confirma en la documentación.
- Despliegue: vLLM 0.34.1rc1.dev212 con `--enable-lora --max-lora-rank 32`, parser de tool calls `qwen3_xml` y parser de razonamiento `qwen3`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta tokens de salida por tarea resuelta (33,5k en SWE-bench Pro, 23,1k en Terminal-Bench 2.1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k (en evaluación) | SWE-bench Pro hard 51: 57,5% avg@3; Terminal-Bench 2.1: 60,3% avg@3 | Apache 2.0 | Hugging Face |
| Este adaptador (LoRA) | 35B totales / 3B activos + LoRA rango 32 | 256k (en evaluación) | SWE-bench Pro hard 51: 60,1% avg@3; Terminal-Bench 2.1: 60,3% avg@3 | Apache 2.0 | Hugging Face |
| Otros adaptadores de la serie harness-hub | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras publicadas no son estadísticamente significativas: los intervalos de confianza del 95% incluyen el cero en las cuatro métricas.
- Es un preview: el autor no garantiza estabilidad ni resultados reproducibles fuera de la configuración exacta de evaluación.
- Solo se ha evaluado con esfuerzo de razonamiento `xhigh`; otros niveles de esfuerzo no se han probado con este adaptador.
- El autor recomienda probar primero el modelo base a esfuerzo `low` o `high`, que en sus mediciones bajo pi igualaba la precisión del adaptador con un 30–35% menos de tokens de salida.
- La model card contiene TODO sin resolver sobre licencia definitiva, datos de entrenamiento y trayectorias, y sobre los enlaces al conjunto hard-51 de SWE-bench Pro.
- Las comprobaciones de legitimidad y contaminación están sin completar (sección TODO); se menciona un intento del modelo base que leyó tests de un mirror de terceros y se marcó como fallo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- El despliegue requiere una nightly concreta de vLLM y un tokenizador alternativo (`tokenizer-compat/`), lo que añade fragilidad operativa.
- Licencia Apache 2.0 heredada del modelo base, según los tags del repositorio; el autor no lo confirma explícitamente en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codex CLI: https://github.com/openai/codex
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
