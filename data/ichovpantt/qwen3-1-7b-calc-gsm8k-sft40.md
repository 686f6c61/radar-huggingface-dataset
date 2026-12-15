# ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40

## Resumen

`ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40` es un ajuste fino por SFT (supervised fine-tuning) del modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba, publicado por el usuario ichovpanTT. El entrenamiento, de solo 40 pasos con LoRA r=32 fusionado en los pesos, enseña al modelo a razonar paso a paso dentro de etiquetas think y a invocar una herramienta `calculator` en cada operación aritmética, devolviendo la respuesta final como `<answer>N</answer>`. El dataset utilizado es `MU-NLPC/Calc-gsm8k` (7.273 ejemplos de entrenamiento).

El modelo no busca maximizar la precisión por sí mismo, sino fijar el formato de tool calling y el bucle multi-turno que después sirve de punto de partida para un entrenamiento GRPO (publicado aparte como `ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300`). Es relevante como ejemplo reproducible de pipeline SFT → RL para razonamiento aritmético con herramientas externas en un modelo pequeño de 1.700 millones de parámetros, desplegable en hardware modesto.

Con 1.103 descargas y licencia Apache 2.0, el checkpoint está pensado para experimentación e investigación en agentes matemáticos con tool calling, no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado con LoRA r=32 / alpha=64 fusionado en los pesos |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B-Base); el recuento no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max length 2048) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en bf16 safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1.700 millones de parámetros. El ajuste se realizó con TRL `SFTTrainer` usando LoRA r=32 / alpha=64 en todas las capas lineales, con pérdida calculada solo sobre los turnos del asistente. Se ejecutaron 40 pasos con batch 16 (8 × grad-accum 2), lo que equivale a 640 ejemplos, con learning rate 2e-4, longitud máxima 2048 y semilla 42. Los pesos LoRA se fusionaron en el modelo base y se guardaron en bf16 safetensors. El tokenizador incluye la plantilla de chat de entrenamiento y `<|im_end|>` como token EOS.

Cada paso `<gadget>` del dataset `MU-NLPC/Calc-gsm8k` se convirtió en un turno del asistente con etiquetas think y una llamada `<tool_call>`, cada `<output>` en un turno de herramienta y cada `<result>` en `<answer>N</answer>`. Se añadieron tokens especiales para `<answer>` y `</answer>` en filas libres del embedding, y se entrenaron también las filas de embedding de las etiquetas de chat y tool calling (no entrenadas en el modelo base) con lr 1e-3 y lm_head atado. La pérdida final de entrenamiento fue 0.264 (0.413 de media) y la de evaluación 0.261. El número de pasos se eligió tras un barrido de 20 a 100 pasos: a partir de 40 pasos el uso correcto de la herramienta se estabiliza en torno al 94%.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso dentro de etiquetas think.
- Tool calling / function calling mediante el formato estándar de chat de Qwen3: el modelo emite `<tool_call>` con nombre `calculator` y argumentos `{"expression": "..."}`.
- Bucle multi-turno con la herramienta: genera hasta `<|im_end|>`, se ejecuta la llamada, se añade `<tool_response>` y se repite hasta que aparece `<answer>`.
- Calculadora restringida a números, `+ - * /`, paréntesis y signo unario (no admite `**`).
- Formato de respuesta final estructurado como `<answer>N</answer>`.
- Capacidades de agente multi-paso limitadas al bucle de calculadora descrito.
- No dispone de visión, audio ni otras modalidades.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en RL para razonamiento matemático: el checkpoint sirve como punto de partida para GRPO. El autor documenta que GRPO desde este modelo duplica la precisión (39,6% → 78,6% en Calc-gsm8k test y 22,5% → 48,6% en gsm-hard), por lo que es útil como baseline reproducible antes de lanzar entrenamientos con recompensa.
- Evaluación de pipelines de tool calling: permite validar un bucle completo de generación, ejecución de herramienta y realimentación de respuesta en un modelo pequeño, con un formato de chat bien definido y tokens especiales dedicados.
- Prototipado de asistentes aritméticos con verificación externa: en escenarios donde la exactitud numérica importa, el modelo delega cada operación en una calculadora y devuelve el resultado en `<answer>`, lo que facilita la validación programática de la salida.
- Educación e I+D en modelos pequeños: con 1.700 millones de parámetros y pesos bf16, cabe en GPU de consumo para experimentar con SFT y RL sin infraestructura de gran escala.
- Generación de datos sintéticos de trayectorias de tool calling: las trazas generadas (etiquetas think + `<tool_call>` + `<tool_response>` + `<answer>`) pueden usarse para destilar o aumentar datasets de entrenamiento en tareas matemáticas.
- Benchmarking de motores de inferencia: útil para medir latencia y throughput de un modelo de 1,7B con bucle multi-turno en vLLM, TGI o llama.cpp, ya que el patrón de generación es corto y repetitivo.

