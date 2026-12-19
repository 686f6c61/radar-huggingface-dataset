# gavinlaw/gui-rl-opd-grpo-teachers

## Resumen

`gavinlaw/gui-rl-opd-grpo-teachers` es un repositorio que agrupa cuatro checkpoints post-entrenados con GRPO sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, especializados como agentes de interfaz gráfica (GUI agents) para entorno móvil. El autor, gavinlaw, los publica como "teachers" del proyecto gui-rl-opd, destinados a servir de referencia en ejecuciones de destilación on-policy.

Cada checkpoint corresponde a una variante de entrenamiento (gc1, gf1, gf2, gf3) que se diferencia en el conjunto de plantillas de entrenamiento utilizado: el split completo de MobileGym o distintos folds con aplicaciones excluidas. Los pesos están en BF16 fusionado y son cargables directamente por vLLM y transformers.

La relevancia radica en que documenta un pipeline reproducible de RL para agentes GUI sobre un modelo multimodal de 4B parámetros, con receta abierta (verl 0.7.1 con rLLM, recompensa binaria de tarea) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4B (según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct (revisión `ebb281ec70b05090aa6165b016eac8ec08e71b17`), un transformer multimodal de 4B parámetros con capacidad de visión. Sobre esa base se aplica post-entrenamiento con GRPO (Group Relative Policy Optimization) en el entorno MobileGym (commit `5fbd3f34`).

La receta concreta: verl 0.7.1 con rLLM, recompensa binaria por tarea, 29 actualizaciones de 12 tareas con 8 rollouts cada una, learning rate 1e-6, temperatura de muestreo 0.7, sin término KL ni de entropía, en BF16. Los cuatro checkpoints corresponden a distintos conjuntos de entrenamiento: `gc1` usa el split completo de 160 plantillas; `gf1` (125 plantillas) excluye spotify, calendar y alipay; `gf2` (134 plantillas) excluye wechat_reading, tencent_meeting y railway12306; `gf3` (125 plantillas) excluye bilibili, weather, x y ebay. Todos con semilla 0 y en el último paso (29).

## Capacidades

- Control de interfaz gráfica móvil como agente: interpretación de pantallas y ejecución de acciones sobre aplicaciones.
- Comprensión visual (visión) heredada del modelo base Qwen3-VL-4B-Instruct.
- Razonamiento multi-paso orientado a tareas de agente.
- Generación de texto y seguimiento de instrucciones del modelo base.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de pruebas de aplicaciones móviles: el agente puede ejecutar flujos de interacción sobre las apps de MobileGym para validar comportamientos de UI de forma automatizada.
- Entrenamiento por destilación on-policy: los checkpoints actúan como teachers para generar trayectorias de referencia que alimentan modelos estudiantes más pequeños.
- Investigación en RL para agentes GUI: sirve como punto de partida reproducible con receta abierta (verl + rLLM) para experimentar con GRPO en entornos móviles.
- Evaluación de generalización entre aplicaciones: los distintos folds (gf1, gf2, gf3) permiten medir cómo generaliza el agente a apps no vistas durante el entrenamiento.
- Asistente de navegación en dispositivos: el modelo puede guiar la ejecución de tareas concretas dentro de apps (lectura, mensajería, reservas) mediante comprensión visual de la pantalla.
- Benchmark de agentes móviles: uso de los checkpoints como baseline en comparativas de rendimiento de agentes GUI sobre MobileGym.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en BF16 para un modelo de 4B parámetros (sin contar overhead de visión y KV cache).
- GPU recomendadas: A100, H100 para entrenamiento; RTX 4090 o GPUs con 16-24 GB para inferencia cómoda.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12-16 GB de VRAM en BF16; con cuantización (no publicada en el repo) cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM y transformers (cargables directamente según la model card); llama.cpp/Ollama no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gavinlaw/gui-rl-opd-grpo-teachers | 4B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros agentes GUI de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado específicamente en las apps y plantillas de MobileGym; la generalización fuera de ese entorno no está validada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinación inherente a modelos de 4B parámetros y a tareas de agente con percepción visual.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct impone sus propios términos que deben verificarse.
- Repositorio de 38.6 GB con cuatro checkpoints; descargar solo la carpeta necesaria mediante `allow_patterns`.
- Sin métricas de latencia ni throughput publicadas; el despliegue en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gavinlaw/gui-rl-opd-grpo-teachers
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Entorno MobileGym: https://github.com/Purewhiter/mobilegym
