# ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40

## Resumen

qwen3-1.7b-calc-gsm8k-sft40 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario ichovpanTT. El objetivo no es maximizar la precision aritmetica, sino ensenar al modelo un formato concreto de razonamiento con llamadas a herramienta: pensar dentro de etiquetas think, invocar una herramienta `calculator` en cada paso aritmetico y emitir la respuesta final como `<answer>N</answer>`. Se trata, por tanto, de un checkpoint intermedio pensado como punto de partida para un entrenamiento posterior con GRPO.

El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones) y se distribuye en safetensors en bf16, con un tamano de repositorio de 3,5 GB. Fue entrenado durante solo 40 pasos sobre el split de entrenamiento del dataset MU-NLPC/Calc-gsm8k, aplicando LoRA r=32 sobre todas las capas lineales y fusionando despues los adaptadores en los pesos base.

Su relevancia es metodologica mas que de producto: demuestra que un SFT muy corto basta para instalar el formato de tool calling correcto (94% de uso adecuado de herramienta) y que ese formato es un buen punto de arranque para RL, ya que el GRPO posterior duplica la precision (39,6% a 78,6% en Calc-gsm8k test). No es un modelo para produccion general, sino una pieza de un pipeline de entrenamiento reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima usada en entrenamiento; el contexto nativo del base no se detalla en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos bf16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only denso de 1,7 mil millones de parametros. Sobre el se aplico un SFT con TRL `SFTTrainer` usando LoRA con r=32 y alpha=64 en todas las capas lineales, con perdida calculada solo sobre los turnos del asistente. El entrenamiento consistio en 40 pasos con batch efectivo de 16 (8 x acumulacion de gradiente 2), es decir, 640 ejemplos, con learning rate 2e-4, longitud maxima 2048 y semilla 42. La perdida final de entrenamiento fue 0,413 (0,264 en el ultimo paso) y la de evaluacion 0,261.

Los datos provienen de MU-NLPC/Calc-gsm8k (split de entrenamiento, 7.273 ejemplos), transformados para que cada paso `<gadget>` se convierta en un turno del asistente con etiquetas think y `<tool_call>`, cada `<output>` en un turno de herramienta y cada `<result>` en `<answer>N</answer>`. Una innovacion tecnica destacable es el tratamiento de tokens especiales: cada etiqueta de formato es un token unico, `<answer>` y `</answer>` se anadieron en filas libres de la matriz de embeddings, y las filas de embedding de las etiquetas de chat y herramienta (no entrenadas en el modelo base) se entrenaron con learning rate 1e-3 y lm_head atado. El numero de pasos se eligio tras un barrido de 20 a 100 pasos, observando que el uso correcto de herramienta se estabiliza en el 94% a partir de los 40 pasos.

## Capacidades

- Generacion de texto y razonamiento paso a paso en ingles, con modo de pensamiento delimitado por etiquetas think.
- Tool calling / function calling en el formato estandar de chat de Qwen3, con llamadas a una herramienta `calculator` que acepta numeros, `+ - * /`, parentesis y signo unario.
- Razonamiento multi-turno con agentes: el bucle genera hasta `<|im_end|>`, ejecuta el `<tool_call>`, anade el `<tool_response>` y repite hasta que aparece `<answer>`.
- Resolucion de problemas aritmeticos de tipo GSM8K y GSM-hard (esta ultima con numeros de 7 a 8 digitos) mediante descomposicion en pasos con calculadora.
- Salida estructurada: respuesta final encapsulada en `<answer>N</answer>`, facil de parsear.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni otros modos.

## Casos de uso

