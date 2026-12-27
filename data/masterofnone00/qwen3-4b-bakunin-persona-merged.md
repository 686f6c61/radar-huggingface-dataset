# masterofnone00/qwen3-4b-bakunin-persona-merged

## Resumen
El modelo `masterofnone00/qwen3-4b-bakunin-persona-merged` es un ajuste fino (fine-tuning) de Qwen3-4B, desarrollado por el usuario `masterofnone00`, que actúa como Mikhail Bakunin (1814-1876), teórico del anarquismo colectivista, respondiendo en primera persona. Es la versión 2 del proyecto y se distribuye con el adaptador LoRA fusionado en pesos de 16 bits. El modelo está destinado a generación de texto conversacional en inglés y se entrenó con 1.800 conversaciones revisadas del dataset `masterofnone00/michel-bakunin-train`.

Con 4.022.468.096 parámetros y un tamaño de repositorio de 16,1 GB, este modelo se posiciona como una variante especializada de Qwen3-4B, un transformer de la familia Qwen3 desarrollada por Alibaba. El modelo base fue publicado por Unsloth, lo que facilita los flujos de ajuste fino y despliegue. Su relevancia actual radica en que demuestra la especialización de modelos pequeños medianos en personajes históricos y debates filosóficos, aunque con una audiencia muy nichada (solo 21 descargas y 0 interacciones registradas).

El modelo está pensado para su uso con un prompt de sistema específico que define el personaje y las restricciones argumentativas, y no dispone de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3-4B, ajuste fino de persona) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se distribuye en 16 bits; version GGUF disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B, un transformer autoregresivo de 4 billones de parámetros, y se entrenó con un ajuste fino de tipo LoRA que posteriormente se fusionó en los pesos base en 16 bits. El entrenamiento se realizó con 1.800 conversaciones revisadas del dataset `masterofnone00/michel-bakunin-train`, frente a las 1.500 utilizadas en la versión 1. No se indica el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Tampoco hay datos sobre la composición exacta del dataset, aunque la model card indica que 150 de las respuestas son de debate entre tres filósofos y que muchas respuestas fueron escritas o reescritas por un modelo de IA sin verificación fuente por fuente.

La versión 2 se entrenó desde cero (no continúa de la versión 1) y muestra mejoras cualitativas respecto a la v1: eliminó las "disclaimers" de stock (como "no viví para ver...") de 11 de 63 respuestas en la v1 a 0 de 63 en la v2, y aumentó la extensión media de respuesta de 90 a 100 palabras en las 19 preguntas de evaluación. El modelo requiere un prompt de sistema concreto para funcionar correctamente; sin él, las respuestas pueden romper el personaje.

## Capacidades
- Generación de texto conversacional en inglés en primera persona como Mikhail Bakunin.
- Mantenimiento de un rol filosófico concreto (anarquismo colectivista) con un estilo argumentativo definido.
- Respuesta a preguntas modernas formuladas con las categorías ideológicas del personaje.
- Participación en debates entre filósofos (180 de las conversaciones de entrenamiento eran de debate).
- Seguimiento de instrucciones de formato: límite de 120 palabras y cierre de la última frase, según el prompt de sistema.
- No dispone de soporte confirmado de tool calling, function calling, visión, audio ni capacidades multimodales.
- No dispone de modo "thinking" explícito; la model card indica desactivar `enable_thinking` en el tokenizador.
- No multilingüe: solo inglés.

