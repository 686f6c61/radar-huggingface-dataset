# ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF

## Resumen
Ministral-3-3B-Instruct-2512-BF16-GGUF es la distribucion cuantizada en formato GGUF del modelo Ministral-3-3B-Instruct-2512-BF16, desarrollado por Mistral AI y cuantizado por el usuario ggufvault. El modelo base es un modelo multimodal de tipo image-text-to-text con arquitectura Mistral3ForConditionalGeneration, 3.429.006.336 parametros en pesos completos (3.85B segun la model card) y capacidad de procesar texto e imagenes. La ficha se centra en la version GGUF, orientada al despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Esta distribucion resulta relevante porque permite ejecutar un modelo multimodal instructivo de aproximadamente 3.4B de parametros en hardware de consumo mediante cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El repositorio incluye el archivo mmproj necesario para el soporte de vision, el chat template de Mistral y una plantilla compatible con tool calling, con licencia Apache 2.0 y soporte para ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformers, multimodal vision-language) |
| Parametros totales | 3.429.006.336 en pesos completos segun metadatos del Hub; 3.85B segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M; IQuants (IQ4_NL, IQ4_XS, IQ3_M y similares) en repositorio aparte |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal de la familia Mistral 3, implementado en transformers como Mistral3ForConditionalGeneration, con proyecto multimodal mmproj para el procesador de imagen y pipeline image-text-to-text. Los pesos completos del modelo base ocupan aproximadamente 3.429 millones de parametros; la model card indica 3.85B. La distribucion GGUF se genero con llama.cpp mediante cuantizacion estatica K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M), y se ofrece una variante adicional con iQuants ponderados en otro repositorio.

La calibracion de las cuantizaciones emplea el corpus "bartowski_v6" en su variante GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre conversacion multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional multi-turno con chat template de Mistral y etiquetas de sistema e instruccion ([SYSTEM_PROMPT], [INST]).
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector multimodal mmproj.
- Tool calling y function calling mediante las etiquetas [AVAILABLE_TOOLS] y [TOOL_CALLS].
- Razonamiento matematico y de cadena de pensamiento, reflejado en el corpus de calibracion con gsm8k.
- Generacion de codigo, con datos de calibracion de instrucciones de Python.
- Soporte multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con inferencia via llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con vLLM y mistral-common.
- Plantilla Jinja2 con fecha dinamica y mensaje de sistema por defecto orientado al uso de herramientas.

## Casos de uso
- Asistente local de escritorio con vision: el modelo puede describir imagenes, extraer texto de capturas y responder preguntas sobre ellas ejecutandose en LM Studio o Jan en un portatil con GPU de consumo, gracias a su tamano de 3.4B y a las cuantizaciones Q4_K_M/Q5_K_M.
- Atencion al cliente automatizada: con el chat template de Mistral y soporte de tool calling, se puede integrar en flujos de soporte multi-turno que consulten sistemas externos mediante function calling.
- Generacion y revision de codigo en entornos locales: la calibracion con instrucciones de Python y la licencia Apache 2.0 permiten usarlo como asistente de programacion en IDE o pipelines internos sin restricciones comerciales.
- Razonamiento matematico asistido: el modelo se ha calibrado con gsm8k y puede resolver problemas paso a paso en aplicaciones educativas o de validacion de calculos.
- Procesamiento documental multimodal: combinando vision y texto, puede resumir documentos escaneados o extraer datos de formularios en un despliegue con Ollama y el archivo mmproj.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten servir el modelo en una unica GPU de consumo o incluso en CPU mediante llama.cpp, con soporte para clientes compatibles con la API de OpenAI (endpoints_compatible).
- Internacionalizacion de contenido: con soporte para ocho idiomas, puede traducir y adaptar textos entre espanol, frances, aleman, italiano, portugues, neerlandes, chino e ingles en aplicaciones locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; orientativamente, un modelo de 3.4B en Q4_K_M requiere del orden de 2-3 GB de pesos, en Q8_0 del orden de 3.5-4 GB, mas la memoria del proyector mmproj y la cache KV.
- GPU recomendadas: no disponible en la informacion; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB o mas de VRAM en cuantizaciones Q4_K_M a Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (con soporte mistral3 y mistral-common).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-BF16-GGUF (esta ficha) | 3.429.006.336 (3.85B segun model card) | no disponible | imagen-texto | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | no disponible | no disponible | imagen-texto | Apache 2.0 | safetensors/BF16 |
| ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF | no disponible | no disponible | imagen-texto | Apache 2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| mistralai/Ministral-3-3B-Base-2512 | no disponible | no disponible | texto | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada; como todo LLM entrenado con datos web, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: la propia plantilla de sistema por defecto instruye al modelo a indicar cuando no dispone de informacion, lo que sugiere riesgo de invencion si no se aplica ese mensaje de sistema.
- Limitaciones de contexto o idioma: la longitud de contexto no se indica en la informacion disponible; el soporte linguistico se limita a los ocho idiomas declarados (en, fr, es, de, it, pt, nl, zh).
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con attribution y bajo los terminos de la licencia; conviene verificar la licencia del modelo base y de los datos de calibracion.
- Caveat de cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M reducen precision y pueden degradar tareas de razonamiento o vision; el archivo mmproj debe desplegarse junto al modelo para mantener las capacidades multimodales.
- Fecha de conocimiento: el mensaje de sistema por defecto del chat template indica "Your knowledge base was last updated on 2023-10-01", por lo que el conocimiento factual del modelo puede estar desactualizado.
- Advertencia de etiquetas think: la informacion proporcionada no menciona modo de razonamiento con etiquetas think; si el modelo base lo incorpora, debe verificarse en la model card original.
- Repositorio cuantizado por terceros: ggufvault no es Mistral AI; conviene validar la fidelidad de la cuantizacion frente al modelo BF16 original antes de usarlo en produccion.

## Enlaces
- Hugging Face (esta ficha): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base (upstream lineage): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
