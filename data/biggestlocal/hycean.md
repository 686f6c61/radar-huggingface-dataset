# biggestlocal/hycean

## Resumen

Hycean 12B (v2.2) es un ajuste fino (fine-tune) del modelo Gemma 4 12B de Google, desarrollado por el usuario biggestlocal y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está orientado a la generación de código, la ejecución autónoma de tareas y el razonamiento agéntico, con un enfoque explícito en la mitigación de bucles repetitivos (anti-loop) y en el cumplimiento estricto de formatos estructurados mediante bloques de razonamiento y llamadas a herramientas.

El entrenamiento combina destilación de trayectorias de modelos frontera (Kimi K3.1 Pro, DeepSeek V4.1 Flash y Qwen 3.8 Max), SFT con RSLoRA sobre 25.000 muestras agénticas y una fase final de aprendizaje por refuerzo con Fast-GRPO y diez recompensas verificables. El repositorio distribuye principalmente una cuantización Q4_K_M en formato GGUF optimizada para su uso con Ollama y LM Studio, además de los pesos en transformers.

Con 1.543.714.304 parámetros en los metadatos del Hub (etiquetado comercialmente como 12B), soporte para 14 idiomas y una ventana de contexto no especificada en la información disponible, Hycean 12B se posiciona como una alternativa local para pipelines de agentes y generación de código en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Gemma 4 12B) |
| Parametros totales | 1.543.714.304 (según metadatos del Hub; etiquetado como 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en transformers |
| Idiomas soportados | tr, en, de, fr, es, ar, ru, zh, ja, ko, pt, hi, id, bn |
| Licencia | Apache 2.0 (sujeta además a los términos de uso de Google Gemma) |
| Formato de pesos | safetensors (transformers), GGUF (Ollama/LM Studio) |

## Arquitectura y entrenamiento

Hycean 12B se construye sobre la arquitectura del transformer causal de Gemma 4 12B (`unsloth/gemma-4-12b-it`), preservando la sintaxis nativa de delimitadores de turno de Gemma (`<turn|>` y `<end_of_turn>`) como tokens atómicos en lugar de adoptar plantillas ChatML. Según la model card, esta decisión busca evitar la fragmentación de pesos en los delimitadores de turno y reducir las alucinaciones multi-turno en las que el modelo genera turnos de usuario virtuales.

El entrenamiento se organiza en tres fases. La primera consiste en destilación de trayectorias de razonamiento profundo generadas por modelos frontera (Kimi K3.1 Pro, DeepSeek V4.1 Flash y Qwen 3.8 Max). La segunda es un SFT anti-alucinación sobre 25.000 muestras agénticas con RSLoRA (r=64, alpha=64, `use_rslora=True`) y `neftune_noise_alpha=5.0`. La tercera aplica Fast-GRPO (Group Relative Policy Optimization) con un conjunto de diez recompensas verificables que premian el formato correcto de bloques de razonamiento y llamadas a herramientas, la ejecución válida de código Python, la precisión numérica en matemáticas, el cumplimiento del idioma solicitado, la citación de búsquedas web, la abstención calibrada, la autoverificación, la concisión y la penalización de bucles de 4-gramas repetidos.

## Capacidades

- Generación de texto y razonamiento estructurado mediante bloques de pensamiento (etiquetas think).
- Generación de código, con verificación de sintaxis Python ejecutable como parte del entrenamiento.
- Llamadas a herramientas (tool calling) en formato JSON dentro de bloques `<tool_call>`.
- Razonamiento agéntico multi-paso y planificación autónoma de tareas.
- Autoverificación y autocorrección dentro de bloques `<verify>`.
- Calibración de abstención: el modelo está entrenado para responder "no lo sé" ante consultas fuera de distribución.
- Citación de búsquedas web mediante tokens `[1]`, `[2]`, etc.
- Soporte multilingüe en 14 idiomas (turco, inglés, alemán, francés, español, árabe, ruso, chino, japonés, coreano, portugués, hindi, indonesio y bengalí).
- Mitigación de bucles repetitivos (anti-loop) entrenada explícitamente mediante recompensa GRPO.
- Cumplimiento estricto del idioma de respuesta solicitado.

## Casos de uso

- **Agentes autónomos de ejecución de código**: el modelo puede planificar, generar y verificar código Python en un bucle de razonamiento multi-paso, aprovechando el bloque `<verify>` y la recompensa de ejecución para reducir errores antes de devolver la respuesta final.
- **Asistentes de desarrollo integrados en IDE**: con tool calling en JSON y cumplimiento estricto de formato, puede invocarse desde extensiones que necesiten llamar a funciones del entorno (lectura de ficheros, ejecución de tests) sin romper la plantilla de conversación.
- **Atención al cliente multilingüe**: el soporte de 14 idiomas y la recompensa de cumplimiento de idioma permiten gestionar conversaciones multi-turno en turco, español, árabe o hindi sin cambiar de modelo.
- **Generación de código en pipelines de CI/CD**: la penalización de bucles y la verificación de sintaxis lo hacen adecuado para tareas de generación de parches o tests donde la salida debe ser ejecutable y no repetitiva.
- **Búsqueda aumentada con citas**: la recompensa de citación web permite construir asistentes que devuelvan respuestas con referencias `[1]`, `[2]` cuando se integran con un motor de búsqueda externo.
- **Despliegue local en estación de trabajo**: la cuantización Q4_K_M en GGUF y las instrucciones para Ollama y LM Studio permiten ejecutar el modelo en equipos con GPU de consumo sin depender de la nube.
- **Aplicación móvil Android (beta cerrada)**: el autor distribuye una app Android en beta cerrada para probar el modelo en dispositivos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, una cuantización Q4_K_M de un modelo etiquetado como 12B suele requerir del orden de 7-9 GB de VRAM, pero el dato no está confirmado en la model card.
- **GPU recomendadas**: no especificadas por el autor. El repositorio está orientado a ejecución local con Ollama y LM Studio.
- **Compatibilidad con GPU de consumo**: el formato GGUF Q4_K_M y las instrucciones para Ollama/LM Studio indican que el modelo está pensado para ejecutarse en GPU de consumo, aunque no se detallan modelos concretos.
- **Opciones de despliegue**: Ollama (con Modelfile proporcionado), LM Studio, transformers (biblioteca declarada en el Hub), text-generation-inference (etiqueta `text-generation-inference` presente en el repo).
- **Latencia y throughput**: no disponibles.
- **Parámetros de generación recomendados por el autor**: temperature 0.3, top_p 0.9, repeat_penalty 1.1, repeat_last_n 256, num_predict 2048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hycean 12B v2.2 | 1.543.714.304 (etiquetado 12B) | No disponible | Apache 2.0 + términos Gemma | Hugging Face, GGUF, Ollama | Fine-tune de Gemma 4 12B con GRPO anti-loop |
| Gemma 4 12B IT (`unsloth/gemma-4-12b-it`) | No disponible | No disponible | Términos de uso de Google Gemma | Hugging Face | Modelo base del que deriva Hycean |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- **Licencia dual**: aunque el modelo se distribuye bajo Apache 2.0, al derivar de Gemma 4 12B los usuarios deben cumplir también los términos de uso de Google Gemma, incluidas sus políticas de redistribución y restricciones de uso malicioso.
- **Riesgo de alucinación**: el autor declara haber entrenado explícitamente contra alucinaciones y a favor de la abstención calibrada, pero no se aportan métricas que cuantifiquen la tasa de alucinación resultante.
- **Contexto no especificado**: no se indica la longitud máxima de contexto, lo que dificulta planificar su uso en tareas de contexto largo.
- **Discrepancia en el número de parámetros**: los metadatos del Hub indican 1.543.714.304 parámetros mientras que la model card lo etiqueta como 12B; conviene verificar el tamaño real antes de dimensionar hardware.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Idiomas**: aunque se declaran 14 idiomas, el entrenamiento y las recompensas se describen principalmente en torno a turco e inglés, por lo que el rendimiento en el resto puede ser desigual.
- **Formato de conversación**: el autor advierte explícitamente de no usar plantillas ChatML y de respetar la plantilla nativa de Gemma 4; hacerlo puede degradar el comportamiento del modelo.
- **Parámetros de generación**: el autor desaconseja temperaturas altas para tareas de verificación de código estructurado.
- **Madurez del proyecto**: se trata de un fine-tune de un autor individual con 1 like y 4.602 descargas en el momento de la consulta, sin benchmarks publicados; conviene tratarlo con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/biggestlocal/hycean
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Beta cerrada Android (Google Play): https://play.google.com/apps/testing/com.biggestlocal.hycean
- Grupo de testers: mailto:hycean-testers@googlegroups.com
- Contacto para feedback: mailto:omerercelep381@gmail.com
