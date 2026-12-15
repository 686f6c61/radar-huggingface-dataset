# ggufvault/Qwen3.5-0.8B-Base-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-Base-GGUF` es una cuantización en formato GGUF del modelo base `Qwen/Qwen3.5-0.8B-Base`, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a la generación de texto, conversación y procesamiento conjunto de imagen y texto. El modelo base pertenece a la familia Qwen3.5 de Alibaba Qwen y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicación reside en que ofrece pesos cuantizados estáticos en K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de gran capacidad. Con aproximadamente 773 millones de parámetros según los metadatos del Hub (873M según la model card), el modelo está pensado para entornos con recursos limitados, incluyendo CPU y GPUs de consumo.

El repositorio incluye además el archivo de proyección multimodal (`mmproj`) necesario para el pipeline de visión, y una plantilla de chat ChatML con soporte de tool calling y de etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text) |
| Parámetros totales | 772.845.888 (metadatos Hub) / 873M (model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una arquitectura multimodal que combina un modelo de lenguaje con un codificador visual y un proyector (`mmproj`) para el procesamiento de imágenes y vídeo. La plantilla Jinja2 embebida en el GGUF incluye tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que confirma el soporte de entradas visuales además de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización se realizó mediante conversión estática K-Quant con llama.cpp. El corpus de calibración empleado fue `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con soporte de vídeo según la plantilla Jinja2.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parámetros estructurados.
- Compatibilidad con modo de razonamiento (etiquetas think) según la plantilla "Thinking-Ready".
- Capacidades de razonamiento matemático y generación de código, reforzadas por la calibración en gsm8k y Python code instructions.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: el modelo puede mantener conversaciones multi-turno en formato ChatML ejecutándose en CPU o GPU de consumo mediante Ollama o llama.cpp, sin depender de servicios en la nube.
- Descripción y análisis de imágenes en local: gracias al pipeline image-text-to-text y al archivo mmproj, puede generar descripciones o responder preguntas sobre imágenes en aplicaciones de accesibilidad o catalogación.
- Automatización con tool calling: la plantilla de chat incluye el formato `<tool_call>` con parámetros JSON, lo que permite integrar el modelo en flujos que invoquen funciones externas (consultas a APIs, cálculos, gestión de datos).
- Generación de código asistida en editores locales: el modelo puede integrarse en plugins de autocompletado o generación de fragmentos de código Python, aprovechando la calibración sobre instrucciones de código.
- Prototipado de agentes pequeños: con soporte de razonamiento (etiquetas think) y tool calling, es adecuado para experimentar con agentes de un solo paso en entornos de desarrollo con recursos limitados.
- Educación y experimentación en IA: por su tamaño reducido y licencia permisiva, sirve como banco de pruebas para estudiar cuantización GGUF, plantillas de chat y pipelines multimodales en investigación.
- Procesamiento de documentos con imágenes: puede extraer información de capturas o figuras combinadas con texto en pipelines de extracción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en Q8_0, 0,7 GB en Q6_K, 0,6 GB en Q5_K_M y 0,5 GB en Q4_K_M (estimación basada en 773M parámetros; el tamaño real depende del archivo y del contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores, y en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-Base-GGUF | ~773M (873M según model card) | no disponible | Sí (imagen/texto/vídeo) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | ~773M | no disponible | Sí | apache-2.0 | safetensors en Hugging Face |
| ggufvault/Qwen3.5-0.8B-Base-i1-GGUF | ~773M | no disponible | Sí | apache-2.0 | GGUF iQuants en Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo base pequeño, es probable que herede sesgos de los datos de entrenamiento del modelo original.
- Riesgo de alucinación: elevado en modelos de menos de 1B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base original.
- Caveat para producción: es un modelo base cuantizado, no ajustado para instrucciones; para uso conversacional real puede requerir fine-tuning o el uso de la variante instruct del modelo base.
- La cuantización K-Quant introduce pérdida de precisión respecto a los pesos originales en safetensors; Q4_K_M es la variante más agresiva de las publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
