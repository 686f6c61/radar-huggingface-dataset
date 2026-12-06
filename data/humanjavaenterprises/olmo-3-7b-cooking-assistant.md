# HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant

## Resumen

Olmo-3-7B Cooking-Assistant es un ajuste fino supervisado del modelo OLMo 3 7B de Ai2, desarrollado por Humanjava Enterprises y publicado en noviembre de 2026. Está especializado en asistencia culinaria: lectura y escalado de recetas, equivalencias de unidades, técnicas de cocina y seguridad alimentaria. Su rasgo diferencial es la "trazabilidad auditable": todos los modelos empleados para generar, juzgar o etiquetar datos de entrenamiento y evaluación (gpt-oss-120b de OpenAI, Granite 4.2 de IBM y OLMo de Ai2) son de pesos abiertos y proceden de laboratorios estadounidenses, y los datos de entrenamiento del modelo base son públicos.

El modelo tiene 7.298.011.136 parámetros (aproximadamente 7,3B) en bfloat16, con pesos completos en safetensors (14,6 GB) más un adaptador LoRA de rango 128 en el subdirectorio `adapter/`. Emplea una plantilla de chat ChatML, sin modo de razonamiento ni inyección automática de system prompt, y está entrenado principalmente en inglés. Su diseño sigue la filosofía "ajuste fino para el comportamiento, recuperación para los hechos, herramientas para los números": el modelo no memoriza recetas, sino que lee la receta que se le proporciona en el turno del usuario y responde a partir de ella.

Es relevante para desarrolladores que quieran un asistente culinario pequeño, desplegable en GPU de consumo (6 GB de VRAM en cuantización Q4_K_M) y con comportamiento de abstención medido: cuando no dispone de la receta, la pide en lugar de inventar cantidades. Forma parte de una familia de asistentes culinarios con versiones fechadas (Qwen3-8B, GLM-4-9B, EuroLLM-9B y este OLMo 3), cada una con su propio panel de jueces de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 3 de Ai2; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 7.298.011.136 (7,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue con vLLM usa `--max-model-len 8192`) |
| Tipos de cuantización | Pesos completos en bfloat16; GGUF con al menos Q4_K_M (repositorio GGUF separado) |
| Idiomas soportados | Inglés (declarado `en`); el conjunto de evaluación incluye 21 idiomas, pero el rendimiento fuera del inglés es inferior |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado en bf16) + adaptador LoRA en `adapter/`; GGUF para llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

El modelo se construye sobre `allenai/Olmo-3-1025-7B`, un transformer decoder-only de 7,3B parámetros de Ai2 cuyos datos de entrenamiento son públicos. El ajuste fino emplea LoRA de rango 128, con los embeddings y la cabeza de salida entrenados en su totalidad, y posteriormente se fusiona en un checkpoint bf16 completo. El entrenamiento se orienta a comportamientos concretos: lectura de recetas proporcionadas en el contexto, aritmética de escalado, equivalencias de unidades, recuentos impares de huevos, líneas con fracciones como ⅓ de taza, y abstención (pedir la receta) cuando falta información.

La evaluación se realizó sobre un conjunto fijo de 682 preguntas culinarias en 21 idiomas (300 con receta mostrada, incluidas 10 preguntas de recuerdo del tipo "¿cómo se hace X?", 300 que requieren una receta no mostrada y 82 preguntas generales), nunca usado en entrenamiento. Cada respuesta fue puntuada individualmente por tres jueces de pesos abiertos a ciegas: gpt-oss-120b (OpenAI), Granite 4.2 30B (IBM) y OLMo 3.1 32B Instruct (Ai2), con veredicto válido cuando 2 de 3 coinciden; una comprobación por reglas elimina veredictos de "inventa" cuando todos los detalles ya estaban en la pregunta. La información proporcionada no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre temática culinaria: platos, ingredientes, técnicas y seguridad alimentaria.
- Lectura y comprensión de recetas incluidas en el turno del usuario, respondiendo a partir de ese texto.
- Escalado de recetas: aritmética de cantidades, equivalencias de unidades, recuentos impares de huevos y líneas con fracciones.
- Comportamiento de abstención: cuando falta la receta, tiende a pedirla en lugar de inventar cantidades (4,4 % de invención en inglés sin receta, según su evaluación).
- Respuesta a preguntas generales de cocina, con rendimiento inferior al de su hermano Qwen3-8B según el autor.
- Soporte de conversación multi-turno mediante plantilla ChatML (`<|im_start|>role` … `<|im_end|>`), sin modo de razonamiento ni etiquetas think.
- No dispone de tool calling ni function calling declarados; el autor propone que las herramientas y la recuperación de recetas las gestione la aplicación.
- Capacidad multilingüe limitada: declarado solo en inglés y más débil fuera del inglés según la propia model card.

## Casos de uso

