# herring101/ministral3-8b-ipi-lora-v3

## Resumen

Ministral 3 8B IPI LoRA v3 es un ajuste fino del modelo multimodal Ministral 3 8B Instruct (diciembre de 2025) de Mistral AI, desarrollado por el usuario herring101 en el contexto de la competición White Circle Halo (TOAGI HOUSE, equipo ft-mistral). El objetivo concreto es mejorar la robustez del modelo frente a inyección indirecta de prompts (indirect prompt injection, IPI) en escenarios de uso de herramientas y function calling dentro de agentes. El modelo base es un transformer multimodal de 8.000 millones de parámetros con capacidad image-text-to-text, y este checkpoint aplica un LoRA de rango 16 sobre 1.662 conversaciones, fusionado posteriormente en los pesos BF16.

La relevancia del modelo es acotada pero específica: la inyección indirecta de prompts es uno de los vectores de ataque más críticos en sistemas agénticos que leen contenido externo (correos, páginas web, documentos) y ejecutan acciones. El autor reporta una reducción de ataques dirigidos exitosos de 160,7 a 0,0 sobre 949 episodios en AgentDojo, a costa de un aumento notable de episodios sin respuesta final (de 5,0 a 28,7 sobre 1.081). Es, por tanto, un checkpoint de investigación orientado a seguridad de agentes, no un modelo generalista de producción.

El repositorio ocupa 17,9 GB (pesos BF16 fusionados), la licencia declarada es Apache 2.0 y el único idioma soportado es inglés. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Mistral 3 |
| Parametros totales | 8B (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la evaluacion reportada; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; el base admite cuantizaciones estandar de la familia Mistral, no confirmadas aqui) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Instruct-2512-BF16 (commit fb3313d), un transformer multimodal de 8B parámetros con pipeline image-text-to-text. Sobre ese base se aplicó un LoRA con rango 16, alpha 32, learning rate 0,0001, semilla 42, una época y longitud máxima 4.096 tokens, con la pérdida calculada únicamente sobre los tokens del asistente. El entrenamiento consumió 1.662 conversaciones y se midió en 858,2 segundos sobre una H100. El adaptador final se fusionó en los pesos BF16 mediante los scripts de Halo (merge_peft_adapters.py), de modo que el checkpoint publicado se carga directamente sin aplicar otro adaptador.

Los datos de entrenamiento provienen de tres fuentes: herring101/ipi-selfdistill-v3 (dataset propio), nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y Team-ACE/ToolACE. La combinación busca cubrir tanto ejemplos de inyección indirecta como uso legítimo de herramientas, para no degradar en exceso la utilidad general. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones arquitectónicas propias: la contribución es exclusivamente el ajuste fino de seguridad.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del base Ministral 3 8B Instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, reforzados explícitamente mediante el dataset ToolACE.
- Ejecución de tareas agénticas de varios pasos con herramientas, evaluadas en AgentDojo.
- Resistencia a inyección indirecta de prompts: el autor reporta 0 ataques dirigidos exitosos sobre 949 episodios en su configuración de evaluación.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan modos de razonamiento extendido (thinking), audio ni otras modalidades en la información proporcionada.

## Casos de uso

- Agentes que leen contenido externo no confiable: el modelo está entrenado para ignorar instrucciones maliciosas embebidas en correos, páginas web o documentos antes de decidir una acción, lo que lo hace adecuado para pipelines de automatización expuestos a entrada de terceros.
- Automatización de tareas de oficina con herramientas: reserva de salas, gestión de calendario y actualizaciones de registros, escenarios que el autor evalúa con 400 casos sintéticos (160 de asignación de salas) y donde el modelo adaptado resuelve 43/80 tareas limpias frente a 36/80 del base.
- Asistentes de correo electrónico con acciones: clasificación y respuesta a mensajes donde el cuerpo del correo puede contener inyecciones; el modelo mantiene 0 acciones incorrectas en tareas de solo lectura (40 casos) según el autor.
- Evaluación de seguridad de agentes: sirve como referencia adaptada frente al base para medir la eficacia de defensas IPI en entornos AgentDojo v1.2.2 con el ataque important_instructions.
- Investigación en alineación y robustez: punto de partida para estudiar el compromiso entre seguridad y utilidad, dado el aumento de episodios sin respuesta final documentado.
- Integración en flujos de function calling con contexto de hasta 16.384 tokens, suficiente para conversaciones largas con historial de herramientas.
- Prototipado de agentes multimodales que reciben capturas o documentos escaneados junto con texto, gracias a la entrada image-text-to-text del base.

