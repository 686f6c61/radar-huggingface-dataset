# Jimmiejames/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf

## Resumen

`Jimmiejames/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf` es un espejo en formato GGUF de la versión abliterada de Llama-3.2-3B-Instruct publicada por huihui-ai, convertida originalmente a GGUF por RichardErkhov. El modelo parte del Llama-3.2-3B-Instruct de Meta (3.606.752.320 parámetros según los metadatos del Hub) y aplica una técnica de *abliteration* que elimina la dirección de rechazo en el espacio de activaciones, reduciendo los mecanismos de negativa del modelo original.

El repositorio contiene únicamente el archivo cuantizado `Llama-3.2-3B-Instruct-abliterated.Q4_K_M.gguf` y se publica como espejo para garantizar la permanencia de enlaces, sin modificar los pesos respecto al original de RichardErkhov. Resulta relevante para desarrolladores que necesitan un modelo conversacional de 3B parámetros en formato GGUF, ejecutable en hardware consumer mediante llama.cpp u Ollama, y con las restricciones de rechazo del modelo base atenuadas para tareas de investigación, red teaming o generación de contenido sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer decoder-only de Llama 3.2 3B Instruct de Meta, con 3.606.752.320 parámetros totales (no MoE). Sobre ese modelo base, huihui-ai aplica abliteration: una modificación de los pesos que identifica y suprime la dirección de activación asociada a los rechazos, de modo que el modelo responde a solicitudes que el modelo original rechazaría. No se documenta en la información disponible el proceso de entrenamiento posterior, el número de tokens, la composición del dataset ni si hubo RLHF o DPO adicionales tras la abliteration.

La conversión a GGUF la realiza RichardErkhov, y este repositorio de Jimmiejames es un espejo sin cambios en los pesos, limitado al archivo Q4_K_M. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct de Meta.
- Razonamiento y respuesta a instrucciones en formato chat, con las restricciones de rechazo atenuadas por la abliteration.
- Generación de código y matemáticas básicas (capacidades del modelo base, no verificadas en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).
- Capacidad especial: comportamiento menos restrictivo que el modelo base gracias a la abliteration; no se documenta modo thinking ni visión/audio.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del Hub).

## Casos de uso

- Investigación de seguridad y red teaming: el modelo permite estudiar cómo responde un LLM sin mecanismos de rechazo, útil para evaluar sesgos y comportamientos en entornos controlados.
- Generación de contenido creativo sin filtros: para proyectos que requieren respuestas sin rechazos en ficción, guiones o roleplay, siempre dentro de los límites legales y de la licencia.
- Despliegue local en hardware consumer: el archivo Q4_K_M permite ejecutar el modelo con llama.cpp, Ollama o similares en GPUs con poca VRAM o incluso en CPU.
- Prototipado rápido de chatbots conversacionales: el formato GGUF y la etiqueta `endpoints_compatible` facilitan integraciones con servidores compatibles con OpenAI API.
- Evaluación comparativa de abliteration: comparar el comportamiento del 3B abliterado frente al Llama-3.2-3B-Instruct original en tareas de instrucción.
- Fine-tuning posterior en entornos de investigación: punto de partida para experimentos de alineación o desalineación con un modelo de 3B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 2-3 GB de VRAM, dado el tamaño del archivo cuantizado y los 3.6B parámetros (estimación orientativa; el tamaño exacto del archivo no se detalla).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; cabe ampliamente en cualquier GPU consumer moderna.
- Cabe en consumer GPU: sí, en GPUs con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y endpoints compatibles con OpenAI API.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B-Instruct abliterated GGUF) | 3.6B | No disponible | Llama 3.2 Community License | GGUF Q4_K_M | Espejo de RichardErkhov |
| Llama-3.2-3B-Instruct (Meta) | 3.6B | Hasta 128K (según documentación de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Modelo base con mecanismos de rechazo intactos |
| huihui-ai/Llama-3.2-3B-Instruct-abliterated | 3.6B | Hasta 128K (según base) | Llama 3.2 Community License | Safetensors | Versión abliterada original de huihui-ai |
| RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf | 3.6B | No disponible | Llama 3.2 Community License | GGUF | Fuente original de este espejo |

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; debe usarse con supervisión y en contextos controlados.
- Riesgo de alucinación presente, como en cualquier modelo de 3B parámetros.
- Idiomas soportados no documentados en esta ficha; el rendimiento multilingüe puede ser limitado.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y requisitos de atribución; es necesario revisar sus términos antes de desplegar en producción.
- El repositorio es un espejo con un único archivo Q4_K_M; no se ofrecen otras cuantizaciones en este espacio.
- No se han publicado benchmarks específicos para esta versión abliterada.
- La información sobre contexto, tool calling y agentes no está confirmada en esta ficha; verificar con el modelo base y el repositorio original antes de asumir capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Jimmiejames/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Fuente original del GGUF: https://huggingface.co/RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf
- Versión abliterada de huihui-ai: https://huggingface.co/huihui-ai/Llama-3.2-3B-Instruct-abliterated (enlace no presente en la información proporcionada; se indica como referencia del autor)
