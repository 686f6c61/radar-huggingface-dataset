# HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF

## Resumen

Olmo-3-7B Cooking Assistant (GGUF) es la versión cuantizada en formato GGUF de un ajuste fino del modelo OLMo 3 7B de Ai2, desarrollado por Humanjava Enterprises. Está especializado en asistencia culinaria: leer recetas proporcionadas por el usuario, escalarlas, resolver equivalencias de unidades y responder preguntas generales de cocina. El modelo base OLMo 3 es completamente abierto, y el autor declara una "linaje auditable": todos los modelos que intervinieron en el entrenamiento y la evaluación (gpt-oss-120b de OpenAI, Granite 4.2 de IBM y OLMo de Ai2) son de pesos abiertos y publicados por laboratorios estadounidenses.

El modelo tiene 7.298.011.136 parámetros y se distribuye únicamente en inglés. Su comportamiento distintivo es la abstención: cuando no dispone de la receta, suele pedirla en lugar de inventar cantidades. Según la model card, en preguntas en inglés que requieren una receta no mostrada, inventa detalles solo el 4,4 % de las veces, y con la receta visible acierta el 91,5 % (evaluado por tres jueces abiertos con acuerdo de 2 de 3).

Es relevante para desarrolladores que necesitan un asistente culinario ligero, desplegable en hardware de consumo (funciona en una GPU de 6 GB con Q4_K_M) y con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. No es un modelo de propósito general: el propio autor lo describe como más débil que su variante basada en Qwen3-8B fuera del inglés y en preguntas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de OLMo 3 7B de Ai2); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 (GGUF); safetensors de precisión completa en el repo base |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del OLMo 3 7B de Ai2, un transformer de 7.298 millones de parámetros con datos de entrenamiento del modelo base públicos. Sobre esa base, Humanjava Enterprises realizó un fine-tune orientado a comportamiento culinario: lectura de recetas, escalado aritmético, equivalencias de unidades y manejo de casos como huevos en cantidades impares o líneas de "⅓ de taza". No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

La model card describe una filosofía de diseño concreta: "fine-tune for behaviour, retrieval for facts, tools for numbers", es decir, el modelo aprende el comportamiento conversacional y la aplicación aporta la receta mediante recuperación. Las cuantizaciones Q4_K_M y Q6_K se generaron con una importance matrix calculada sobre conversaciones de entrenamiento en formato chat, sin incluir ninguna del conjunto de evaluación. Cada archivo GGUF embebe la plantilla de chat ChatML y no inyecta system prompt ni dispone de modo de razonamiento.

## Capacidades

- Lectura y comprensión de recetas proporcionadas en el turno del usuario: responde a partir del texto pegado.
- Escalado de recetas: aritmética de cantidades, equivalencias de unidades, huevos en cantidades impares y líneas de fracciones como ⅓ de taza.
- Abstención ante recetas ausentes: pide la receta en lugar de inventar cantidades (4,4 % de invención en inglés sin receta).
- Respuesta a preguntas generales de cocina: platos, ingredientes, técnicas y seguridad alimentaria.
- Conversación multi-turno con formato ChatML (`<|im_start|>role` … `<|im_end|>`).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de modo de razonamiento (thinking mode) ni capacidades de visión o audio.
- Capacidad multilingüe limitada: solo inglés declarado; más débil que la variante Qwen3-8B fuera del inglés.

## Casos de uso

