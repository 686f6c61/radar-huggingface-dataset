# hidekatsu-scratch/raxoi-usitat-1.0-300m-ja

## Resumen

raxoi-usitat-1.0-300m-ja es un modelo de lenguaje conversacional en japonés desarrollado por el usuario hidekatsu-scratch, obtenido mediante ajuste fino (fine-tuning) del modelo instruct SmolLM2-360M-Instruct de HuggingFaceTB. El modelo está orientado a generación de texto y diálogo en japonés, con un tamaño reducido de aproximadamente 300 millones de parámetros tras una reducción del vocabulario respecto al modelo base. Su publicación se enmarca en el ecosistema de modelos pequeños y desplegables en hardware modesto.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2 y la licencia MIT del modelo original, lo que permite uso comercial sin restricciones significativas. Al estar disponible en formato safetensors y con un tamaño de repositorio de 0,9 GB, resulta adecuado para experimentación en entornos con recursos limitados, prototipado rápido de asistentes conversacionales en japonés o investigación sobre ajuste fino de modelos pequeños.

La relevancia actual radica en la proliferación de modelos compactos ajustados a idiomas específicos, que permiten desplegar asistentes conversacionales en dispositivos de borde o GPU de consumo sin depender de APIs externas. No obstante, al tratarse de un modelo de 300M de parámetros, sus capacidades de razonamiento complejo y conocimiento factual son limitadas, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2) |
| Parametros totales | ~300M (con vocabulario reducido) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en SmolLM2-360M-Instruct de HuggingFaceTB, un transformer decoder-only de la familia SmolLM2. El autor indica que se ha realizado una reducción del vocabulario respecto al modelo original, lo que explica que el recuento final de parámetros sea de aproximadamente 300M en lugar de los 360M del modelo base. El ajuste fino se ha realizado sobre datos de conversación y chat en japonés, con el objetivo de especializar el modelo en diálogo en dicho idioma.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de alineación como RLHF o DPO en la información proporcionada. Tampoco se documentan innovaciones técnicas específicas más allá del propio ajuste fino y la reducción de vocabulario.

## Capacidades

- Generación de texto y respuestas conversacionales en japonés.
- Diálogo multi-turno orientado a chat, heredado del formato instruct del modelo base.
- Generación de texto general en japonés.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al japonés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional ligero en japonés: el modelo puede gestionar diálogos simples en japonés en aplicaciones de chat o asistentes embebidos, gracias a su tamaño reducido y a su ajuste específico para conversación.
- Prototipado rápido de chatbots: adecuado para pruebas iniciales de interfaces conversacionales en japonés antes de escalar a modelos mayores, por su baja huella de memoria y despliegue sencillo.
- Despliegue en dispositivos de borde o GPU de consumo: al tratarse de un modelo de ~300M de parámetros, puede ejecutarse en hardware modesto, lo que facilita la integración en aplicaciones locales sin conexión.
- Investigación sobre ajuste fino de modelos pequeños: sirve como ejemplo práctico de fine-tuning de SmolLM2 con reducción de vocabulario y datos en un idioma específico.
- Generación de texto creativo breve en japonés: útil para tareas de redacción sencilla, resúmenes cortos o generación de respuestas en contextos acotados.
- Pruebas de pipelines de inferencia: ideal para validar infraestructura de despliegue (librerías de inferencia, cuantización, servidores) con un modelo de bajo coste computacional antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 para los pesos (~300M parámetros) y menos de 0,5 GB en cuantización de 8 bits o 4 bits; el pico de memoria depende de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090 o GPUs integradas con suficiente memoria son más que suficientes.
- Compatibilidad con GPU de consumo: sí, cabe en prácticamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: al estar en formato safetensors, es compatible con librerías como Transformers, vLLM, TGI y llama.cpp (previa conversión a GGUF). No se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera baja latencia en GPU de consumo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raxoi-usitat-1.0-300m-ja | ~300M | No disponible | Japones | MIT | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible en la informacion | Ingles y multilingue | Apache 2.0 (segun modelo base) | Hugging Face |
| Modelos de ~300-500M ajustados a japones | No disponible | No disponible | Japones | Variable | No disponible |

La comparativa principal es con el modelo base SmolLM2-360M-Instruct, del que este modelo hereda la arquitectura y la licencia. La diferencia clave es el ajuste a japonés y la reducción de vocabulario, que reduce el recuento de parámetros. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo de ~300M de parámetros: el propio autor advierte de limitaciones en razonamiento complejo y en la exactitud del conocimiento factual.
- Riesgo de alucinación: la model card indica explícitamente que no se garantiza la exactitud de las respuestas.
- Limitación de idioma: el modelo está ajustado únicamente al japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Longitud de contexto no documentada: se desconoce la ventana efectiva de contexto, lo que complica planificar aplicaciones con conversaciones largas.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base SmolLM2 por si hubiera requisitos adicionales.
- Sin datos de benchmarks ni de cuantización: no hay evidencia pública de rendimiento que permita comparar con alternativas.
- Repositorio con 0 descargas y 0 likes: modelo de reciente publicación y sin validación comunitaria.
- Para producción: se recomienda validar exhaustivamente la calidad de las respuestas y considerar modelos mayores si se requieren tareas de razonamiento o conocimiento factual.

## Enlaces

- Hugging Face: https://huggingface.co/hidekatsu-scratch/raxoi-usitat-1.0-300m-ja
- Modelo base en Hugging Face: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
