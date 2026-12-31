# ggufvault/Ministral-3-3B-Instruct-2512-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-GGUF es la conversión cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512 desarrollado por Mistral AI, publicada por el usuario ggufvault. El modelo es capaz de procesar texto e imágenes (pipeline image-text-to-text) y está pensado para su despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin requerir GPU de gran tamaño.

La cuantización se ha realizado con llama.cpp mediante K-Quants estáticos en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M), con el corpus de calibración "bartowski_v6" (mezcla de chat multi-turno, tool calling, código y chain-of-thought matemático). El modelo base cuenta con 3.429.006.336 parámetros según los metadatos del Hub (la model card indica 3,85B) y una arquitectura Mistral3ForConditionalGeneration. La licencia Apache 2.0 y su reducido tamaño lo hacen relevante para despliegues en hardware de consumo, prototipado de asistentes multimodales y aplicaciones edge con requisitos de privacidad.

El modelo soporta ocho idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés y chino) y se adhiere a la plantilla de chat Mistral con soporte para tool calling mediante --jinja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal, base Mistral) |
| Parametros totales | 3.429.006.336 (metadatos Hub); model card indica 3,85B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos; IQ4_NL, IQ4_XS, IQ3_M disponibles en i1-GGUF) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con transformers, vLLM, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de Mistral AI con arquitectura Mistral3ForConditionalGeneration, preparado para entrada texto e imagen (image-text-to-text). Incluye un proyector multimodal (mmproj) para los embeddings visuales. El modelo base es Ministral-3-3B-Instruct-2512, derivado del modelo reentrenado Ministral-3-3B-Base-2512.

Esta versión de ggufvault es una cuantización estática en GGUF realizada con llama.cpp usando K-Quants. La calibración empleó el corpus "bartowski_v6", diseñado como mezcla estratificada multi-dominio: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, combinando chat multi-turno, function calling, chain-of-thought matemático y fragmentos de código. La plantilla de chat Mistral está embebida en tokenizer.chat_template (14.528 caracteres, compatible con --jinja), con tokens EOS [/INST] y </s>.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, francés, español, alemán, italiano, portugués, neerlandés y chino.
- Comprensión de imágenes combinada con texto (entrada image-text-to-text), con proyector multimodal mmproj incluido.
- Razonamiento aritmético y matemático mediante chain-of-thought (calibrado con GSM8K).
- Generación de código (calibrado con python_code_instructions_18k_alpaca).
- Soporte de tool calling / function calling conforme a la plantilla Mistral ([AVAILABLE_TOOLS] / [TOOL_CALLS]).
- Compatibilidad con vLLM, llama.cpp, Ollama, LM Studio, Jan y Open WebUI; endpoints compatibles con API OpenAI.
- Plantilla de sistema con gestión de fechas dinámica (strftime_now).

## Casos de uso

- **Asistentes locales multimodales con privacidad**: el modelo puede analizar capturas de pantalla, fotos de documentos o diagramas sin enviar datos a la nube, siendo adecuado para herramientas internas de soporte en empresas reguladas.
- **Automatización de atención al cliente**: con tool calling y soporte multilingüe (8 idiomas), se puede integrar en sistemas de chat para consultas en varios idiomas y consultas a APIs internas (CRM, buscadores) mediante function calling.
- **Procesado de documentos y extracción de información**: a partir de imágenes de recibos, formularios o facturas, el modelo puede generar extracciones estructuradas combinando razonamiento textual e imagen.
- **Generación asistida de código en IDE**: la calibración con datasets de código y la ventana Mistral permiten autocompletado y refactoring locales dentro de VS Code u otros editores con extensiones conectadas a llama.cpp.
- **Tutoriales y material educativo multimodal**: a partir de una imagen (p. ej., un ejercicio resuelto), el modelo puede generar explicaciones paso a paso con chain-of-thought en el idioma del usuario.
- **Prototipado rápido de pipelines agenticos**: la compatibilidad con la plantilla Mistral de tool calling y endpooints compatibles con OpenAI permite integrarlo en frameworks de agentes (Semantic Kernel, LangChain) sin infraestructura de GPU grande.
- **Tareas de razonamiento matemático en el borde (edge)**: al ser cuantizable a Q4_K_M en un modelo de ~3-4B parámetros, se puede ejecutar en portátiles sin GPU dedicada para problemas tipo GSM8K y ejercicios aritméticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada por cuantización y tamaño ~3.4-3.85B): Q8_0 ~4 GB, Q6_K ~3,2 GB, Q5_K_M ~2,8 GB, Q4_K_M ~2,4 GB (más los buffers de contexto y el mmproj para visión, que añade ~0,5-1 GB adicionales).
- GPU recomendadas: modelo pequeño, escalable a cualquier GPU moderna; puede ejecutarse con holgura en RTX 3060/4070/4090, RTX A2000, A10G; también en A100/H100 pero no es el objetivo.
- Cabe en GPU de consumo: sí, en GPUs con ≥6 GB (RTX 3060, RTX 4070, RTX 4060 Ti), y en Apple Silicon (M1/M2/M3 con ≥8 GB unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (con soporte Mistral3), transformers (con mistral-common).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-GGUF (este) | 3.429.006.336 | no disponible | Apache 2.0 | Sí (mmproj) | GGUF | Sin benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | ~7.240.000.000 | 32K tokens | Apache 2.0 | No | safetensors, GGUF | Benchmarks públicos, sin tool calling nativo en GGUF estándar |
| Qwen2-VL-2B-Instruct | ~2.200.000.000 | 32K tokens | Apache 2.0 | Sí | safetensors, GGUF | Benchmarks públicos en MMMU y DocVQA |
| Llama-3.2-3B-Instruct | ~3.210.000.000 | 128K tokens | Llama 3.2 Community License | No | safetensors, GGUF | Benchmarks públicos; texto solo |

## Limitaciones y advertencias

- Las cuantizaciones K-Quants introducen pérdida de calidad frente al modelo base en FP16/BF16, especialmente en tareas matemáticas y de generación de código extenso.
- Riesgo de alucinación inherente a modelos de 3-4B parámetros; la model card recomienda usar herramientas para hechos actuales y fechas (plantilla de sistema con fecha dinámica).
- La ventana de contexto no se documenta en la información disponible; puede limitar el rendimiento en conversaciones o documentos muy largos.
- El corpus de calibración es una mezcla multi-dominio limitada (chat, tool calling, matemáticas, código); tareas de visión complejas (OCR denso, diagramas técnicos) pueden sufrir degradación.
- Licencia Apache 2.0 permite uso comercial sin restricciones de redistribución, aunque se debe mantener el archivo de licencia y atribución.
- La model card advierte que el conocimiento del modelo está actualizado a fecha 2023-10-01 en la plantilla de sistema, lo que puede provocar respuestas desactualizadas en consultas temporales.
- El repositorio pesa 11,9 GB (incluye cuatro cuantizaciones + mmproj), lo que puede ser relevante en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face (repo actual): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Modelo base Mistral AI: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Modelo base pre-instruction: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Cuantizaciones iMatrix (i1-GGUF): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Teknium OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- OpenAI GSM8K: https://huggingface.co/datasets/openai/gsm8k
- python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