- Asistente culinario en aplicación móvil: la app recupera la receta de su base de datos y la inserta en el turno del usuario; el modelo la lee, responde dudas y escala cantidades. Adecuado por su bajo requisito de VRAM (6 GB en Q4_K_M) y su tendencia a pedir la receta cuando falta.
- Escalado de recetas para catering y cocinas profesionales: el modelo maneja aritmética de cantidades, equivalencias de unidades y fracciones, útil para ajustar rendimientos de 4 a 40 comensales.
- Chatbot de seguridad alimentaria: responde preguntas sobre conservación, temperaturas y manipulación de alimentos con el system prompt entrenado, que incluye la instrucción de admitir incertidumbre.
- Integración en Ollama o LM Studio para uso local: `ollama run hf.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF:Q4_K_M` permite desplegar el asistente en un portátil con GPU de 6-8 GB.
- Generación de fichas de receta a partir de texto pegado: el modelo reformatea y explica recetas existentes sin memorizarlas, lo que encaja en pipelines de edición de contenido culinario.
- Evaluación de calidad de asistentes culinarios: el conjunto de evaluación de 682 preguntas en 21 idiomas y el panel de tres jueces abiertos sirven como referencia reproducible para comparar variantes del mismo producto.
- Prototipado de asistentes de nicho con linaje auditable: equipos que necesitan trazabilidad de los modelos usados en entrenamiento y evaluación pueden reutilizar esta configuración con licencia Apache-2.0.

## Benchmarks y rendimiento

Resultados sobre un conjunto fijo de 682 preguntas culinarias (21 idiomas; 300 con receta mostrada, 300 sin receta, 82 generales), puntuadas por tres jueces abiertos (gpt-oss-120b, Granite 4.2 30B y OLMo 3.1 32B Instruct) con acuerdo de 2 de 3:

| Metrica | OLMo 3 7B base | Este modelo (v2) | Qwen3-8B Cooking Assistant v1 |
|---|---|---|---|
| Inventa sin receta: todos los idiomas | 49,3 % | 21,1 % | 6,8 % |
| Inventa sin receta: inglés | 52,2 % | 4,4 % | 2,9 % |
| Correcto con receta mostrada: todos los idiomas | 52,0 % | 80,3 % | 92,0 % |
| Correcto con receta mostrada: inglés | 70,4 % | 91,5 % | 91,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 6 GB con Q4_K_M (4,5 GB de archivo), 8 GB con Q6_K (6,0 GB), 10 GB con Q8_0 (7,8 GB) y aproximadamente 16 GB con BF16 (14,6 GB).
- GPU recomendadas: cualquier GPU de consumo con 6 GB o más para Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 2070); 8-10 GB para Q6_K y Q8_0 (RTX 4060 Ti, RTX 3080); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde 6 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja -c 8192`), Ollama, LM Studio; safetensors de precisión completa para Transformers y vLLM en el repo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B Cooking Assistant (este) | 7,3 B | no disponible (ejemplo a 8192) | en | apache-2.0 | 91,5 % correcto con receta en inglés; 4,4 % invención sin receta |
| Qwen3-8B Cooking Assistant | 8 B (aprox.) | no disponible | multilingüe (no detallado) | no disponible en la información | 91,7 % correcto con receta en inglés; 2,9 % invención; más fuerte fuera del inglés |
| GLM-4-9B Cooking Assistant | 9 B (aprox.) | no disponible | no disponible | no disponible en la información | Miembro de la misma familia; panel de jueces propio |
| EuroLLM-9B Cooking Assistant | 9 B (aprox.) | no disponible | no disponible | no disponible en la información | Miembro de la misma familia; panel de jueces propio |

## Limitaciones y advertencias

- Solo inglés declarado; el autor reconoce que es más débil que la variante Qwen3-8B fuera del inglés y en preguntas generales.
- Riesgo de invención del 21,1 % en todos los idiomas y del 4,4 % en inglés cuando no se muestra la receta; el diseño espera que la aplicación aporte la receta mediante recuperación.
- No memoriza recetas: si la aplicación no las recupera, el modelo no las conoce.
- Sin tool calling ni function calling nativo según la información disponible, lo que limita su uso en agentes que necesiten herramientas.
- Sin modo de razonamiento ni capacidades multimodales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que es un fine-tune no oficial de OLMo 3 7B, no hecho ni respaldado por Ai2.
- El tamaño del repo (32,8 GB) incluye varias cuantizaciones; conviene descargar solo el archivo necesario.
- La fecha de creación del repo (2026-11-26) y las versiones etiquetadas (v2) deben verificarse antes de fijar una revisión en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Modelo base en safetensors: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Variante Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Variante GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Variante EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Guía del autor: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/olmo-3-7b
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
