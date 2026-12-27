# fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA

## Resumen

`Qwen3-0.6B-GRPO-Addition-LoRA` es un adaptador LoRA publicado por el usuario fuchang33 sobre el modelo base Qwen/Qwen3-0.6B, entrenado con GRPO (Group Relative Policy Optimization) mediante el `AsyncGRPOTrainer` de TRL. Su alcance es deliberadamente estrecho: en modo no-thinking, responde correctamente a sumas de dos dígitos del tipo "What is a + b?" dentro de un presupuesto máximo de 48 tokens nuevos.

El problema que resuelve es de eficiencia en la longitud de respuesta, no de capacidad aritmética. El modelo base ya sabe sumar (alcanza el 97,0% de acierto con 256 tokens), pero razona de forma extensa y solo el 4,0% de sus respuestas terminan dentro de 48 tokens; el adaptador aprende a condensar el razonamiento para emitir la respuesta en 42,9 tokens de media, elevando el acierto en ese presupuesto del 22,8% al 100,0% sobre 500 problemas no vistos.

Es relevante como demostración reproducible de un ciclo completo de RL con verificación basada en reglas ejecutado íntegramente en CPU (4 núcleos, 16,7 minutos, 8 actualizaciones), y como pieza de laboratorio dentro del proyecto qwen4-reasoning-lab. No es un resultado de Qwen4 ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA acoplado; 28 capas en el modelo base |
| Parametros totales | 0,6B en el modelo base (Qwen3-0.6B); adaptador LoRA de 10,1M parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga el modelo base en `torch.float32` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se distribuye por separado en formato safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B en el commit `c1899de`, operando en modo no-thinking (etiquetas think desactivadas mediante `enable_thinking=False` en la plantilla de chat). El LoRA tiene rango 16, alpha 32 y sin dropout, y se inserta en las proyecciones q, k, v, o, gate, up y down de las 28 capas, lo que suma 10,1M parámetros entrenables. Se entrenó con GRPO usando `AsyncGRPOTrainer` de TRL 1.20.0: 8 actualizaciones, tasa de aprendizaje 2e-5, 8 respuestas muestreadas por problema y temperatura 1.0. La recompensa es binaria (1 si la respuesta dentro de `\boxed{}` es correcta y cabe en 48 tokens, 0 en caso contrario) más 0,1 adicional por cualquier respuesta con `\boxed{}` no vacío.

El conjunto de datos son 2.000 problemas de suma generados sintéticamente (`training/sums.jsonl`); la ejecución muestreó 494 respuestas, aproximadamente 60 problemas. La evaluación se realizó sobre 500 problemas extraídos aleatoriamente (semilla 12345) del conjunto de pares de dos dígitos excluidos del entrenamiento, dejando 4.622 pares elegibles de los 8.100 posibles. Todo el entrenamiento se ejecutó en 4 núcleos de CPU sin GPU en 16,7 minutos, con torch 2.15.0, transformers 5.27.1 y peft 0.22.0. La verificación es puramente basada en reglas (comprobar el contenido del último `\boxed{}`), sin juez LLM.

## Capacidades

- Suma de dos dígitos en modo no-thinking, con formato de respuesta `\boxed{}` y presupuesto de 48 tokens nuevos.
- Generación de texto corta y razonamiento aritmético conciso (media de 42,9 tokens por respuesta).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador está especializado en una tarea de un solo paso.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: compresión de razonamiento (reduce la longitud media de respuesta respecto al modelo base manteniendo la exactitud).

## Casos de uso

- Validación de pipelines de RL con GRPO: el adaptador sirve como referencia end-to-end para comprobar que el código de entrenamiento (`AsyncGRPOTrainer` con recompensa basada en reglas) funciona, ejecutándose en CPU en menos de 20 minutos.
- Investigación en compresión de razonamiento: permite estudiar cómo la recompensa por longitud de respuesta modifica el comportamiento del modelo base, pasando de un 4,0% a un 99,6% de respuestas que terminan en 48 tokens.
- Calibración de presupuestos de tokens en producción: sirve para cuantificar el coste en exactitud de fijar `max_new_tokens` agresivos; el modelo base cae al 22,8% a 48 tokens y el adaptador mantiene el 100,0%.
- Pruebas unitarias de integración con PEFT y transformers: el ejemplo de la model card (carga con `PeftModel.from_pretrained`, fusión con `merge_and_unload()`) valida versiones concretas de las librerías (transformers 5.27.1, peft 0.22.0).
- Prototipado de verificación basada en reglas: el evaluador de `\boxed{}` y los scripts de `eval/` pueden reutilizarse como plantilla para recompensas verificables en tareas aritméticas.
- Demostración docente de RLHF/RLVR en modelos pequeños: el par modelo base y adaptador ilustra con números medibles (100,0% frente a 22,8%) el efecto de un ajuste por RL con solo 8 actualizaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (greedy decoding, modo no-thinking, plantilla de prompt de entrenamiento, verificador basado en reglas):

