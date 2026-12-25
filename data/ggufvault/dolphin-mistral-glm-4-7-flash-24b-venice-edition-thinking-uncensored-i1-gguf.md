# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo base DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored, publicada por el usuario ggufvault el 22 de diciembre de 2026. Se trata de la variante i1-GGUF, es decir, cuantización con matriz de importancia (imatrix) generada con llama.cpp, pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente combina la arquitectura MistralForCausalLM (clase de 23,57 mil millones de parámetros) con una destilación del modelo GLM 4.7 Flash de tipo "thinking", afinada sobre el dataset TeichAI/glm-4.7-2000x y sin censura de contenido. Su linaje parte de dphn/Dolphin-Mistral-24B-Venice-Edition. La ventana de contexto máxima es de 32.768 tokens y la plantilla de chat es la estándar de Mistral con etiquetas de sistema específicas.

Es relevante para desarrolladores que quieren un modelo de razonamiento y escritura creativa de 24B ejecutable en hardware consumer, con cuantizaciones de aproximadamente 13,28 GB para la variante IQ4_XS recomendada. La licencia declarada es Apache 2.0. Los idiomas documentados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only, según el autor) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | No disponible (no es MoE según los metadatos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ4_XS recomendada; Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en pesos originales está en formato transformers y safetensors |
| Tamano del repo | 13,3 GB |
| Tamano del fichero IQ4_XS | 13,28 GB |
| Metodo de cuantizacion | Importance Matrix (imatrix), tensor-locked kaggle_27b_q8, corpus bartowski_v6 |
| Plantilla de chat | Mistral (Jinja2, compatible con --jinja); stop tokens [/INST] y </s> |
| Temperatura por defecto | 0,15 (según generation_config.json del modelo base) |

## Arquitectura y entrenamiento

No se proporcionan detalles internos de la arquitectura en la información disponible más allá de la clase `MistralForCausalLM` (transformer decoder-only de 23,57B parámetros) y la longitud de contexto de 32K. El modelo es una destilación de GLM 4.7 Flash combinada con una afinación sobre el dataset TeichAI/glm-4.7-2000x, con rasgos "thinking" (etiquetas think) y un afinado de tipo uncensored, según las etiquetas y la descripción del autor. No se documentan el número de tokens de entrenamiento, la composición completa del dataset, ni si se aplicó RLHF o DPO.

La cuantización i1-GGUF se realizó mediante matrix de importancia (imatrix) con llama.cpp. El corpus de calibración es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo es preservar precisión en instrucciones, tool calling, razonamiento matemático (CoT) y código. El archivo imatrix.dat está incluido en el repositorio.

## Capacidades

- Generación de texto conversacional con soporte multi-turno vía plantilla Mistral.
- Razonamiento profundo y modo de pensar con etiquetas think, según las etiquetas y el nombre del modelo.
- Escritura creativa narrativa, ficción y creative writing, según las etiquetas del autor.
- Capacidad "uncensored": el sistema por defecto declara que se siguen instrucciones sin restricciones de contenido; conviene considerar esto como un caveat más que como una capacidad técnica verificada.
- Idiomas inglés y chino documentados.
- Disponible para runtime llama.cpp/Ollama/LM Studio/Jan/Open WebUI; el tool calling no aparece documentado explícitamente en la ficha.
- Se etiqueta "endpoints_compatible" y "conversational".

## Casos de uso

- Asistentes locales conversacionales: la ventana de 32.768 tokens y el formato Mistral permiten diálogos multiturno en máquinas consumer con 16 GB de VRAM, empleando IQ4_XS.
- Escritura creativa y ficción: la afinación Dolphin, etiquetada como creative/fiction y no censurada, está orientada a generar relatos con pocas restricciones temáticas; útil en herramientas de generación narrativa.
- Experimentación en razonamiento con modo "thinking": las etiquetas think permiten usar el modelo en pipelines de cadena de razonamiento sin necesidad de API externa.
- Evaluación de modelos cuantizados: con imatrix.dat y un corpus de calibración documentado (bartowski_v6), el repositorio sirve para comparar pérdida de precisión entre cuantizaciones IQ4_XS frente a K-quants en tareas de código y matemáticas.
- Despliegue en Ollama/LM Studio para prototipado: al ofrecer GGUF directo con plantilla Jinja2 embebida, permite lanzar chats locales sin servidores GPU dedicados.
- Investigación sobre seguridad y preferencias: dado que el modelo es uncensored por diseño, puede usarse en estudios controlados sobre comportamiento de modelos sin filtros editoriales, siempre en entornos en sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para IQ4_XS (13,28 GB de fichero): aproximadamente 14-16 GB entre VRAM y RAM para cargar el modelo completo; el autor indica "Min RAM / VRAM" en la tabla de ficheros, pero los valores exactos no están disponibles en la información proporcionada.
- GPU recomendadas: no disponibles en la ficha del autor. Por tamaño, un modelo de ~23,57B en 4 bit suele encajar en GPUs con 16-24 GB (RTX 4090, RTX 3090, RTX A5000, A6000); en A100 40GB/H100 cabe con holgura usando el quant de mayor precisión disponible (Q8_0 en el repo hermano).
- GPU consumer: sí, cabe en RTX 4090, RTX 3090, RTX 4080 con IQ4_XS; en GPUs de 24 GB se puede subir a Q5_K_M o Q6_K del repositorio K-quants.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatible según la etiqueta "endpoints_compatible".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF (este) | 23,57B | 32K | GGUF i1 (IQ4_XS) | Apache-2.0 | Hugging Face |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (base) | 23,57B | 32K | Transformers (pesos completos) | Apache-2.0 | Hugging Face |
| ggufvault/...-GGUF (K-quants Q4_K_M, Q5_K_M, Q6_K, Q8_0) | 23,57B | 32K | GGUF K-quants | Apache-2.0 | Hugging Face |
| dphn/Dolphin-Mistral-24B-Venice-Edition | 24B (aprox.) | No disponible en la información | Transformers | No disponible | Hugging Face |

Rendimiento comparativo en benchmarks: no disponible.

## Limitaciones y advertencias

- Alucinación de contenido: es un modelo 24B destilado, no se han publicado métricas de fidelidad en benchmarks; asumir limitaciones típicas de modelos de este tamaño.
- Sesgos y contenido no filtrado: el sistema por defecto declara no aplicar restricciones éticas, legales ni morales, lo que supone un riesgo en producción y puede violar las políticas de uso de plataformas o clientes finales.
- Licencia Apache-2.0: permite uso comercial, pero el modelo incorpora componentes procedentes de destilaciones de GLM 4.7 y Dolphin Mistral cuyas condiciones reales de redistribución no se detallan; conviene verificar condiciones de los modelos base antes de un despliegue comercial.
- Idiomas: solo inglés y chino soportados oficialmente; rendimiento en castellano no está documentado y es probable que sea inferior.
- Contexto: 32.768 tokens, pero el formato Mistral y las etiquetas de sistema personalizadas pueden presentar problemas de adherencia en prompts complejos o en tool calling no documentado.
- Solo se documenta cuantización IQ4_XS en este repositorio; la calidad frente a pesos completos no está evaluada en la información disponible.
- Repositorio de terceros: ggufvault no es el autor del modelo base; los resultados y soporte dependen del repositorio de DavidAU.
- Fechas: el repositorio se creó el 22 de diciembre de 2026 y se actualizó el 24 de diciembre de 2026, por lo que puede tratarse de un artefacto reciente sin validación amplia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Linaje Dolphin Mistral 24B Venice Edition: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo de calibración imatrix.dat: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/resolve/main/imatrix.dat
- Fichero IQ4_XS recomendado: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/resolve/main/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored.i1-IQ4_XS.gguf
