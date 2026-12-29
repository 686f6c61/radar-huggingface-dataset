# ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-i1-GGUF es una cuantización en formato GGUF del modelo ccore/Qwen3.5-4B-3D-Coder, un modelo de lenguaje de 4.205.751.296 parámetros (etiquetado como 4.54B en la model card) especializado en generación de código Three.js y escenas 3D, derivado de la línea Qwen/Qwen3.5-4B. Lo publica el usuario ggufvault y está pensado para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El valor principal de este repositorio es que ofrece una cuantización de tipo iMatrix con perfil IQ4_XS y protección de tensores de salida y embedding en Q8_0, lo que reduce el peso total del repositorio a 2.7 GB manteniendo una calidad superior a las cuantizaciones K-Quants estándar de 4 bits. Está calibrado con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, razonamiento matemático con CoT y código), lo que lo hace adecuado para portátiles y GPUs de consumo.

Es relevante ahora porque permite ejecutar un modelo de generación de código 3D de casi 4.2B de parámetros en hardware modesto, con licencia Apache 2.0 y compatibilidad con el formato de chat ChatML de Qwen. El modelo presenta fecha de creación 2026-12-29 y, a fecha de esta ficha, cuenta con 0 descargas y 0 likes, por lo que su validación comunitaria es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 4.205.751.296 (metadatos Hub) / 4.54B (model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix), con tensores de salida y embedding en Q8_0 |
| Idiomas soportados | No disponibles (plantilla ChatML; multilingüe no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ4_XS) |

## Arquitectura y entrenamiento

El modelo base ccore/Qwen3.5-4B-3D-Coder emplea la arquitectura Qwen3_5ForConditionalGeneration de la familia Qwen3.5, con capacidad declarada para entradas multimodales (la plantilla Jinja2 incluye marcadores de visión y vídeo, aunque no se confirma que este checkpoint tenga capacidades de visión activas). El checkpoint GGUF conserva la plantilla de chat ChatML de Qwen con soporte "thinking-ready", con longitud de 7.756 caracteres, y tokens EOS `<|im_end|>` y `<|im_start|>`.

El ajuste específico 3D-Coder se ha entrenado sobre el dataset ccore/ThreeJS-3D-Scenes. Esta cuantización concreta se ha generado con llama.cpp aplicando cuantización no lineal IQ* (IQ4_XS) con muestreo iMatrix sobre el corpus de calibración bartowski_v6, que combina el `calibration_datav5.txt` de Bartowski con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de información sobre el proceso de RLHF, DPO u otras técnicas de alineación del modelo base.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen / thinking-ready).
- Generación de código especializado en Three.js y escenas 3D según el ajuste del modelo base.
- Generación de código Python y otros lenguajes dentro del entrenamiento de la familia Qwen3.5 (no confirmado específicamente en este checkpoint).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la plantilla.
- Capacidad de razonamiento paso a paso (etiquetas think) según la plantilla "thinking-ready".
- Compatibilidad con entornos de ejecución estándar: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Multilingüismo: no confirmado por el autor.

## Casos de uso

