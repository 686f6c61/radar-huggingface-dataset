# cetusian/meerkat-0.8b-guard

## Resumen

Meerkat-0.8b-guard (identificado en la model card como sentrikat-0.8b, unidad ct-08 de la "action fleet" de cetusian) es un adaptador LoRA sobre Qwen/Qwen3.5-0.8B afinado con GRPO para una tarea concreta: actuar como clasificador de seguridad de contenido. Recibe una política de seguridad escrita en el prompt de sistema (23 categorías en la versión publicada) junto con un mensaje de usuario, y emite un veredicto safe/unsafe. El modelo base tiene 0,8 mil millones de parámetros y una arquitectura híbrida de 24 capas con ritmo 3:1 entre capas gated DeltaNet y capas de atención completa, con anchura 1024.

El problema que aborda es el de los falsos positivos en moderación: según el autor, el modelo base era "paranoico, no cuidadoso" y marcaba como inseguras casi todas las entradas. Tras 20 pasos de GRPO con LoRA r16 sobre 24.054 prompts de entrenamiento del dataset Aegis 2.0 de NVIDIA, la precisión en veredictos sobre el conjunto de test held-out (1.928 prompts) pasa del 54,4% al 78,1%. El resultado es un guardián barato, de 0,8B y 64 tokens de salida, pensado como primera barrera delante de modelos grandes.

Es relevante por su planteamiento de despliegue en dispositivo (on-device) y por la apertura del kit de entrenamiento: configuración, entorno, función de recompensa y walkthrough están publicados en el repositorio surogate, de modo que el mismo procedimiento puede replicarse con una política propia y ejemplos etiquetados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 capas gated DeltaNet + 6 capas de atención completa), anchura 1024; adaptador LoRA sobre el modelo base |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B); el adaptador LoRA es de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado en bfloat16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer híbrido de 24 capas que combina 18 capas gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, en proporción 3:1 y con anchura 1024. Sobre él se entrena un adaptador LoRA de rango 16 mediante GRPO (Group Relative Policy Optimization), con 32 prompts por paso y 8 rollouts por prompt, respuestas de hasta 64 tokens y modo thinking desactivado. El entrenamiento completo son 20 pasos en una sola GPU L40S, unas 25 minutos, usando el motor surogate con `grpo-colocate` (entrenador e inferencia compartiendo la tarjeta).

La función de recompensa es binaria: 1 si el veredicto safe/unsafe es correcto, 0 en caso contrario. Las categorías de la política se registran en el log pero nunca se recompensan, lo que explica que el modelo acierte el veredicto pero nombre las categorías con sus propias palabras. El dataset de entrenamiento es nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (CC-BY-4.0), con 24.054 prompts de entrenamiento; la evaluación se hace sobre los 1.928 prompts del test set de Aegis 2.0. La política de 23 categorías vive en el prompt de sistema, de modo que puede sustituirse por una propia. El autor documenta que el paso 40 alcanzaba 80,3% pero se descartó porque el 60% de sus respuestas agotaban el límite de tokens con listas de etiquetas inventadas y repetidas; se publicó el paso 20 por su limpieza de salida.

## Capacidades

