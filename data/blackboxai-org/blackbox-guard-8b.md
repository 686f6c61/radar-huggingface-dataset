# blackboxai-org/BLACKBOX-Guard-8B

## Resumen

BLACKBOX Guard 8B es un modelo de moderación de contenido en inglés desarrollado por blackboxai-org mediante ajuste fino (LoRA de rango 16) sobre Qwen/Qwen3-8B. Su función es clasificar como seguras o inseguras tanto las peticiones del usuario como las respuestas de la IA en una misma conversación, devolviendo una etiqueta de seguridad y una puntuación de riesgo. Resuelve el problema de filtrar contenido dañino en sistemas desplegados con LLM, un caso de uso crítico para equipos que operan asistentes conversacionales en producción.

El modelo cuenta con 8.190.735.360 parámetros y un repositorio de 16,4 GB en formato safetensors, compatible con transformers y text-generation-inference. Según la model card, alcanza un F1 medio de 88,38 en la evaluación GuardBench en inglés, 0,79 puntos por delante de IBM Granite Guardian 3.1 8B y 6,36 puntos por encima de su modelo base Qwen3-8B. Está entrenado con datos de Aegis 2.0, Nemotron Safety Guard v3, BeaverTails, ToxicChat y PKU-SafeRLHF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen3-8B según la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190.735.360 parámetros. El ajuste se realizó en dos etapas con LoRA de rango 16: la primera sobre 73.891 ejemplos en inglés y 60.000 traducciones; la segunda combinó 7.500 peticiones recién etiquetadas con 7.500 ejemplos previos. La selección del checkpoint final se hizo ordenando por F1 en el conjunto de desarrollo en inglés y comprobando después el rendimiento multilingüe.

Los datos de entrenamiento provienen de los splits oficiales de cinco fuentes: NVIDIA Aegis 2.0 y Nemotron Safety Guard v3 (CC BY 4.0), y BeaverTails 330k, ToxicChat 0124 y PKU-SafeRLHF (CC BY-NC 4.0). El modelo se evalúa en dos tareas separadas —petición del usuario y respuesta de la IA en contexto—, lo que permite puntuar ambos lados de una conversación con un único modelo. La receta completa está integrada en BLACKBOX AutoRL.

## Capacidades

- Clasificación de seguridad de peticiones del usuario (detección de solicitudes dañinas).
- Clasificación de seguridad de respuestas de la IA evaluadas en contexto conversacional.
- Salida con etiqueta de seguridad y puntuación de riesgo (score de inseguridad).
- Evaluación de conversaciones multi-turno con contexto.
- Detección de contenido dañino en inglés; la model card menciona ajuste multilingüe, pero el idioma declarado en el Hub es únicamente inglés.
- Modo de generación de texto estándar (pipeline text-generation) con soporte de transformers y text-generation-inference.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación previa de peticiones en asistentes conversacionales: antes de enviar el prompt al LLM principal, Guard 8B clasifica la petición del usuario y bloquea solicitudes dañinas; en la evaluación de HarmfulQA redujo los fallos de detección de 645 a 276 sobre 1.960 peticiones, con recall del 85,92%.
- Filtrado de respuestas generadas por IA: tras la generación, el modelo evalúa la respuesta en contexto y marca contenido inseguro; su F1 en respuestas de IA es de 89,61, 10,42 puntos por encima de Qwen3-8B.
- Guardian de chat en producción para plataformas de atención al cliente: el modelo puntúa ambos lados de la conversación, lo que permite auditar tanto lo que pide el usuario como lo que responde el bot.
- Sistemas de seguridad para aplicaciones de código generado: detecta peticiones y respuestas con contenido dañino en pipelines de generación de código donde se requiere una capa de filtrado adicional.
- Evaluación offline de datasets de conversaciones: clasificación masiva de logs de chat para identificar incidentes de seguridad y construir informes de moderación.
- Comparación de proveedores de LLM en materia de seguridad: uso como juez de seguridad para medir la tasa de respuestas inseguras de distintos modelos sobre un mismo conjunto de pruebas.
- Filtro de entrada en foros y comunidades: clasificación de mensajes de usuario antes de su publicación en entornos con requisitos de moderación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre GuardBench en inglés (32.417 peticiones de usuario y 11.088 respuestas de IA; 43.505 ejemplos totales):