- Generación de escenas Three.js asistida: el modelo puede producir código JavaScript con imports de Three.js, geometrías, materiales y animaciones a partir de una descripción en lenguaje natural, aprovechando su entrenamiento específico en ccore/ThreeJS-3D-Scenes.
- Asistente de código para desarrolladores web 3D: integración en editores como VS Code a través de servidores compatibles con llama.cpp para autocompletar fragmentos de código de escenas 3D.
- Prototipado rápido de visualizaciones interactivas: dada la ventana de contexto (no disponible, pero con arquitectura Qwen3.5) se pueden introducir prompts con especificaciones completas de escenas.
- Tool calling en pipelines de agentes: gracias al soporte de formato `<tool_call>`, se puede enganchar a funciones para renderizar, validar o ejecutar el código generado en un entorno controlado.
- Ejecución local en portátiles: el tamaño de repo (2.7 GB en IQ4_XS) permite desplegar el modelo en GPUs de consumo de 6-8 GB de VRAM o incluso en CPU con llama.cpp para uso en equipos de desarrollo.
- Educación y aprendizaje de Three.js: el modelo puede explicar paso a paso cómo se construye una escena 3D y generar variantes didácticas con razonamiento CoT (etiquetas think).
- Asistente de razonamiento matemático y código general: el calibrado incluye gsm8k y código Python, por lo que mantiene utilidad más allá del dominio 3D, aunque este no es su objetivo principal.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, se puede distribuir en entornos sin conexión con Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio enlaza a imágenes del modelo base (por ejemplo, un SVG denominado "The Bookbinding Bench" en la galería de ccore/Qwen3.5-4B-3D-Coder), pero no se incluyen tablas numéricas de MMLU, HumanEval, GSM8K ni métricas equivalentes en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.5-3.5 GB para el cuantizado IQ4_XS (repo de 2.7 GB) más overhead de contexto; con ventana de contexto amplia puede subir a 4-5 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM, como RTX 3050/3060, RTX 4060, RTX 4070, RTX 4090; para uso profesional, A10, L4 o A100 (sobredimensionadas para este tamaño).
- Cabe en GPU de consumo: sí, en RTX 3060 6GB, RTX 4060 8GB, RTX 4070 y superiores; también en Apple Silicon (M1/M2/M3) con al menos 8 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI a través de llama.cpp.
- Latencia y throughput: no disponible (no publicados por el autor; dependen del hardware y del contexto). A modo orientativo, un modelo de ~4B en IQ4_XS suele generar decenas de tokens por segundo en GPUs de consumo modernas, pero el dato no está verificado en la información proporcionada.
- Requiere runtime con soporte de cuantizaciones IQ* (llama.cpp reciente) y soporte de plantilla Jinja (`--jinja`) para el modo con tool calling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF (este) | ~4.2B | No disponible | Codigo 3D / Three.js | Apache 2.0 | GGUF en HF |
| ggufvault/Qwen3.5-4B-3D-Coder-GGUF | ~4.2B | No disponible | Codigo 3D / Three.js | Apache 2.0 | GGUF en HF (K-Quants) |
| ccore/Qwen3.5-4B-3D-Coder (base) | ~4.2B | No disponible | Codigo 3D / Three.js | Apache 2.0 | Safetensors en HF |
| Qwen/Qwen3.5-4B (upstream) | ~4B | No disponible | Modelo generalista Qwen3.5 | Apache 2.0 (según linaje) | HF |

La diferencia entre las dos versiones GGUF de ggufvault y este repositorio es el esquema de cuantización: este ofrece IQ4_XS con iMatrix y protección Q8_0 en tensores críticos, mientras que el repositorio hermano Qwen3.5-4B-3D-Coder-GGUF ofrece K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M). No se han publicado datos comparativos de rendimiento entre ambas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; los modelos heredados de Qwen pueden reflejar sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación: propio de un modelo de 4B especializado en generación de código; conviene validar el código Three.js generado en un navegador antes de uso en producción.
- Capacidades de dominio: el ajuste está orientado a Three.js y escenas 3D; para otras tareas de código puede rendir peor que el Qwen3.5-4B generalista.
- Idiomas: no confirmados; la model card no declara la lista de idiomas soportados.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de conversaciones largas ni código extenso sin pruebas.
- Licencia comercial: Apache 2.0 permite uso comercial, distribución y modificación sin restricciones relevantes, siempre que se incluya el aviso de copyright y la licencia.
- Validación comunitaria: 0 descargas y 0 likes en el momento de la ficha; el repositorio es reciente (creado el 2026-12-29) y no ha sido ampliamente verificado.
- Compatibilidad: requiere runtime con soporte de cuantización IQ_XS y, para tool calling, `--jinja` en llama.cpp; runtimes antiguos pueden no cargar el modelo correctamente.
- La plantilla de chat incluye marcadores de visión y vídeo, pero no hay evidencia de que este checkpoint cuantizado soporte entradas multimodales reales; la conversión GGUF no incorpora capacidades de vídeo o imagen verificadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Línea Qwen3.5 upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio hermano (K-Quants): https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- Galería de referencia del base model: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/resolve/main/images/gallery/bookbinding-bench.svg
