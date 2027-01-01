# Leno778/ByteCode-1.5B

## Resumen

ByteCode-1.5B es un fine-tune QLoRA del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por Leno778 (DreamByte Studios) y orientado a la generación de código con respuestas en español. El modelo se especializa en lenguajes y frameworks vinculados al desarrollo de videojuegos y aplicaciones: Roblox/Luau, Godot, SwiftUI, Android y desarrollo web.

El problema que aborda es la falta de asistencia de código en español con un enfoque práctico y directo, adaptado a los lenguajes y estilo de trabajo del autor. Con una arquitectura transformer heredada de la familia Qwen2.5-Coder, está pensado para entornos de bajo recurso computacional gracias a su cuantización de 4 bits mediante bitsandbytes.

Por su naturaleza de fine-tune sobre un modelo base pequeño (1.5B), es relevante para desarrolladores que necesitan un asistente de código local, ligero y en español, sin requerir GPU de gama alta ni APIs de terceros, aunque su alcance queda acotado a los dominios cubiertos durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (según el nombre del modelo; alcance no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (bitsandbytes); pesos almacenados en safetensors |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ha ajustado mediante QLoRA (LoRA con cuantización de 4 bits vía bitsandbytes). El fine-tune emplea el código y el estilo de trabajo del autor, orientado a respuestas en español, directas y prácticas, con especial énfasis en Roblox/Luau, Godot, SwiftUI, Android y desarrollo web.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del procedimiento QLoRA descrito en la model card.

## Capacidades

- Generación de código en dominios específicos: Roblox/Luau, Godot, SwiftUI, Android y desarrollo web.
- Respuestas en español (idioma principal del ajuste) e inglés, según los metadatos del modelo.
- Estilo de respuesta directo y práctico, alineado con el flujo de trabajo del autor.
- Generación de texto general como capacidad heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Soporte de conversación multi-turno mediante la interfaz de chat de la pipeline de transformers (tag de role/content).
- Tool calling / function calling: no disponible en la información proporcionada (no confirmado).
- Capacidades de visión y audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en Roblox/Luau: el modelo puede generar scripts y explicaciones en español para el desarrollo de experiencias en Roblox, aprovechando el ajuste específico en Luau.
- Desarrollo de proyectos en Godot: ayuda a redactar scripts y resolver dudas sobre el motor Godot en español, con respuestas prácticas y directas.
- Programación de interfaces en SwiftUI: generación de vistas y componentes SwiftUI para apps iOS/macOS.
- Desarrollo Android: apoyo en la generación de código y explicaciones para aplicaciones Android dentro de un flujo de trabajo en español.
- Desarrollo web: generación de fragmentos HTML, CSS y JavaScript con explicaciones en español.
- Entorno local de bajo recurso: al ser un modelo de 1.5B cuantizado a 4 bits, puede ejecutarse en equipos modestos o sin conexión para asistencia de código privada, evitando enviar código a servicios externos.
- Aprendizaje y documentación: responder preguntas técnicas en español sobre los dominios cubiertos, útil para desarrolladores que prefieren material en su idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1.2 GB. El tamaño exacto de los pesos y la VRAM necesaria no están verificados; no se deben inferir a partir del recuento de parámetros no verificado.
- Cuantización: 4-bit (bitsandbytes), lo que reduce el consumo de memoria respecto a los pesos en precisión completa; los requisitos concretos de VRAM no están disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 1.5B y la cuantización de 4 bits sugieren viabilidad en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: transformers (pipeline de text-generation, según el ejemplo de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ByteCode-1.5B | 1.5B (según nombre, no verificado) | no disponible | Apache 2.0 | Hugging Face (Leno778/ByteCode-1.5B) | Fine-tune QLoRA de Qwen2.5-Coder-1.5B-Instruct, orientado a es y dominios concretos |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-Coder-1.5B-Instruct) | Modelo base del fine-tune; sin especialización en español ni en Luau/Godot/SwiftUI/Android |
| Otras alternativas de 1.5B para código | no disponible | no disponible | no disponible | no disponible | Sin datos proporcionados para comparar |

## Limitaciones y advertencias

- Alucinación: como modelo de 1.5B, existe riesgo de generar código o explicaciones incorrectas; conviene revisar las respuestas antes de usarlas en producción.
- Sesgos: el fine-tune está ajustado al estilo y código del autor, lo que puede sesgar las respuestas hacia sus convenciones y alejarlas de buenas prácticas generales.
- Cobertura limitada: el ajuste se centra en Roblox/Luau, Godot, SwiftUI, Android y web; fuera de esos dominios el rendimiento puede degradarse.
- Idiomas: los metadatos declaran es y en; no hay información sobre el rendimiento en otros idiomas.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide evaluar su idoneidad para repositorios o conversaciones largas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-Coder-1.5B-Instruct y conviene verificar las condiciones de la licencia del modelo base.
- Producción: no hay benchmarks publicados ni datos de despliegue (vLLM, TGI, etc.), por lo que la evaluación en producción queda pendiente.
- Recuento de parámetros sin verificar: el tamaño del modelo se deduce del nombre; no se ha validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leno778/ByteCode-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
