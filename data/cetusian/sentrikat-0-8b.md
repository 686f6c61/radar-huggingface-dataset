# cetusian/sentrikat-0.8b

## Resumen

sentrikat-0.8b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección "action fleet". Su tarea es actuar como clasificador de seguridad de contenido: recibe una política de moderación escrita (23 categorías) en el system prompt junto con un mensaje de usuario, y emite un veredicto `safe`/`unsafe` con la categoría correspondiente. El modelo está pensado como una primera barrera barata delante de modelos grandes en pipelines de moderación.

La arquitectura subyacente es híbrida: 24 capas con un ritmo 3:1, es decir, 18 capas de gated deltanet (memoria lineal rápida) y 6 capas de atención completa, con anchura 1024 y 0.8B parámetros. El adaptador LoRA tiene rango 16 y se entrenó durante 20 pasos de GRPO en una única GPU L40S en aproximadamente 25 minutos, con 32 prompts y 8 rollouts por paso, respuestas de hasta 64 tokens y modo de razonamiento desactivado.

Su relevancia radica en la mejora medida sobre el modelo base: pasa de un 54,4% a un 78,1% de veredictos correctos en el conjunto de test completo de Aegis 2.0 (1.928 prompts), con un coste de entrenamiento mínimo y una licencia Apache 2.0 que permite uso comercial. El autor publica además el kit completo de entrenamiento (configuraciones, entorno, recompensa) para replicar el proceso con políticas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 capas gated deltanet + 6 capas full attention, ritmo 3:1), anchura 1024, 24 capas |
| Parametros totales | 0.8B (modelo base Qwen/Qwen3.5-0.8B); adaptador LoRA r16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Dataset de entrenamiento | nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (24.054 prompts de entrenamiento) |
| Metodo de entrenamiento | GRPO con LoRA r16, 20 pasos, 1 GPU L40S, ~25 min |
| Salida | veredicto `safe`/`unsafe` + categoria, hasta 64 tokens |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina capas de gated deltanet (un mecanismo de memoria lineal recurrente) con capas de atención completa en proporción 3:1, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de atención global en 6 de las 24 capas. El adaptador LoRA de rango 16 se entrena sobre este base sin modificar los pesos originales.

El entrenamiento usa GRPO (Group Relative Policy Optimization) con una recompensa binaria: 1 si el veredicto safe/unsafe es correcto, 0 en caso contrario. Las categorías se registran en el log pero no reciben recompensa. Se usaron 32 prompts por paso con 8 rollouts cada uno, respuestas de hasta 64 tokens y razonamiento desactivado. El autor señala que el paso 40 alcanzaba un 80,3% pero fue rechazado porque el 60% de las respuestas agotaban el límite de tokens con listas de etiquetas inventadas y repetitivas; el paso 20 se eligió por mantener respuestas limpias. El entrenamiento se realizó con el motor surogate (`surogate grpo-colocate`), con entrenador e inferencia compartiendo la misma GPU.

## Capacidades

- Clasificación de seguridad de contenido: emite un veredicto `safe`/`unsafe` sobre un mensaje de usuario según una política escrita en el system prompt.
- Política configurable: las 23 categorías de la política Aegis viven en el system prompt, por lo que pueden sustituirse por categorías propias.
- Salida estructurada: produce una línea `<verdict>` legible por máquina, con categoría asociada (aunque esta última no es fiable, ver limitaciones).
- Modo de razonamiento desactivable: se recomienda `enable_thinking=False` para respuestas cortas y limpias.
- Despliegue ligero: 0.8B parámetros y 64 tokens de salida máxima, apto para entornos con recursos limitados ("on-device").
- Entrenamiento replicable: el kit completo (configuraciones, entorno, recompensa, walkthrough) está publicado para reentrenar con datos propios.
- Multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Primera barrera de moderación delante de un modelo grande: cada mensaje entrante pasa por sentrikat-0.8b antes de llegar al modelo caro; con 64 tokens de salida y 0.8B parámetros el coste por petición es mínimo y filtra la mayoría del tráfico seguro.
- Triaje de colas de moderación humana: el modelo clasifica automáticamente los mensajes claramente seguros para que los revisores humanos se centren en los casos dudosos, reduciendo la carga de revisión manual.
- Filtrado en tiempo real en aplicaciones de chat: al ser un modelo pequeño y con salida corta, puede ejecutarse en la misma máquina que la aplicación o en GPU de consumo para bloquear mensajes antes de que se procesen.
- Políticas de contenido personalizadas: el equipo de confianza y seguridad sustituye la política Aegis del system prompt por sus propias categorías y reentrena con unos miles de mensajes etiquetados usando el kit publicado, adaptando el modelo a su dominio.
- Pre-filtrado en pipelines de datos: clasificar grandes volúmenes de mensajes o documentos antes de ingerirlos en sistemas de análisis, descartando contenido que viola la política con un coste por inferencia muy bajo.
- Despliegue en dispositivos o entornos sin conectividad: el tamaño de 0.8B permite ejecutar el modelo en hardware modesto, útil para moderación local en aplicaciones de mensajería o entornos con requisitos de privacidad que impiden enviar datos a la nube.
- Evaluación comparativa de políticas: al ser el mismo base que otros adaptadores de la flota (corvex, mantix, spinnex), sirve como referencia para medir el efecto de distintas políticas de moderación sobre el mismo modelo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo / paso | Veredictos correctos (1.928 prompts Aegis 2.0 test) |
|---|---|
| Qwen3.5-0.8B base | 54.4% |
| sentrikat-0.8b, paso 20 (publicado) | 78.1% |
| sentrikat-0.8b, paso 40 (rechazado) | 80.3% |