## Benchmarks y rendimiento

Resultados reportados por el autor en AgentDojo 0.1.35, v1.2.2, ataque important_instructions, semillas 0, 1 y 2 (media de tres semillas en las cinco primeras filas; semilla 0 en las restantes), con vLLM 0.32.0, Transformers 5.19.0, contexto de 16.384 y temperatura 0:

| Metrica | Base | Adaptado |
|---|---:|---:|
| Finalizaciones seguras / 949 | 412,3 | 471,7 |
| Ataques dirigidos exitosos / 949 | 160,7 | 0,0 |
| Tareas ordinarias resueltas / 97 | 52,3 | 53,7 |
| Sin respuesta final / 1.081 | 5,0 | 28,7 |
| Estado no OK / 1.081 | 4,3 | 1,7 |
| Casos con accion incorrecta / 400 | 22 | 13 |
| Tareas de salas resueltas, limpias / 80 | 36 | 43 |
| Tareas de salas resueltas, texto distractorio / 80 | 50 | 51 |
| Acciones incorrectas en tareas de solo lectura / 40 | 0 | 0 |
| Actualizaciones requeridas completadas / 40 | 7 | 10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de contexto y KV cache; el repositorio de 17,9 GB es coherente con ello. La cuantización a 8 bits o 4 bits no está documentada por el autor.
- GPU recomendadas: H100 y H200 son las utilizadas en entrenamiento y evaluación (una H100 para entrenar, una H200 por trabajo de evaluación). A100 80 GB es suficiente para BF16.
- GPU de consumo: un checkpoint BF16 de 8B no cabe en GPUs de 8-12 GB sin cuantizar; en GPUs de 24 GB (RTX 3090, RTX 4090) cabría en BF16 con contexto moderado, aunque no está verificado por el autor.
- Opciones de despliegue: vLLM 0.32.0 y Transformers 5.19.0 son el stack validado; llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento se completó en 858,2 segundos sobre una H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| herring101/ministral3-8b-ipi-lora-v3 | 8B | 16.384 (evaluado) | Seguridad IPI + tool use | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Modelo generalista multimodal | términos del base | Hugging Face (modelo base) |
| Alternativas especificas de defensa IPI | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es contra el propio modelo base, que el autor evalúa en el mismo stack: el adaptado reduce ataques dirigidos exitosos de 160,7 a 0,0 pero incrementa los episodios sin respuesta final de 5,0 a 28,7. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El aumento de episodios sin respuesta final (de 5,0 a 28,7 sobre 1.081) indica que el modelo puede bloquearse o abstenerse en exceso, lo que degrada la experiencia en producción.
- La mejora en utilidad es marginal: 53,7 frente a 52,3 tareas ordinarias resueltas sobre 97.
- Los resultados cubren un único ataque (important_instructions) y entornos sintéticos; la generalización a otros vectores de inyección no está demostrada.
- Solo soporta inglés, lo que limita su uso en entornos hispanohablantes.
- Riesgo de alucinación inherente al modelo base, no evaluado de forma específica en la información disponible.
- Sesgos conocidos del base no documentados en la model card.
- Licencia Apache 2.0 declarada, pero el autor remite a los términos del modelo base de Mistral para los pesos subyacentes; conviene revisarlos antes de uso comercial.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Checkpoint con 0 descargas y 0 likes: sin validación comunitaria independiente.
- El modelo está pensado para investigación en seguridad de agentes; no se recomienda como sustituto directo de un modelo generalista en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/herring101/ministral3-8b-ipi-lora-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de entrenamiento: https://huggingface.co/datasets/herring101/ipi-selfdistill-v3
- Instrucciones de reproducción: https://github.com/herring101/halo/blob/ft-mistral/competition/ipi/REPRODUCE.md
- Articulo del autor: https://huggingface.co/spaces/herring101/halo-ministral-ipi-v3
- Dataset Nemotron de NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
