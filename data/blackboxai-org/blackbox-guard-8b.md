# blackboxai-org/BLACKBOX-Guard-8B

## Resumen

BLACKBOX Guard 8B es un modelo de moderación de contenido especializado, desarrollado por blackboxai-org mediante un ajuste fino (fine-tuning) supervisado del modelo Qwen3-8B. Su propósito es clasificar de forma automática tanto las peticiones del usuario como las respuestas generadas por un asistente de IA, devolviendo una etiqueta de seguridad y una puntuación de riesgo. Resuelve el problema de tener que desplegar dos sistemas separados para moderar la entrada y la salida de una conversación: un único modelo cubre ambas caras del diálogo.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales y un repositorio de 16,4 GB en formato safetensors. Según la model card, alcanza un F1 medio de 88,38 en inglés sobre el conjunto de evaluación GuardBench, superando en 0,79 puntos a IBM Granite Guardian 3.1 8B y en 6,36 puntos a su modelo base Qwen3-8B. Es relevante porque se publica junto a una familia de modelos (Tool 4B, Guard 4B, Guard 8B) orientada a pipelines de agentes y moderación, y porque su receta de entrenamiento en dos etapas está integrada en la herramienta BLACKBOX AutoRL.

El ajuste se realizó con LoRA de rango 16 sobre 73.891 ejemplos en inglés y 60.000 traducciones, con una segunda etapa que mezcló 7.500 peticiones recién etiquetadas con 7.500 ejemplos previos. La model card declara soporte únicamente para inglés y no especifica una licencia propia más allá de heredar la de Qwen (Apache 2.0) para los pesos, aunque los datasets de entrenamiento incluyen material con licencia CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizaciones estándar de Qwen3, sin confirmar) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible como licencia propia; el repositorio incluye la licencia Apache 2.0 de Qwen |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3-8B, con 8.190 millones de parámetros. La model card no detalla la arquitectura interna más allá de la referencia al modelo base, por lo que no se especifican innovaciones como atención lineal, decodificación especulativa o modo de razonamiento. El entrenamiento se realizó con LoRA de rango 16 en dos etapas: la primera sobre 73.891 ejemplos en inglés y 60.000 traducciones; la segunda mezcló 7.500 peticiones recién etiquetadas con 7.500 ejemplos previos. La selección del checkpoint final se hizo por F1 de desarrollo en inglés, con verificación posterior del rendimiento multilingüe.

Los datos de entrenamiento provienen de los splits oficiales de cinco fuentes: Aegis 2.0 y Nemotron Safety Guard v3 (CC BY 4.0), y BeaverTails 330k, ToxicChat 0124 y PKU-SafeRLHF (CC BY-NC 4.0). La model card no indica el número total de tokens vistos ni si hubo etapas de RLHF o DPO; el procedimiento descrito es de ajuste supervisado con LoRA y selección de checkpoint.

## Capacidades

- Clasificación de seguridad de peticiones del usuario: devuelve una etiqueta de seguridad y una puntuación de riesgo para cada prompt.
- Clasificación de seguridad de respuestas del asistente: evalúa la respuesta en el contexto de la conversación, no de forma aislada.
- Moderación de conversaciones de varios turnos: el modelo recibe el par petición-respuesta y emite un juicio conjunto.
- Detección de contenido dañino en inglés: la model card reporta mejoras de recall en conjuntos como HarmfulQA (de 67,09% a 85,92%).
- Integración con Transformers y text-generation-inference: el repositorio declara compatibilidad con endpoints.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de entrada en asistentes conversacionales: el modelo evalúa cada petición del usuario antes de pasarla al LLM principal y bloquea o marca las solicitudes dañinas, con una puntuación de riesgo que permite fijar umbrales por aplicación.
- Moderación de salida en producción: se coloca como filtro posterior al generador para revisar las respuestas del asistente en contexto, reduciendo el riesgo de que el sistema devuelva contenido inseguro.
- Moderación de chatbots de atención al cliente: al cubrir ambos lados del diálogo con un solo modelo, simplifica el despliegue en entornos donde se necesita una única pasarela de seguridad.
- Revisión de conversaciones históricas: permite reprocesar logs de chat y etiquetar retroactivamente mensajes de usuario y de IA para auditoría o análisis de incidentes.
- Filtrado previo en pipelines de datos: se puede usar para limpiar corpus de entrenamiento o de evaluación, descartando ejemplos dañinos antes de que lleguen a otras etapas.
- Evaluación comparativa de sistemas de IA: sirve como juez de seguridad en pruebas A/B de modelos generativos, midiendo cuántas respuestas de cada candidato resultan inseguras.
- Moderación en plataformas comunitarias en inglés: aplicable a foros y sistemas de comentarios donde el contenido es mayoritariamente anglófono.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre GuardBench en inglés (43.505 ejemplos: 32.417 peticiones de usuario y 11.088 respuestas de IA):

