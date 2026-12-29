# ggufvault/OCC-4B-i1-GGUF

## Resumen

OCC-4B-i1-GGUF es una cuantización en formato GGUF del modelo OCC-4B, publicada por ggufvault. El modelo base, occ-ai/OCC-4B, procede de la familia Qwen3.5-4B y usa la arquitectura Qwen3_5ForConditionalGeneration, con 4.326.350.848 parámetros según los metadatos del Hub (la model card indica 4,66B). Esta edición emplea cuantizaciones no lineales IQ* con protección de tensores de salida y de embedding en Q8_0, calibradas con el corpus bartowski_v6.

El paquete está pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 2,8 GB. La model card incluye plantilla de chat ChatML de estilo Qwen con soporte de etiquetas think y de tool calling, así como referencias a entrada imagen-texto (pipeline image-text-to-text y tokens de visión en la plantilla Jinja2).

Es relevante porque permite ejecutar un modelo conversacional de ~4B en hardware de consumo con cuantización IQ4_XS, manteniendo compatibilidad con herramientas estándar de inferencia local y con endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 4.326.350.848 (4,66B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, con protección Q8_0 de tensores de salida/embedding); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo separado ggufvault/OCC-4B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 2,8 GB); librería declarada: transformers |

## Arquitectura y entrenamiento

El modelo base usa la arquitectura Qwen3_5ForConditionalGeneration, un transformer de la familia Qwen3.5 con 4.326.350.848 parámetros. La plantilla Jinja2 incluida en el GGUF contempla contenido multimodal (imágenes y vídeo mediante tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), y los tags del repositorio incluyen image-text-to-text, lo que indica capacidad de entrada imagen-texto además de texto. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se aplicó RLHF o DPO.

La cuantización i1-GGUF se generó con llama.cpp usando calibración iMatrix sobre el corpus bartowski_v6 (mezcla híbrida de chat, tool calling, código y chain-of-thought). La composición declarada del dataset de calibración es Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica protección Q8_0 a los tensores de salida y de embedding (perfil kaggle_27b_q8, corpus de referencia bartowski_v6). La plantilla de chat es ChatML de estilo Qwen, lista para modo thinking, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (etiquetas think) según la model card, con referencias a benchmarks en modo instruct y thinking.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidad de entrada imagen-texto y vídeo según la plantilla Jinja2 y los tags del repositorio (image-text-to-text).
- Razonamiento matemático y de cadena de pensamiento, evidenciado por la inclusión de gsm8k en la calibración.
- Generación de código, con python_code_instructions_18k_alpaca en la calibración.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI; compatible con endpoints.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo se ejecuta con Ollama o llama.cpp en un equipo de sobremesa y gestiona diálogos multi-turno con plantilla ChatML; el tamaño de ~4,3B y la cuantización IQ4_XS permiten inferencia en GPU de consumo.
- Agente con herramientas en local: mediante el formato `<tool_call>` en JSON, el modelo puede invocar funciones definidas por el usuario (consultas a APIs, cálculo, acceso a ficheros) en flujos de varios pasos sin salir del entorno local.
- Análisis de imágenes con descripción textual: la plantilla admite contenido de imagen y vídeo, por lo que puede usarse para extraer texto o describir capturas en pipelines de documentación o accesibilidad, siempre que el runtime soporte la parte de visión.
- Generación de código en entornos sin conexión: con soporte de código en la calibración, sirve para autocompletar y explicar fragmentos en IDE locales integrados vía LM Studio o Jan.
- Razonamiento matemático asistido: el modo thinking y la calibración con gsm8k lo hacen adecuado para resolver problemas paso a paso en cuadernos o scripts de validación.
- Despliegue en estaciones de trabajo con recursos limitados: al ocupar 2,8 GB el repositorio y usar IQ4_XS, encaja en portátiles con GPU de 6-8 GB para prototipado y pruebas de agentes antes de escalar a modelos mayores.
- Integración en Open WebUI como backend local: el formato GGUF y la compatibilidad con endpoints permiten conectarlo como modelo por defecto en interfaces de chat autoalojadas.

## Benchmarks y rendimiento

La model card enlaza figuras de benchmarks del modelo base (occ-ai/OCC-4B) en modo instruct y thinking, pero no se han transcrito cifras numéricas en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,8 GB en IQ4_XS; la inferencia requiere aproximadamente 3-4 GB de VRAM o RAM según el runtime y la longitud de contexto.
- GPU recomendadas: GPU de consumo con 6-8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para mayor throughput, A100 o H100 en entornos de servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en IQ4_XS; con cuantizaciones mayores (Q8_0) se necesitan aproximadamente 5-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio declara endpoints compatibles. No se indica soporte de vLLM ni TGI para este GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/OCC-4B-i1-GGUF (este) | 4,33B | no disponible | apache-2.0 | GGUF en Hugging Face; también en ggufvault/OCC-4B-GGUF (K-quants) |
| occ-ai/OCC-4B (base) | 4,33B | no disponible | apache-2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-4B (linaje) | ~4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales; conviene validar tareas sensibles con el modelo base o con Q8_0.
- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto efectiva; el uso en producción multilingüe requiere evaluación propia.
- Riesgo de alucinación inherente a modelos de ~4B, especialmente en tareas de conocimiento factual y tool calling encadenado.
- La capacidad de visión depende de que el runtime (llama.cpp/Ollama) soporte la parte multimodal; no está garantizada en todas las versiones.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se declaran restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/OCC-4B-i1-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- K-quants alternativos: https://huggingface.co/ggufvault/OCC-4B-GGUF
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
