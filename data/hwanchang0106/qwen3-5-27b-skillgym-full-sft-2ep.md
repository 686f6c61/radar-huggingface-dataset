# HwanChang0106/Qwen3.5-27B-SkillGym-full-SFT-2ep

## Resumen

Qwen3.5-27B-SkillGym-full-SFT-2ep es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.5-27B, publicado por el usuario HwanChang0106. El modelo está especializado en trayectorias de agente que emplean «skills»: ficheros de instrucciones específicas de tarea y scripts auxiliares que el agente lee y ejecuta durante la resolución de problemas. El entrenamiento se realizó sobre el conjunto de datos SkillGym (split mini-swe-agent) durante 2 épocas, con 6.092 trayectorias y 97.794 turnos de asistente.

Se trata de un checkpoint de investigación dentro de una comparativa controlada sobre datos de SFT para uso de skills: todos los modelos de la comparativa comparten la misma receta y solo cambia el conjunto de datos. El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text), con 27.781.427.952 parámetros totales y una ventana de contexto de 262.144 tokens. No ha sido evaluado todavía por el autor, por lo que su rendimiento en benchmarks no está documentado.

Su relevancia radica en que explora el entrenamiento de agentes capaces de leer y aplicar skills de forma consistente en contextos muy largos (hasta 195.800 tokens por trayectoria), un patrón cada vez más usado en agentes de ingeniería de software y automatización de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la del base Qwen3.5-27B; incluye encoder de visión y cabeza MTP de predicción multi-token, ambos congelados) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el checkpoint se sirve en bf16 con transformers, vLLM o SGLang) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y conserva su arquitectura, configuración, tokenizador y plantilla de chat. Solo se entrenaron los pesos del modelo de lenguaje; el encoder de visión y la cabeza MTP (multi-token prediction) se copiaron sin cambios del base. El ajuste es SFT de parámetros completos con precisión bf16 mixta (pesos maestros, reducción de gradientes y estado de Adam en fp32), usando Megatron-Bridge 0.7.1 y Megatron-Core 0.20.1 sobre 16 GPU GH200 (TP4 · CP4 · DP1, recomputación completa de activaciones), con un tiempo total de entrenamiento de 7 h 52 min.

Los datos provienen de SkillGym (split mini-swe-agent, fichero `miniswe.jsonl`, 6.423 trayectorias exitosas con recompensa 1.0). Antes del entrenamiento se descartaron 208 trayectorias con turnos de error de formato de mini-swe-agent y 123 trayectorias en modo no-thinking, quedando 6.092 trayectorias (97.794 turnos de asistente). Se mantuvieron el nivel silver y las aumentaciones por perturbación de herramientas y prompts. Cada trayectoria se renderizó como una única muestra de entrenamiento con la plantilla de chat del modelo, conservando el razonamiento de todos los turnos previos, con filtro de longitud a 262.144 tokens sin truncamiento. Estadísticas: 222,4 M tokens por época (110,78 M tokens entrenados de asistente), longitud p50 de 32,3k, p90 de 61,4k y máximo de 195,8k tokens. La receta usa 2 épocas (762 pasos de optimizador), batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno, warmup lineal de 23 pasos, AdamW (β = 0,9/0,999, ε = 1e-8, weight decay 0), clipping de gradiente 1.0 y pérdida solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y token de fin de turno). La pérdida media fue 0,5133 en la época 1 y 0,4172 en la época 2 (0,4069 en el último paso; 0,6952 en el paso 1).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) conservado en todos los turnos.
- Uso de herramientas (tool calling / function calling) con parser `qwen3_coder` en vLLM.
- Ejecución de agentes multi-paso con lectura y aplicación de skills (ficheros de instrucciones y scripts auxiliares).
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base (encoder de visión congelado).
- Conversación multi-turno con contexto largo (hasta 262.144 tokens) manteniendo el razonamiento de turnos anteriores.
- Compatible con endpoints y con los frameworks transformers, vLLM y SGLang.
- Capacidades multilingües: no disponibles (no documentadas en la información proporcionada).