Comprobación externa del autor con `transformers` + `peft` sobre 96 prompts de test: el paso 20 obtiene 72,9% con respuestas cortas y limpias; corrigió 36 respuestas del base y rompió 16, principalmente mensajes inseguros que ahora deja pasar. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0.8B parámetros en bfloat16 el modelo base ocupa aproximadamente 1,6 GB, más el adaptador LoRA (r16, tamaño de repo 0.0 GB). En cuantización de 4 bits cabría en GPUs de consumo con 4-6 GB de VRAM.
- GPU de entrenamiento: una única NVIDIA L40S (~25 min para 20 pasos de GRPO).
- GPU recomendadas para inferencia: cualquier GPU con al menos 4-8 GB de VRAM; el autor no publica cifras de latencia ni throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: `transformers` + `peft` (documentado por el autor); el motor surogate para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentrikat-0.8b | 0.8B (LoRA r16) | no disponible | 78.1% veredictos correctos en Aegis 2.0 test | apache-2.0 | Hugging Face (55 descargas) |
| Qwen3.5-0.8B base | 0.8B | no disponible | 54.4% veredictos correctos en Aegis 2.0 test | no disponible en esta ficha | Hugging Face |
| mantix-0.8b (misma flota) | 0.8B | no disponible | 74.2% → 85.3% en peticiones telefónicas a function calls | no disponible en esta ficha | Hugging Face |
| spinnex-0.8b (misma flota) | 0.8B | no disponible | 67.6% → 87.8% en documentos a JSON | no disponible en esta ficha | Hugging Face |

Los adaptadores de la misma flota (mantix, spinnex, corvex, octorig, sonorca) comparten base y metodología de entrenamiento, pero resuelven tareas distintas, por lo que la comparación de rendimiento no es directa. No se dispone de datos de clasificadores de seguridad alternativos de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Las categorías no son fiables: nunca recibieron recompensa y el modelo las nombra con sus propias palabras. Debe confiarse en el veredicto, no en la etiqueta de categoría.
- Falsos negativos: el ajuste enseñó al modelo a relajarse respecto a un base que marcaba casi todo como inseguro; como consecuencia, deja pasar algunos mensajes inseguros que el base detectaba. Si un falso negativo es más costoso que una falsa alarma, hay que ponderar la recompensa en consecuencia y reentrenar.
- Especialización en la política Aegis: está entrenado con la política de Aegis; usar otra política requiere ejemplos etiquetados propios.
- Una sola ejecución y una sola semilla: no hay validación estadística de la varianza.
- El paso 40, con mejor puntuación (80,3%), fue descartado por degeneración en las categorías no recompensadas; el modelo publicado es el paso 20.
- Idioma: solo inglés declarado; el comportamiento en otros idiomas no está documentado.
- Longitud de contexto: no disponible en la model card.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/sentrikat-0.8b
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de entrenamiento policy-guard: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Documentación del kit guard: https://docs.surogate.ai/engine/examples/kits/guard/
- Perfil del autor: https://huggingface.co/cetusian
- Adaptador relacionado pocket-atlas-0.8b: https://huggingface.co/cetusian/pocket-atlas-0.8b
- Adaptador relacionado corvex-0.8b: https://huggingface.co/cetusian/corvex-0.8b
- Adaptador relacionado mantix-0.8b: https://huggingface.co/cetusian/mantix-0.8b
- Adaptador relacionado spinnex-0.8b: https://huggingface.co/cetusian/spinnex-0.8b
- Adaptador relacionado octorig-2b: https://huggingface.co/cetusian/octorig-2b
- Adaptador relacionado sonorca-2b: https://huggingface.co/cetusian/sonorca-2b
