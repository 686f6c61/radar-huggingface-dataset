# elrashid/Qwen2.5-1.5B-Instruct-HQQ-4bit

## Resumen

Qwen2.5-1.5B-Instruct-HQQ-4bit es una versión cuantizada a 4 bits del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario elrashid en Hugging Face. El modelo original lo desarrolla el equipo Qwen de Alibaba Cloud y pertenece a la familia Qwen2.5, una de las más utilizadas en el ecosistema open source por su equilibrio entre tamaño, calidad y licencia permisiva. Esta variante aplica cuantización HQQ (Half-Quadratic Quantization) con un tamaño de grupo de 64, generando pesos de aproximadamente 1,2 GB que reducen de forma significativa los requisitos de memoria frente al modelo en bfloat16.

El interés de esta ficha reside en que se trata de una cuantización de un modelo pequeño y muy extendido, pensada para despliegues con recursos limitados: GPUs de consumo, entornos de CI, prototipado rápido o ejecución en CPU. HQQ es una técnica de cuantización post-entrenamiento que no requiere calibración con datos, lo que simplifica la reproducibilidad del proceso. El modelo base tiene 1.540 millones de parámetros, una ventana de contexto de 32.768 tokens y soporte para más de 29 idiomas.

La relevancia de esta variante es acotada: no introduce mejoras de capacidad sobre el modelo original, sino que empaqueta los mismos pesos en un formato de 4 bits. Sirve como ejemplo de flujo de cuantización reproducible con HQQ y como opción práctica cuando el objetivo es ejecutar un asistente conversacional ligero en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con RoPE, SwiGLU y atención con GQA |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | HQQ 4 bits, group size 64, aritmética en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta más de 29 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos cuantizados HQQ guardados (repo de 1,2 GB); no se especifica formato GGUF ni safetensors estándar |
| Herramienta de cuantizacion | hqq 0.2.8.post1, torch 2.13.0, transformers 5.20.2 |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.540 millones de parámetros. Emplea atención con Grouped Query Attention (GQA) para reducir el coste de memoria del KV cache, activaciones SwiGLU en las capas feed-forward y embeddings rotatorios (RoPE) para la codificación posicional. El modelo original fue entrenado por el equipo Qwen de Alibaba Cloud sobre un corpus multilingüe de gran escala (el informe técnico de Qwen2.5 indica 18 billones de tokens para la familia completa, aunque la cifra exacta por tamaño no se detalla en la información disponible) y posteriormente ajustado con instrucciones y preferencias humanas mediante SFT y optimización de preferencias.

Esta variante concreta no reentrena ni modifica el modelo: aplica cuantización HQQ de 4 bits sobre los pesos del modelo base. HQQ es un método de cuantización post-entrenamiento que aproxima los pesos por grupos mediante un problema de minimización half-quadratic, sin necesidad de datos de calibración. El autor indica un tamaño de grupo de 64 y aritmética en bfloat16, con la herramienta hqq 0.2.8.post1. Según la model card, los pesos se cuantizan en memoria en cada carga y los archivos publicados son una copia guardada del resultado, reproducible con la misma herramienta y ajustes.

## Capacidades

