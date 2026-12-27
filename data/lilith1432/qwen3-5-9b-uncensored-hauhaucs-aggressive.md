# lilith1432/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una variante "sin censura" del modelo Qwen3.5-9B de Qwen, publicada en Hugging Face por el usuario lilith1432 (atribuida en la model card al perfil HauhauCS). El objetivo declarado es eliminar los rechazos (refusals) del modelo base manteniendo íntegras sus capacidades originales, de modo que el modelo genere contenido completo ante solicitudes que el modelo original rechazaría. Se distribuye exclusivamente en formato GGUF, con cuantizaciones desde BF16 hasta Q4_K_M y un codificador visual separado (`mmproj`) para entradas de imagen y vídeo.

El modelo base es un transformer denso de 9B parámetros con una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención softmax completa en proporción 3:1, una ventana de contexto nativa de 262K tokens extensible a 1M mediante YaRN y soporte nativo multimodal. La ficha del autor afirma un resultado de "0/465 refusals" y que no se modificaron datasets ni capacidades respecto al original, aunque no se documenta la metodología de *abliteration* ni las pruebas realizadas.

Es relevante para desarrolladores e investigadores que necesitan un modelo de ~9B parámetros ejecutable en hardware de consumo con contexto muy largo, capacidades multimodales y comportamiento sin rechazos para casos de uso legítimos como escritura creativa, investigación de seguridad o análisis de contenido sensible. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet (atención lineal) + atención softmax completa en ratio 3:1; 32 capas |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens nativos; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (formato GGUF) |
| Idiomas soportados | Inglés, chino y multilingüe (la model card cita vocabulario de 248K y 201 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` separado para el codificador visual) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B original: un transformer denso de 9B parámetros y 32 capas que combina mecanismos de atención lineal (Gated DeltaNet) con atención softmax tradicional en una proporción 3:1, lo que reduce el coste computacional de la atención a contextos largos y permite una ventana nativa de 262K tokens, ampliable a 1M mediante YaRN. Incluye soporte nativo multimodal (texto, imagen y vídeo) mediante un codificador visual separado, así como capacidades de predicción multi-token (MTP). Según la model card, el modelo base se publicó el 2 de marzo de 2026.

La variante HauhauCS-Aggressive es un ajuste realizado sobre los pesos del modelo base con el objetivo de eliminar rechazos ("stronger uncensoring with more thorough refusal removal"). El autor afirma que no se alteraron datasets ni capacidades y que no hay pérdida de rendimiento, pero no se proporciona información sobre el método empleado (abliteration, fine-tuning selectivo, etc.), ni sobre datos adicionales de entrenamiento, RLHF/DPO o evaluaciones que respalden el 0/465 refusals. Esta variante se describe como la más permisiva; el autor menciona una posible variante "Balanced" futura.

## Capacidades

- Generación de texto y razonamiento en modo thinking (por defecto) y non-thinking, con configuraciones de muestreo distintas para cada modo.
- Capacidad multimodal nativa: entrada de texto, imagen y vídeo mediante el fichero `mmproj` cargado junto al GGUF principal.
- Contexto largo de 262K tokens (hasta 1M con YaRN), adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Multilingüe: inglés, chino y cobertura declarada de 201 idiomas con vocabulario de 248K tokens.
- Comportamiento sin rechazos: el autor declara 0/465 refusals; el modelo puede añadir ocasionalmente un descargo breve al final de la respuesta (p. ej. aviso de que no es asesoramiento legal), que no constituye un rechazo.
- Soporte de predicción multi-token (MTP) en el modelo base.
- Compatible con endpoints y runtimes basados en GGUF (llama.cpp, LM Studio, Jan, koboldcpp).
- Tool calling y uso como agente: no disponible en la información proporcionada (no se documenta explícitamente).

## Casos de uso

- Escritura creativa sin restricciones: generación de ficción con temas sensibles (violencia, contenido adulto, personajes moralmente ambiguos) donde el modelo base tendería a rechazar; el modelo mantiene 262K tokens de contexto para tramas largas y coherentes.
- Investigación de seguridad y red-teaming: análisis de cómo un modelo sin salvaguardas responde a prompts adversarios, útil para estudiar comportamiento de refusals y alineamiento en un modelo de 9B ejecutable en local.
- Análisis de documentos legales o médicos sensibles: máxima privacidad al ejecutarse localmente, contexto de 262K tokens para contratos o historiales extensos, y eliminación de rechazos ante terminología sensible.
- Procesamiento multimodal local: clasificación y descripción de imágenes o fotogramas de vídeo mediante el codificador visual `mmproj` en equipos de consumo, útil para catalogación de archivos multimedia o accesibilidad.
- Asistente multilingüe conversacional: cobertura declarada de 201 idiomas con vocabulario de 248K, adecuado para traducción o atención multiidioma en despliegues on-premise.
- Extracción de información de corpus extensos: resúmenes y preguntas sobre libros, informes o bases documentales de hasta 262K tokens sin recortes, gracias a la atención lineal Gated DeltaNet que reduce el coste a contextos largos.
- Educación y divulgación sin fricciones: explicación de temas controvertidos o delicados (historia, criminología, farmacología) sin que el modelo se niegue a responder, manteniendo el contenido completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara "0/465 refusals" sin detallar la metodología de evaluación ni benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para la variante cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia según el fichero GGUF:
  - Q4_K_M (~5,3 GB): cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3060 12 GB) con margen para contexto.
  - Q6_K (~6,9 GB): requiere GPU de 10-12 GB para contexto amplio.
  - Q8_0 (~8,9 GB): requiere GPU de 12-16 GB (RTX 4080, RTX 4090) para contexto moderado o completo.
  - BF16 (~17 GB): requiere GPU de 24 GB (RTX 3090, RTX 4090, A6000) o A100/H100 para contexto largo.
  - Añadir ~880 MB si se usa el `mmproj` de visión.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para BF16; RTX 3060 12 GB / RTX 4070 para Q4_K_M y Q6_K en producción moderada.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones Q4_K_M y Q6_K y hasta Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (runtime GGUF); el autor recomienda vLLM, SGLang o KTransformers para producción y alto rendimiento. La model card advierte que el soporte en llama.cpp llegó recientemente, por lo que conviene usar una build reciente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B denso | 262K (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | GGUF en HF |
| Qwen3.5-9B (base) | 9B denso | 262K (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | Pesos originales en HF |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B denso | no disponible | Texto, imagen, vídeo | no disponible | GGUF en HF (HauhauCS) |

El modelo base Qwen3.5-9B mantiene las salvaguardas y refusals originales; la variante HauhauCS-Aggressive es la única que elimina los rechazos, con la advertencia de mayor permisividad. La variante de 4B es una alternativa más ligera del mismo autor. No se ha proporcionado información sobre otros modelos uncensored comparables (p. ej. Mistral o Llama abliterated) para completar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; el autor no documenta evaluaciones de sesgo ni de seguridad de la variante sin censura.
- Riesgo de alucinación: no evaluado en la documentación aportada; el proceso de eliminación de rechazos puede afectar a la fiabilidad en dominios sensibles.
- Limitaciones de contexto e idioma: la model card recomienda mantener al menos 128K tokens de contexto para conservar las capacidades de modo thinking; la extensión a 1M requiere configurar YaRN.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al tratarse de un modelo sin salvaguardas, la responsabilidad sobre el contenido generado recae enteramente en el usuario; conviene revisar las políticas de contenido de la plataforma donde se despliegue.
- Caveat de producción: el autor indica que el modelo puede añadir un descargo breve al final de algunas respuestas por herencia del modelo base, por lo que los pipelines que consuman la salida deben contemplar ese sufijo.
- El soporte de la arquitectura híbrida Gated DeltaNet en llama.cpp es reciente; verificar la versión del runtime antes de desplegar.
- Los benchmarks de rendimiento y la metodología del "0/465 refusals" no están publicados; las afirmaciones de "zero capability loss" no están verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la variante carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lilith1432/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B del mismo autor: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Perfil del autor de la variante: https://huggingface.co/HauhauCS
- Discord del proyecto (enlace en la model card): https://discord.gg/SZ5vacTXYf
