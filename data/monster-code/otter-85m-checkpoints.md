# Monster-Code/Otter-85M-checkpoints

## Resumen

Otter-85M es un modelo de lenguaje decoder-only de 88,72 millones de parámetros desarrollado por Monster-Code, orientado a chat e instrucciones en inglés. Su rasgo diferencial es que sustituye la atención softmax por un núcleo de atención lineal basado en Gated DeltaNet, con una regla delta que permite escritura y borrado asociativo sobre un estado recurrente de tamaño fijo.

La consecuencia práctica es que la memoria de inferencia no crece con la longitud del contexto: no necesita caché KV y el coste de generar cada token es independiente del texto previo. El estado recurrente ocupa 1.179.648 flotantes (unos 2,4 MB en bf16) de forma constante, lo que permite ejecutar el modelo en una única GPU de consumo o incluso en CPU.

El modelo se publica bajo licencia Apache 2.0 en un repositorio de checkpoints en formato PyTorch (no safetensors ni GGUF), con tokenizador BPE de 32.000 tokens y una ventana de contexto de 2.048 tokens. Está pensado para tareas de razonamiento de formato corto, como problemas aritméticos o intercambios breves de instrucciones, no para conocimiento factual amplio ni generación long-form.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only con Gated DeltaNet (atención lineal con regla delta), 12 bloques |
| Parámetros totales | 88.720.416 (24,58 M de embedding atado + 64,14 M de transformer) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (el repo publica pesos en fp32; la model card indica inferencia en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/otter85m_latest.pt`, state dict en fp32); no se distribuyen safetensors ni GGUF |

Datos adicionales de arquitectura: hidden size de 768, 12 cabezas con key de 64 y value de 128, feed-forward SwiGLU con anchura oculta de 256, normalización RMSNorm pre-norm con normalización de salida con compuerta SiLU, convolución causal depthwise de kernel 4 y sin codificación posicional explícita.

## Arquitectura y entrenamiento

El bloque central es un Gated DeltaNet: en lugar de mantener una caché KV que crece con el contexto, mantiene una matriz de estado recurrente S_t que se actualiza mediante la regla delta `S_t = e^{g_t} S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ`, con salida `o_t = S_tᵀ q_t`. La regla delta escribe un valor y borra la componente de memoria que colisiona con su clave, lo que proporciona recuperación asociativa exacta con estado de tamaño constante. La compuerta `e^{g_t}` aporta un comportamiento de olvido similar al de softmax. El orden posicional se obtiene de la convolución causal de kernel 4 y de la compuerta de decaimiento, sin RoPE ni embeddings posicionales.

El entrenamiento y la generación comparten la misma recurrencia: los lotes de tokens se procesan con un solver paralelo por chunks y los tokens individuales con la actualización de un paso. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se menciona ninguna fase de ajuste por preferencias. La única información de entrenamiento disponible es la estructura del checkpoint, que incluye `train_state` con step y phase, y el optimizador.

## Capacidades

- Generación de texto en inglés con formato de chat e instrucciones.
- Razonamiento paso a paso de formato corto y problemas aritméticos verbales.
- Seguimiento de instrucciones breves en conversaciones de varios turnos.
- Recuperación asociativa de nombres, restricciones y resultados intermedios gracias a la regla delta.
- Generación sin caché KV: prefill una vez y continuación token a token con estado recurrente, con logits idénticos bit a bit respecto a una pasada completa.
- Capacidad de extrapolación de longitud por construcción de la arquitectura (sin embeddings posicionales), aunque el contexto declarado es de 2.048 tokens.
- Sin soporte de tool calling, ejecución de código, recuperación aumentada ni visión.

## Casos de uso

- Asistente de chat en local para una sola GPU o CPU: el estado recurrente constante de ~2,4 MB en bf16 permite servir conversaciones multi-turno sin que la memoria crezca con el historial, algo útil en entornos con VRAM muy limitada.
- Resolución de problemas aritméticos verbales: el modelo está orientado a razonamiento de respuesta corta, por lo que encaja en tareas de tipo GSM8K simplificado o ejercicios escolares de una o dos operaciones.
- Enseñanza e investigación de atención lineal: al incluir la implementación de referencia y el bucle de generación con estado explícito, sirve como banco de pruebas para estudiar Gated DeltaNet frente a transformers clásicos con presupuestos de parámetros equivalentes.
- Generación en streaming con batching por usuario: como cada token cuesta lo mismo independientemente del prefijo, se pueden mantener varios estados recurrentes en paralelo y avanzar cada conversación con un forward pass por token.
- Prototipado de pipelines de instrucciones cortas: clasificación, extracción de campos o reformateo de texto en inglés donde la latencia y el consumo de memoria importan más que la cobertura factual.
- Despliegue en dispositivos periféricos o entornos sin GPU dedicada: con 88,7 M de parámetros y sin caché KV, el modelo puede ejecutarse en CPU con un presupuesto de memoria predecible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 355 MB (88,72 M × 4 bytes); en bf16, unos 177 MB. El estado recurrente añade ~2,4 MB en bf16 (1.179.648 flotantes) y es constante independientemente de la longitud del contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, y también en CPU.
- Opciones de despliegue: el repositorio solo publica pesos PyTorch y una implementación de referencia en un notebook marimo; no se distribuyen pesos en GGUF, por lo que no hay soporte directo documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card destaca que el coste por token es independiente de la longitud del prefijo, pero no aporta cifras medidas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas en la información disponible. Como referencia estructural, el modelo se sitúa en la categoría de modelos pequeños de chat (del orden de 80-100 M de parámetros) con atención lineal recurrente, un nicho poco poblado frente a los transformers pequeños con atención softmax. No se dispone de datos verificados para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Tamaño reducido: la amplitud factual y la escritura long-form están muy por debajo de modelos grandes; está diseñado para tareas de razonamiento con respuestas cortas.
- Contexto limitado a 2.048 tokens; los prompts más largos deben truncarse, no extenderse.
- Sin soporte de tool use, ejecución de código ni recuperación.
- No está ajustado en seguridad: no hay RLHF ni entrenamiento de rechazo, por lo que las salidas reflejan lo que contenía el dataset de ajuste. No debe desplegarse sin salvaguardas.
- Sin embeddings posicionales: longitudes de entrada muy distintas a las vistas en entrenamiento pueden degradar el rendimiento.
- Solo inglés.
- Los pesos se publican únicamente en PyTorch fp32; no hay versiones cuantizadas ni formatos alternativos en el repositorio.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Monster-Code/Otter-85M-checkpoints
- Checkpoint: https://huggingface.co/Monster-Code/Otter-85M-checkpoints/blob/main/checkpoints/otter85m_latest.pt
- Tokenizador: https://huggingface.co/Monster-Code/Otter-85M-checkpoints/blob/main/tokenizer/tokenizer.json
- Configuración: https://huggingface.co/Monster-Code/Otter-85M-checkpoints/blob/main/config.json