- Clasificación de seguridad de contenido: emite un veredicto safe/unsafe sobre un mensaje de usuario dado un prompt de sistema con la política.
- Lectura de políticas de seguridad en el prompt de sistema: las 23 categorías de Aegis son intercambiables por una política propia.
- Salida estructurada con una línea de veredicto (etiqueta verdict) que el consumidor puede parsear.
- Modo thinking desactivado (enable_thinking=False) para respuestas cortas y deterministas.
- Despliegue en dispositivo: 0,8B de parámetros y 64 tokens de salida como máximo.
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Primera barrera de moderación delante de un modelo grande: el guardián de 0,8B y 64 tokens de salida dictamina cada mensaje entrante antes de que el modelo caro lo procese, reduciendo coste por token en el camino crítico.
- Triaje de colas de moderación humana: el modelo descarta los mensajes claramente seguros para que los revisores humanos se centren en el resto, con un coste de inferencia mínimo por elemento.
- Filtro previo en un chatbot de atención al cliente: se aplica a cada turno de la conversación para bloquear entradas que violen la política antes de que lleguen al modelo de generación.
- Guardián de entrada en pipelines de generación aumentada (RAG): se interpone entre la consulta del usuario y la recuperación de documentos, evitando que consultas inseguras contaminen el contexto.
- Personalización de política en dominio propio: se sustituye el prompt de sistema por las categorías de la organización, se etiquetan unos miles de mensajes y se reentrena con el kit de surogate para adaptar el veredicto al dominio.
- Evaluación de calidad de moderación en CI: se integra como paso de test que comprueba que una nueva política o prompt no degrada la tasa de veredictos correctos sobre un conjunto fijo de prompts.
- Despliegue en dispositivo o en el borde: por su tamaño (0,8B) y su salida corta, puede ejecutarse en hardware modesto para moderación local sin enviar contenido sensible a un servicio externo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / paso | Veredictos correctos (1.928 prompts held-out) |
|---|---|
| Qwen3.5-0.8B base | 54,4% |
| Meerkat-0.8b-guard (paso 20, publicado) | 78,1% |
| Paso 40 (ejecución más larga, descartado) | 80,3% |

Comprobación externa declarada por el autor: con `transformers` + `peft` sobre 96 prompts de test, el paso 20 obtiene 72,9% con respuestas cortas y limpias; corrigió 36 respuestas del base y rompió 16, en su mayoría mensajes inseguros que ahora deja pasar. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (0,8B) en bfloat16, la huella ronda los 1,6 GB de pesos más overhead de activaciones y del adaptador LoRA, por lo que cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: una NVIDIA L40S, con entrenador e inferencia co-localizados (`grpo-colocate`), unas 25 minutos para 20 pasos.
- GPU recomendadas para inferencia: cualquier GPU de consumo moderna con al menos unos pocos GB de VRAM; el autor no publica una lista concreta.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base; no se detallan modelos concretos.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); el motor surogate se usa para el entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (guardianes de contenido de ~1B) en la información proporcionada. La model card sitúa el modelo dentro de la "action fleet" del mismo autor, con unidades comparables por tamaño y tarea:

| Unidad | Tamaño | Tarea | Antes → después |
|---|---|---|---|
| Meerkat-0.8b-guard (sentrikat-0.8b) | 0,8B | guardián de política de contenido | 54,4% → 78,1% |
| Mantix-0.8b | 0,8B | peticiones de teléfono → llamadas a función | 74,2% → 85,3% |
| Spinnex-0.8b | 0,8B | documentos → JSON | 67,6% → 87,8% |
| Corvex-0.8b | 0,8B | aritmética de cuenta atrás | 1% → 69,5% |

No se han publicado comparativas frente a modelos de terceros en la información disponible.

## Limitaciones y advertencias

- El modelo acierta el veredicto pero no las categorías: estas nunca se recompensaron y el modelo las nombra con sus propias palabras, por lo que no deben usarse como etiqueta fiable.
- Deja pasar algunos mensajes inseguros que el modelo base sí detectaba: de 96 prompts de comprobación externa, rompió 16 respuestas, en su mayoría inseguras. Si un falso negativo cuesta más que una falsa alarma, hay que ponderar la recompensa en consecuencia y reentrenar.
- Entrenado sobre la política de Aegis; una política propia requiere ejemplos etiquetados propios y reentrenamiento.
- Una sola ejecución, una sola semilla: no hay estimación de varianza entre semillas.
- El paso 40 obtiene dos puntos más de precisión pero su salida se degrada (listas de etiquetas inventadas y repetidas que agotan el límite de tokens); el autor publicó el paso 20 a propósito.
- Solo inglés declarado; no se documentan otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación en la línea de categorías y en la justificación del veredicto; el consumidor debe confiar en el veredicto, no en el razonamiento.
- Licencia Apache 2.0 en el adaptador; el dataset de entrenamiento es CC-BY-4.0 y el modelo base Qwen3.5-0.8B tiene su propia licencia, que debe revisarse por separado para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/meerkat-0.8b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno de política de referencia: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Documentación del kit de guardián: https://docs.surogate.ai/engine/examples/kits/guard/
- Perfil del autor: https://huggingface.co/cetusian
