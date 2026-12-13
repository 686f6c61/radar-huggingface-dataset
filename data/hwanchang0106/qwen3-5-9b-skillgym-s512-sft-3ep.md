# HwanChang0106/Qwen3.5-9B-SkillGym-s512-SFT-3ep

## Resumen

Qwen3.5-9B-SkillGym-s512-SFT-3ep es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario HwanChang0106. El modelo se entrena sobre trayectorias de agente que emplean "skills" (archivos de instrucciones específicas de tarea y scripts auxiliares que el agente lee y ejecuta), extraídas del subconjunto de 512 trayectorias de SkillGym. Se trata de un checkpoint de investigación de una comparación controlada de datos de SFT para uso de skills, donde todos los modelos de la comparación comparten la misma receta y solo cambian los datos.

El modelo conserva la arquitectura, configuración, tokenizador y plantilla de chat del base Qwen3.5-9B; únicamente se entrenaron los pesos del modelo de lenguaje, mientras que el codificador de visión y la cabeza MTP (multi-token prediction) se copian sin cambios. Cuenta con 9.653.104.368 parámetros totales y un contexto de entrenamiento de 262.144 tokens sin truncamiento. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales heredadas del base.

Su relevancia es acotada: es un artefacto de investigación sin evaluación publicada, con cero descargas y cero likes en el momento de la ficha. Resulta útil para quienes estudian cómo el SFT sobre trayectorias de agente con skills afecta al comportamiento del modelo, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3.5-9B; incluye codificador de visión y cabeza MTP) |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no especificada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos del base Qwen3.5-9B, con la misma disposición, configuración, tokenizador y plantilla de chat. Solo se entrenaron los pesos del modelo de lenguaje; el codificador de visión y la cabeza MTP se mantienen intactos. El entrenamiento se realizó con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 8 GPU H200 con paralelismo TP2 · CP2 · DP2 y recomputación completa de activaciones, en 48 minutos.

Los datos provienen de SkillGym, split mini-swe-agent (archivo miniswe.jsonl, 6.423 trayectorias exitosas con recompensa 1.0). Antes de entrenar se descartaron 208 trayectorias con turnos de error de formato de mini-swe-agent y 123 trayectorias cuyo profesor operó en modo no-thinking, quedando 6.092 trayectorias (97.794 turnos de asistente). Se usó un subconjunto estratificado de 512 trayectorias por dominio y task_profile, con semilla 1234, manteniendo la distribución original (diferencia máxima de 0,1 puntos porcentuales por dominio). Cada trayectoria se renderizó como una única muestra con la plantilla de chat del modelo, conservando el razonamiento de cada turno previo.

La receta: 3 épocas (96 pasos de optimizador), batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno a 0, warmup de 3 pasos lineales, AdamW con β=(0,9, 0,999) y ε=1e-8, weight decay 0, clipping de gradiente 1,0, precisión bf16 mixta con pesos maestros en fp32. La pérdida se calcula solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin), promediada sobre el batch global. Longitud máxima de 262.144 tokens por trayectoria sin truncamiento. Estadísticas del set: 18,8M tokens por época, 9,57M tokens entrenados por época, longitud p50 32,6k, p90 61,8k, máximo 175,2k tokens.

## Capacidades

- Generación de texto y razonamiento con modo thinking heredado del base (la plantilla conserva el razonamiento de cada turno).
- Uso de herramientas (tool calling / function calling) mediante el parser qwen3_coder y auto-selección de herramientas en vLLM.
- Ejecución de agentes multi-paso con trayectorias de mini-swe-agent, incluyendo lectura y ejecución de scripts auxiliares (skills).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), heredadas del codificador de visión no entrenado.
- Soporte de contexto largo de hasta 262.144 tokens, adecuado para trayectorias de agente extensas.
- Capacidades multilingües: no disponibles (no especificadas por el autor).

## Casos de uso

- Investigación sobre SFT de uso de skills: sirve como punto de comparación controlada frente a otros tamaños y datasets en estudios sobre datos de trayectorias de agente, ya que la receta es idéntica y solo cambian los datos.
- Agentes de ingeniería de software: el modelo está entrenado sobre trayectorias de mini-swe-agent, por lo que puede emplearse para reproducir flujos de resolución de tareas con lectura de archivos de instrucciones y ejecución de scripts auxiliares.
- Automatización de tareas con tool calling: integrable en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder` para pipelines que requieran llamadas a funciones estructuradas.
- Procesamiento de trayectorias largas: su contexto de 262.144 tokens permite manejar conversaciones multi-turno con razonamiento acumulado sin truncar, útil en entornos de agente con historial extenso.
- Evaluación de generalización de skills: al no haberse evaluado aún, puede usarse para medir su comportamiento en SkillsBench o Skill-Use-Bench (sin solapamiento con el set de entrenamiento según el autor).
- Base para posteriores ajustes: al ser un checkpoint Apache 2.0 con la misma interfaz que el base, puede servir de punto de partida para RLHF, DPO o ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo "no ha sido evaluado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9.653.104.368 parámetros, en bf16 requiere aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV para contexto largo.
- GPU recomendadas: el entrenamiento usó 8 × H200; para inferencia se recomiendan GPU con memoria suficiente para el contexto de 262.144 tokens (A100 80 GB, H100 80 GB, H200).
- GPU de consumo: no cabe en GPU de consumo típicas en bf16 con contexto completo; requeriría cuantización (no especificada por el autor) y reducir la longitud de contexto.
- Opciones de despliegue: transformers, vLLM y SGLang (el autor indica que carga igual que el base). Comando de ejemplo: `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-SkillGym-s512-SFT-3ep | 9,65B | 262.144 | Apache 2.0 | Hugging Face | SFT sobre 512 trayectorias de SkillGym, sin evaluar |
| Qwen/Qwen3.5-9B (base) | 9,65B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de skills |
| Otros modelos de la comparación SkillGym | no disponible | no disponible | no disponible | no disponible | El autor menciona una comparación controlada por tamaño y datos, pero no detalla los modelos |

No se dispone de datos de benchmarks para comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada; el autor indica explícitamente que no ha sido evaluado.
- Sesgos conocidos: no disponibles (no documentados por el autor).
- Riesgo de alucinación: no cuantificado; al ser un SFT sobre trayectorias de agente, puede generar llamadas a herramientas o razonamientos plausibles pero incorrectos.
- Limitaciones de contexto: aunque el contexto es de 262.144 tokens, el entrenamiento se realizó sobre trayectorias con máximo de 175,2k tokens; el comportamiento más allá de esa longitud no está validado.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B.
- Caveat de producción: el modelo solo se entrenó sobre 512 trayectorias (subconjunto del 8% del set completo de 6.092), lo que limita la cobertura de dominios; además, el codificador de visión y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se han adaptado al uso de skills.
- El checkpoint corresponde solo a la época 3 (paso 96); no se guardaron épocas intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-9B-SkillGym-s512-SFT-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/reasonwang/skillgym-sft
