# mjfmark/PhonoThink-Qwen-RL-v2-merged

## Resumen

PhonoThink-Qwen-RL-v2-merged es un modelo de lenguaje de 7.615.616.512 parámetros derivado de Qwen2.5-7B, publicado por el usuario mjfmark en Hugging Face. Se trata del resultado de aplicar un ajuste fino con GRPO (Group Relative Policy Optimization, una técnica de aprendizaje por refuerzo) sobre una versión previamente entrenada con SFT, mjfmark/qwen2.5-7b-multi-task-learning-data2221-2epoch, y fusionar posteriormente el adaptador LoRA resultante en pesos de 16 bits.

El modelo está orientado a tareas de corrección ortográfica en chino (chinese-csc, Chinese Spelling Correction) y a interacción conversacional, según las etiquetas de la model card. La relevancia de esta ficha es limitada: el modelo acumula 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas soportados, y la documentación disponible se limita a los enlaces al modelo base, al adaptador LoRA y al repositorio de código del pipeline GRPO.

Dada la ausencia de benchmarks, licencia explícita y datos de entrenamiento detallados, esta ficha debe tratarse como una evaluación preliminar de un modelo experimental de investigación, no como una opción lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (tag `qwen2`), pesos fusionados en 16 bits tras GRPO + fusión de LoRA |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B admite hasta 128K tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible; el checkpoint publicado está en 16 bits (repo de 15,2 GB). Al estar en formato safetensors compatible con transformers, es cuantizable a 8 y 4 bits con herramientas estándar |
| Idiomas soportados | No disponible (la model card menciona chinese-csc como tarea, pero no declara lista de idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers), compatible con text-generation-inference y endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B, un transformer decoder-only de 7.615.616.512 parámetros. El proceso de entrenamiento documentado en la model card consta de dos fases: primero un ajuste fino supervisado (SFT) que da lugar al modelo mjfmark/qwen2.5-7b-multi-task-learning-data2221-2epoch, descrito por su nombre como un entrenamiento multitarea con 2221 datos durante 2 épocas; después, un ajuste con GRPO mediante un adaptador LoRA (mjfmark/PhonoThink-Qwen-RL-v2-lora) que se fusiona en los pesos base para producir este checkpoint en 16 bits.

Las etiquetas del modelo indican que el entrenamiento con GRPO se orienta a "phonothink" y "chinese-csc": un pipeline de razonamiento (think) aplicado a la corrección ortográfica en chino. El código del pipeline GRPO está publicado en GitHub (carpeta `grpo_v2_revised` del repositorio sdmjf/Phonothink). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de DPO o RLHF adicional, ni innovaciones técnicas como decodificación especulativa.

## Capacidades

