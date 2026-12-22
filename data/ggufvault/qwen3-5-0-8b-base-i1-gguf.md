# ggufvault/Qwen3.5-0.8B-Base-i1-GGUF

## Resumen

Qwen3.5-0.8B-Base-i1-GGUF es una versión cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B-Base, publicada por el usuario ggufvault. Se trata de un modelo de generación de texto de aproximadamente 773 millones de parámetros efectivos según los metadatos del Hub (la model card declara 873M), pensado para ejecución local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación radica en que ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con el método imatrix de llama.cpp y con protección de tensores de salida y embeddings en Q8_0, lo que reduce el tamaño en disco manteniendo una calidad razonable para un modelo de menos de mil millones de parámetros. El repositorio ocupa 1,8 GB e incluye una plantilla de chat ChatML con soporte de modo de razonamiento (etiquetas think) y de llamada a herramientas, heredada del modelo base.

Al estar bajo licencia Apache 2.0 y con pesos en GGUF listos para usar, el modelo es adecuado para prototipado, experimentación y despliegue en dispositivos de consumo, aunque no se han publicado resultados de benchmarks ni detalles de arquitectura o entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; detalles internos no disponibles) |
| Parametros totales | 772.845.888 según metadatos del Hub (la model card indica 873M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con imatrix y protección Q8_0 en embeddings y salida); las K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también etiquetado como transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B-Base, de la familia Qwen 3.5, con arquitectura declarada Qwen3_5ForConditionalGeneration. La model card no proporciona detalles sobre el número de capas, dimensiones, mecanismo de atención, datos de entrenamiento, número de tokens vistos ni si se aplicó RLHF o DPO. Tampoco se especifica si la arquitectura incorpora innovaciones como atención lineal o decodificación especulativa.

La información disponible se centra en el proceso de cuantización: ggufvault generó los archivos GGUF con llama.cpp usando el método imatrix y un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este perfil de calibración combina chat multiturno, llamada a funciones, razonamiento matemático y código. La cuantización aplica protección de tensores de salida y embeddings en Q8_0 (perfil sota_protect).

## Capacidades

- Generación de texto en formato conversacional mediante plantilla ChatML con etiquetas de inicio y fin de turno (`<|im_start|>`, `<|im_end|>`).
- Soporte de modo de razonamiento (etiquetas think) heredado de la plantilla del modelo base.
- Soporte de llamada a herramientas y funciones mediante bloques `<tool_call>` con parámetros en formato JSON o XML, según la plantilla Jinja2 incluida en el GGUF.
- Capacidad multimodal declarada en la plantilla de chat (etiquetas de visión para imágenes y vídeo, con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), aunque no se confirma que el modelo base 0.8B-Base tenga pesos de visión funcionales.
- Generación de código y matemáticas, inferida por la composición del corpus de calibración (gsm8k y python_code_instructions), sin métricas publicadas.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede ejecutarse con Ollama o LM Studio en un portátil sin GPU dedicada gracias a sus menos de mil millones de parámetros y a las cuantizaciones IQ3_M e IQ4_XS, que reducen el peso en disco por debajo de 1 GB.
- Prototipado de agentes con llamada a herramientas: la plantilla incluye formato `<tool_call>` y ejemplos de integración con herramientas JSON, lo que permite construir agentes sencillos que invoquen funciones locales en flujos de automatización.
- Clasificación y extracción de información en pipelines de datos: al ser un modelo base pequeño y rápido, puede usarse para tareas de etiquetado, resumen corto o extracción de campos en lotes grandes donde el coste por token importa.
- Generación de código asistida en entornos sin conexión: el corpus de calibración incluye instrucciones de Python, por lo que el modelo puede servir para autocompletado o generación de fragmentos en editores locales con llama.cpp.
- Educación y experimentación con cuantizaciones: el repositorio permite comparar el efecto de IQ4_NL, IQ4_XS e IQ3_M frente a las K-quants estándar del repositorio hermano, útil para investigar el impacto de la cuantización en modelos pequeños.
- Despliegue en dispositivos periféricos o contenedores ligeros: con 1,8 GB de repositorio y formatos GGUF compatibles con llama.cpp, el modelo cabe en Raspberry Pi, mini-PC o contenedores Docker con poca memoria para tareas de chat básico o generación de texto en segundo plano.
- Integración en Open WebUI o Jan como modelo por defecto: la plantilla ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>` permiten conectarlo directamente a interfaces web autoalojadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con IQ3_M, 0,6-0,9 GB con IQ4_XS e IQ4_NL, sumando overhead de contexto (no se especifica la longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU. No se dispone de datos específicos para A100, H100 o RTX 4090, aunque el modelo es sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-i1-GGUF (este) | 773M (metadatos) / 873M (model card) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B-Base (original) | 873M | No disponible | No disponible en la información | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-0.8B-Base-GGUF (K-quants) | 873M | No disponible | No disponible en la información | Apache 2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Otros modelos de ~1B (p. ej. Llama 3.2 1B, Gemma 3 1B) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de benchmarks ni especificaciones de modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo base pequeño, es probable que herede sesgos de los datos de entrenamiento del modelo original, pero no se detallan.
- Riesgo de alucinación: no cuantificado; los modelos de menos de mil millones de parámetros suelen tener mayor propensión a errores factuales, aunque no hay datos publicados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se indican restricciones adicionales.
- Caveats para producción: el modelo es una cuantización no oficial (quantized_by: ggufvault) del modelo base; la calidad puede variar respecto al original. La model card declara 873M parámetros mientras que los metadatos del Hub indican 772.845.888, discrepancia que conviene verificar. La capacidad multimodal declarada en la plantilla no está confirmada con pesos de visión funcionales. No se han publicado benchmarks que avalen el rendimiento tras la cuantización.
- La plantilla de chat incluye etiquetas de razonamiento (etiquetas think) y de visión; su correcto funcionamiento depende del runtime y del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración bartowski_v6: no disponible como enlace directo en la información proporcionada
