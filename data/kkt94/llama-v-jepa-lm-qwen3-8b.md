# kkt94/Llama-V-JEPA-LM-Qwen3-8B

## Resumen

Llama-V-JEPA-LM-Qwen3-8B es un modelo de video-lenguaje de la familia Llama-V-JEPA-LM, desarrollado por el autor de Hugging Face kkt94. Combina un codificador de video congelado basado en el modelo del mundo V-JEPA 2.1 (ViT-g) con el modelo de lenguaje Qwen3-8B, unidos mediante un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. La arquitectura resultante es una adaptación de tipo transformer multimodal con módulos personalizados (custom_code) gestionada con la librería transformers.

El modelo resuelve tareas de comprensión de video y respuesta a preguntas sobre video (video-text-to-text), con especial énfasis en el razonamiento temporal y en la lectura de dinámicas de escena: dirección, velocidad, orden de eventos y cambios de estado. Su entrenamiento se apoya en supervisión contrafactual, en la que transformaciones de píxeles sobre videos públicos generan variantes equilibradas en respuestas cuyo resultado queda fijado por construcción y solo varía según cómo cambia la escena.

Es relevante ahora por su rendimiento declarado en varios benchmarks de video, con resultados destacados en TOMATO (56,5), TVBench (75,3) y una cuarta posición en NExT-QA (81,2), según los distintivos de Papers with Code incluidos en la model card. El repositorio ocupa 18,5 GB, los pesos suman 9.228.761.088 parámetros y se publica bajo licencia Apache-2.0. El prefijo "Llama" del nombre se debe a que los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, cuyo licenciamiento exige ese prefijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de video-lenguaje: codificador V-JEPA 2.1 (ViT-g, congelado) + puente espectral + modelo de lenguaje Qwen3-8B |
| Parametros totales | 9.228.761.088 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | video-text-to-text |
| Libreria | transformers (con custom_code) |
| Base | Qwen/Qwen3-8B (finetune) |
| Entrada visual | Clips de 32 fotogramas convertidos en 1.024 tokens visuales |

## Arquitectura y entrenamiento

El modelo acopla un codificador de video congelado V-JEPA 2.1, de arquitectura ViT-g y concebido como modelo del mundo, a un modelo de lenguaje Qwen3-8B de 8.000 millones de parámetros (la familia Qwen3 incluye decodificadores de tipo transformer, aunque la model card no detalla aquí la configuración interna). El mecanismo de conexión es un puente espectral que proyecta cada clip de 32 fotogramas a 1.024 tokens visuales, de modo que el modelo de lenguaje razona sobre una representación compacta de la dinámica del video en lugar de sobre fotogramas individuales.

El entrenamiento se basa en supervisión contrafactual: se aplican transformaciones de píxeles sobre videos públicos para producir variantes con respuestas equilibradas, fijadas por construcción y distintas únicamente en cómo evoluciona la escena. El objetivo es que el modelo de lenguaje aprenda a leer las dinámicas (dirección, velocidad, orden, estado). La model card no indica el número de tokens de entrenamiento ni la composición completa del conjunto de datos, y no menciona etapas de RLHF o DPO.

## Capacidades

- Generación de texto condicionada a video y respuesta a preguntas sobre video (video question answering), con foco en razonamiento temporal.
- Comprensión de dinámicas de escena: dirección, velocidad, orden de eventos y cambios de estado.
- Inferencia de pares y comparaciones temporales (evaluada en MVP, Vinoground y TemporalBench).
- Clasificación de acciones y reconocimiento de eventos en formato de elección múltiple (evaluada en SSv2).
- Extracción de características de vídeo (tag feature-extraction) gracias al codificador V-JEPA.
- Soporte de etiquetas personalizadas (custom_code) y carga mediante la librería transformers.
- Capacidades de tool calling, uso de agentes y razonamiento multietapa: no disponibles en la información proporcionada.
- Capacidades multilingües: el modelo declara únicamente inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Búsqueda y anotación de video: el modelo transforma cada clip de 32 fotogramas en 1.024 tokens visuales, lo que permite indexar vídeos por contenido descriptivo y responder consultas textuales sobre ellos en pipelines de gestión de archivo audiovisual.
- Auditoría de eventos en grabaciones de vigilancia o tráfico: la supervisión contrafactual orientada a dinámicas (dirección, velocidad, orden) lo hace adecuado para preguntas como qué ocurrió primero o hacia dónde se movía un objeto entre dos instantes.
- Control de calidad en líneas de producción automatizada: permite consultar si el orden de operaciones observado en un vídeo de planta se corresponde con el esperado, evaluado en tareas de elección múltiple como SSv2 (93,8 declarado).
- Evaluación de modelos de visión por computador: como codificador V-JEPA congelado con cabecera de lenguaje, puede servir para generar descripciones y preguntas de verificación en conjuntos de evaluación interna de investigación.
- Etiquetado de datos para entrenamiento de modelos de vídeo: respondiendo preguntas sobre clips, puede asistir la generación de etiquetas temporales y de accion en conjuntos propios antes de entrenar otros modelos.
- Sistemas de asistencia en accesibilidad audiovisual: descripción textual de secuencias de vídeo para resúmenes y subtítulos descriptivos, activando el modelo en modo one-shot sobre solicitudes del usuario.
- Investigación en modelos del mundo y V-JEPA: al exponer el puente espectral y el codificador de mundo en un repo con código y paper, es útil como base para estudiar cómo la dinámica visual se transfiere al espacio del lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (video question answering):