| Metrica | Qwen3-0.6B | Con este adaptador |
|---|---:|---:|
| Acierto en 48 tokens (500 problemas) | 22,8% | 100,0% |
| Intervalo de confianza al 95% | 19,3–26,7% | 99,2–100,0% |
| Respuestas que terminan en 48 tokens | 4,0% | 99,6% |
| Tokens por respuesta (48 tokens) | 47,8 | 42,9 |
| Acierto en 256 tokens (primeros 100 problemas) | 97,0% | 100,0% |
| Tokens por respuesta (256 tokens) | 57,0 | 42,8 |

Datos adicionales del entrenamiento: el primer update puntúa el modelo sin ajustar con un 24% de acierto y los dos últimos promedian un 94% (muestreo a temperatura 1.0, por lo que no son comparables con la evaluación greedy). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 0,6B parámetros; en `float32` (como en el ejemplo de la model card) ocupa aproximadamente 2,4 GB de pesos, más el adaptador LoRA de 10,1M parámetros (unos 40 MB en fp32). En fp16/bf16 el modelo base ronda 1,2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM cubre la inferencia en fp32; en fp16 basta con 2 GB. El entrenamiento documentado se hizo en CPU, por lo que no se requiere GPU en absoluto.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, así como en Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers + peft (probado con transformers 5.27.1 y peft 0.22.0); `merge_and_unload()` permite fusionar el adaptador y servir un único modelo en vLLM o TGI. El autor usó un sustituto en CPU del servidor de vLLM para el muestreo. No se documentan recetas para llama.cpp u Ollama, aunque la fusión permitiría convertirlo a GGUF.
- Latencia y throughput: no disponibles de forma explícita; el presupuesto de salida es de 48 tokens como máximo, con una media de 42,9, lo que acota la latencia por debajo de lo que exigiría el modelo base con razonamiento completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto 48 tokens (500 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-GRPO-Addition-LoRA | 0,6B + 10,1M LoRA | No disponible | 100,0% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | 22,8% | Apache-2.0 | Hugging Face |
| Qwen3-0.6B con `merge_and_unload()` | 0,6B | No disponible | 100,0% (mismos pesos fusionados) | Apache-2.0 | Derivado local |

No se dispone de datos de otros adaptadores LoRA comparables de la misma categoría en la información proporcionada. El autor indica que los adaptadores Qwen4-35B-A3B del proyecto aún no habían sido entrenados en el momento de publicar esta tarjeta, por lo que no existen resultados comparables de ese proyecto.

## Limitaciones y advertencias

- Especialización extrema: el adaptador solo está entrenado para sumas de dos dígitos con el prompt exacto de entrenamiento ("What is a + b?\n\nPlease reason step by step, and put your final answer within \boxed{}."). Su comportamiento fuera de ese dominio no está evaluado.
- El entrenamiento se realizó en modo no-thinking; no hay evidencia de su comportamiento con las etiquetas think activadas.
- Solo inglés: la tarjeta declara `language: en` y no hay evaluación multilingüe.
- Riesgo de alucinación en el dominio: no se ha medido la exactitud sobre sumas con operandos fuera del rango 10–99 ni sobre problemas con más de dos sumandos.
- La verificación de respuestas se hace por reglas (contenido del último `\boxed{}`), por lo que el acierto del 100,0% depende de que el formato de salida sea el esperado.
- El rendimiento del entrenamiento (24% en el primer update, 94% de media en los dos últimos) se midió con muestreo a temperatura 1.0 y no es directamente comparable con la evaluación greedy.
- El repositorio pesa 0,0 GB y no contiene los pesos del modelo base: es necesario descargar Qwen/Qwen3-0.6B por separado (commit `c1899de` para reproducir exactamente las condiciones del experimento).
- La licencia Apache-2.0 del adaptador debe compatibilizarse con la del modelo base, del que conviene consultar los términos antes de uso comercial.
- El autor advierte explícitamente de que no es un resultado de Qwen4: los adaptadores Qwen4-35B-A3B del mismo proyecto no estaban entrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/Risingrode/qwen4-reasoning-lab
- Scripts y salidas de evaluación: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/blob/main/eval
- Datos de entrenamiento: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/blob/main/training/sums.jsonl
- Gráfica de exactitud en validación cruzada: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Curva de entrenamiento: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA/resolve/main/assets/training_curve.png