## Casos de uso

- Agentes de ingeniería de software: el modelo puede leer ficheros de skill con instrucciones y scripts, ejecutarlos mediante tool calling y resolver tareas de reparación o modificación de código en repositorios, aprovechando su contexto de 262.144 tokens para mantener el estado de la tarea.
- Automatización de tareas con skills reutilizables: en pipelines internos donde cada tarea tiene su fichero de instrucciones y helpers, el modelo aplica el skill correspondiente de forma consistente, ya que fue entrenado exactamente con ese patrón.
- Agentes de investigación multi-paso: para tareas que requieren encadenar llamadas a herramientas y razonamiento intermedio, el modelo conserva el razonamiento de turnos previos tal como lo hace mini-swe-agent en inferencia.
- Evaluación comparativa de datos de SFT: como checkpoint de referencia en experimentos controlados sobre qué datos de skills mejoran el comportamiento agéntico, al compartir receta con el resto de la comparativa.
- Asistentes técnicos con contexto documental extenso: tareas que requieren procesar documentos o trazas de hasta ~195k tokens (longitud máxima de las trayectorias de entrenamiento) sin truncamiento.
- Prototipado de agentes con entrada de imagen y texto: al conservar el encoder de visión del base, puede usarse en flujos que combinen capturas de pantalla o diagramas con instrucciones textuales, aunque esta capacidad no fue entrenada en el SFT.
- Servicio de inferencia con vLLM: despliegue con `--max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder` para reproducir la distribución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el checkpoint «no ha sido evaluado todavía».

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.781.427.952 parámetros en bf16, los pesos ocupan aproximadamente 55,6 GB, por lo que se necesita al menos ~60 GB de VRAM para cargar el modelo sin cuantizar, más memoria para KV cache con contexto de 262.144 tokens.
- GPU recomendadas: no documentadas por el autor. Por tamaño, encajan GPU de 80 GB o superiores (A100 80GB, H100 80GB, GH200); el entrenamiento se realizó en 16 × GH200.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: transformers, vLLM y SGLang (el autor indica que el checkpoint carga exactamente igual que el base). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-SkillGym-full-SFT-2ep | 27.781.427.952 | 262.144 tokens | Sin evaluar (checkpoint de investigación) | Apache 2.0 | Hugging Face (15 descargas) |
| Qwen/Qwen3.5-27B (base) | 27.781.427.952 (según el fine-tune) | 262.144 tokens (usado en entrenamiento) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de la comparativa SkillGym | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el modelo base Qwen/Qwen3.5-27B, del que este checkpoint hereda arquitectura, tokenizador, plantilla de chat y licencia, diferenciándose únicamente por el ajuste SFT sobre trayectorias con skills. No hay datos de rendimiento para ninguno de los dos en la información disponible.

## Limitaciones y advertencias

- No ha sido evaluado: el autor indica que el checkpoint no tiene evaluación publicada, por lo que no hay evidencia de mejora frente al base.
- Checkpoint de investigación: forma parte de una comparativa controlada de datos; no está pensado como modelo de producción sin validación previa.
- Solo se entrenaron los pesos del modelo de lenguaje; el encoder de visión y la cabeza MTP están congelados y no se adaptaron a las trayectorias de skills.
- El entrenamiento se hizo con la plantilla de chat del base conservando el razonamiento de todos los turnos; servir con otros ajustes (sin reasoning parser, contexto menor o sin tool-call parser) puede degradar el comportamiento respecto a la distribución de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al ser un SFT sobre trayectorias exitosas con recompensa 1.0, no hay información sobre su comportamiento fuera de distribución.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, heredada del base, permite uso comercial con las obligaciones de la licencia.
- Los datos de entrenamiento incluyen el nivel silver y aumentaciones por perturbación de herramientas y prompts, lo que puede introducir ruido en el comportamiento aprendido.
- No se documentan cuantizaciones ni requisitos de hardware para despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-27B-SkillGym-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/reasonwang/skillgym-sft
