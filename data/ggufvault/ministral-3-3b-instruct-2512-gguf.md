# ggufvault/Ministral-3-3B-Instruct-2512-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512 de Mistral AI, publicada por el usuario ggufvault. Se trata de un modelo de 3,85 mil millones de parámetros con arquitectura `Mistral3ForConditionalGeneration`, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`) y generar respuestas conversacionales, con soporte para ocho idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés y chino).

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo multimodal de Mistral en hardware de consumo sin necesidad de GPUs de datacenter. El repositorio incluye además el proyector multimodal (`mmproj`) necesario para el procesamiento de imágenes y una plantilla de chat Jinja2 compatible con tool calling.

La licencia Apache 2.0 y el tamaño compacto del modelo lo convierten en una opción atractiva para prototipado local, aplicaciones de visión por computador asistida por lenguaje y despliegues en el borde (edge computing) donde no es viable ejecutar modelos de mayor envergadura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal) |
| Parámetros totales | 3.429.006.336 (metadatos Hub); la model card indica 3,85B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-3B-Instruct-2512 de Mistral AI, derivado de Ministral-3-3B-Base-2512. La arquitectura es `Mistral3ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje con un proyector de visión para tareas de image-text-to-text. El repositorio GGUF conserva la plantilla de chat Mistral (14.528 caracteres, compatible con `--jinja`) y los tokens de parada `[/INST]` y `</s>`.

La cuantización se realizó mediante conversión estática K-Quant con llama.cpp. El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matemático con chain-of-thought y fragmentos de código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas.
- Procesamiento de imágenes y texto (image-text-to-text) mediante el proyector multimodal mmproj.
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` de la plantilla Mistral.
- Razonamiento matemático y chain-of-thought (el corpus de calibración incluye GSM8K).
- Generación y asistencia en código (el corpus de calibración incluye instrucciones de Python).
- Capacidad de agentes y razonamiento multi-paso, implícita en el soporte de tool calling.
- Compatibilidad con plantilla Jinja2 embebida en el GGUF (`tokenizer.chat_template`).
- Modo conversacional con mensaje de sistema por defecto que incluye fecha dinámica y directrices de uso de herramientas.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede analizar capturas de pantalla, fotografías o documentos escaneados y responder preguntas sobre ellos, ejecutándose en Ollama o LM Studio sobre una GPU de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Atención al cliente con soporte de imágenes: integrado en un chatbot que recibe fotos de productos defectuosos o tickets y genera respuestas contextualizadas, aprovechando el soporte multilingüe en ocho idiomas.
- Automatización de extracción de información de documentos: el modelo puede procesar imágenes de facturas, formularios o recibos y devolver datos estructurados mediante tool calling.
- Asistente de código en IDE local: con la cuantización Q6_K o Q8_0, el modelo puede integrarse en extensiones tipo Continue o similares para autocompletado y explicación de código sin enviar datos a la nube.
- Prototipado de agentes con herramientas: el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` permite construir agentes que invocan APIs externas (búsqueda, cálculo, bases de datos) en flujos multi-paso.
- Educación y tutoría matemática: el modelo puede resolver problemas paso a paso (chain-of-thought) en español u otros idiomas soportados, adecuado para aplicaciones educativas offline.
- Análisis de imágenes en el borde: despliegue en dispositivos con recursos limitados (Raspberry Pi con GPU externa, mini-PCs) para clasificación y descripción de imágenes en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3,85B parámetros, sin contar el proyector de visión):
  - Q8_0: aproximadamente 4,5-5 GB.
  - Q6_K: aproximadamente 3,5-4 GB.
  - Q5_K_M: aproximadamente 3-3,5 GB.
  - Q4_K_M: aproximadamente 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 6 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida para las cuantizaciones más bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (según los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (GGUF) | 3,85B | No disponible | Sí (image-text-to-text) | Apache 2.0 | Hugging Face (ggufvault) |
| Llama 3.2 3B Instruct | 3,2B | 128K | No (solo texto) | Llama 3.2 Community | Hugging Face, Ollama |
| Qwen2.5-VL-3B-Instruct | 3,75B | 32K | Sí (visión) | Apache 2.0 | Hugging Face, Ollama |
| Gemma 3 4B | 4B | 128K | Sí (visión) | Gemma Terms | Hugging Face, Ollama |

Ministral-3-3B destaca frente a Llama 3.2 3B por su capacidad multimodal y su licencia Apache 2.0 más permisiva. Frente a Qwen2.5-VL-3B, comparte licencia Apache 2.0 y capacidades de visión, aunque no se dispone de datos comparativos de rendimiento. Gemma 3 4B ofrece contexto más largo pero con licencia más restrictiva.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el modelo hereda los posibles sesgos del modelo base de Mistral AI.
- Riesgo de alucinación: presente como en cualquier LLM; la plantilla de sistema recomienda usar herramientas cuando no se esté seguro y pedir aclaraciones ante preguntas ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada en la información disponible; el soporte multilingüe se limita a los ocho idiomas declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar los términos del modelo base de Mistral AI.
- Caveats para producción: la cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original; para tareas sensibles se recomienda Q6_K o Q8_0. El modelo tiene fecha de conocimiento declarada como 2023-10-01 en su mensaje de sistema por defecto, por lo que no dispone de información posterior sin herramientas externas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Modelo base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
