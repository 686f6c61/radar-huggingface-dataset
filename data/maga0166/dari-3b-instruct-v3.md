# maga0166/dari-3b-instruct-v3

## Resumen

Dari 3B Instruct v3 es un ajuste fino (LoRA) del modelo Qwen/Qwen2.5-3B-Instruct, realizado por el usuario maga0166. El modelo se ha entrenado sobre un conjunto de datos propio denominado "Dari's dataset v3", compuesto por 1156 pares pregunta/respuesta que incluyen una FAQ limpia, lecciones de profesor, notas de investigación, proyectos, small talk y preguntas en tiempo real sobre fecha y hora.

El objetivo declarado es obtener un asistente conversacional en ruso con personalidad y conocimiento específicos del proyecto "Dari". La relevancia actual es limitada: se trata de un modelo experimental, con cero descargas y cero likes en el momento de la consulta, y sin licencia especificada. Aun así, resulta útil como ejemplo de adaptación de un transformer de 3B parámetros mediante LoRA sobre hardware modesto (2x Tesla T4 en Kaggle).

La arquitectura subyacente es Qwen2, un transformer denso de 3B parámetros, sobre el que se ha aplicado un adaptador de rango r=16 entrenado durante 2 épocas. El repositorio tiene un tamaño de 6,4 GB e incluye tanto el adaptador LoRA como los pesos fusionados en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (heredados de la base; recuento sin verificar según la plataforma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru (ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA y modelo fusionado en fp16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de la familia Qwen2. Sobre él se ha entrenado un adaptador LoRA de rango r=16 durante 2 épocas y 1156 pares pregunta/respuesta. El entrenamiento se realizó en Kaggle con dos GPUs Tesla T4. El adaptador se ha fusionado en un archivo `model.safetensors` en fp16, y el repositorio conserva adicionalmente la carpeta `adapter/` con el LoRA sin fusionar.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset (más allá de la enumeración de categorías), ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto conversacional en ruso.
- Small talk y gestión de personalidad ("persona/small talk" en el dataset).
- Respuestas sobre fecha y hora en tiempo real (según el dataset "live date/time Q&A").
- Contenido de tipo FAQ, lecciones y notas de investigación, presumiblemente relacionado con el proyecto "Dari".
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingües: limitadas al ruso según los metadatos; el modelo base sí soporta más idiomas, pero el adaptador no documenta su conservación.
- Thinking mode, visión, audio: no disponible.

## Casos de uso

- Asistente zonal del proyecto Dari: el modelo respondería las preguntas frecuentes de la FAQ de Dari, gestión de conversaciones multiturno cortas (contexto no documentado) y consultas habituales de usuarios del proyecto.
- Small talk y atención al cliente: al haber sido entrenado con pares de conversación informal, podría emplearse en chatbots de atención con personalidad fija en ruso, siempre que las limitaciones de tamaño y dataset se acepten.
- Respuestas sobre fecha y hora: útil como asistente de consulta rápida en calendario y hora local si se integra el modelo en un bot.
- Tutoría con lecciones predefinidas: la inclusión de lecciones de profesor en el dataset permite usarlo como tutor sencillo sobre temas concretos de Dari, aunque la cobertura está limitada a esos contenidos.
- Prototipado en entornos con hardware modesto: al ser un 3B, se puede ejecutar en GPUs de consumo para pruebas rápidas y demos de loop de respuesta.
- Base para experimentos de ajuste fino: el adaptador LoRA de rango 16 disponible en el repositorio facilita reentrenar o modificar la personalidad sin tocar el modelo base.
- Documentación técnica del proyecto: pueden usarse las notas de investigación incluidas en el dataset como asistente de resumen para ese dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. No obstante, al derivarse de un modelo de 3B parámetros, en fp16 serían del orden de 6-8 GB de VRAM (el repositorio tiene 6,4 GB de pesos fusionados); en cuantizaciones de 8 bits o 4 bits cabría aproximadamente en 3-4 GB y 2 GB, respectivamente. Estas cifras son estimaciones basadas en el tamaño del modelo base y no en datos proporcionados por el autor.
- GPU recomendadas: Tesla T4 (la usada para el entrenamiento), A100, H100, RTX 4090, RTX 3090.
- Cabe en GPU de consumo como RTX 3060/4070/4080/4090 con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (según los tags), endpoints-compatible; vLLM y llama.cpp no aparecen documentados, pero el modelo base Qwen2.5-3B-Instruct está ampliamente soportado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dari 3B Instruct v3 | 3B (base Qwen2.5-3B-Instruct) | no disponible | no disponible | HF: maga0166/dari-3b-instruct-v3 |
| Qwen2.5-3B-Instruct | 3B | 32K (según especificaciones de Qwen, no confirmado en la información) | Apache 2.0 en el modelo base (no confirmado en la información) | HF: Qwen/Qwen2.5-3B-Instruct |
| Otros ajustes LoRA de 3B en ruso | no disponible | no disponible | no disponible | no disponible |
| Modelos instruct de 3B genéricos (Llama 3.2 3B, Gemma 2 2B, Phi-3 Mini) | 2-3.8B | variables | licencias específicas de cada proyecto | ampliamente disponibles |

## Limitaciones y advertencias

- Dataset muy pequeño (1156 pares): alto riesgo de sobreajuste y de respuestas frágiles ante preguntas fuera de dominio.
- Cobertura lingüística reducida al ruso; el comportamiento en otros idiomas no está documentado.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: elevado al ser un ajuste sobre un modelo de 3B con datos muy limitados.
- Licencia no disponible: no se puede garantizar uso comercial del adaptador ni del modelo fusionado sin consultar al autor y verificar la licencia del modelo base.
- El modelo está pensado para el dominio del proyecto Dari; extrapolarlo a otros dominios requiere evaluación adicional.
- Cero descargas y cero likes en la plataforma: no existe señal de validación comunitaria ni resultados reproducibles.
- El alcance del recuento de parámetros está sin verificar según la plataforma; no se deben inferir tamaños de peso o VRAM a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maga0166/dari-3b-instruct-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
