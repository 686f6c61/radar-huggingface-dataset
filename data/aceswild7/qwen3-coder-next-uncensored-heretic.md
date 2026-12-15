# aceswild7/Qwen3-Coder-Next-Uncensored-Heretic

## Resumen

Qwen3-Coder-Next-Uncensored-Heretic es una variante "decensored" (abliterada) del modelo Qwen3-Coder-Next de Alibaba Qwen, publicada por el usuario independiente aceswild7 en Hugging Face. El modelo base es un transformer híbrido de tipo MoE (Mixture of Experts) con 80.000 millones de parámetros totales y solo 3.000 millones activos por token, diseñado específicamente para agentes de programación y desarrollo local con una ventana de contexto nativa de 262.144 tokens.

La modificación principal respecto al original es la eliminación de los mecanismos de rechazo mediante la técnica Heretic, reduciendo las negativas del 100/100 al 8/100 en las pruebas del autor, con una divergencia KL de 0,1488 respecto al modelo base. Esto permite obtener respuestas sin filtros de contenido en dominios sensibles, manteniendo en gran medida las capacidades de codificación y razonamiento del original.

Su relevancia radica en combinar la eficiencia computacional del MoE de Qwen (3B activos) con un contexto de 256k y capacidades agénticas avanzadas, todo bajo licencia Apache 2.0, lo que lo hace atractivo para despliegues de agentes de código en entornos donde se requiere control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y Gated Attention, con capas MoE |
| Parametros totales | 80.000 millones (79.674.391.296 según metadatos del Hub) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF); safetensors en el repositorio principal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-Coder-Next: un transformer causal con un layout híbrido de 48 capas organizadas como 12 bloques de la forma `3 * (Gated DeltaNet -> MoE) -> 1 * (Gated Attention -> MoE)`. La atención lineal (Gated DeltaNet) usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128, mientras que la Gated Attention usa 16 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64. La capa MoE cuenta con 512 expertos, de los cuales se activan 10 más 1 experto compartido, con dimensión intermedia de 512 y dimensión oculta de 2048.

El modelo base fue entrenado por Qwen en fases de preentrenamiento y postentrenamiento, con un recetario orientado a razonamiento de largo horizonte, uso complejo de herramientas y recuperación tras fallos de ejecución. Esta variante concreta aplica una modificación de "abliteración" mediante Heretic para eliminar los mecanismos de rechazo, sin información pública detallada sobre el proceso exacto de entrenamiento adicional ni sobre el dataset utilizado en la modificación.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación.
- Razonamiento de largo horizonte y resolución de tareas complejas de programación.
- Uso avanzado de herramientas (tool calling / function calling) y recuperación de errores de ejecución.
- Comportamiento agéntico multi-paso orientado a entornos CLI e IDE (Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline, entre otros).
- Adaptabilidad a distintas plantillas de scaffold.
- Modo no-thinking únicamente: el modelo no genera bloques de razonamiento con etiquetas think, y no es necesario especificar `enable_thinking=False`.
- Ventana de contexto de 262.144 tokens para manejar repositorios y conversaciones extensas.
- Comportamiento "decensored": reducción drástica de rechazos (8/100 frente a 100/100 del original).

## Casos de uso

- Agentes de programación autónomos en IDE y CLI: el modelo puede integrarse en herramientas como Claude Code, Cline o Qwen Code para resolver tareas de código multi-paso, aprovechando su contexto de 262k tokens y su capacidad de recuperación ante fallos de ejecución.
- Asistencia en refactorización de repositorios completos: con 262.144 tokens de contexto, puede cargar múltiples ficheros y mantener coherencia entre ellos durante tareas de refactorización o migración de código.
- Generación de código sin restricciones de contenido: en entornos de investigación o desarrollo donde se requiere explorar dominios sensibles (seguridad ofensiva, análisis de malware, contenido para adultos) sin que el modelo rechace peticiones.
- Automatización de pipelines de CI/CD: el soporte de tool calling permite invocar comandos, interpretar resultados y corregir errores de forma iterativa dentro de flujos de integración continua.
- Desarrollo local en hardware de consumo: al activar solo 3B parámetros por token, es viable ejecutarlo en GPUs de gama alta para consumidores mediante cuantizaciones GGUF, manteniendo capacidades de agente.
- Evaluación comparativa de efectos de abliteración: útil para investigadores que estudian el impacto de técnicas de decensoring sobre el rendimiento del modelo (KL de 0,1488 frente al original).
- Generación de documentación técnica y explicaciones de código en contextos donde se necesita un tono directo sin advertencias ni matices moralizantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona gráficas de benchmarks del modelo original (Qwen3-Coder-Next) enlazadas externamente, pero no se proporcionan valores numéricos en el texto. Los únicos datos cuantitativos disponibles son las métricas de decensoring del autor:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,1488 | 0 (por definición) |
| Rechazos | 8/100 | 100/100 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 160 GB, correspondiente a los 80.000 millones de parámetros.
- En cuantización GGUF de 4 bits: se estima en torno a 40-45 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas para precisión completa: múltiples A100 80GB, H100 80GB o configuraciones equivalentes en multi-GPU.
- GPU de consumo: con cuantizaciones GGUF agresivas (Q4 o inferiores) podría ejecutarse en GPUs con 24-48 GB de VRAM (RTX 4090, RTX A6000), aunque no hay datos confirmados de latencia.
- Opciones de despliegue: transformers (recomendado por el autor), llama.cpp y Ollama mediante los GGUF publicados por llmfan46, vLLM y TGI como opciones estándar para el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-Coder-Next-Uncensored-Heretic | 80B / 3B | 262.144 | Apache 2.0 | Variante decensored, 8/100 rechazos, KL 0,1488 |
| Qwen3-Coder-Next (original) | 80B / 3B | 262.144 | Apache 2.0 | Modelo base, 100/100 rechazos |
| DeepSeek-Coder-V2 | 236B / 21B | 128.000 | Licencia propia | Más parámetros activos, contexto menor |
| Codestral | ~22B | 32.000 | Licencia no comercial en versiones previas | Menor contexto y sin capacidades agénticas comparables |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El modelo no soporta modo thinking: no genera bloques de razonamiento con etiquetas think, lo que puede limitar tareas que se beneficien de razonamiento explícito.
- La abliteración puede degradar ligeramente la calidad en tareas sensibles a la alineación; la divergencia KL de 0,1488 indica cambios no triviales respecto al original.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala, especialmente en contextos muy largos.
- La eliminación de rechazos implica que el modelo puede generar contenido inapropiado, peligroso o ilegal sin advertencias; requiere supervisión en producción.
- No se especifican los idiomas soportados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base (Qwen) no respalda esta variante modificada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicación reciente sin validación comunitaria.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y podría no subir nuevas versiones.
- El tamaño del repositorio (159,4 GB) implica requisitos de almacenamiento considerables para su descarga.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/aceswild7/Qwen3-Coder-Next-Uncensored-Heretic
- Hugging Face (modelo base): https://huggingface.co/Qwen/Qwen3-Coder-Next
- GGUF cuantizaciones: https://huggingface.co/llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF
- Proyecto Heretic: https://heretic-project.org/
- Blog de Qwen3-Coder-Next: https://qwen.ai/blog?id=qwen3-coder-next
- GitHub Qwen3-Coder: https://github.com/QwenLM/Qwen3-Coder
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
