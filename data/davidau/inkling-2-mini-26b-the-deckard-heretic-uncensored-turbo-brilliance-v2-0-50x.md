# DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini publicado por DavidAU, un creador independiente de modelos en Hugging Face. El modelo base es un Mixture of Experts (MoE) disperso de 26.388.641.280 parámetros (26B), con 128 expertos y 8 activados por token, construido sobre una arquitectura de transformer con bucle (looping transformer) de tres pasadas: 16 capas internas procesadas tres veces y capas externas procesadas una sola vez. Según el autor, esta configuración equivale funcionalmente a un modelo de unos 5.4B de parámetros activos, lo que reduce los requisitos de VRAM y acelera el entrenamiento.

El ajuste aplica cuatro finetunes sucesivos sobre los datasets internos "DECKARD" usando Unsloth, partiendo de una versión "Unbound" (sin censura) del modelo. El resultado es una variante "heretic/abliterated" que elimina los mecanismos de rechazo del modelo original y añade un sistema propietario llamado "Turbo Brilliance" que el autor describe como un conjunto de 27 modos de razonamiento, 27 modos de instrucción, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs". El modelo se distribuye con licencia Apache 2.0, soporta inglés y chino, y está orientado a generación de texto, razonamiento, código y escritura creativa sin restricciones de contenido.

Es relevante en el contexto de los modelos abiertos por su arquitectura MoE con bucle, que busca un equilibrio entre tamaño total y coste de inferencia, y por su enfoque en la eliminación de alineación de seguridad, un fenómeno creciente en la comunidad de modelos abiertos. No obstante, la información técnica verificable es escasa: los benchmarks no están publicados en la información disponible y la mayor parte de las capacidades descritas provienen de afirmaciones del autor sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con bucle (3 pasadas), 128 expertos, 8 activos por token |
| Parametros totales | 26.388.641.280 (26B) |
| Parametros activos | ~5.4B (equivalente funcional según el autor; nominal ~3B-A por configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en safetensors; GGUF (q4km mencionado por el autor, en preparación) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 52.8 GB); GGUF anunciado pero pendiente |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con bucle: 16 capas internas se procesan tres veces y las capas externas una sola vez, combinada con un MoE disperso de 128 expertos del que se activan 8 por token. Esta configuración, según el autor, reduce el coste computacional efectivo a unos 5.4B de parámetros activos y permite un entrenamiento rápido (25 minutos por época sobre cinco datasets DECKARD en una RTX 5090 con aproximadamente 24 GB de VRAM a 2k de contexto). El ajuste se realizó con Unsloth sobre una versión "Unbound" del modelo base, aplicando cuatro finetunes sucesivos denominados Deckard 1, Deckard 2a y 2b, y una variante de tres pasadas.

El autor menciona innovaciones como el sistema "Turbo Brilliance", que estructura la generación en modos de razonamiento e instrucción predefinidos, y "AI Constructs" que actúan como perfiles de comportamiento (Brainstorm, Universal Teacher, Agent, Coder). También se documentan experimentos con versiones de una sola pasada ("pass 1") que alcanzan 180-235 tokens por segundo en GGUF q4km sobre una RTX 5090, frente a los 80-85 T/s de la configuración estándar de tres pasadas. No se especifican el número de tokens de entrenamiento, la composición exacta de los datasets DECKARD ni si se aplicaron técnicas de RLHF o DPO. La información sobre el proceso de "abliteration" (eliminación de rechazos) no detalla la metodología concreta.

## Capacidades

