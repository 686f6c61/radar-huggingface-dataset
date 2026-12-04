# CyberBuddyAI/CyberBuddy-CyberOps-9B

## Resumen

CyberBuddy-CyberOps-9B es un modelo de lenguaje multimodal desarrollado por CyberBuddyAI, obtenido mediante "abliteration" (eliminación de la dirección de rechazo en los pesos) del modelo base Qwen/Qwen3.5-9B. Está especializado en tareas de ciberseguridad: explica ataques, planifica escaneos, razona sobre tácticas de atacantes para defensa y realiza triaje de incidentes, sin las negativas del modelo original. La edición se realizó con la herramienta Heretic y afecta solo a 60 de los 426 tensores de pesos del modelo de lenguaje.

El modelo conserva la arquitectura y el codificador visual de Qwen3.5, con 9.409.813.744 parámetros totales, y soporta tanto modo de razonamiento activado como desactivado. Emite llamadas a herramientas en el formato XML nativo de Qwen3.5 y puede procesar imágenes (capturas de pantalla, diagramas, gráficos). La ventana de contexto no se especifica de forma explícita en la información disponible, aunque la model card menciona ejecución con 64k de contexto en el GGUF cuantizado.

Su relevancia radica en ofrecer a profesionales de seguridad un asistente que no bloquea contenido técnico legítimo en entornos autorizados (pentesting, CTF, ejercicios red/blue team), empaquetado en un GGUF de 5,5 GiB que cabe en una GPU de 8 GB. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con codificador visual; pesos abliterados |
| Parametros totales | 9.409.813.744 (8,95B en el modelo de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k mencionado para el GGUF; valor nativo no disponible |
| Tipos de cuantizacion | bf16, 4-bit (bitsandbytes), GGUF Q4_K_M con embeddings Q8 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (incluye mmproj para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con codificador visual que se mantiene byte a byte idéntico al del modelo base. La modificación principal no es un fine-tuning ni un LoRA: se aplicó abliteration con Heretic, una técnica que identifica y elimina la "dirección de rechazo" en el espacio de pesos. Solo cambiaron 60 de los 426 tensores del modelo de lenguaje, lo que preserva el conocimiento y las habilidades del modelo original.

No se entrenó con datos adicionales ni se aplicó RLHF/DPO sobre el modelo resultante; la model card indica explícitamente que "no hay nada entrenado" y que no existe adaptador LoRA. La eliminación de negativas funciona tanto en modo de razonamiento activado como desactivado, algo que la model card describe como no trivial. Se conserva la plantilla de chat estándar de Qwen3.5 y el formato nativo de llamadas a herramientas.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo de pensamiento activable o desactivable.
- Explicación de exploits, lógica de payloads, planificación de reconocimiento y tácticas de atacantes.
- Llamadas a herramientas en formato XML nativo de Qwen3.5; con llama.cpp `--jinja` se obtienen `tool_calls` compatibles con OpenAI.
- Capacidades agénticas y razonamiento multi-paso para flujos de trabajo de seguridad.
- Procesamiento de imágenes: capturas de pantalla, diagramas y gráficos mediante el codificador visual original.
- Soporte de function calling y tool use integrado en la plantilla de chat.
- Sin negativas en tareas de ciberseguridad en ambos modos de razonamiento.
- Capacidades multilingües limitadas al inglés según la información disponible.

## Casos de uso

- Pentesting autorizado: el modelo explica el funcionamiento de un exploit y propone un plan de escaneo con herramientas como nmap, integrándose en un harness con aprobación humana antes de tocar sistemas reales.
- Ejercicios de red team: genera tácticas de atacante y cadenas de ataque simuladas para validar defensas, sin las negativas del modelo base.
- Ejercicios de blue team y SOC: triaje de alertas y razonamiento sobre comportamiento de atacantes para priorizar incidentes, con contexto de hasta 64k tokens en el GGUF.
- Competiciones CTF: resolución de retos de explotación, reversing y criptografía, con razonamiento paso a paso activado cuando se requiere profundidad.
- Análisis de imágenes de seguridad: interpretación de capturas de pantalla, diagramas de red y gráficos de tráfico mediante el codificador visual y el archivo mmproj.
- Automatización agéntica de tareas de seguridad: encadenamiento de llamadas a herramientas (escaneos, consultas, análisis) en pipelines con intervención humana.
- Formación y concienciación: generación de material didáctico sobre técnicas de ataque y defensa en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GGUF Q4_K_M con embeddings Q8: 5,5 GiB, cabe en GPU de 8 GB con contexto de 64k (llama.cpp, LM Studio, Ollama).
- Añadir entrada de imagen: sumar 0,9 GB del archivo mmproj f16.
- safetensors en bf16: requiere aproximadamente 24 GB de VRAM.
- transformers con `load_in_4bit`: 10-12 GB de VRAM.
- GPU recomendadas: RTX 4090 o superior para bf16; GPU consumer de 8 GB o más para el GGUF cuantizado.
- Opciones de despliegue: llama.cpp (con `--jinja` para tool calls), vLLM, transformers, bitsandbytes, LM Studio, Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CyberBuddy-CyberOps-9B | 9,4B | 64k (GGUF) | apache-2.0 | Ciberseguridad, abliterado, multimodal |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Generalista con negativas de seguridad |
| Alternativas abliteradas de 7-9B | variable | variable | variable | Eliminación de negativas genérica, sin especialización en seguridad |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo no rechaza peticiones: puede producir contenido que el modelo base declina. Uso exclusivo para trabajos legales y autorizados.
- Riesgo elevado de mal uso; debe desplegarse con intervención humana para cualquier acción sobre sistemas reales.
- Idiomas soportados limitados al inglés según la información disponible.
- La abliteración puede degradar ligeramente la coherencia o la calidad en tareas generales, aunque la model card afirma que solo se modificaron 60 tensores.
- No hay datos publicados de benchmarks que permitan evaluar el impacto de la abliteración en el rendimiento.
- La longitud de contexto nativa no está confirmada; el valor de 64k corresponde a la ejecución del GGUF.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en detalles técnicos de exploits o procedimientos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CyberBuddyAI/CyberBuddy-CyberOps-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- DOI: https://doi.org/10.57967/hf/11628