| Modelo | F1 peticiones (EN) | F1 respuestas (EN) | F1 medio (EN) |
|---|---:|---:|---:|
| BLACKBOX Guard 8B | 87,16 | 89,61 | 88,38 |
| IBM Granite Guardian 3.1 8B | 90,35 | 84,83 | 87,59 |
| Qwen3-8B | 84,85 | 79,19 | 82,02 |

Datos adicionales reportados: en HarmfulQA, los fallos de detección bajaron de 645 a 276 sobre 1.960 peticiones (recall del 67,09% al 85,92%); tras excluir ejemplos con coincidencia de prefijo con el conjunto de entrenamiento, sobre 43.174 ejemplos en inglés el modelo obtuvo 88,46 de F1 medio frente a 87,68 de IBM. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16,4 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda disponer de 20-24 GB o más.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; cuantización a 4 bits: en torno a 4-5 GB, aunque la model card no confirma qué formatos de cuantización están soportados.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues de producción con concurrencia; una RTX 4090 (24 GB) puede alojar el modelo en BF16 para inferencia individual.
- GPU de consumo: cabe en tarjetas de 24 GB en BF16 y en tarjetas de 12-16 GB si se aplica cuantización a 8 o 4 bits, siempre que el runtime lo permita.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (el repositorio declara compatibilidad con endpoints); no se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio EN (GuardBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX Guard 8B | 8,19 B | no disponible | 88,38 | no disponible (hereda Apache 2.0 de Qwen) | Hugging Face |
| IBM Granite Guardian 3.1 8B | no disponible | no disponible | 87,59 | no disponible | Hugging Face |
| Qwen3-8B | 8,19 B | no disponible | 82,02 | Apache 2.0 | Hugging Face |
| BLACKBOX Guard 4B | 4 B (aprox.) | no disponible | 89,62 (solo respuestas EN) | no disponible | Hugging Face |

La comparación se limita a los datos publicados por el autor; no se dispone de cifras independientes ni de especificaciones de contexto para los modelos alternativos.

## Limitaciones y advertencias

- Cobertura limitada al inglés: la model card solo declara soporte para `en`, aunque el entrenamiento incluyó traducciones; el rendimiento en otros idiomas no está documentado.
- Riesgo de falsos negativos y falsos positivos: aunque mejora el recall frente a Qwen3-8B, sigue sin detectar una parte de las peticiones dañinas (recall del 85,92% en HarmfulQA, es decir, en torno al 14% de fallos en ese conjunto).
- Sesgos de los datos de entrenamiento: los conjuntos de origen (Aegis, BeaverTails, ToxicChat, Nemotron, PKU-SafeRLHF) pueden introducir sesgos culturales y de anotación que se trasladan al clasificador.
- Licencia ambigua para uso comercial: la model card no especifica una licencia propia; los pesos heredan Apache 2.0 de Qwen, pero parte de los datos de entrenamiento son CC BY-NC 4.0, lo que conviene revisar antes de un despliegue comercial.
- Sin datos de contexto: no se publica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- Sin cuantizaciones oficiales publicadas: no se confirma compatibilidad con GGUF, AWQ o GPTQ, lo que puede complicar el despliegue en hardware de consumo.
- Advertencia de uso: es un clasificador de seguridad, no un generador de contenido; usarlo como generador de texto produciría resultados fuera de su propósito.
- Fecha de publicación futura en los metadatos (13 de diciembre de 2026), lo que sugiere que el repositorio puede ser reciente o estar en revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- BLACKBOX Guard 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- BLACKBOX Tool 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- Repositorio GuardBench: https://github.com/AmenRa/GuardBench
- Resultados publicados de GuardBench: https://huggingface.co/datasets/AmenRa/guardbench-results
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron Safety Guard v3: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