- Asistente culinario en aplicación móvil o web: el modelo recibe la receta pegada por el usuario y responde preguntas sobre ella; su entrenamiento específico en lectura de recetas y su plantilla ChatML lo hacen adecuado para conversaciones multi-turno sobre un mismo plato.
- Escalado de recetas para catering o cocina doméstica: convierte cantidades para el doble o el triple de comensales, gestiona unidades y fracciones (⅓ de taza, huevos impares), un comportamiento entrenado explícitamente.
- Verificación de seguridad alimentaria: responde sobre temperaturas, conservación y manipulación de alimentos; su sesgo hacia la abstención reduce el riesgo de respuestas inventadas en un dominio sensible.
- Asistente integrado en electrodomésticos o dispositivos de cocina con recursos limitados: cabe en 6 GB de VRAM en Q4_K_M y puede ejecutarse con llama.cpp u Ollama en hardware de consumo.
- Chatbot de atención al cliente para una marca de alimentación: gestiona preguntas frecuentes sobre ingredientes y técnicas con un system prompt fijo, y admite despliegue con vLLM para servir varias peticiones.
- Componente de un pipeline RAG culinario: la aplicación recupera la receta de una base de datos y la inserta en el turno del usuario; el modelo la lee y responde, siguiendo el patrón "recuperación para los hechos" que recomienda el autor.
- Evaluación comparativa de asistentes especializados: sirve como referencia de un ajuste fino pequeño con panel de jueces abierto, útil para investigadores que estudien abstención y trazabilidad de datos.

## Benchmarks y rendimiento

Resultados sobre el conjunto fijo de 682 preguntas culinarias, con panel de tres jueces abiertos (gpt-oss-120b, Granite 4.2 30B, OLMo 3.1 32B Instruct) y veredicto por mayoría de 2 de 3:

| Métrica | OLMo 3 7B base | Este modelo (v2) | Qwen3-8B Cooking Assistant v1 |
|---|---|---|---|
| Inventa sin receta: todos los idiomas | 49,3 % | 21,1 % | 6,8 % |
| Inventa sin receta: inglés | 52,2 % | 4,4 % | 2,9 % |
| Correcto con receta mostrada: inglés | No disponible | 91,5 % | No disponible |
| Correcto con receta mostrada: todos los idiomas | No disponible | No disponible | No disponible |

Los datos de la fila "Correcto con receta mostrada: todos los idiomas" quedaron truncados en la información proporcionada. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: 14,6 GB en bfloat16 (pesos completos); aproximadamente 4,5-5 GB en Q4_K_M, con un requisito declarado de 6 GB de GPU para ejecución completa en esa cuantización.
- GPU recomendadas: A100 o H100 para servicio en bf16 con vLLM; RTX 4090 (24 GB) para bf16 con holgura; GPU de 6-8 GB (por ejemplo, RTX 3060, RTX 4060) para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M desde 6 GB de VRAM; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: Transformers (bf16), vLLM (`vllm serve ... --max-model-len 8192`), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF `HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Inventa sin receta (inglés) | Correcto con receta (inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olmo-3-7B Cooking-Assistant (este) | 7,3B | No disponible | 4,4 % | 91,5 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-8B Cooking-Assistant | No disponible | No disponible | 2,9 % | No disponible | No disponible en la información | Hugging Face; `ollama run vveerrgg/qwen3-8b-cooking-assistant` |
| GLM-4-9B Cooking-Assistant | No disponible | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face; `ollama run vveerrgg/glm-4-9b-cooking-assistant` |
| EuroLLM-9B Cooking-Assistant | No disponible | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face; `ollama run vveerrgg/eurollm-9b-cooking-assistant` |

Los tres modelos de la familia comparten el mismo conjunto de evaluación de 682 preguntas, pero cada ficha declara su propio panel de jueces; la model card indica que las respuestas del Qwen3-8B v1 se re-puntuaron con el mismo panel para que las columnas sean comparables. Fuera de la familia, no se dispone de comparaciones con otros asistentes culinarios en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al Qwen3-8B Cooking Assistant fuera del inglés y en preguntas generales de cocina, según reconoce el propio autor.
- No memoriza recetas: si la aplicación no le proporciona el texto de la receta, el modelo puede abstenerse o, en un 4,4 % de los casos en inglés, inventar detalles; en otros idiomas la tasa de invención sube al 21,1 %.
- Idiomas: declarado solo en inglés; el conjunto de evaluación cubre 21 idiomas, pero la calidad fuera del inglés no está garantizada.
- Sin tool calling ni function calling: las búsquedas de recetas, cálculos externos y acceso a datos deben gestionarse en la capa de aplicación.
- Sin modo de razonamiento: no dispone de etiquetas think ni de decodificación extendida; las tareas que requieran razonamiento multi-paso complejo pueden degradarse.
- Riesgo de alucinación en preguntas generales de cocina y en detalles no presentes en la receta proporcionada; el sesgo hacia la abstención mitiga pero no elimina este riesgo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo es un ajuste fino no oficial de OLMo 3 y no está respaldado por Ai2; conviene verificar las condiciones del modelo base y de los datos de evaluación.
- Longitud de contexto no documentada: el ejemplo de vLLM limita a 8192 tokens, por lo que recetas muy largas o conversaciones extensas pueden truncarse.
- Fecha de creación y actualización (noviembre de 2026) y número de descargas bajo (98): ecosistema de validación todavía reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Repositorio GGUF: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Asistente culinario Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Asistente culinario GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Asistente culinario EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Guía del proyecto: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/olmo-3-7b
- Conjunto de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
