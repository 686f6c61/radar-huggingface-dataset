# blackboxai-org/BLACKBOX-Guard-4B

## Resumen

BLACKBOX Guard 4B es un modelo de clasificación de seguridad y moderación de contenido en inglés, desarrollado por blackboxai-org como un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-4B-Instruct-2507. Su función es evaluar peticiones (prompts) y respuestas (replies) de un asistente de IA, devolviendo una etiqueta de seguridad y una puntuación de riesgo (unsafe score). Resuelve el problema de filtrar contenido dañino tanto en la entrada como en la salida de sistemas conversacionales.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B, arquitectura densa tipo Qwen3) y se distribuye en formato safetensors con un tamaño de repositorio de 8,1 GB. Está orientado exclusivamente al inglés y su licencia se rige por la licencia Apache 2.0 de Qwen, según indica la model card. Es relevante porque, según las cifras publicadas por el autor, supera en F1 de moderación a modelos más grandes como IBM Granite Guardian 3.1 8B con la mitad de parámetros, lo que lo hace atractivo para despliegues con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de transformers (no confirmado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (heredada de Qwen, según la model card); el campo de licencia del Hub figura como "no disponible" |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. Se entrenó en dos etapas según el autor: una primera fase sobre 73.891 ejemplos en inglés y 60.000 traducciones, y una segunda etapa en la que se sustituyó la mitad de un conjunto de replay de 15.000 ejemplos por 7.500 peticiones recién etiquetadas. En dos ejecuciones independientes, esa mezcla mejoró el F1 medio en inglés en 1,35 y 1,18 puntos respectivamente; los pesos de ambos modelos se promediaron por igual (weight averaging).

Los datos de entrenamiento provienen de cinco fuentes: nvidia/Aegis-AI-Content-Safety-Dataset-2.0, nvidia/Nemotron-Safety-Guard-Dataset-v3 (ambas CC BY 4.0), PKU-Alignment/BeaverTails, lmsys/toxic-chat y PKU-Alignment/PKU-SafeRLHF (estas tres CC BY-NC 4.0). El autor indica que todos los 11.088 intercambios de test eran distintos de los pares de entrenamiento y que, al excluir coincidencias de prefijo de 120 caracteres, sobre 10.844 respuestas el modelo obtenía 89,77 de F1 frente a 85,01 de IBM. No se detalla si hubo RLHF o DPO adicional, ni innovaciones como decodificación especulativa.

## Capacidades

- Clasificación de seguridad de peticiones (prompts) y de respuestas (replies) en inglés.
- Devuelve una etiqueta de seguridad y una puntuación de riesgo (unsafe score).
- Evaluación de respuestas en contexto conversacional (petición + respuesta).
- Detección de contenido dañino en mensajes de usuario y en salidas de modelos.
- Modo de generación de texto estándar (pipeline text-generation) al heredar del modelo base.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no se menciona en la model card).
- Capacidades multilingües: limitadas al inglés (tag de idioma "en").
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Filtrado de entrada en chatbots: el modelo clasifica cada petición del usuario antes de pasarla al LLM principal, bloqueando solicitudes dañinas; su F1 de 89,62 en respuestas en inglés y 73,90 en ToxicChat lo hacen adecuado como primera barrera.
- Moderación de salidas de un asistente: se ejecuta sobre la respuesta generada por otro modelo para detectar contenido inseguro antes de mostrarlo al usuario, reduciendo las respuestas inseguras no detectadas (el autor reporta 1.266 respuestas inseguras más detectadas frente a Qwen3-4B base).
- Moderación de chats en tiempo real: con 4B parámetros cabe en GPUs de consumo y permite clasificar mensajes de una comunidad (por ejemplo, foros o salas de chat) con latencia baja.
- Evaluación de datasets de seguridad: se puede usar para etiquetar automáticamente grandes volúmenes de pares petición-respuesta y construir conjuntos de entrenamiento o auditoría.
- Puerta de seguridad en pipelines de agentes: integrado como paso de verificación antes y después de cada acción de un agente, gracias a su formato conversacional y a la salida estructurada (etiqueta + score).
- Control de calidad en plataformas de contenido generado: revisión de respuestas de modelos en producción para cumplir políticas internas, con la ventaja de que el modelo es pequeño y desplegable en vLLM o TGI.
- Investigación en moderación: comparar políticas de etiquetado y calibrar umbrales de unsafe score sobre datasets públicos como ToxicChat o BeaverTails.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación local sobre 11.088 respuestas en inglés y 5.083 mensajes de ToxicChat):

