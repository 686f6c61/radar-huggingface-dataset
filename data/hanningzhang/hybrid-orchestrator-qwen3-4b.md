# HanningZhang/hybrid-orchestrator-qwen3-4b

## Resumen
Hybrid Orchestrator (Qwen3-4B) es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario HanningZhang y entrenado con GRPO para decidir cuándo invocar a un experto en la nube (openai/gpt-oss-20b) mediante una herramienta llamada `expert`. El objetivo es resolver el problema de eficiencia y precisión en dispositivos locales combinando un modelo pequeño en el borde con un modelo grande en la nube solo cuando es necesario.

La ficha corresponde al checkpoint 899 del run r3, presentado en el artículo «Hybrid Intelligence: An On-Device Orchestrator That Delegates to Cloud Experts» como el modelo "Ours". El entrenamiento incorpora un moldeado de recompensa sensible a la dificultad (α = 0.25, β = 0.5) para incentivar llamadas al experto únicamente en problemas difíciles.

Es relevante porque ilustra un patrón de despliegue híbrido (modelo local + experto remoto) con una interfaz de tool calling estándar (formato Hermes/Qwen3), licencia Apache 2.0 y compatibilidad con `transformers` y text-generation-inference. El repositorio es de tamaño 8,1 GB y no presenta descargas ni likes en el momento de la captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507, ajustado con GRPO como orquestador con tool calling |
| Parametros totales | No disponible (el modelo base la familia Qwen3-4B; el recuento exacto no aparece en la información) |
| Parametros activos | No procede (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos safetensors |
| Idiomas soportados | No disponibles en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (transformador denso con chat template de Qwen3) y se afina con GRPO (Group Relative Policy Optimization) para aprender a emitir una llamada a la herramienta `expert` cuando el problema lo requiere. La recompensa está moldeada según la dificultad con α = 0.25 y β = 0.5, lo que penaliza las llamadas innecesarias en problemas fáciles y favorece delegar en problemas difíciles. El prompt de sistema y la definición de la herramienta se rinden con la plantilla de chat de Qwen3 e incluyen un límite de tres llamadas al experto por conversación.

Durante el entrenamiento, la trayectoria se compone de: mensajes de sistema y usuario, razonamiento del orquestador, un bloque `<tool_call>` con nombre `expert`, la respuesta del experto insertada como mensaje `tool` (renderizado como `<tool_response>`), y la continuación del orquestador hasta la respuesta final. Los tokens del experto se enmascaran de la pérdida. El experto (GPT-OSS-20B con `reasoning_effort=medium`) es "ciego": no ve el razonamiento del orquestador ni los argumentos de la llamada, y solo se le pasa el mensaje del usuario original con una instrucción de sistema que le pide resolver paso a paso y dar la respuesta en `\boxed{...}`. Si el experto no produce contenido, se devuelve el texto fijo "The expert was unable to produce a final answer for this problem."

## Capacidades
- Generación de trayectorias de razonamiento en formato Qwen3, con bloques de pensamiento y respuesta final en `\boxed{...}`.
- Tool calling en formato Hermes/Qwen3 compatible con OpenAI (campo `tool_calls` y mensajes `role: "tool"`).
- Orquestación multi-paso: decide cuándo delegar y continúa la resolución tras la respuesta del experto (hasta 3 llamadas por conversación).
- Razonamiento matemático y problemas de competición aptos para pasos intermedios y verificación por experto.
- Integración con vLLM mediante `--enable-auto-tool-choice --tool-call-parser hermes` y con la librería `transformers` usando `apply_chat_template` y `EXPERT_TOOL`.
- Multilingüe: no documentado en los metadatos (idiomas no disponibles).

## Casos de uso
- Razonamiento matemático en dispositivo: el orquestador razona localmente y delega en un modelo en la nube (por ejemplo, GPT-OSS-20B) cuando el problema se atasca, reduciendo coste de API y latencia respecto a enviar todos los problemas al experto.
- Asistente de resolución de deberes o problemas de olimpiadas: se usa el chat template con el prompt de sistema y la herramienta `expert`; el límite de 3 llamadas acota coste y evita bucles de delegación.
- Despliegue híbrido en edge con control de costes: al enrutar solo los problemas difíciles a la nube, el coste por consulta baja frente a un orquestador que delegue siempre.
- Investigación sobre agentes con tool calling: sirve como referencia reproducible para estudiar decisión de delegación, shaping de recompensa y entrenamiento con GRPO.
- Evaluación de políticas de delegación: útil para comparar orquestadores entrenados frente a heurísticas de enrutado (por ejemplo, delegar siempre, delegar nunca, delegar por longitud).
- Generación de código y problemas de razonamiento en pipelines con verificación externa: la interfaz estándar de tool calling permite insertar un experto en un bucle de ejecución y reintenge.
- Integración en servicios de inferencia con vLLM y text-generation-inference: los tags incluyen text-generation-inference y endpoints_compatible, lo que facilita desplegarlo como endpoint compatible con OpenAI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El recuento de parámetros está sin verificar y no se debe inferir tamaño de pesos ni VRAM a partir del tamaño del repo (8,1 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Idoneidad para GPUs de consumo: no evaluada; no se ofrecen recomendaciones concretas.
- Despliegue: compatible con `transformers` y text-generation-inference (tags del repo); la model card indica el comando de vLLM `--enable-auto-tool-choice --tool-call-parser hermes`. No se mencionan soporte de llama.cpp ni de Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid Orchestrator (Qwen3-4B) | No disponible (base Qwen3-4B) | No disponible | No disponible | Apache 2.0 | Hugging Face (HanningZhang) |
| Qwen/Qwen3-4B-Instruct-2507 | No disponible en this ficha | No disponible | No disponible | No disponible en los metadatos | Hugging Face |
| openai/gpt-oss-20b (experto usado) | No disponible en this ficha | No disponible | No disponible | No disponible en los metadatos | No disponible en los metadatos |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no tiene descargas ni likes y se creó y actualizó el 2026-12-25; se trata de un checkpoint de investigación, no de un modelo validado para producción.
- El recuento de parámetros está sin verificar; no se debe inferir VRAM ni tamaño de pesos a partir del tamaño del repo (8,1 GB).
- El experto es "ciego": no ve el razonamiento ni los argumentos del orquestador, por lo que la delegación no aprovecha el intento previo y puede duplicar trabajo.
- Límite estricto de 3 llamadas al experto por conversación; superarlo rompe el contrato de entrenamiento.
- La respuesta del experto se devuelve como cadena sin su razonamiento; si está vacía se usa un texto de error fijo, lo que puede degradar la respuesta final.
- Riesgo de alucinación no cuantificado; no hay benchmarks en la información disponible.
- Idiomas y contexto máximo no documentados; no se recomienda asumir cobertura multilingüe amplia.
- Uso comercial: la licencia Apache 2.0 permite uso comercial del modelo, pero las dependencias (plantilla de chat, modelo experto externo, API en la nube) tienen sus propias condiciones no detalladas aquí.
- Se debe registrar explícitamente en la configuración de despliegue el prompt de sistema y la definición de `EXPERT_TOOL`, incluido el espacio final del prompt de sistema; cambios en la plantilla de chat pueden romper el comportamiento entrenado.

## Enlaces
- Hugging Face: https://huggingface.co/HanningZhang/hybrid-orchestrator-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Experto usado en entrenamiento: https://huggingface.co/openai/gpt-oss-20b
- Trayectoria de ejemplo: https://huggingface.co/HanningZhang/hybrid-orchestrator-qwen3-4b/blob/main/example_trajectory.txt