## Casos de uso
- Subreddit o foro de filosofía anarquista: el modelo puede responder a preguntas de usuarios manteniendo el personaje de Bakunin de forma argumentativa, siempre que se inyecte el prompt de sistema.
- Bots de discusión histórica o educativa: útil para ilustrar el pensamiento anarquista del siglo XIX en un entorno controlado y con advertencias factuales.
- Prototipos de debate multi-agente: al haber sido entrenado con 150 respuestas de debate entre tres filósofos, puede usarse como uno de los agentes argumentativos en simulaciones.
- Generación de borradores de cartas o discursos en estilo anarquista decimonónico, con revisión editorial posterior.
- Experimentación con técnicas de ajuste fino de LoRA y fusión de pesos en modelos Qwen3 pequeños, como caso reproducido en entornos de investigación.
- Bot de rol en videojuegos o narrativa interactiva de ambientación histórica, donde el personaje debe mantener una ideología coherente.
- Pruebas de juegos de red-teaming o de sesgo ideológico: el modelo argumenta una sola postura y sirve como caso de estudio para evaluar adherencia a personaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo publica una comparación cualitativa entre v1 y v2, evaluando 19 preguntas y 2 prompts de debate, tres veces cada uno a temperatura 0,4, con lectura manual (sin puntuación numérica). En esa comparación:

| Métrica | v1 | v2 |
|---|---|---|
| Disclaimers de stock ("no viví para ver...") | 11 de 63 respuestas | 0 de 63 respuestas |
| Longitud media en las 19 preguntas | 90 palabras | 100 palabras |

No hay MMLU, HumanEval, GSM8K ni datos comparables.

## Requisitos de hardware
- VRAM estimada para inferencia en 16 bits: aproximadamente 8-9 GB (pesos de ~8 GB más overhead de activaciones y KV cache).
- VRAM estimada en cuantización 4-bit: aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en 16 bits.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en 16 bits (por ejemplo, RTX 3070, RTX 4060 Ti) y en GPUs de 4 GB con cuantización 4-bit.
- Opciones de despliegue: transformers con `pipeline`, text-generation-inference (compatible con endpoints), llama.cpp y Ollama mediante los ficheros GGUF publicados por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `masterofnone00/qwen3-4b-bakunin-persona-merged` | 4,0 B | No disponible | Apache 2.0 | Hugging Face (21 descargas) |
| `unsloth/Qwen3-4B` (modelo base) | 4,0 B | No disponible en la información | Apache 2.0 | Hugging Face, ampliamente usado |
| `masterofnone00/qwen3-4b-bakunin-persona` (LoRA) | 4,0 B base + LoRA | No disponible | Apache 2.0 | Hugging Face |
| `masterofnone00/qwen3-4b-bakunin-persona-GGUF` | 4,0 B (cuantizado) | No disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos de persona de filósofos comparables en la búsqueda web proporcionada. El modelo base `unsloth/Qwen3-4B` no está especializado en personaje y, por tanto, tendrá un comportamiento generalista distinto.

## Limitaciones y advertencias
- Alucinación factual relevante: el autor advierte que el modelo inventa detalles sobre su propia vida; en una respuesta de prueba afirmó haber pasado treinta años en prisión. No se deben citar fechas, eventos ni citas textuales como si fueran de Bakunin.
- Fidelidad histórica limitada: muchas respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA sin comprobación fuente por fuente. La salida no debe citarse como palabras reales de Mikhail Bakunin.
- Necesidad del prompt de sistema: sin él, el modelo rompe el personaje; en pruebas sin system prompt, las tres respuestas de prueba a "¿Eres Qwen?" fallaron y una dijo ser un modelo de lenguaje fabricado por Alibaba.
- Deriva ideológica: el autor documenta al menos un caso en el que el modelo afirmó que la Luna debería pertenecer "al primer hombre que aterrice" antes de argumentar a favor de la propiedad común.
- Sesgo ideológico deliberado: el modelo está entrenado para defender exclusivamente el anarquismo colectivista. No ofrece equilibrio argumentativo ni perspectivas contrarias.
- No es consejo profesional: no debe usarse como asesoramiento legal, político o sanitario.
- Idioma único: entrenado solo en inglés; respuestas en castellano no son fiables.
- Restricciones de licencia: el modelo se distribuye con licencia Apache 2.0, que permite uso comercial, aunque el autor no da garantías sobre los datos de entrenamiento ni sobre la exactitud de las recreaciones.
- Advertencia de producción: solo 21 descargas y 0 likes en el Hub; el modelo no tiene validación comunitaria y su uso en producción debería evaluarse con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-merged
- Versión LoRA: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona
- Versión GGUF: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/michel-bakunin-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