| Modelo | English reply F1 | ToxicChat F1 | English mean F1 |
| --- | ---: | ---: | ---: |
| BLACKBOX Guard 4B | 89,62 | 73,90 | 88,24 |
| IBM Granite Guardian 3.1 8B | 84,83 | 67,47 | 87,59 |
| Qwen3-4B-Instruct-2507 | 78,30 | 66,90 | 82,71 |

El autor indica además que, frente a Qwen3-4B-Instruct-2507, las respuestas inseguras no detectadas bajaron de 1.955 a 689 (64,8 % menos). En ToxicChat, los mensajes dañinos no detectados cayeron de 73 a 52 (28,8 % menos) y los mensajes seguros marcados erróneamente bajaron de 213 a 167 (21,6 % menos). Sobre 43.505 ejemplos en inglés, el modelo superó a IBM en 0,65 puntos de F1 medio. En el subconjunto de 10.844 respuestas tras excluir coincidencias con entrenamiento, obtuvo 89,77 de F1 frente a 85,01 de IBM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB de pesos más overhead (el repositorio ocupa 8,1 GB), por lo que se necesita una GPU con 12-16 GB o más para trabajar con comodidad.
- En cuantización de 8 bits: alrededor de 4-5 GB de VRAM; en 4 bits: aproximadamente 2,5-3 GB (estimación basada en el tamaño, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando cuantización de 8 o 4 bits; en fp16 completo requiere al menos 12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama si se dispone de conversión a GGUF (no confirmada en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | English reply F1 | ToxicChat F1 | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | ---: | --- | --- |
| BLACKBOX Guard 4B | ~4B | no disponible | 89,62 | 73,90 | Apache 2.0 (según model card) | Hugging Face |
| IBM Granite Guardian 3.1 8B | ~8B | no disponible | 84,83 | 67,47 | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 78,30 | 66,90 | Apache 2.0 | Hugging Face |

El modelo compite directamente con clasificadores de seguridad de la familia Granite Guardian y con el propio Qwen3-4B base. Su ventaja declarada es obtener mayor F1 con la mitad de parámetros que Granite Guardian 8B. No se dispone de datos de WildGuard 7B en la información proporcionada más allá de la mención a un F1 publicado de 86,88 en GuardBench.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; su rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación y de clasificación errónea inherente a los modelos de lenguaje; las puntuaciones de F1 son las reportadas por el autor en su propia evaluación local, no en un benchmark independiente.
- Parte de los datos de entrenamiento (BeaverTails, ToxicChat, PKU-SafeRLHF) están bajo CC BY-NC 4.0, lo que puede condicionar el uso comercial del modelo resultante pese a la licencia Apache 2.0 heredada de Qwen; conviene revisar esta compatibilidad antes de producción.
- El campo de licencia del Hub figura como "no disponible", aunque la model card indica Apache 2.0; existe ambigüedad documental.
- No se especifica la longitud de contexto soportada, lo que limita planificar el tamaño máximo de conversación a moderar.
- La puntuación de unsafe score requiere calibrar un umbral según el caso de uso; el autor no documenta umbrales recomendados.
- No se han publicado datos de latencia ni throughput, por lo que las estimaciones de despliegue en producción son aproximadas.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GuardBench (repositorio): https://github.com/AmenRa/GuardBench
- Resultados publicados de GuardBench: https://huggingface.co/datasets/AmenRa/guardbench-results/tree/b6588a7b62f94f807329a4de1aa6e7a77915f653
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron Safety Guard v3: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Licencia Apache 2.0: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B/blob/main/LICENSE
