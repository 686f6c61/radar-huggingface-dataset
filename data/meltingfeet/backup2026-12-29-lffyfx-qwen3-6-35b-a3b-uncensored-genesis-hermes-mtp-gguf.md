# meltingfeet/Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF

## Resumen
Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF es una cuantización GGUF publicada por el usuario meltingfeet sobre el modelo base HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, un Qwen3.6 de arquitectura Mixture-of-Experts con 35B parámetros (según el nombre) y aproximadamente 3B activos. El modelo ha sido afinado con LoRA (acción atribuida a Unsloth en los tags) y una capa adicional de ajuste "Genesis-Hermes" orientada a seguimiento de instrucciones y function calling, usando el dataset NousResearch/hermes-function-calling-v1.

Se distribuye únicamente en formato GGUF (tamaño del repositorio 59,8 GB), con acceso restringido que exige aceptar condiciones en Hugging Face. Soporta entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text), está etiquetado como "uncensored" (con los riesgos de seguridad que ello implica) y declara capacidades multilingües con inglés y chino como idiomas principales.

Su relevancia práctica reside en ofrecer una vía de ejecución local (llama.cpp/Ollama) de una mezcla MoE de tamaño medio con function calling y visión, con licencia Apache 2.0. No obstante, no hay información publicada sobre datos de entrenamiento, contexto real, benchmarks ni parámetros verificados: la única base disponible es la info de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Mixture-of-Experts (inferido de la etiqueta `moe`; familia Qwen3.6) |
| Parametros totales | 35B (según el nombre del repositorio; no verificado) |
| Parametros activos | ~3B (según el sufijo "A3B" del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no listadas; repositorio de 59,8 GB) |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (la librería declarada es "hermes") |
| Capacidades declaradas | function calling, multimodal (image-text-to-text), LoRA, uncensored, MTP (en el nombre) |
| Modelo base | HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento
La arquitectura se corresponde con la familia Qwen3.6 en configuración MoE, con 35B parámetros totales y aproximadamente 3B activos por token (según la nomenclatura "35B-A3B"). No se dispone de detalles oficiales del model card sobre número de capas, cabezas de atención, dimensión oculta ni mecanismos de atención/soporte de contextos largos; el nombre incluye el sufijo "MTP", que en la práctica suele referirse a Multi-Token Prediction, pero no hay documentación que lo confirme en este repositorio.

El proceso de ajuste, según los tags, parte del modelo audace HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, sobre el que se aplica un ajuste LoRA (se menciona `unsloth`) orientado a function calling con el dataset NousResearch/hermes-function-calling-v1 y una capa posterior "Genesis-Hermes". No se documenta RLHF, DPO, número de tokens de entrenamiento, composición del dataset ni si el módulo de visión original se mantuvo o se reentrenó. Existe una referencia de paper (`arxiv:2605.29843`) en los tags, pero no se ha podido verificar su contenido.

