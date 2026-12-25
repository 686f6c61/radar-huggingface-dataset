# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF es la cuantización en formato GGUF (K-quants estáticos) del modelo de mismo nombre publicado por DavidAU, realizada por el usuario ggufvault. Se trata de un modelo de 23.570 millones de parámetros basado en la arquitectura `MistralForCausalLM` (clase de transformador decoder-only de Mistral), afinado sobre la línea Dolphin-Mistral-24B-Venice-Edition y destilado con datos de razonamiento de GLM 4.7 Flash (el autor referencia el dataset TeichAI/glm-4.7-2000x). No es un MoE: es un modelo denso, con ventana de contexto máxima de 32.768 tokens.

El modelo está pensado para ejecución local y offline en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de plantilla de chat Mistral y etiquetas think para modos de razonamiento. Combina tres rasgos atípicos: un ajuste "sin censura" (uncensored) que responde a instrucciones sin filtros de contenido, un entrenamiento orientado a razonamiento profundo y escritura creativa, y un perfil multilingüe limitado a inglés y chino.

Su relevancia ahora radica en la popularización de modelos de razonamiento destilados de tamaño medio (24B) distribuidos ya cuantizados para consumidores con GPU de 24 GB, de modo que un desarrollador puede ejecutar en su equipo un razonamiento en cadena con contexto de 32K sin depender de API. El repositorio ocupa 19,7 GB y ofrece principalmente Q6_K (19,67 GB), con la recomendación del cuantizador de usar Q6_K como equilibrio entre precisión, velocidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only denso) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | K-quants estáticos: Q8_0, Q6_K, Q5_K_M, Q4_K_M (iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte `i1-GGUF`) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | GGUF (llama.cpp), también compatible con transformers |
| Tamaño del repositorio | 19,7 GB |
| Plantilla de chat | Mistral (1.174 caracteres, con `--jinja`) |
| Tokens de parada / EOS | `[/INST]`, `</s>` |
| Temperatura por defecto | 0.15 (según `generation_config.json`) |
| Cuantizador | ggufvault |

## Arquitectura y entrenamiento

Arquitectura de transformador denso de tipo `MistralForCausalLM` con 23,57B de parámetros. El modelo base es `DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored`, que a su vez desciende de `dphn/Dolphin-Mistral-24B-Venice-Edition`. La destilación se apoya en datos del dataset `TeichAI/glm-4.7-2000x`, asociados a GLM 4.7 Flash, e incluye un modo de razonamiento identificado en la model card como "thinking" (etiquetas think). El repositorio GGUF conserva la plantilla Jinja2 de chat de Mistral, que por defecto inyecta un mensaje de sistema que describe al modelo como "Dolphin Mistral 24B Venice Edition", un modelo sin censura.

No se publican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset de ajuste fino (SFT/DPO/RL) ni detalles como la profundidad de capas, el número de cabezas de atención ni si se utilizó decodificación especulativa o atención lineal. El proceso de cuantización utiliza K-quants estáticos de llama.cpp con un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. También está disponible una variante con iMatrix ponderado (`i1-GGUF`) para cuantizaciones IQ.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento en cadena (etiquetas think) para tareas de razonamiento profundo.
- Generación de código y resolución de problemas matemáticos (el corpus de calibración incluye GSM8K y Python).
- Soporte de conversación multi-turno dentro de la ventana de 32.768 tokens.
- Escritura creativa y de ficción, con un ajuste orientado a tono narrativo y producción de texto largo.
- Alineación "sin censura": responde a instrucciones sin aplicar filtros de contenido por ética, legalidad o seguridad, según su propia plantilla.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Punto de acceso compatible con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio ni tool calling formal; la plantilla Jinja2 solo admite los roles `user`, `system` y `assistant`, lo que sugiere ausencia de soporte nativo de roles de herramienta.

## Casos de uso

