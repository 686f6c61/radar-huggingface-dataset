# ggufvault/granite-4.0-micro-i1-GGUF

## Resumen

granite-4.0-micro-i1-GGUF es una reedición cuantizada en formato GGUF del modelo base ibm-granite/granite-4.0-micro de IBM, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje conversacional de 3.402 millones de parámetros con una ventana de contexto de 131.072 tokens, pensado para generar texto y soportar diálogo multi-turno, llamadas a herramientas y razonamiento con modo de pensamiento interno.

El modelo base emplea la arquitectura GraniteMoeHybridForCausalLM, una variante híbrida del transformer con componentes MoE (mixture of experts) en el rango de los 3B parámetros. Esta reedición ofrece cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS e IQ3_M) construidas con llama.cpp y calibradas con el corpus bartowski_v6, lo que permite ejecutar el modelo en equipos de consumo con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter.

La relevancia práctica de esta ficha radica en que permite desplegar localmente un modelo de 3,4B con contexto de 128K y licencia Apache-2.0, lo que reduce la huella de memoria a menos de 3 GB en cuantizaciones IQ3/IQ4 y facilita inferencia en portátiles y estaciones de trabajo sin aceleración dedicada. La versión cuantizada se actualizó por última vez el 28 de diciembre de 2026 y acumula 1.796 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer híbrido con componentes MoE) |
| Parametros totales | 3.402.836.480 (~3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con protección de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | no disponible (la model card del base no desglosa idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también pesos base en safetensors en ibm-granite/granite-4.0-micro) |
| Metodo de cuantizacion | IQ* con perfil tensor-protected sota_protect, corpus de calibracion bartowski_v6 |
| Plantilla de chat | Jinja2 embebida en el GGUF (compatible con --jinja) |
| Token EOS | <\|end_of_text\|> |
| Libreria declarada | transformers |
| Tamano del repositorio | 5,8 GB (todos los ficheros GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente utiliza GraniteMoeHybridForCausalLM, la arquitectura híbrida de IBM Granite 4.0, que combina capas de atención con componentes de tipo MoE (mixture of experts) y mecanismos recurrentes/híbridos para reducir el coste de atención en contextos largos. De los 3,40B parámetros totales, la model card de esta reedición no desglosa cuántos son activos por token, por lo que ese dato queda como no disponible.

La cuantización i1-GGUF se generó con llama.cpp aplicando un esquema no lineal IQ con protección de tensores críticos (salida y embedding en Q8_0) y el perfil sota_protect. El corpus de calibración bartowski_v6 combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamadas a funciones, razonamiento matemático de cadena de pensamiento y código. La model card no detalla el proceso de entrenamiento original del modelo base (RLHF, DPO o composición exacta del dataset), solo la calibración de la cuantización.

## Capacidades

- Generación de texto en modo conversacional con plantilla Jinja2 que soporta roles system, user y assistant.
- Llamada a herramientas y function calling: la plantilla embebe las herramientas dentro de etiquetas <tools></tools> y espera que el modelo devuelva objetos JSON en etiquetas tool_call.
- Uso de documentos externos en contexto: la plantilla admite etiquetas <documents></documents> para respuestas ancladas a un conjunto de fuentes.
- Razonamiento con modo de pensamiento interno (etiquetas think en la model card del base).
- Capacidades de código y matemáticas, al menos parcialmente cubiertas por el corpus de calibración de la cuantización (OpenHermes-2.5, GSM8K, instrucciones de Python).
- Ventana de contexto de 131.072 tokens, apta para conversaciones largas y análisis de documentos extensos.
- Capacidades multilingües no detalladas en la información disponible; la plantilla de chat está en inglés y no se listan idiomas.

## Casos de uso

- Asistente de atención al cliente en local: con 131.072 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto incrustada en etiquetas documents, sin salir del equipo del operador.
- Copiloto de código en IDE sin GPU de datacenter: las cuantizaciones IQ4_XS e IQ3_M ocupan entre 1,8 y 2,5 GB y pueden ejecutarse con llama.cpp u Ollama en un portátil, integradas como backend local de autocompletado.
- Automatización de tareas con llamadas a funciones: la plantilla de herramientas embebida permite que el modelo emita JSON en etiquetas tool_call, lo que lo hace apto para orquestadores de agentes que ejecutan APIs externas.
- Razonamiento matemático de cadena de pensamiento en entornos sin red: el corpus de calibración incluye GSM8K, por lo que el modelo es utilizable en ejercicios y derivaciones paso a paso, aunque sin benchmarks públicos que avalen su precisión.
- Análisis de documentos extensos off-chain: con 128K tokens de contexto se pueden ingerir contratos, manuales o informes completos y hacer preguntas ancladas a los documentos mediante la etiqueta documents de la plantilla.
- Prototipado de chatbots en LM Studio, Jan u Open WebUI: el GGUF incluye la plantilla Jinja2 y el token EOS listos para usar, lo que permite desplegar una demo conversacional en minutos sin escribir código de inferencia.
- Investigación sobre cuantización no lineal: las variantes IQ4_NL, IQ4_XS e IQ3_M sirven como banco de pruebas para comparar calidad frente a las k-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que ggufvault publica en un repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones en MMLU, HumanEval, GSM8K ni otros conjuntos, ni siquiera comparando las distintas cuantizaciones (IQ4_NL frente a IQ4_XS frente a IQ3_M).

## Requisitos de hardware

- VRAM estimada: ~3,7 GB para pesos en FP16 (~7 GB con overhead de contexto a 128K), ~2,5-3,1 GB para IQ4_NL/IQ4_XS y ~1,8-2,3 GB para IQ3_M (estimación a partir de los 3,40B parámetros y la profundidad de bit de cada formato; la model card no publica cifras de memoria exactas).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060/4060, RTX 4070/4090, A10, L4 y A100/H100 pueden ejecutarlo con holgura y, en las de mayor memoria, con contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RX 6600, etc.) con las variantes IQ4 e IQ3; también en Apple Silicon (M1/M2/M3 con 8 GB unificados) mediante llama.cpp Metal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; los ficheros son compatibles con --jinja para la plantilla embebida.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion GGUF | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.0-micro-i1-GGUF (este) | 3,40B | 131.072 | Apache-2.0 | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, sota_protect) | Cuantización no lineal con protección de tensores críticos; plantilla Jinja2 embebida |
| ggufvault/granite-4.0-micro-GGUF (hermano) | 3,40B | 131.072 | Apache-2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | K-quants estándar del mismo base; mayor tamaño a igual profundidad |
| ibm-granite/granite-4.0-micro (base oficial) | 3,40B | 131.072 | Apache-2.0 | No aplica (safetensors) | Modelo original de IBM; requiere transformers y GPU o CPU potente |
| Otros modelos de 3B-4B con GGUF en Hub | no disponible | no disponible | no disponible | Q4_K_M y similares | La model card no referencia comparativas; no se dispone de datos fiables para otras filas |

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; no hay información sobre evaluación de sesgos ni de seguridad.
- No se han publicado métricas de alucinación ni benchmarks, por lo que el comportamiento en tareas factuales es desconocido.
- La lista de idiomas soportados no está publicada; la plantilla de chat está en inglés y los mensajes sistema y de herramientas están también en inglés.
- Las cuantizaciones IQ3_M de un modelo de 3,4B pueden degradar notablemente la calidad frente a IQ4 o al base en FP16; la model card no reporta la pérdida de calidad por variante.
- El modelo está distribuido bajo Apache-2.0, lo que permite uso comercial sin restricciones adicionales, si bien conviene verificar los términos del modelo base de IBM.
- Los ficheros GGUF incluyen la plantilla Jinja2 embebida; el uso con --jinja es necesario para reproducir el formato de llamadas a herramientas y documentos. Sin --jinja, la inferencia no respetará correctamente las etiquetas tools y documents.
- La ventana de 131.072 tokens está declarada, pero el rendimiento real en contextos largos no está documentado y puede degradarse con este tamaño de modelo.
- La cuantización IQ* es sensible al calibrado; el corpus bartowski_v6 es una mezcla, no el dataset original de entrenamiento, lo que puede introducir sesgos en las distribuciones de pesos.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Repositorio de k-quants estándar: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración bartowski_v6: no disponible como URL directa en la model card
- Datasets referenciados: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (identificadores de Hugging Face, sin URL ampliada en la model card)