- Punto de partida para RL: es el checkpoint inicial disenado para GRPO; un equipo que quiera reproducir el pipeline puede arrancar aqui y entrenar 300 pasos para pasar del 39,6% al 78,6% en Calc-gsm8k test.
- Investigacion de formatos de tool calling: sirve para estudiar como un SFT de solo 640 ejemplos instala un formato de llamada a herramienta con 94% de uso correcto y 95% de formato valido.
- Generacion de datos sinteticos de razonamiento aritmetico: sus trazas con etiquetas think y llamadas a calculadora pueden usarse como semillas para destilar o filtrar datos de entrenamiento.
- Evaluacion de infraestructura de inferencia: al ser pequeno (1,7B en bf16), es util para validar bucles de agente con tool calling en vLLM, TGI o transformers antes de escalar a modelos mayores.
- Prototipado de asistentes matematicos con verificacion externa: el patron de delegar cada operacion en una calculadora reduce errores de calculo en comparacion con la generacion directa, aunque la precision global del checkpoint sigue siendo baja (39,6%).
- Docencia y demostraciones: permite ilustrar en un taller el ciclo completo base, SFT corto y RL con recompensas verificables sobre un modelo que cabe en una sola GPU.

## Benchmarks y rendimiento

Validacion (200 preguntas x 4 muestras, temperatura 1,0):

| Pasos SFT | Precision | Uso correcto de herramienta | Todos los pasos via calculadora | Formato correcto |
|---|---|---|---|---|
| 0 (base) | 12,5% | 0% | 0% | 0% |
| 40 (este modelo) | 47,0% | 94,0% | 76,0% | 95,0% |

Test (pass@1 sobre 1.319 preguntas, 16 muestras por pregunta):

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 72,9% | 27,9% |
| Qwen/Qwen3-1.7B-Base, zero-shot | 31,9% | 13,9% |
| Base + SFT 40 (este modelo) | 39,6% | 22,5% |
| Base + SFT 40 + GRPO 300, en Tenstorrent | 78,6% | 48,6% |
| Base + SFT 40 + GRPO 300, referencia NVIDIA (TRL, LoRA) | 76,7% | 49,4% |

El pass@16 de este modelo es 90,0% en Calc-gsm8k test y 65,9% en gsm-hard. Metodo de evaluacion: temperatura 1,0, top-k 32, maximo 1.024 tokens generados y 16 turnos por muestra; una muestra es correcta si el numero de `<answer>` coincide con la respuesta gold o, si no hay `<answer>`, si coincide el ultimo numero del texto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB en bf16 (1,72B parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para inferencia con contexto de 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o L40S para servir en produccion con concurrencia; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 en adelante y equivalentes.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF, que el autor no publica.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calc-gsm8k test | gsm-hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40 | 1,72B | 2048 (entrenamiento) | 39,6% | 22,5% | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | 31,9% | 13,9% | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (post-entrenado) | 1,72B | no disponible | 72,9% | 27,9% | apache-2.0 | Hugging Face |
| ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300 | 1,72B | 2048 (entrenamiento) | 78,6% | 48,6% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es solo la etapa SFT: ensena el formato, no la precision. Su 39,6% en Calc-gsm8k test queda por debajo del 72,9% del Qwen3-1.7B post-entrenado sin herramientas.
- Riesgo alto de alucinacion aritmetica y de saltarse la calculadora: solo el 76% de las muestras usan la herramienta en todos los pasos.
- El uso previsto es como checkpoint intermedio para GRPO; desplegarlo directamente en produccion no esta justificado por sus resultados.
- Solo soporta ingles segun la model card.
- La calculadora acepta numeros, `+ - * /`, parentesis y signo unario, pero no `**`; expresiones fuera de ese subconjunto fallaran.
- La longitud de contexto practica documentada es de 2048 tokens; no se detalla el contexto nativo del modelo base.
- No se publican cuantizaciones GGUF ni otros formatos, lo que limita el despliegue en entornos sin soporte bf16.
- No se documentan sesgos especificos; al derivar de Qwen3-Base, hereda los sesgos del corpus de entrenamiento original, no analizados en la model card.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias de calidad para ese fin.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Modelo GRPO derivado: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo Qwen3-1.7B post-entrenado: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/MU-NLPC/Calc-gsm8k