- Generación de texto general, razonamiento y escritura creativa en inglés y chino.
- Razonamiento multi-paso con modo "thinking" (etiquetas think) y 9 modos de razonamiento de alta intensidad ("Xhigh") según el autor.
- Generación de código y tareas de programación, con un "Coder AI Construct" dedicado.
- Capacidades multimodales declaradas por el pipeline image-text-to-text (entrada de imagen y texto), aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: el autor incluye un "Agent AI Construct" y "AGI Constructs", pero sin especificación técnica verificable.
- Modos de instrucción y razonamiento conmutables mediante el comando "help" en el chat.
- Escritura de ficción, roleplaying y todos los géneros literarios, sin restricciones de contenido (modelo "uncensored/heretic").
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Escritura creativa y ficción sin restricciones: el modelo está ajustado para eliminar rechazos, por lo que puede generar narrativa de géneros adultos, terror o roleplaying que otros modelos alineados rechazarían; adecuado para autores que necesitan libertad creativa total.
- Generación de código en entornos controlados: el "Coder AI Construct" y los modos de instrucción permiten tareas de programación, aunque su uso en producción requiere validación humana por la falta de benchmarks publicados.
- Asistencia conversacional multi-turno: los modos de razonamiento e instrucción conmutables permiten adaptar el comportamiento del modelo a distintos perfiles de usuario dentro de una misma sesión.
- Prototipado de agentes: el "Agent AI Construct" y los "AGI Constructs" ofrecen perfiles preconfigurados para experimentar con flujos multi-paso, siempre con supervisión.
- Investigación sobre alineación y seguridad: como modelo "abliterated", sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con sus versiones alineadas.
- Fine-tuning rápido sobre hardware de consumo: su arquitectura MoE con bucle permite entrenar épocas en menos de 30 minutos en una RTX 5090, lo que lo hace útil para experimentación académica con recursos limitados.
- Generación de texto bilingüe inglés-chino para documentación técnica o contenido localizado, dentro de las capacidades declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona pruebas internas ("Turbo Brilliance testing") y cifras de throughput (80-85 T/s en configuración estándar, 180-235 T/s en variantes de una pasada, GGUF q4km sobre RTX 5090), pero no ofrece resultados de MMLU, HumanEval, GSM8K ni métricas comparables. Los benchmarks del modelo base podrían consultarse en el repositorio thinkingmachines/Inkling-2-Mini, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para inferencia a 2k de contexto en la configuración de referencia del autor (probablemente en bfloat16 o cuantización alta).
- GPU recomendadas: RTX 5090 (usada por el autor para entrenamiento e inferencia), A100 y H100 para despliegues en bfloat16 completo; GPUs con 24 GB o más para cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 5090) usando cuantización GGUF q4km; el repo safetensors de 52.8 GB requiere más VRAM en precisión completa.
- Opciones de despliegue: llama.cpp (mencionado explícitamente para GGUF), Ollama y vLLM previsiblemente compatibles, aunque no se confirman en la información disponible.
- Latencia y throughput: 80-85 T/s en GGUF q4km sobre RTX 5090 en configuración de tres pasadas; 180-235 T/s en variantes de una sola pasada según el autor. No hay datos de latencia para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-26B-DECKARD-Heretic (este) | 26B totales, ~5.4B activos | no disponible | Apache 2.0 | safetensors; GGUF pendiente |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales, ~5.4B activos | no disponible | no disponible | Hugging Face |
| thinkingmachines/TML-d24-varloop-research | no disponible | no disponible | no disponible | Hugging Face (investigación) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Modelo "uncensored/heretic/abliterated": se han eliminado deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sexualmente explícito sin filtros. No apto para aplicaciones orientadas al público general sin moderación externa.
- Riesgo elevado de alucinación: no hay benchmarks publicados que validen la fiabilidad factual; los ajustes agresivos y la eliminación de alineación pueden incrementar la generación de información falsa.
- Sesgos conocidos: no documentados en la información disponible; la falta de evaluación independiente impide conocer los sesgos de género, raza o idioma.
- Limitaciones de idioma: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no especificada: no se puede confirmar la ventana real de contexto, lo que limita su uso en tareas de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets DECKARD podrían tener condiciones adicionales no detalladas; verificar antes de producción.
- Caveat de producción: los "AI Constructs" y "Turbo Brilliance" son sistemas propietarios del autor sin documentación técnica pública; su comportamiento no es reproducible ni auditable.
- Disponibilidad limitada: el GGUF está anunciado pero pendiente de publicación; solo hay safetensors en el repo, lo que dificulta el despliegue en hardware de consumo.
- Trazabilidad dudosa: el modelo tiene 15 descargas y 40 likes, con afirmaciones de rendimiento no verificadas por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión de investigación con bucle variable: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Documentación de Turbo Brilliance (modelo relacionado): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- GGUF de una pasada (Warp Speed): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Perfil del autor: https://huggingface.co/DavidAU
