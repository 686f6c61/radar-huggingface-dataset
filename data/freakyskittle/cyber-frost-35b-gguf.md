# freakyskittle/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la versión cuantizada en formato GGUF del modelo Blackfrost-AI/Cyber-Frost-35B, un ajuste fino (DWM + LoRA) del modelo base Qwen/Qwen4-35B-A3B. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, e incorpora innovaciones arquitectónicas como hyper-connections, atención dispersa QSA, una tabla PLE de n-gramas y una cabeza MTP (multi-token prediction), además de torre de visión. Está orientado a tareas de ciberseguridad y se distribuye con la etiqueta "derisked".

Este repositorio, publicado por el usuario freakyskittle, contiene únicamente los pesos convertidos a GGUF para su uso con llama.cpp, no el modelo original. La arquitectura declarada en GGUF es `qwen4exp`, idéntica a la del release base de unsloth, por lo que cualquier build de llama.cpp compatible con Qwen4-35B-A3B puede cargar estos ficheros. El pipeline declarado es image-text-to-text, coherente con la inclusión de un fichero de proyección multimodal (mmproj) separado.

La relevancia de esta ficha es doble: por un lado, documenta un modelo especializado en ciberseguridad con capacidades multimodales; por otro, advierte de una discrepancia importante entre el nombre del modelo ("35B") y el recuento real de parámetros en safetensors del repositorio (446.571.248, es decir, unos 0,45B), lo que sugiere que el repositorio contiene solo un subconjunto de los pesos o un componente parcial. El tamaño total del repo es de 0,9 GB, muy inferior a los 60 GB que ocupa el cuantizado Q8_0 mencionado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp en GGUF), con hyper-connections, atención dispersa QSA, tabla PLE de n-gramas, cabeza MTP y torre de visión |
| Parametros totales | 35B (según model card); 446.571.248 en safetensors del repo (dato real) |
| Parametros activos | ~3B (MoE, según model card) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de uso (`-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (split), Q4_K_M (mencionado en ejemplo), Q5_1 e IQ4_NL para la tabla PLE; tabla PLE no admite K-quants |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj F16 separado para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y unos 3B activos por token. Incorpora varias innovaciones técnicas: hyper-connections (conexiones residuales alternativas), atención dispersa QSA (sparse attention), una tabla PLE (per-layer token embedding) de n-gramas de aproximadamente 20,5B parámetros con filas de 128 dimensiones, una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión que habilita el pipeline image-text-to-text. El ajuste fino Cyber-Frost-35B se realizó mediante DWM + LoRA sobre Qwen/Qwen4-35B-A3B, según la model card.

Los detalles de entrenamiento del ajuste fino (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card indica que la tabla PLE, la cabeza MTP y la torre de visión son byte-idénticas al modelo upstream Qwen4-35B-A3B, lo que sugiere que el ajuste fino afectó principalmente a las capas del transformer y no a esos componentes. Los cuantizados IQ utilizan la imatrix de unsloth calculada sobre el modelo base Qwen4-35B-A3B, no sobre este finetune, lo que puede afectar ligeramente a la calidad de esos cuantizados.

## Capacidades

- Generación de texto y razonamiento, con modo de esfuerzo de razonamiento configurable mediante `chat_template_kwargs` (`reasoning_effort`: off/low/medium/high/xhigh).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante el fichero mmproj separado.
- Generación de código: el smoke test del autor verifica la generación de un script Python funcional (`is_prime`).
- Soporte de decodificación especulativa mediante la cabeza MTP incluida en el fichero principal (`blk.40.nextn.*`), aunque los builds sin soporte qwen4exp MTP la ignoran.
- Plantilla de chat Jinja compatible con Qwen (tokenizer `qwen35`, mismo vocabulario BPE que Qwen3.5).
- Especialización declarada en ciberseguridad (tag `cybersecurity`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de código y detección de vulnerabilidades: el modelo está especializado en ciberseguridad y puede revisar fragmentos de código en busca de patrones inseguros, apoyándose en su ventana de contexto de hasta 32.768 tokens para analizar ficheros completos o parches.
- Asistencia en tareas de seguridad ofensiva/defensiva controlada: generación de scripts de auditoría, explicación de técnicas de ataque y contramedidas, adecuado por su ajuste específico en el dominio.
- Procesamiento de documentación técnica multimodal: gracias a la torre de visión y al pipeline image-text-to-text, puede interpretar capturas de pantalla, diagramas de red o resultados de herramientas de seguridad junto con texto.
- Generación de código en pipelines de desarrollo: el smoke test confirma la generación de código Python funcional; puede integrarse en flujos de revisión automatizada con llama-server.
- Razonamiento multi-paso con esfuerzo configurable: el parámetro `reasoning_effort` permite ajustar el coste computacional según la complejidad de la tarea, útil en agentes que alternan consultas rápidas y análisis profundos.
- Despliegue en hardware de consumo: los cuantizados Q4_K_M y Q5_1 permiten ejecutar el modelo en GPUs de consumo manteniendo la tabla PLE en CPU, lo que facilita prototipado local sin infraestructura de datacenter.
- Investigación en eficiencia MoE: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas con hyper-connections, atención dispersa y tablas PLE en entornos llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los números de benchmark de la tarjeta del modelo fuente corresponden a los pesos BF16 en vLLM y no son transferibles a estos cuantizados. El único dato de validación es un smoke test cualitativo (generación de un script `is_prime` correcto a temperatura 0 en llama-server con Vulkan sobre Radeon 680M), que no constituye una medida de rendimiento.

## Requisitos de hardware

- VRAM estimada: el cuantizado Q8_0 ocupa 60,0 GB en ficheros divididos; el Q4_K_M mencionado en el ejemplo de uso sería sustancialmente menor, aunque su tamaño exacto no está disponible.
- El fichero mmproj F16 para visión ocupa 0,9 GB adicionales.
- GPU recomendadas: para Q8_0 se requiere al menos una GPU con 60+ GB (A100 80GB, H100 80GB) o reparto entre varias. Para cuantizados menores (Q4_K_M, Q5_1) podría caber en GPUs de consumo de gama alta, aunque no se especifica.
- El autor verificó el funcionamiento en una Radeon 680M (GPU integrada) con Vulkan, manteniendo `per_layer_token_embd` y `exps` en CPU (`-ot "per_layer_token_embd=CPU,exps=CPU"`), lo que demuestra viabilidad en hardware modesto a costa de latencia.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de Vulkan y presumiblemente CUDA/ROCm. No se mencionan vLLM, TGI ni Ollama para estos ficheros GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-GGUF | 35B totales / ~3B activos (MoE) | 32.768 (ejemplo) | Apache-2.0 | GGUF | Finetune de ciberseguridad con visión y MTP |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (MoE) | No disponible | No disponible | safetensors | Modelo base upstream |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos (MoE) | No disponible | No disponible | GGUF | Cuantizados del base, misma arquitectura `qwen4exp` |

## Limitaciones y advertencias

- Discrepancia crítica de parámetros: el recuento real en safetensors del repositorio es de 446.571.248 parámetros (0,45B), frente a los 35B declarados. El tamaño del repo (0,9 GB) es incompatible con un modelo de 35B en cualquier cuantización, salvo que el repositorio contenga solo un subconjunto de pesos o un componente parcial. Verificar la integridad de los ficheros antes de usarlos en producción.
- El cuantizado Q8_0 ocupa 60 GB y se distribuye en ficheros divididos; el ejemplo de uso menciona un Q4_K_M cuyo fichero no aparece listado en la tabla de ficheros de la model card, lo que genera ambigüedad sobre qué ficheros están realmente disponibles.
- Los cuantizados IQ usan la imatrix del modelo base, no de este finetune, por lo que su calidad puede diferir de la esperada para un modelo especializado.
- El smoke test solo valida la generación de un script trivial; no hay evidencia de rendimiento en tareas de ciberseguridad ni de calidad del ajuste fino.
- La torre de visión (mmproj) no fue probada según la model card ("not tested (vision)").
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el tokenizer `qwen35` sugiere herencia del vocabulario de Qwen3.5, pero no se confirma cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero al ser un finetune de un modelo base cuyos términos no se detallan, conviene verificar la licencia del upstream Qwen4-35B-A3B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Requiere builds de llama.cpp con soporte `qwen4exp` y, para decodificación especulativa, soporte MTP; builds sin él ignoran la cabeza MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freakyskittle/Cyber-Frost-35B-GGUF
- Modelo base (finetune): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Plantilla de chat compatible: `Qwen4-35B-A3B/tokenizer-compat` (referenciada en la model card)
