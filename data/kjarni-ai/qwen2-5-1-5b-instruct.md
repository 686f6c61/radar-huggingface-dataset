# kjarni-ai/Qwen2.5-1.5B-Instruct

## Resumen

Qwen2.5-1.5B-Instruct es un modelo de lenguaje conversacional de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) desarrollado por el equipo Qwen de Alibaba y publicado originalmente en septiembre de 2024 bajo licencia Apache 2.0. Este repositorio concreto, alojado por kjarni-ai, no introduce ningun cambio en los pesos: es una réplica byte a byte del modelo original de Qwen, reempaquetada para su uso con Kjarni, una libreria nativa (sin runtime de Python) que permite ejecutar el modelo en local mediante CLI, Python, Rust, C#, C++, Go y un servidor compatible con la API de OpenAI.

El modelo resuelve el caso de uso de inferencia local en hardware modesto: con aproximadamente 3,1 GB en precision completa y una fraccion de eso en cuantizacion de 4 bits (GGUF Q4_K_M incluido en el repositorio), es capaz de ejecutarse en CPU de portatil manteniendo una calidad de seguimiento de instrucciones notablemente superior a la variante de 0,5B de la misma familia. Soporta una ventana de contexto de 32.768 tokens y cubre mas de 29 idiomas, lo que lo situa como una opcion practica para prototipado, RAG ligero y asistentes embebidos sin dependencia de la nube.