- Escritura creativa y de ficción: el ajuste está orientado a narrativa y tono literario, con contexto de 32K que permite mantener continuidad de personajes y tramas en capítulos extensos.
- Generación local de código en entornos sin conexión: el modelo se ejecuta en llama.cpp con el corpus de calibración que incluye instrucciones de código Python; adecuado para autocompletado y generación de scripts en estaciones de trabajo aisladas.
- Investigación sobre alineación y censura: al ser un modelo deliberadamente "uncensored", sirve para estudiar cómo se comportan los modelos sin filtros de seguridad y comparar respuestas frente a versiones alineadas.
- Prototipado de razonamiento en cadena en local: el modo thinking permite obtener cadenas de razonamiento auditables en dominios como matemáticas o lógica, sin exponer datos a APIs externas.
- Evaluación de cuantizaciones: el repositorio ofrece Q6_K recomendado y variantes Q8_0/Q5_K_M/Q4_K_M, lo que permite medir el impacto de la compresión en la calidad de generación sobre un mismo modelo.
- Localización EN/ZH: la cobertura de inglés y chino permite tareas de generación o reformulación bilingüe en productos para mercados asiáticos o de angloparlantes.
- Asistente personal o chat interactivo en escritorio: integrable en LM Studio o Open WebUI como servicio local con plantilla Mistral, útil para usuarios que priorizan que las conversaciones no salgan del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio solo indica que la calibración utilizó el corpus `bartowski_v6` y que la cuantización recomendada es Q6_K, sin cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto KV):
  - Q8_0: aproximadamente 25-26 GB.
  - Q6_K: aproximadamente 19,7 GB (tamaño de fichero declarado); mínimo indicado en la tabla del repositorio: no disponible de forma explícita, pero el archivo ocupa 19,67 GB.
  - Q5_K_M: aproximadamente 16-17 GB.
  - Q4_K_M: aproximadamente 14-15 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para servicio concurrente; RTX 4090 (24 GB) y RTX A6000 (48 GB) en un solo nodo. En consumer GPU de 24 GB cabe Q6_K ajustado (con contexto reducido), y Q5_K_M o Q4_K_M con más margen para la caché KV.
- En consumer GPU de 16 GB (RTX 4080, 4070 Ti Super) solo caben Q4_K_M con contexto moderado; en 12 GB o menos hay que reducir cuantización por debajo de Q4 o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (nativo), Ollama, LM Studio, Jan, Open WebUI y servidor compatible con OpenAI de llama.cpp; también es posible cargar el modelo base en transformers para GPU (formato safetensors, no GGUF).
- Latencia y throughput: el cuantizador no publica cifras de tokens/s en la información disponible; en una RTX 4090 con Q6_K a 32K de contexto es esperable una velocidad moderada por tamaño y ventana, pero no hay datos concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (este, GGUF Q6_K) | 23,57B | 32.768 | Apache 2.0 | en, zh | GGUF (llama.cpp, Ollama, LM Studio) | Pensado para local, uncensored, razonamiento con etiquetas think |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (base) | 23,57B | 32.768 | Apache 2.0 | en, zh | Safetensors (transformers) | Mismo modelo sin cuantizar; referencia para el GGUF |
| dphn/Dolphin-Mistral-24B-Venice-Edition (línea upstream) | 24B (aprox.) | no disponible | Apache 2.0 | no disponible | Safetensors | Upstream de la línea Dolphin Mistral Venice |
| Repositorio hermano ggufvault/…-i1-GGUF | 23,57B | 32.768 | Apache 2.0 | en, zh | GGUF con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Variante de cuantización ponderada del mismo modelo |
| Modelos de 24B con razonamiento: comparativa frente a alternativas como Qwen 2.5-32B o Mistral Small 24B | no disponible | no disponible | varias | varias | varias | No hay datos de benchmarks en la información para comparar rendimiento de forma honesta |

No se dispone de datos de benchmarks comparativos de este modelo con alternativas de la misma categoría, por lo que la comparación en rendimiento se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos y contenido: el ajuste "uncensored" está diseñado expresamente para responder cualquier instrucción sin filtros de seguridad; puede generar contenido ilegal, dañino, sesgado o, no apto para producción de cara al público. Su uso debe limitarse a entornos controlados.
- Alucinaciones: al no haber datos de benchmarks publicados, no se puede verificar su fidelidad factual; modelos de razonamiento en cadena sin evaluar pueden producir razonamientos con apariencia verosímil pero incorrectos.
- Idiomas: solo inglés y chino; el castellano no está soportado como idioma declarado, por lo que su rendimiento en español es una incógnita.
- Ventana de contexto: 32.768 tokens. No soporta contextos mayores sin extensión externa y cuantitativamente no se ha probado la degradación en el límite.
- Licencia: Apache 2.0 permite uso comercial, pero la propia descripción del modelo y su comportamiento sin censura pueden chocar con políticas de uso de productos y plataformas; es responsabilidad del operador evaluar el riesgo legal y de reputación.
- Tool calling: la plantilla de chat solo admite roles `user`, `system` y `assistant`; no hay role de herramienta, por lo que integraciones de function calling requieren envoltorios adicionales.
- Cuantización: las cifras de memoria en la tabla del repositorio no están detalladas para todas las cuantizaciones; usar margen amplio en 24 GB si se despliega Q6_K con contexto largo, por la caché KV.
- Estado del modelo: creado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026; 470 descargas y 0 likes en el momento de la consulta; ecosistema reducido y sin validación comunitaria extensa.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Repositorio con cuantizaciones IQ ponderadas: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Línea upstream (Dolphin-Mistral-24B-Venice-Edition): https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q6_K: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF/resolve/main/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-Q6_K.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Dataset de calibración: https://huggingface.co/datasets/teknium/OpenHermes-2.5 ; https://huggingface.co/datasets/openai/gsm8k ; https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
