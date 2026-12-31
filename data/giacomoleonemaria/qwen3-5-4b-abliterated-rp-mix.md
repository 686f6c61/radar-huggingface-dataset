# GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix

## Resumen

Qwen3.5-4B-abliterated-rp-mix es un fine-tune de rol (*roleplay*) del modelo abliterado GiacomoLeoneMaria/Qwen3.5-4B-abliterated, que a su vez deriva de Qwen/Qwen3.5-4B. Lo publica el usuario GiacomoLeoneMaria en Hugging Face y está entrenado mediante LoRA (r = 32) sobre conversaciones multi-turno en inglés, con el adaptador fusionado en pesos completos en bfloat16. Su objetivo es conversar encarnando personajes de forma coherente, tanto cuando se le proporciona una ficha de personaje (*character card*) en el prompt de sistema como cuando no la hay.

La arquitectura es híbrida Qwen3.5: capas de atención lineal Gated DeltaNet combinadas con capas de atención completa, más un codificador de visión, con unos 5.200 millones de parámetros totales (modelo de lenguaje más visión). El pipeline declarado es image-text-to-text, aunque el fine-tune se ha realizado sobre el modelo de lenguaje. La relevancia de esta ficha es acotada: es un modelo de investigación, sin filtrado, con la conducta de rechazo eliminada del modelo base y entrenado con contenido maduro, violencia y contenido sexual explícito entre personajes ficticios.

No debe desplegarse ante usuarios finales ni en entornos donde una salida sin moderación pueda causar daño. La licencia heredada es Apache-2.0, pero el propio autor advierte de que los datos de entrenamiento proceden en parte de novelas publicadas y de diálogos generados por LLM, sin detallar su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: capas de atención lineal Gated DeltaNet + capas de atención completa, con codificador de visión |
| Parametros totales | 5.174.964.736 (~5,2B, modelo de texto más codificador de visión) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (pesos completos); GGUF en el repositorio hermano Qwen3.5-4B-abliterated-rp-mix-GGUF para llama.cpp, Ollama y LM Studio |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere transformers >= 5.0) |
| Precision de entrenamiento | bfloat16, LoRA r = 32, alpha = 32, dropout = 0.1, fusionado |
| Modo de razonamiento | No entrenado ni evaluado; el autor recomienda enable_thinking=False |
| Tokens de parada | `<|im_end|>` y `<|endoftext|>` (definidos en generation_config.json) |
| Tamano del repositorio | 10,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5: capas de atención lineal Gated DeltaNet intercaladas con capas de atención completa, más un codificador de visión que justifica el pipeline image-text-to-text. El autor recomienda instalar los núcleos de atención lineal (`flash-linear-attention` y `causal-conv1d`) para acelerar la inferencia con transformers >= 5.0.

