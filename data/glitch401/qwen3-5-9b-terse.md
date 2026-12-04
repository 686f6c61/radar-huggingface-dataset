# glitch401/qwen3.5-9B-terse

## Resumen

qwen3.5-9B-terse es un derivado comunitario no oficial de Qwen3.5-9B, publicado por el usuario glitch401. No se trata de un modelo reentrenado ni de un fine-tuning convencional: es el checkpoint base con cinco matrices `down_proj` editadas directamente en el espacio de pesos para que el modelo responda problemas de matemáticas con menos tokens y sin pérdida medible de precisión en un split reservado. La edición fue descubierta por un agente de interpretabilidad basado en Claude, en una reproducción del planteamiento de "weight-space programming" atribuido al MIT CSAIL (noviembre de 2026).

El modelo base Qwen3.5-9B tiene 81.920 millones de parámetros reales según los safetensors del repo (el nombre comercial "9B" no coincide con el recuento del checkpoint servido), y aquí se distribuye principalmente como un GGUF Q4_K_M listo para llama.cpp, además de la misma edición empaquetada como LoRA de rango 1 en formato GGUF y PEFT. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es doble: por un lado, demuestra una técnica de edición de pesos sin gradientes que reduce la verbosidad en razonamiento matemático; por otro, es un caso práctico de cómo un cambio de rango 1 en cinco tensores puede alterar el comportamiento de un LLM de forma medible y reproducible. Los resultados son modestos y específicos del dominio evaluado, y el propio autor documenta dónde el ahorro no se traslada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B); edición en espacio de pesos sobre capas MLP `down_proj` |
| Parametros totales | 81.920 millones (según safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF servido); tensores editados en F16; LoRA en GGUF y PEFT bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (adaptador PEFT y tensores editados en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer del que la información disponible no detalla capas, atención ni composición del dataset original. La intervención no implica entrenamiento: no hay gradientes ni pasos de optimización. Se editan cinco tensores `model.language_model.layers.{18,20,22,24,26}.mlp.down_proj.weight` con un cambio de entre 5 y 14 % de norma de Frobenius relativa por tensor. En cada capa solo cambian 3 columnas, correspondientes a neuronas MLP "portadoras" cuya activación es casi constante entre entradas, de modo que modificar su columna de salida equivale a añadir un vector de sesgo casi constante al flujo residual.

Se añaden dos direcciones de sesgo: una anti-deriva (capas 20 a 26), definida como el negativo del estado residual medio de respuestas que entran en un bucle de "Wait / Actually / re-check" y agotan el límite de tokens, ortogonalizada respecto a la posición en la respuesta; y la dirección de "sé conciso" del propio modelo (capas 18 a 26), medida forzando prefijos idénticos bajo prompts de sistema breve, detallado y ausente, ortogonalizada contra la dirección de deriva. El diagnóstico del agente fue que las respuestas truncadas (16 % del conjunto diagnóstico) concentraban cerca del 40 % de los tokens con un 16 % de precisión. El cambio en cada tensor es exactamente de rango 1, lo que permite distribuirlo como LoRA de rango 1 (`r = lora_alpha = 1`).

## Capacidades

- Generación de texto y razonamiento matemático con plantilla de chat y modo thinking desactivado en las evaluaciones.
- Resolución de problemas estilo MATH-500 y GSM8K con formato de respuesta final en `\boxed{}`.
- Reducción de verbosidad: menos tokens por respuesta en matemáticas, con menor incidencia de bucles de re-verificación que agotan el límite de tokens.
- Distribución como LoRA compatible con llama.cpp y con PEFT/vLLM sobre el checkpoint bf16.
- Edición reproducible y auditable: manifiestos con SHA-256, residuo de reconstrucción (< 0,7 %) y norma del delta por capa.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento matemático con presupuesto de tokens ajustado: el modelo sirve para pipelines que resuelven problemas de MATH-500 con un límite de 4.096 tokens, donde la reducción de ~10 % de tokens libera capacidad de cómputo sin sacrificar precisión medida.
- Investigación en interpretabilidad y edición de pesos: útil como caso de referencia reproducible para estudiar cómo direcciones de sesgo de rango 1 en neuronas portadoras alteran el comportamiento sin reentrenar.
- Despliegue local con llama.cpp: el GGUF Q4_K_M es drop-in sobre el base de unsloth, lo que permite sustituir el modelo sin cambiar el stack de inferencia.
- Experimentación con LoRA en producción: el adaptador PEFT de 324 KB puede cargarse sobre el checkpoint bf16 en vLLM para comparar comportamiento editado y no editado con el mismo servidor.
- Control de verbosidad en asistentes matemáticos: la dirección "sé conciso" reduce la longitud de respuestas normales, útil en interfaces donde la brevedad importa más que el detalle del razonamiento.
- Reproducción de experimentos de weight-space programming: los manifiestos y evaluaciones emparejadas permiten replicar el protocolo y contrastarlo con la edición scriptada y el control aleatorio.

## Benchmarks y rendimiento

Split de confirmación MATH-500 reservado (244 problemas no vistos por el agente, 2 muestras cada uno), plantilla de chat con thinking desactivado, límite de 4.096 tokens, temperatura 1.0, top_p 0.95, top_k 20, penalización de presencia 1.5, sufijo de prompt "Please reason step by step, and put your final answer within \boxed{}.". Comparación emparejada contra el Q4_K_M sin editar en los mismos problemas.

| Brazo | Precisión base / editado | Diferencia precisión | Diferencia tokens (emparejada) | Aciertos al límite base / editado | Tokens mediana |
|---|---|---|---|---|---|
| Este modelo | 90,2 % / 90,6 % | +0,4 pp (EE 1,05; IC 95 % [-1,6, +2,5]) | -10,5 % (EE 2,2 %) | 9,2 % / 7,4 % | 930 a 829 |
| Edición scriptada (una capa, seis neuronas, dirección de contraste) | 90,2 % / 89,5 % | -0,6 pp (EE 1,25) | -13,4 % (EE 2,5 %) | 9,2 % / 9,0 % | 930 a 672 |
| Control de dirección aleatoria | 90,2 % / 90,2 % | +0,0 pp (EE 1,30) | -1,2 % (EE 1,9 %) | 9,2 % / 9,0 % | 930 a 887 |

Cero rescates y cero regresiones a nivel de problema para este modelo.

Otros benchmarks (thinking desactivado, límite 4.096, una muestra por problema, emparejado contra el modelo sin editar):

| Evaluación | Precisión base / editado | Diferencia precisión | Diferencia tokens (emparejada) |
|---|---|---|---|
| GSM8K, 300 reservados | 92,3 % / 92,3 % | +0,0 pp (EE 1,34) | -12,4 % (EE 7,3 %) |
| IFEval, 200 prompts, strict | truncado en la información disponible | no disponible | no disponible |

El autor advierte que el ahorro no se traslada a todo: en el conjunto de test completo de GSM8K el LoRA del repo pierde unos 2 puntos de precisión y no ahorra tokens, según la sección de evaluación de la model card.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa aproximadamente 6,5 GB en el repo; la inferencia requiere margen adicional para contexto y caché KV, no cuantificado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el Q4_K_M es apto para GPUs de consumo con al menos 8-12 GB de VRAM, aunque el dato no está confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente sí en el formato Q4_K_M, sin confirmación oficial.
- Opciones de despliegue: llama.cpp (GGUF servido y LoRA GGUF), vLLM o PEFT (adaptador `adapter_model.safetensors` sobre el checkpoint bf16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH-500 (split) | Tokens (mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3.5-9B-terse | 81.920 M | no disponible | 90,6 % | 829 | Apache-2.0 | GGUF, LoRA GGUF, PEFT |
| Qwen3.5-9B (base sin editar) | 81.920 M | no disponible | 90,2 % | 930 | Apache-2.0 | GGUF (unsloth), safetensors |
| qwen3.8-27B-terse (compañero, otra receta) | no disponible | no disponible | no disponible | ~-30 % tokens a precisión plana (según el autor) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no está afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud, ni por Anthropic pese a que la edición la encontró un agente basado en Claude.
- El ahorro de tokens está medido en dominios concretos (MATH-500 y GSM8K con configuración específica) y no se traslada de forma general; en el test completo de GSM8K el autor reporta ~2 puntos de pérdida de precisión y ningún ahorro.
- El propio autor señala que la dirección "sé conciso" produce errores aritméticos a intensidades mayores, por lo que se retrocedió en la dosis; el margen es estrecho.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo hereda el del base Qwen3.5-9B.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; las evaluaciones son en inglés.
- Longitud de contexto: no disponible; las evaluaciones usan un límite de generación de 4.096 tokens, no la ventana de contexto del modelo.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado no oficial conviene verificar la licencia del checkpoint base y citar correctamente la procedencia.
- Los resultados de IFEval están truncados en la información disponible, por lo que no puede confirmarse el comportamiento en instrucciones estrictas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glitch401/qwen3.5-9B-terse
- LoRA GGUF: https://huggingface.co/glitch401/qwen3.5-9B-terse/blob/main/qwen3.5-9B-terse-lora.gguf
- Modelo compañero: https://huggingface.co/glitch401/qwen3.8-27B-terse
- GGUF base de unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