- Generación de texto en formato conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Corrección ortográfica en chino (Chinese Spelling Correction, CSC), tarea principal declarada en las etiquetas `chinese-csc`.
- Razonamiento explícito mediante modo "think", según la etiqueta `phonothink`; la model card no detalla el formato de las etiquetas think.
- Ajuste optimizado con GRPO (aprendizaje por refuerzo con recompensa de grupo), lo que sugiere capacidad de mejorar la precisión en tareas con recompensa verificable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible; la presencia de modo think sugiere razonamiento paso a paso, pero no está documentado.
- Capacidades multilingües: no disponible; solo se menciona chino como idioma de la tarea CSC.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Corrección ortográfica de textos en chino: el modelo está etiquetado específicamente con `chinese-csc`, por lo que su uso más directo es la detección y corrección de errores tipográficos y homófonos en documentos chinos, aprovechando el modo think para razonar sobre el contexto antes de proponer la corrección.
- Preprocesado de datos en pipelines de NLP: integrado como paso de normalización ortográfica en la construcción de corpus chinos, por ejemplo antes de entrenar modelos de traducción o clasificación.
- Asistentes conversacionales en chino experimentales: gracias a su formato conversacional y a los 7,6 mil millones de parámetros, puede gestionar diálogos multi-turno; su uso en producción está condicionado a una evaluación propia, dado que no hay benchmarks publicados.
- Investigación en RL para modelos de lenguaje: el modelo sirve como referencia reproducible para estudiar el efecto de GRPO sobre un SFT base, junto con el código en GitHub (`grpo_v2_revised`).
- Evaluación comparativa de técnicas de post-entrenamiento: permite comparar el checkpoint SFT base frente al checkpoint fusionado con GRPO en tareas de CSC, midiendo la mejora atribuible a la fase de refuerzo.
- Generación de datos sintéticos supervisados: puede emplearse para producir pares (texto incorrecto, texto corregido) en chino que alimenten otros modelos, siempre que se valide la calidad de las salidas mediante filtros automáticos.
- Prototipado en entornos de investigación con GPU de gama alta: con 15,2 GB en 16 bits, cabe en una única GPU de 24 GB cuantizado, lo que permite desplegarlo con vLLM o TGI para experimentos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 15,2 GB en safetensors de 16 bits, por lo que la inferencia en precisión completa requiere aproximadamente 16-18 GB de VRAM (pesos más caché KV y overhead). En cuantización de 8 bits se estima en torno a 8-9 GB y en 4 bits en torno a 5-6 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: para 16 bits, GPU de 24 GB o superior (RTX 4090, A10, L40S) o A100/H100 en entornos multiusuario con vLLM. Para cuantización 4/8 bits, GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) pueden ser suficientes con llama.cpp u Ollama.
- Cabe en consumer GPU: sí, en 16 bits en RTX 4090 (24 GB) y en cuantizaciones reducidas en tarjetas de 8-12 GB, sin datos medidos por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). Al ser safetensors estándar de Qwen2, también es convertible a GGUF para llama.cpp y Ollama, aunque no se menciona explícitamente en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoThink-Qwen-RL-v2-merged | 7,62 B | No disponible | CSC en chino + GRPO + modo think | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-7B (base oficial) | 7,62 B | Hasta 128K tokens (según documentación de Qwen, no confirmado en esta ficha) | Modelo generalista SFT/RLHF | Apache 2.0 (según Qwen2.5) | Hugging Face, ampliamente usado |
| mjfmark/qwen2.5-7b-multi-task-learning-data2221-2epoch | 7,62 B | No disponible | SFT multitarea, modelo base de este checkpoint | No disponible | Hugging Face |
| mjfmark/PhonoThink-Qwen-RL-v2-lora | Adaptador LoRA sobre 7,62 B | No disponible | Adaptador GRPO previo a la fusión | No disponible | Hugging Face |

La ventaja diferencial de PhonoThink-Qwen-RL-v2-merged frente a Qwen2.5-7B es la especialización en corrección ortográfica china con razonamiento explícito y GRPO; su debilidad es la falta de licencia declarada y de benchmarks, frente a la licencia Apache 2.0 y el ecosistema maduro del modelo original.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; el modelo hereda el base Qwen2.5-7B (normalmente Apache 2.0), pero el autor no lo declara, por lo que debe consultarse antes de cualquier uso en producción.
- Idiomas no declarados: aunque la tarea CSC es en chino, no hay garantía documentada de calidad en castellano u otros idiomas; el modelo podría degradarse fuera del chino.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en CSC, MMLU, HumanEval ni en tareas de razonamiento general.
- Riesgo de alucinación: como todo modelo de 7B con ajuste por refuerzo, puede generar correcciones plausibles pero incorrectas; en CSC esto implica introducir errores nuevos, por lo que se recomienda validación automática en pipelines.
- Longitud de contexto no confirmada: la model card no especifica si se preserva la ventana de 128K de Qwen2.5-7B tras el ajuste GRPO.
- Señales de madurez bajas: 0 descargas, 0 likes, creado y actualizado el mismo día (31 de diciembre de 2026); es un artefacto experimental sin validación comunitaria.
- Posible dependencia del formato de etiquetas think: si el modelo fue entrenado con etiquetas de razonamiento, el rendimiento puede degradarse cuando se invoca sin ese formato; la model card no documenta la plantilla de prompt.
- Tamaño del repo de 15,2 GB: requiere espacio en disco y ancho de banda considerables para descarga e inferencia en 16 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjfmark/PhonoThink-Qwen-RL-v2-merged
- Modelo base SFT: https://huggingface.co/mjfmark/qwen2.5-7b-multi-task-learning-data2221-2epoch
- Adaptador LoRA GRPO: https://huggingface.co/mjfmark/PhonoThink-Qwen-RL-v2-lora
- Código GRPO en GitHub: https://github.com/sdmjf/Phonothink/tree/main/grpo_v2_revised
