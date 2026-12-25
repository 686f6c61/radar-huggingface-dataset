# ggufvault/Qwen3.5-2B-Base-i1-GGUF

## Resumen

Qwen3.5-2B-Base-i1-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-2B-Base, publicada por el usuario ggufvault. Se distribuye en cuantización no lineal IQ4_XS generada con llama.cpp e iMatrix, con protección Q8_0 en las matrices de salida y de embeddings. El objetivo es ofrecer una versión compacta (repositorio de 1,4 GB) lista para ejecutarse en entornos locales con Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo subyacente tiene 1.942.653.248 parámetros según los metadatos del Hub (la model card indica 2,27B), una arquitectura identificada como Qwen3_5ForConditionalGeneration y licencia Apache 2.0. La model card incluye plantilla ChatML "thinking-ready", soporte declarado de tool calling mediante etiquetas de llamada a herramienta y referencias a entradas de imagen y vídeo en la plantilla Jinja2, lo que apunta a un modelo multimodal de la familia Qwen 3.5.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de ~2B parámetros en GPUs de consumo y en CPU con memoria reducida; por otro, el perfil de cuantización está calibrado con un corpus mixto de chat multi-turno, tool calling, razonamiento matemático (GSM8K) y código (Python), lo que lo orienta a asistentes conversacionales, agentes ligeros y tareas de programación en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 según metadatos del Hub; la model card indica 2,27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (con protección Q8_0 en tensores de salida y embeddings); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/Qwen3.5-2B-Base-GGUF |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1,4 GB) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un modelo entrenado desde cero. El modelo base es Qwen/Qwen3.5-2B-Base, con arquitectura declarada Qwen3_5ForConditionalGeneration y 1.942.653.248 parámetros en los metadatos del Hub. La cuantización se ha realizado con llama.cpp empleando el método iMatrix (cuantización no lineal IQ4_XS) y un perfil de protección de tensores denominado "kaggle_27b_q8", que mantiene las matrices de salida y de embeddings en Q8_0. La plantilla de chat incrustada en el archivo GGUF es ChatML de Qwen, con 7.755 caracteres, compatibilidad con --jinja y gestión de contenido de imagen y vídeo mediante etiquetas de visión (vision_start, image_pad, video_pad, vision_end).

El corpus de calibración es "bartowski_v6" en su variante GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, llamadas a funciones y herramientas, razonamiento matemático de cadena de pensamiento y fragmentos de código. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas de la arquitectura original.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML.
- Razonamiento matemático y de cadena de pensamiento, reforzado por la inclusión de GSM8K en la calibración.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Tool calling / function calling mediante el formato de etiquetas de herramienta descrito en la plantilla (tools, tool_call y parámetros con nombre).
- Plantilla compatible con contenido multimodal: la plantilla Jinja2 contempla imágenes y vídeo con marcadores de visión, aunque las capacidades efectivas de visión del modelo base no se detallan en la información disponible.
- Modo "thinking-ready": la plantilla y las etiquetas de chat están preparadas para razonamiento previo a la respuesta (etiquetas think).
- Ejecución local mediante GGUF en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con plantilla ChatML y ejecutarse en un portátil o equipo de sobremesa con GPU de consumo, gracias al tamaño de ~2B parámetros y a la cuantización IQ4_XS.
- Agentes ligeros con llamadas a herramientas: el formato de tool calling embebido permite integrarlo en flujos donde el modelo decide invocar funciones (búsquedas, cálculos, APIs internas) antes de responder.
- Generación de código en local para autocompletado y explicaciones: la calibración sobre python_code_instructions_18k_alpaca lo hace adecuado para entornos de desarrollo sin conexión o con requisitos de privacidad.
- Razonamiento matemático y resolución de problemas paso a paso: la inclusión de GSM8K en la calibración favorece respuestas estructuradas con cadena de pensamiento en tareas de cálculo y lógica.
- Prototipado y evaluación de pipelines RAG: su tamaño reducido permite iterar rápidamente en entornos de desarrollo antes de escalar a modelos mayores, ejecutándose con Ollama o llama.cpp.
- Despliegue en entornos con restricciones de recursos: al caber en memoria reducida y en GPUs de gama media, sirve para aplicaciones embebidas, estaciones de trabajo sin GPU dedicada o contenedores con límites de VRAM.
- Integración en Open WebUI o LM Studio como modelo local por defecto: la compatibilidad con endpoints y con la plantilla ChatML facilita su uso en interfaces de chat autoalojadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el corpus de calibración (Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca) y el perfil de cuantización, sin métricas de evaluación del modelo base ni de la versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en IQ4_XS (repositorio de 1,4 GB), más memoria para el contexto y las cachés KV; el tamaño exacto depende de la longitud de contexto configurada, que no está especificada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar la cuantización IQ4_XS, incluidas RTX 3050, RTX 4060, RTX 3060 y superiores; en A100, H100 o RTX 4090 el modelo queda sobredimensionado en memoria y el cuello de botella será la latencia, no la capacidad.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también es viable en CPU con cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio incluye plantilla Jinja2 lista para --jinja.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-Base-i1-GGUF (IQ4_XS) | ~1,94B (2,27B según model card) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-2B-Base | ~1,94B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3.5-2B-Base-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | ~1,94B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF) |
| Modelos comparables de ~2B (p. ej. familia Qwen3 1.7B/4B) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa con terceros no puede completarse con los datos disponibles: la ficha no incluye métricas de rendimiento ni especificaciones de contexto, y no se han identificado en la información proporcionada modelos alternativos concretos con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo base de ~2B parámetros sin ajuste instructivo explícito declarado, es esperable una alineación limitada, pero no hay datos que lo confirmen.
- Riesgo de alucinación: no cuantificado; el modelo es de tamaño reducido y no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está indicada y no se enumeran los idiomas soportados; no se debe asumir cobertura multilingüe sin verificarla.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; no se han detectado cláusulas adicionales en la información disponible.
- Caveats para producción: la cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base en BF16/FP16, especialmente en tareas sensibles al formato o a cálculos precisos; conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- Multimodalidad: la plantilla contempla imágenes y vídeo, pero la model card no detalla si la cuantización IQ4_XS conserva el proyector multimodal ni con qué calidad; debe verificarse antes de usar el modelo con entradas visuales.
- Formato de herramienta: el tool calling se documenta mediante etiquetas XML propias (tool_call, function, parameter) y no como JSON estándar emitido por el modelo; el integrador debe adaptarse a ese formato.
- Licencia del modelo base: es responsabilidad del usuario confirmar los términos vigentes de Qwen/Qwen3.5-2B-Base, ya que la licencia Apache 2.0 aquí indicada corresponde a la cuantización publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Repositorio de cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenHermes-2.5 (corpus de calibración): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K (corpus de calibración): https://huggingface.co/datasets/openai/gsm8k
- python_code_instructions_18k_alpaca (corpus de calibración): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
