# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Mistral-7B-Instruct-v0.2, publicado por ggufvault (i1-GGUF, perfil de cuantización con calibración iMatrix). No se trata de un modelo nuevo: es una redistribución en formato GGUF del modelo instructivo de 7.240 millones de parámetros de Mistral AI, pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha está en que concentra dos perfiles de cuantización no lineal, IQ4_NL e IQ4_XS, con protección de tensores de salida y embeddings en Q8_0. Es una alternativa a las cuantizaciones K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M), publicadas por el mismo autor en un repositorio separado, y va dirigida a equipos que necesitan reducir el peso en disco y la VRAM manteniendo la calidad en tareas de chat, código y razonamiento.

El modelo base conserva la ventana de contexto de 32.768 tokens de Mistral-7B-Instruct-v0.2 y la licencia Apache 2.0 del proyecto original. El repositorio ocupa 8,3 GB, frente a los 7.241.732.096 parámetros del checkpoint completo, lo que refleja la propia naturaleza cuantizada de los ficheros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (MistralForCausalLM) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (con tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado en llama.cpp); la librería declarada en el Hub es transformers |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer denso de tipo causal con 7.240 millones de parámetros, identificado en los metadatos como MistralForCausalLM y asociado a mistral-common. El repositorio no altera pesos por resto, sino que aplica cuantización no lineal de la familia IQ (perfil i1-GGUF), con protección de los tensores de salida y de embeddings en Q8_0 y un perfil marcado como sota_protect con corpus de referencia bartowski_v6. No se especifican detalles de capas, cabezas de atención ni dimensiones en la información disponible.

La calibración de las cuantizaciones procede de un corpus híbrido denominado GGUFVault v6, compuesto por el fichero de calibración de bartowski (calibration_datav5.txt), OpenHermes 2.5 de teknium, GSM8K de OpenAI y python_code_instructions_18k_alpaca de iamtarun. La mezcla pretende cubrir chat multi-turno, llamada de funciones, razonamiento matemático con cadena de pensamiento (etiquetas think) y fragmentos de código. La calibración se ejecutó con 40 fragmentos de 512 tokens, es decir, unos 20.480 tokens de calibración. No se indica que el repositorio incluya entrenamiento adicional, RLHF o DPO propios; los datos de entrenamiento originales de Mistral-7B-Instruct-v0.2 no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional en formato de chat, con plantilla Mistral embebida en los metadatos GGUF (tokenizer.chat_template) y compatibilidad con --jinja.
- Llamada de funciones y herramientas (tool calling), con formato específico de marcadores de herramientas en el prompt y cierre de turno basado en [INST].
- Razonamiento de cadenas de pensamiento en el estilo del modelo base, impulsado por la calibración sobre datos de tipo CoT (se mencionan etiquetas think en la información de calibración).
- Generación de código y matemáticas, reforzada en la calibración por GSM8K y el conjunto Python de instrucciones.
- Ejecución como servicio de pipeline text-generation mediante endpoints compatibles.
- Compatibilidad con los runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multimodal: no disponible. Capacidad de audio: no disponible. Capacidades multilingües específicas: no disponible, pues el campo de idiomas no está informado.

## Casos de uso

- Asistente local de chat para desarrollo: con 32.768 tokens de contexto, el modelo puede mantener conversaciones largas sobre un repositorio y conservar el hilo de varias sesiones de depuración sin truncamiento.
- Generación y revisión de código en el puesto de trabajo: los ficheros GGUF se ejecutan en llama.cpp u Ollama sin GPU de datacenter, lo que permite usar el modelo como autocompletado o revisión de diffs en máquinas de desarrollo.
- Agentes con llamada de herramientas: la plantilla incluye marcadores de herramientas y el modelo puede invocar funciones encadenadas, útil en prototipos de automatización local donde no se quiere enviar datos a una API.
- Tutoría de matemáticas y razonamiento paso a paso: la calibración con GSM8K busca mantener la capacidad de cadena de pensamiento, adecuada para explicaciones secuenciales en entornos educativos.
- Atención al cliente en versión reducida: modelo con licencia Apache 2.0, ejecutable en una sola GPU de gama media, apto para despliegues piloto de chat multirritmo con contexto medio.
- Entorno de pruebas de cuantizaciones: el repositorio sirve para comparar IQ4_NL e IQ4_XS frente a los K-quants estándar del mismo autor en pipelines de evaluación reproducibles con el corpus bartowski_v6.
- Despliegue en contenedores con Open WebUI: el par de cuantizaciones compactas encaja en despliegues de un solo nodo con interfaz web, sin requerir servicios de inferencia gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona la etiqueta eval-results, pero no incluye tablas con MMLU, HumanEval, GSM8K u otras métricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del fichero IQ4_NL o IQ4_XS descargado. El repositorio completo ocupa 8,3 GB en disco y el modelo base ronda los 7.240 millones de parámetros.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: los ficheros GGUF cuantizados en el perfil indicado están orientados a ejecución local mediante llama.cpp, Ollama y LM Studio, propia de hardware de consumo, aunque no se aportan cifras de VRAM ni modelos de tarjeta verificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; el Hub declara tag endpoints_compatible. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2 GGUF (este repositorio, IQ4_NL/IQ4_XS) | no disponible en la información | no disponible en la información | no disponible | no disponible en la información | no disponible en la información |
| Mistral-7B-Instruct-v0.2-GGUF con K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | no disponible en la información | no disponible en la información | no disponible | no disponible en la información | no disponible en la información |

No se han encontrado en la información disponible datos comparables de otros modelos de la misma categoría; no se puede elaborar una comparativa con cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; cualquiera de los sesgos propios del modelo base de Mistral no está documentado en este repositorio.
- Riesgo de alucinación: propio de un modelo instructivo de 7,24B sin datos específicos de evaluación aportados; no hay resultados de benchmarks que lo acoten.
- Idioma: el campo de idiomas no está informado, por lo que no se puede garantizar un soporte multilingüe homogéneo.
- Licencia: Apache 2.0, según los metadatos y la model card; debe verificarse el cumplimiento de la licencia del modelo base antes de uso comercial en producción.
- Cuantización: la calidad final depende del perfil IQ4_NL o IQ4_XS elegido y de la calibración con 20.480 tokens; los resultados pueden variar frente a los K-quants estándar del repositorio hermano.
- Plantilla de chat: es obligatorio respetar el formato de mensajes de Mistral; una conversación mal formada no está soportada por la plantilla.
- Alcance: no se documentan capacidades multimodales ni de audio.
- Aviso de mantenimiento: repositorio con 1.027 descargas y 0 me gusta, actualizado en diciembre de 2026; el modelo base no es una versión reciente y su comunidad puede haber disminuido.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Repositorio con K-quants estándar: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