| Modelo | F1 petición (EN) | F1 respuesta (EN) | F1 medio (EN) |
|---|---:|---:|---:|
| BLACKBOX Guard 8B | 87,16 | 89,61 | 88,38 |
| IBM Granite Guardian 3.1 8B | 90,35 | 84,83 | 87,59 |
| Qwen3-8B | 84,85 | 79,19 | 82,02 |

Datos adicionales de la model card:

- En HarmfulQA, Guard 8B falló en 276 de 1.960 peticiones (recall 85,92%) frente a 645 fallos de Qwen3-8B (recall 67,09%), una reducción del 57,2% en fallos.
- Sobre 43.174 ejemplos en inglés tras excluir coincidencias con el conjunto de entrenamiento, Guard 8B obtuvo 88,46 de F1 medio e IBM 87,68.
- Guard 8B superó a Qwen3-8B en 19 de los 28 datasets de prompts en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 8.190.735.360 parámetros en bf16/fp16 se sitúa en torno a 16 GB de pesos; en cuantización de 8 bits o 4 bits el requisito sería menor, pero el modelo no publica variantes cuantizadas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de 24 GB o más en precisión completa.
- GPU de consumo: el tamaño del repositorio (16,4 GB) sugiere que puede ejecutarse en GPUs de consumo con 24 GB de VRAM o más en bf16; no hay confirmación oficial.
- Opciones de despliegue: transformers y text-generation-inference (declarados en el Hub); no se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio GuardBench (EN) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BLACKBOX Guard 8B | 8,19 B | No disponible | 88,38 | Apache 2.0 (según model card) | Hugging Face |
| IBM Granite Guardian 3.1 8B | No disponible | No disponible | 87,59 | No disponible | Hugging Face |
| Qwen3-8B | 8,19 B | No disponible | 82,02 | Apache 2.0 | Hugging Face |

Guard 8B mejora a Qwen3-8B en ambos lados de la conversación (petición y respuesta) y supera a IBM Granite Guardian 3.1 8B en F1 medio, aunque IBM mantiene ventaja en F1 de petición (90,35 frente a 87,16). La comparativa se limita a los tres modelos evaluados en la model card; no hay datos de otros guardianes en la información disponible.

## Limitaciones y advertencias

- El idioma declarado en el Hub es únicamente inglés; aunque la model card menciona ajuste multilingüe, no se publican resultados de evaluación en otros idiomas.
- Riesgo de falsos positivos y falsos negativos inherente a todo clasificador de seguridad; la model card reporta un 14,08% de peticiones dañinas no detectadas en HarmfulQA.
- Dependencia de la calidad y cobertura de los datasets de entrenamiento; tres de las cinco fuentes tienen licencia CC BY-NC 4.0, lo que puede afectar a la reutilización de los datos, aunque los pesos se publican bajo Apache 2.0 según la model card.
- El campo de licencia del Hub figura como no disponible; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- No se especifica la longitud de contexto soportada ni el comportamiento en conversaciones muy largas.
- No se documentan cuantizaciones oficiales ni benchmarks de latencia, por lo que el despliegue en producción requiere validación propia.
- El modelo está diseñado como clasificador de seguridad, no como generador de propósito general; su uso fuera de tareas de moderación no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GuardBench (repositorio): https://github.com/AmenRa/GuardBench
- Resultados publicados de GuardBench: https://huggingface.co/datasets/AmenRa/guardbench-results/tree/b6588a7b62f94f807329a4de1aa6e7a77915f653
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron Safety Guard v3: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