El fine-tune se realizó con LoRA en bf16 sin cuantización, con la pérdida calculada únicamente sobre los tokens de asistente (incluido `<|im_end|>`), enmascarando los tokens de sistema, usuario y rol, así como el bloque vacío de etiquetas think que inserta la plantilla de chat. La LoRA (r = 32, alpha = 32, dropout = 0.1) se aplicó sobre las proyecciones lineales principales del modelo de lenguaje, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj` en las capas de atención completa y las capas Gated DeltaNet, y se fusionó después en los pesos. Los datos son conversaciones de rol multi-turno en inglés en formato chat: aproximadamente 3,5 millones de tokens por época, de los cuales unos 1,5 millones corresponden a tokens de asistente usados para la pérdida. El reparto es de 1.796 conversaciones de entrenamiento (894 sin ficha de personaje), 102 de validación (54 sin ficha) y 102 de test (todas con ficha). La composición aproximada es un 75 % de rol con ficha de personaje (descripciones de persona, `*acciones*` y diálogo entrecomillado), un 17 % de diálogos adaptados de novelas con `(acciones)` y prefijos de hablante `Nombre:` y un 8 % de rol colaborativo en tercera persona y prosa larga. En la mitad aleatoria (semilla 0) de las conversaciones de entrenamiento y validación se eliminó el prompt de sistema, y cuando eso dejaba una conversación empezando por un turno de asistente se eliminaba también ese turno inicial.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a rol y a encarnar personajes.
- Seguimiento de fichas de personaje (*character card*) cuando se proporcionan en el prompt de sistema.
- Estilo de rol autónomo cuando no hay prompt de sistema, en lugar de respuestas de asistente genérico.
- Capacidad declarada de entrada imagen-texto por el pipeline image-text-to-text y la presencia del codificador de visión, aunque no hay evaluación documentada de la visión tras el fine-tune.
- Mimetismo del formato de acciones de la conversación: `*acciones*` con diálogo entrecomillado, `(acciones)` con prefijos `Nombre:` o prosa narrativa en tercera persona.
- Sin modo de razonamiento: las etiquetas think no se entrenaron ni se evaluaron y el autor recomienda `enable_thinking=False`.
- No hay información disponible sobre tool calling, function calling, uso de agentes, razonamiento matemático o multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre desinhibición de modelos (abliteration): permite estudiar cómo eliminar la conducta de rechazo afecta a los comportamientos del modelo y a la coherencia conversacional, con el modelo bien delimitado como entorno de laboratorio.
- Evaluación de metodologías de fine-tune de rol: el diseño del dataset (ficha de personaje presente o ausente, formatos de acción distintos) sirve para comparar estrategias de condicionamiento por prompt de sistema.
- Generación de ficción interactiva en entornos recreativos privados: el modelo mantiene conversación multi-turno con un personaje definido en el prompt de sistema y reproduce estilos narrativos de forma consistente.
- Estudio de mimetismo de formato: útil para analizar cómo los modelos imitan la convención de acciones del histórico (`*acciones*`, `(acciones)`, prosa en tercera persona) según cómo se arranque la conversación.
- Banco de pruebas para cadenas de seguridad: sirve como modelo "sin filtro" para validar clasificadores de contenido, moderadores de salida y sistemas de detección de personajes no seguros.
- Análisis de datos sintéticos de rol: entrenado sobre conversaciones de personaje, puede emplearse como línea base para comparar la calidad de diálogos generados frente a otros fine-tunes de rol.
- Experimentos con modelos híbridos ligeros: al estar pensado para ejecutarse en GPUs de consumo (modelo de ~5,2B en bf16, o cuantizado en GGUF), sirve como referencia para pruebas de atención lineal Gated DeltaNet en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 10-11 GB de pesos más el espacio de activaciones, por lo que se necesitan aproximadamente 14-16 GB en la práctica; con cuantización GGUF (por ejemplo 4 bits) recomienda alrededor de 3-4 GB de pesos.
- GPU recomendadas: A100, H100 o GPUs de 24 GB (RTX 4090, RTX 3090) para bf16 en condiciones cómodas; para cuantizado GGUF bastan GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en bf16 en RTX 4090/3090 (24 GB) y con margen amplio en tarjetas de 16 GB; en cuantizado GGUF puede ejecutarse en tarjetas de 8 GB, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers >= 5.0 con `AutoModelForImageTextToText`; llama.cpp, Ollama y LM Studio mediante el repositorio GGUF hermano; no se mencionan vLLM ni TGI en la información disponible.
- Para velocidad: instalar `flash-linear-attention` y `causal-conv1d` para los núcleos de atención lineal.
- Latencia y throughput: no disponible.
- Parámetros de generación recomendados: `temperature 0.8`, `top_p 0.9`, `top_k 20`, `repetition_penalty 1.12`, `no_repeat_ngram_size 6`; añadir `<|im_end|>` como secuencia de parada si el entorno no lee `generation_config.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-rp-mix (este) | ~5,2B | No disponible | Rol en inglés | Apache-2.0 | Hugging Face, GGUF y LoRA hermanos |
| Qwen3.5-4B-abliterated | No disponible | No disponible | Base abliterado sin fine-tune de rol | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | No disponible | No disponible | Base multimodal sin abliterar | No indicada en la información | Hugging Face |
| Qwen3.5-4B-abliterated-rp-mix-lora | Adaptador (sobre ~5,2B) | No disponible | Adaptador LoRA de rol | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación y sin filtrado: el modelo base tiene la conducta de rechazo eliminada (abliteration) y el fine-tune se entrenó con contenido maduro, violencia y contenido sexual explícito entre personajes ficticios. El autor advierte explícitamente de no desplegarlo ante usuarios finales ni donde una salida sin moderación pueda causar daño.
- Riesgo de alucinación y deriva narrativa: con una penalización de repetición baja (en torno a 1.05) el modelo puede caer en bucles de repetición en prosa larga en tercera persona; se recomienda `repetition_penalty 1.12` y `no_repeat_ngram_size 6`.
- Si el runtime no lee `generation_config.json`, el modelo puede seguir escribiendo el turno siguiente del usuario; hay que añadir `<|im_end|>` como secuencia de parada.
- Las etiquetas think no se entrenaron ni se evaluaron; activar el modo de razonamiento puede degradar la calidad.
- Idioma limitado al inglés; no hay evaluación documentada en castellano.
- Longitud de contexto no documentada.
- Licencia: Apache-2.0 se hereda del modelo base y aplica a los pesos, pero el autor no reclama derechos sobre los textos subyacentes: parte de los datos proviene de novelas publicadas y de conversaciones generadas por LLM, sin desglose de procedencia. Antes de un uso comercial que no sea de investigación, habría que revisar ese punto.
- Evaluación mínima: 6 descargas y 0 likes en el Hub a fecha de la ficha, sin benchmarks publicados ni comunidad de validación.
- La capacidad de visión se hereda de la arquitectura, pero no hay ninguna evaluación de la misma tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix
- Modelo base abliterado: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated
- Adaptador LoRA: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-lora
- Versión cuantizada GGUF: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-GGUF