| Dataset | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 72,8 |
| PerceptionTest | accuracy | 77,8 |
| TVBench | accuracy | 75,3 |
| TempCompass | accuracy | 79,4 |
| TOMATO | accuracy | 56,5 |
| MotionBench | accuracy | 59,1 |
| NExT-QA | accuracy | 81,2 |
| MVP | pair accuracy | 58,1 |
| TemporalBench (binary) | accuracy | 73,5 |
| SSv2 (multiple choice) | accuracy | 93,8 |
| Vinoground text | text pair accuracy | 75,2 |
| Vinoground video | video pair accuracy | 38,6 |

La model card incluye distintivos de Papers with Code que declaran SOTA en TOMATO y TVBench y el puesto número 4 en NExT-QA. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia aritmética, los pesos safetensors ocupan 9.228.761.088 parámetros, es decir, unos 18,5 GB en fp16 solo para el modelo, sin contar estado de kernel, caché KV ni el resto del repo.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible; el tamaño del repo (18,5 GB) sugiere que necesita al menos una GPU de gama alta con VRAM suficiente, pero no se proporciona confirmación.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed, además de inferencia por lotes de Hugging Face con FlashAttention 2, según la actualización de diciembre de 2026 en el repositorio de GitHub. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.
- Existen demos en ZeroGPU de Hugging Face Spaces para las variantes Qwen3-4B, Qwen3-30B-A3B y Llama3.1-8B.

## Comparativa con modelos similares

No se dispone de una comparativa detallada en la información proporcionada. La model card menciona otros miembros de la familia Llama-V-JEPA-LM que comparten arquitectura: Llama-V-JEPA-LM-Llama3.1-8B, Llama-V-JEPA-LM-Qwen3-4B y Llama-V-JEPA-LM-Qwen3-30B-A3B (este último MoE). No hay datos de rendimiento de esas variantes en la información disponible.

| Modelo | Parametros | Contexto | NExT-QA | TVBench | TOMATO | Licencia |
|---|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-8B | 9.228.761.088 | No disponible | 81,2 | 75,3 | 56,5 | Apache-2.0 |
| Llama-V-JEPA-LM-Llama3.1-8B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Llama-V-JEPA-LM-Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo admite inglés; las consultas en castellano u otros idiomas no están cubiertas por la declaración de idiomas del modelo.
- Riesgo de alucinación en video question answering: no se ha publicado información sobre mitigaciones, métodos de grounding ni tasas de error.
- El rendimiento en Vinoground video cae a 38,6 (frente a 75,2 en Vinoground text), lo que indica una debilidad clara en la distinción visual fina entre pares de vídeos.
- TOMATO (56,5) y MVP (58,1) presentan valores modestos pese a que la model card declara SOTA en TOMATO, lo que sugiere tareas de razonamiento temporal aún difíciles.
- Los resultados de benchmarks están marcados como no verificados (verified: false) en el model-index: son declaraciones del autor, no evaluaciones independientes.
- La licencia del modelo es Apache-2.0, pero el nombre arrastra la obligación de prefijo "Llama" derivada del conjunto de datos PLM-Video-Human (FGQA), cuyo licenciamiento exige esa denominación a los modelos entrenados sobre él. Conviene revisar esa condición antes de renombrar o redistribuir.
- El modelo requiere custom_code y la librería transformers; la compatibilidad con otras herramientas de inferencia depende del código publicado en el repositorio de GitHub.
- No se documentan sesgos conocidos ni limitaciones de longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-8B
- Paper: https://arxiv.org/abs/2611.17831
- Código y technical report: https://github.com/kkt94/Llama-V-JEPA-LM
- Carpeta de inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
