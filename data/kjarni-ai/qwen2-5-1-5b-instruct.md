# kjarni-ai/Qwen2.5-1.5B-Instruct

## Resumen

Qwen2.5-1.5B-Instruct es un modelo de chat de 1.500 millones de parámetros desarrollado por el equipo Qwen de Alibaba, publicado en septiembre de 2024 bajo licencia Apache 2.0. La ficha que nos ocupa, `kjarni-ai/Qwen2.5-1.5B-Instruct`, es un rehosting sin modificaciones del modelo original: todos los ficheros de pesos son idénticos byte a byte a los de `Qwen/Qwen2.5-1.5B-Instruct` (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`), salvo el README y un fichero GGUF de 4 bits procedente de `Qwen/Qwen2.5-1.5B-Instruct-GGUF`.

El objetivo de este repositorio es ofrecer el modelo empaquetado para la librería nativa Kjarni, que permite ejecutarlo en local sin runtime de Python, sin servidor y sin servicios en la nube, con bindings para Python, Rust, C#, C++ y Go. Es un modelo pequeño orientado a inferencia en CPU de portátil, con capacidad de seguir instrucciones y generar salida estructurada como JSON, lo que lo hace útil para prototipado rápido, RAG local y despliegues en entornos con recursos limitados.

Su relevancia actual radica en que combina un tamaño reducido (apto para hardware de consumo), una ventana de contexto de hasta 32.768 tokens y soporte para más de 29 idiomas, todo bajo una licencia permisiva que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP16/BF16 (pesos originales) y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Más de 29, entre ellos: en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Qwen2.5-1.5B-Instruct pertenece a la familia Qwen2.5, basada en una arquitectura transformer decoder-only con atención estándar y mecanismos propios de la serie Qwen2 (como normalización RMSNorm y atención con sesgo QKV según la documentación pública de Qwen). El modelo original fue entrenado por el equipo Qwen de Alibaba y posteriormente ajustado con técnicas de instrucción y alineación; sin embargo, la model card de este repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO, por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación destacable de este repositorio no es arquitectónica sino de empaquetado: se distribuye el modelo sin cambios junto con una build GGUF Q4_K_M para ejecución local mediante Kjarni, una librería nativa que evita dependencias de Python y permite invocar el modelo desde múltiples lenguajes (Python, Rust, C#, C++23 y Go). El modelo base mantiene las capacidades del Qwen2.5-1.5B-Instruct original, incluida la generación de salida estructurada (JSON) y la lectura de contextos de hasta 32.768 tokens.

## Capacidades

- Generación de texto conversacional multi-turno en modo chat.
- Seguimiento de instrucciones, con mejora notable respecto al Qwen2.5-0.5B según la propia model card.
- Generación de salida estructurada, en particular JSON, útil para integración con clientes compatibles con OpenAI y validación con Pydantic.
- Razonamiento básico y respuesta a preguntas sobre documentos propios (RAG local).
- Soporte multilingüe en más de 29 idiomas, con especial cobertura de inglés y chino y presencia de español, francés, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés y árabe.
- Ejecución local en CPU de portátil o en GPU mediante flag `--gpu` / `device="gpu"`.
- Modo cuantizado en 4 bits (GGUF) para reducir memoria y acelerar la generación en CPU.
- Compatibilidad con servidor local compatible con la API de OpenAI (`kjarni serve`).
- No se menciona soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de chat local en el portátil: el modelo se ejecuta con `kjarni chat -m qwen2.5-1.5b-instruct` sin servidor ni nube, lo que permite conversaciones interactivas sin enviar datos a terceros, aprovechando su contexto de 32.768 tokens para mantener historiales largos.
- Generación de JSON garantizado en pipelines de datos: combinado con Pydantic y el cliente de OpenAI contra `kjarni serve`, el modelo produce salidas estructuradas válidas para extracción de campos, clasificación o etiquetado en procesos automatizados.
- RAG sobre documentos propios: el ejemplo `python-document-qa` de kjarni-examples muestra cómo responder preguntas a partir de documentación interna; el modelo es adecuado por su ventana de contexto amplia para su tamaño y su capacidad de seguir instrucciones.
- Prototipado de aplicaciones de IA en entornos sin Python: al disponer de bindings para Rust, C#, C++23 y Go, se puede integrar el modelo en aplicaciones de escritorio o servicios nativos sin añadir un runtime de Python.
- Atención al cliente automatizada de bajo coste: para consultas frecuentes y de dominio acotado, el modelo puede gestionar conversaciones multi-turno en varios idiomas con latencia baja en CPU, siempre que no se requiera razonamiento complejo.
- Clasificación y resumen de textos multilingües: su cobertura de más de 29 idiomas permite resumir o clasificar correos, tickets o reseñas en español, inglés, chino, árabe, etc., en un único modelo pequeño.
- Educación y experimentación: por su tamaño reducido y licencia Apache 2.0, es adecuado para aprender a desplegar LLM en local, comparar cuantizaciones o servir de baseline en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card original de `Qwen/Qwen2.5-1.5B-Instruct` para consultar datos de entrenamiento, benchmarks y uso previsto, pero esos resultados no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos en precisión completa ocupan aproximadamente 3,1 GB según la model card; la versión GGUF Q4_K_M requiere una fracción de esa memoria (el tamaño del repo completo es de 4,2 GB, incluyendo ambos formatos).
- GPU recomendadas: no se especifican modelos concretos; el modelo es lo bastante pequeño para caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales de rendimiento por GPU en la información disponible.
- Caben en GPU de consumo: sí, con holgura en cualquier GPU con 4 GB o más de VRAM en cuantización de 4 bits, y en torno a 4-6 GB en FP16.
- Ejecución en CPU: es uno de los casos de uso principales según la model card ("still quick on a laptop CPU"), con la variante GGUF Q4_K_M recomendada para acelerar la generación en CPU.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++23, Go), servidor local compatible con OpenAI (`kjarni serve`) y ficheros GGUF compatibles con el ecosistema GGUF (llama.cpp, Ollama, etc., aunque la model card solo documenta Kjarni).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (kjarni-ai) | 1.5B | 32.768 | Apache 2.0 | Hugging Face, Kjarni | Rehosting sin cambios del original, con GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct (Qwen) | 1.5B | 32.768 | Apache 2.0 | Hugging Face | Modelo original; misma arquitectura y pesos |
| Qwen2.5-0.5B-Instruct (Qwen) | 0.5B | 32.768 | Apache 2.0 | Hugging Face | Mismo contexto, menor tamaño; la model card indica que el 1.5B sigue instrucciones notablemente mejor |
| Qwen2.5-3B-Instruct (Qwen) | 3B | 32.768 | Apache 2.0 | Hugging Face | Mismo contexto y licencia, el doble de parámetros; mayor calidad a cambio de más recursos |

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de 1.5B parámetros, puede inventar hechos, citas o datos; no es fiable para tareas que exijan precisión factual sin verificación.
- Capacidad de razonamiento limitada: por su tamaño, no es adecuado para problemas matemáticos complejos, razonamiento multi-paso largo ni tareas de código avanzadas; la model card no documenta soporte de tool calling ni agentes.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el modelo hereda los sesgos de los datos de entrenamiento de Qwen2.5, no detallados aquí.
- Limitaciones de idioma: aunque declara más de 29 idiomas, la calidad puede variar mucho entre ellos; el inglés y el chino son los idiomas principales del entrenamiento original.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero Kjarni y este hosting no están afiliados ni respaldados por Alibaba ni por el equipo Qwen.
- Caveat de producción: el repositorio es un rehosting sin cambios; cualquier corrección o actualización del modelo debe seguirse en el repositorio original de Qwen. La librería Kjarni es un proyecto de terceros y su soporte, estabilidad y hoja de ruta no están garantizados por el autor del modelo base.
- El tamaño del repo (4,2 GB) incluye tanto los pesos completos como el GGUF; en despliegues hay que elegir el formato adecuado para no duplicar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-1.5B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Versión GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Guía de JSON estructurado con Pydantic y cliente OpenAI: https://kjarni.ai/blog/structured-output-local-llm-pydantic/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de chat local en Python: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-local-llm
- Ejemplo de RAG sobre documentos: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-document-qa
- Ejemplo de servidor compatible con OpenAI: https://github.com/kjarni-ai/kjarni-examples/tree/main/openai-compatible-server