## Capacidades
- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta `multilingual`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`): descripción de imágenes y respuesta a preguntas sobre imágenes.
- Function calling / tool calling, atribuido al ajuste con el dataset Hermes Function Calling v1.
- Capacidades de agente y razonamiento multi-paso: posibles gracias al soporte de tool calling, aunque no hay benchmark que lo demuestre.
- Estilo "uncensored": el modelo base elimina o reduce las restricciones de seguridad típicas, lo que afecta a su comportamiento ante peticiones sensibles.
- Ejecución local vía GGUF, compatible con llama.cpp, Ollama y otros runtimes.
- Posible optimización Multi-Token Prediction (el sufijo "MTP" del nombre), no documentada.

## Casos de uso
- **Ejecución local de un asistente multimodal**: usar un GGUF del repositorio con llama.cpp u Ollama para responder preguntas sobre capturas de pantalla o fotos sin enviar datos a la nube; adecuado por el pipeline image-text-to-text y la distribución GGUF.
- **Agente de automatización de herramientas**: conectar el modelo a APIs (calendario, CRM, sistemas internos) explotando el ajuste en function calling; el dataset Hermes FC v1 está orientado específicamente a este escenario.
- **Desarrollo de asistentes conversacionales en inglés/chino**: el modelo soporta varios idiomas; útil para prototipos bilingües siempre que se respete la licencia Apache 2.0.
- **Investigación sobre modelos "uncensored"**: permite estudiar el comportamiento de un MoE sin refuerzos de seguridad en tareas de generación libre; apropiado para entornos controlados de laboratorio.
- **Pipeline de IA en borde con presupuesto de cómputo moderate**: la activación de solo ~3B parámetros reduce el coste por token frente a un modelo denso de 35B, por lo que puede desplegarse en GPUs de consumo con GGUF cuantizado.
- **Prototipado de agentes con memoria y razonamiento en varios pasos**: encadenar tool calls para consultar bases de código o documentación interna; la ventana de contexto real debe validarse antes de producción.
- **Generación asistida de código y consultas técnicas**: útil como copiloto local en inglés; el function calling facilita integración en pipelines de CI/CD (por ejemplo, consultar logs o crear issues), aunque no hay benchmarks de HumanEval para medir su fiabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de visión o function calling en el repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantización GGUF concreta y no se detalla en el repositorio. Como referencia orientativa para un MoE de 35B, caben en GPUs de 16-24 GB con cuantizaciones bajas (Q4-Q5) y requieren 32-48 GB para cuantizaciones altas; esta estimación es genérica y no verificada en este modelo.
- GPU recomendadas: no disponibles en la info del modelo. Para un MoE 35B/3B activo se sugiere RTX 4090/5090 o A100/H100 para entornos profesionales; también es viable CPU + RAM abundante con llama.cpp.
- Consumer GPU: probablemente sí con GGUF cuantizado en RTX 3090/4090, pero debe confirmarse probando las variantes concretas (no listadas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores Hugging Face con GGUF; vLLM y TGI no soportan necesariamente este formato.
- Latencia y throughput: no disponibles. La activación de ~3B parámetros por token suele ofrecer un throughput notablemente superior a un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Este modelo (meltingfeet/...Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF) | 35B totales / ~3B activos (no verificado) | no disponible | Apache 2.0 | GGUF, gated, multimodal, uncensored |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / ~3B | no disponible | no disponible | Modelo base del repositorio |
| Qwen3 / Qwen3.5 MoE oficialmente publicados | 30B-35B MoE | 32k-128k (no verificado) | Apache 2.0 o similar | Sin ajuste "uncensored"; normalmente con más documentación y benchmarks |
| Llama 3.x / 4 Mixtral-style locales | 8B-35B | variable | licencia propia | Alternativas para ejecución local; algunas restringen uso comercial |

La comparativa debe tomarse como orientativa: no hay datos verificados de rendimiento ni de contexto del modelo evaluado.

## Limitaciones y advertencias
- **Modelo "uncensored"**: el ajuste elimina o debilita las salvaguardas de seguridad; no es apto para aplicaciones de cara al público sin una capa adicional de moderación.
- **Acceso restringido**: es necesario aceptar condiciones en Hugging Face; el uso comercial requiere revisar los términos del repositorio y la licencia Apache 2.0 del modelo base.
- **Datos no verificados**: no hay model card detallada; los parámetros y el contexto provienen del nombre y de los tags, no de documentación oficial.
- **Repositorio de backup con sufijo "LffyFx"**: el nombre sugiere un respaldo personal y no un punto de distribución canónico; puede desaparecer o no ser reproducible.
- **Riesgo de alucinación**: no hay benchmarks que acoten su precisión en dominios técnicos o médicos; requiere validación humana en producción.
- **Idiomas**: aunque se declara "multilingual", no hay evidencia de calidad en español; el entrenamiento destacado es en inglés y chino.
- **Sin información sobre contexto**: no se puede garantizar el soporte de ventanas largas; debe medirse antes de diseñar agentes con memoria extensa.
- **Visión**: el pipeline indica multimodal, pero no hay detalles sobre resolución, número de tokens de imagen ni datasets de entrenamiento visual.

## Enlaces
- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Paper referenciado en tags: arxiv:2605.29843 (contenido no verificado)