- Generación de texto conversacional multi-turno en el modelo base.
- Razonamiento de propósito general y resolución de problemas de complejidad media.
- Generación y explicación de código en lenguajes habituales, con calidad limitada por el tamaño de 1,5B.
- Matemáticas básicas y de nivel intermedio; el modelo base declara mejoras en tareas de matemáticas y código respecto a Qwen2.
- Soporte de tool calling y function calling estructurado (capacidad del modelo base Qwen2.5-Instruct).
- Capacidad de seguir instrucciones con formato JSON y salidas estructuradas.
- Multilingüismo amplio en el modelo base (más de 29 idiomas), aunque la model card de esta variante no lista idiomas.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode); esas capacidades pertenecen a otras variantes de la familia.
- La cuantización a 4 bits puede degradar ligeramente la precisión en tareas sensibles, especialmente matemáticas y código.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos multi-turno con contexto de hasta 32.768 tokens, adecuado para un chatbot personal en una GPU de consumo o incluso en CPU con suficiente RAM.
- Prototipado de pipelines de agentes: al soportar tool calling, sirve para validar flujos de function calling y orquestación multi-paso antes de migrar a modelos mayores, con un coste de memoria de aproximadamente 1,2 GB.
- Generación de código en entornos con recursos limitados: útil para autocompletado, generación de tests unitarios o explicación de fragmentos en editores ligeros, aunque no se recomienda para producción crítica por el tamaño del modelo.
- Extracción de información estructurada: convertir texto libre en JSON mediante prompting, aprovechando la capacidad de seguir instrucciones del modelo base.
- Clasificación y etiquetado de texto: tareas de moderación, categorización o resumen corto donde la latencia y el coste importan más que la precisión máxima.
- Educación y experimentación: ejecutar un asistente instructivo en portátiles o entornos docentes sin GPU dedicada, gracias al reducido tamaño del repo.
- Evaluación de técnicas de cuantización: sirve como caso de estudio reproducible para comparar HQQ frente a otras técnicas (GPTQ, AWQ) sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación ni comparaciones con el modelo sin cuantizar, por lo que no es posible cuantificar la pérdida de precisión introducida por la cuantización HQQ a 4 bits en este caso concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos en 4 bits; sumando el KV cache y overhead de runtime, entre 2 y 3 GB para contextos moderados.
- Cabe en GPUs de consumo: GTX 1660, RTX 3060, RTX 4060, RTX 4090, así como en iGPU con suficiente memoria compartida.
- Ejecución en CPU viable con 4-8 GB de RAM, con latencia mayor.
- Opciones de despliegue: al ser pesos HQQ, requiere el runtime de la librería hqq (versión 0.2.8.post1 o compatible) junto con transformers 5.20.2 y torch 2.13.0. No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI, que esperan formatos GGUF o safetensors estándar; para esos motores habría que reconvertir los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-HQQ-4bit | 1,54B | 32.768 | apache-2.0 | pesos HQQ 4 bits | Requiere runtime hqq; 1,2 GB |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | apache-2.0 | safetensors bf16 | Modelo base sin cuantizar; mayor precisión, mayor memoria |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,54B | 32.768 | apache-2.0 | GGUF (varias cuantizaciones) | Compatible con llama.cpp y Ollama |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 | Llama 3.2 Community License | safetensors | Alternativa de tamaño similar; licencia no Apache |

La comparación directa de rendimiento entre estas variantes no está disponible en la información proporcionada. La principal diferencia práctica es el formato: los GGUF oficiales ofrecen compatibilidad amplia con motores de inferencia, mientras que esta versión HQQ está atada a su runtime específico.

## Limitaciones y advertencias

- Alucinación: como todo modelo de 1,5B, tiende a inventar datos en preguntas factuales o de nicho; no debe usarse como fuente de verdad sin verificación.
- Sesgos: hereda los sesgos del corpus de entrenamiento del modelo base, no documentados en esta model card.
- Pérdida por cuantización: la cuantización a 4 bits puede degradar tareas de matemáticas, código y razonamiento de precisión; no hay evaluación publicada que lo cuantifique.
- Idiomas: la model card no lista idiomas; el multilingüismo depende del modelo base y puede ser desigual fuera de inglés y chino.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de la herramienta hqq.
- Compatibilidad: los pesos HQQ no son directamente utilizables en llama.cpp, Ollama, vLLM o TGI sin conversión; esto limita su adopción en producción.
- Madurez: el repositorio tiene cero descargas y cero likes, y fue creado recientemente; no hay evidencia de uso en producción ni de validación por terceros.
- Reproducibilidad: el autor indica que los pesos se regeneran en memoria en cada carga con hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2; versiones distintas pueden producir resultados ligeramente diferentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-HQQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Librería HQQ: https://github.com/mobiusml/hqq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