La relevancia actual del repositorio radica en su empaquetado: al ofrecer binarios nativos multi-lenguaje y un servidor compatible con OpenAI, reduce la friccion de despliegue de un modelo pequeno en entornos donde no se desea instalar Python ni mantener infraestructura de servidores dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; pesos completos en safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (la model card indica mas de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 4,2 GB |
| Libreria de despliegue | kjarni (nativa; tambien compatible con endpoints) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2 original: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El repositorio no aporta informacion nueva sobre el entrenamiento; la model card remite explicitamente a la model card de Qwen para datos de entrenamiento, benchmarks y uso previsto. Segun la informacion disponible, el modelo fue publicado por el equipo Qwen de Alibaba en septiembre de 2024 y esta optimizado para seguir instrucciones y generar salida estructurada como JSON.

La unica innovacion tecnica relevante de este repositorio no reside en el modelo sino en el runtime: Kjarni es una libreria nativa que ejecuta el modelo sin interprete de Python, con soporte para GPU mediante flag `--gpu` o parametro `device="gpu"`, y con seleccion de pesos cuantizados mediante `--gguf` o `quantized=True`. Los pesos de 4 bits incluidos son el archivo Q4_K_M oficial de Qwen (revision 91cad51170dc346986eccefdc2dd33a9da36ead9). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta ficha; esos datos deben consultarse en la model card original de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Seguimiento de instrucciones, con mejora notable respecto al modelo de 0,5B de la misma familia segun la model card.
- Generacion de salida estructurada, incluido JSON.
- Comprension y generacion multilingue en mas de 29 idiomas (la model card lista 13 idiomas explicitos en el campo `language`).
- Lectura de contextos de hasta 32.768 tokens.
- Ejecucion local en CPU y GPU mediante la libreria Kjarni.
- Exposicion como servidor compatible con la API de OpenAI (`kjarni serve`), lo que habilita su uso con el cliente oficial de OpenAI en Python.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: el modelo se ejecuta en CPU con los pesos Q4_K_M, lo que permite mantener un chat multi-turno sin conexion a internet ni coste por token, adecuado para entornos con requisitos de privacidad.
- Respuesta a preguntas sobre documentos propios (RAG): el ejemplo `python-document-qa` de kjarni-examples demuestra el patron de recuperacion y generacion con el modelo como generador final; su contexto de 32.768 tokens permite incluir varios fragmentos recuperados en una sola llamada.
- Prototipado rapido de aplicaciones LLM: al exponerse como servidor compatible con OpenAI, se puede apuntar el cliente oficial de OpenAI a `kjarni serve` y cambiar a un modelo mayor en produccion sin reescribir el codigo de la aplicacion.
- Generacion de salida estructurada para pipelines de datos: la capacidad de producir JSON permite usarlo para extraccion de campos, clasificacion con esquema fijo o normalizacion de registros en scripts de procesamiento por lotes.
- Integracion en aplicaciones de escritorio o moviles mediante bindings nativos: los ejemplos en Rust, C#, C++ y Go permiten incrustar el modelo en binarios sin dependencia de Python, util para herramientas de escritorio con asistente integrado.
- Filtrado y preprocesado de texto multilingue: con soporte para 13 idiomas listados y mas de 29 segun la model card, sirve para tareas de resumen, reescritura o traduccion ligera en pipelines de ingestion de datos.
- Educacion y demostraciones: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para talleres y cursos donde se ensena a desplegar un LLM en local sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la model card original de Qwen/Qwen2.5-1.5B-Instruct para consultar los resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas overhead de contexto KV; en la practica, entre 3,5 y 4,5 GB segun longitud de contexto.
- VRAM estimada con cuantizacion Q4_K_M: una fraccion de los 3,1 GB (el repositorio incluye el archivo Q4_K_M oficial de Qwen); cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues con muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, incluso en configuraciones de gama baja con cuantizacion.
- Ejecucion en CPU: si, es uno de los escenarios objetivo segun la model card ("still quick on a laptop CPU").
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go) y servidor compatible con OpenAI (`kjarni serve`). El repositorio incluye pesos safetensors y GGUF, por lo que tambien es compatible con runtimes estandar de GGUF como llama.cpp u Ollama, aunque la model card no los menciona explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Qwen2.5-1.5B-Instruct (este) | 1.543.714.304 | 32.768 | Apache 2.0 | Hugging Face + runtime Kjarni nativo | Replica byte a byte del original con empaquetado multi-lenguaje |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 | Apache 2.0 | Hugging Face | Modelo original; requiere transformers o runtime compatible |
| Qwen/Qwen2.5-0.5B-Instruct | aproximadamente 0,5B | 32.768 | Apache 2.0 | Hugging Face | Mas ligero; la model card indica peor seguimiento de instrucciones que el 1,5B |
| Otros modelos de tamano similar (Llama 3.2 1B, Gemma 2 2B) | 1B-2B | 128K (Llama 3.2) / 8K (Gemma 2) | licencias respectivas | Hugging Face | Datos de rendimiento no disponibles en la informacion proporcionada para esta comparativa |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card original de Qwen.
- Riesgo de alucinacion: inherente a los modelos de 1,5B; la model card no aporta tasas de alucinacion medidas. No se recomienda su uso en tareas de alta precision sin verificacion humana o recuperacion de fuentes.
- Limitacion de contexto: 32.768 tokens; superar esa longitud requiere truncado o estrategias de recuperacion.
- Limitacion de idioma: aunque la model card menciona mas de 29 idiomas, el campo `language` solo lista 13; el rendimiento en idiomas no listados puede degradarse.
- Capacidad limitada por tamano: al ser un modelo de 1,5B, su razonamiento complejo, matematicas avanzadas y generacion de codigo largo son inferiores a los de modelos mayores; no se han publicado benchmarks en este repositorio para cuantificar la brecha.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor del repositorio aclara que Kjarni y este alojamiento no estan afiliados ni respaldados por Alibaba ni por el equipo Qwen.
- Caveat de produccion: el repositorio es una copia sin modificaciones del modelo original; cualquier correccion o actualizacion de pesos debe provenir del repositorio oficial de Qwen, no de este.
- El README sustituye la model card original de Qwen, por lo que la documentacion de entrenamiento, datos y uso previsto debe consultarse en el repositorio de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-1.5B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Pesos GGUF oficiales de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo python-local-llm: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-local-llm
- Ejemplo python-document-qa: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-document-qa
- Ejemplo openai-compatible-server: https://github.com/kjarni-ai/kjarni-examples/tree/main/openai-compatible-server
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