## Benchmarks y rendimiento

Validación (200 preguntas × 4 muestras, T=1.0):

| Pasos SFT | Precisión | Uso correcto de herramienta | Todos los pasos vía calculadora | Formato correcto |
|---|---|---|---|---|
| 0 (base) | 12,5% | 0% | 0% | 0% |
| 40 (este modelo) | 47,0% | 94,0% | 76,0% | 95,0% |

Conjuntos de test, pass@1 sobre las 1.319 preguntas, 16 muestras por pregunta:

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 72,9% | 27,9% |
| Qwen/Qwen3-1.7B-Base, zero-shot | 31,9% | 13,9% |
| Base + SFT 40 (este modelo) | 39,6% | 22,5% |
| Base + SFT 40 + GRPO 300 en Tenstorrent (`qwen3-1.7b-calc-gsm8k-grpo300`) | 78,6% | 48,6% |
| Base + SFT 40 + GRPO 300, referencia NVIDIA (TRL, LoRA) | 76,7% | 49,4% |

El pass@16 de este modelo es 90,0% en Calc-gsm8k test y 65,9% en gsm-hard. Método de evaluación: temperatura 1.0, top-k 32, máximo 1.024 tokens generados y 16 turnos por muestra; se considera correcta una muestra cuando el número de `<answer>` coincide con la respuesta de referencia o, si no hay `<answer>`, el último número del texto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3090, RTX 4090, A100, H100 son suficientes y sobradas. En cuantización de 4 bits podría caber en GPUs de 4-6 GB, aunque el autor no publica versiones cuantizadas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en bf16; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están mencionados explícitamente en la información disponible, pero el formato safetensors permite convertirlo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El bucle multi-turno con hasta 16 turnos y 1.024 tokens por muestra condiciona la latencia efectiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calc-gsm8k test | gsm-hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40 | 1,7B | No disponible | 39,6% | 22,5% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,7B | No disponible | 31,9% | 13,9% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | No disponible | 72,9% | 27,9% | Apache 2.0 | Hugging Face |
| ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300 | 1,7B | No disponible | 78,6% | 48,6% | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3-1.7B porque la información proporcionada no incluye otros modelos de referencia. El modelo post-entrenado `Qwen/Qwen3-1.7B` supera a este SFT en precisión sin herramientas (72,9% frente a 39,6%), pero este checkpoint está diseñado para ser entrenado con GRPO, etapa tras la cual supera al modelo post-entrenado (78,6% frente a 72,9%).

## Limitaciones y advertencias

- Es solo la etapa SFT: enseña el formato, no la precisión. El autor lo indica explícitamente; la precisión en Calc-gsm8k test es 39,6%, inferior al modelo Qwen3-1.7B post-entrenado sin herramientas.
- El modelo base es de 1.700 millones de parámetros; la capacidad de razonamiento matemático complejo es limitada y depende del bucle con calculadora.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La calculadora acepta únicamente números, `+ - * /`, paréntesis y signo unario; no admite exponenciación (`**`) ni funciones.
- El bucle de inferencia debe gestionarse externamente: generar hasta `<|im_end|>`, ejecutar `<tool_call>`, añadir `<tool_response>` y repetir hasta `<answer>`. Sin este bucle el modelo no produce respuestas correctas.
- Riesgo de alucinación en la respuesta final si el bucle no se implementa correctamente o si el modelo emite `<answer>` antes de completar los pasos.
- No se han publicado datos sobre sesgos del modelo ni sobre comportamiento fuera del dominio aritmético.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B-Base tiene sus propios términos que conviene revisar.
- Los pesos están en bf16; no se publican versiones cuantizadas oficiales, por lo que el despliegue en hardware muy limitado requiere cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo post-entrenado de referencia: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint GRPO derivado: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Dataset: MU-NLPC/Calc-gsm8k (referenciado en la model card; no se proporciona URL directa en la información disponible)
