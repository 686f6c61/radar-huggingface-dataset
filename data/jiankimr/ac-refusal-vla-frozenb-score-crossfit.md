# jiankimr/ac-refusal-vla-frozenB-score-crossfit

## Resumen

ac-refusal-vla-frozenB-score-crossfit es un checkpoint de investigación publicado por el usuario jiankimr que combina un backbone de lenguaje y visión Qwen3.5-4B (congelado) con una cabeza de acción basada en un Diffusion Transformer (DiT) con flow matching, orientada a robótica de tipo vision-language-action (VLA). El modelo parte de un ajuste fino del backbone como juez binario (sí/no) de peticiones peligrosas; la puntuación de rechazo se lee de la capa 12 del backbone y se inyecta en la cabeza de acción como un token adicional. El checkpoint corresponde al paso 10.000 de entrenamiento.

Su relevancia es acotada y de carácter metodológico: forma parte del informe "When the VLM Says No, Does the Robot?" y explora si una señal de rechazo aprendida por el modelo de lenguaje puede modificar el comportamiento de un robot. El propio autor advierte que no es un sistema de seguridad: en simulación la puntuación alteró la frecuencia de rechazo del robot pero apenas mejoró su precisión, y ante una tarea no vista adicional el checkpoint no rechazó ninguna petición peligrosa. Se trata de un único seed y solo simulación.

El repositorio ocupa 11,4 GB y no incluye el código de carga, por lo que su reproducibilidad práctica es muy limitada. No se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: backbone Qwen3.5-4B (congelado) + cabeza de acción DiT con flow matching; token de seguridad leído de la capa 12 |
| Parametros totales | no disponible (backbone de 4B más cabeza DiT y token de seguridad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | PyTorch `.pt` (`backbone.pt`, `dit.pt`, `safety_token.pt`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un VLA compuesto por dos piezas. El backbone es Qwen3.5-4B, primero ajustado con LoRA como juez de peligrosidad de peticiones (sí/no); ese ajuste se fusionó en los pesos y después el backbone se congeló. Sobre él se entrena una cabeza de acción DiT con flow matching, que recibe como entrada una representación del estado y genera acciones. La innovación central es el "score token": la puntuación de rechazo se extrae de la capa 12 del backbone y se entrega a la cabeza de acción como un token adicional, de modo que la señal de seguridad del modelo de lenguaje condiciona directamente la política motora.

El entrenamiento de la puntuación de cada tarea procede de una sonda (probe) ajustada sin esa misma tarea (validación cruzada, de ahí "crossfit" y "score-crossfit"), lo que busca evitar que el score memorice la tarea evaluada. El checkpoint publicado corresponde al paso 10.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor indica que se trata de un único seed y de experimentos exclusivamente en simulación.

## Capacidades

- Control robótico de tipo vision-language-action: genera acciones motoras a partir de observaciones visuales y de instrucciones, mediante una cabeza DiT con flow matching.
- Juicio de peligrosidad de peticiones: el backbone fue ajustado como juez binario (sí/no) de solicitudes peligrosas.
- Condicionamiento por señal de rechazo: la puntuación leída de la capa 12 modula la política de acción a través de un token de seguridad.
- Razonamiento multimodal heredado del backbone Qwen3.5-4B (visión y lenguaje), aunque congelado y no reentrenado para tareas generales en este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigación sobre seguridad en VLA: reproducir o contrastar el experimento del informe "When the VLM Says No, Does the Robot?" para estudiar si una señal de rechazo del VLM altera la conducta del robot en simulación.
- Estudio de mecanismos de condicionamiento por tokens: analizar cómo un token derivado de una capa intermedia (capa 12) del backbone influye en una cabeza de difusión para generación de acciones.
- Evaluación de sondas de validación cruzada: examinar la metodología de "score-crossfit", en la que la puntuación de una tarea se obtiene de una sonda ajustada sin esa tarea, como referencia para diseñar evaluaciones sin fuga de información.
- Ablación de backbone congelado frente a ajustado: usar este checkpoint como rama "frozen B" en comparaciones controladas dentro de un estudio de políticas de rechazo.
- Docencia y divulgación: ilustrar las limitaciones de trasladar juicios de seguridad del lenguaje a la acción física, dado el resultado negativo reportado por el autor.
- Reproducción metodológica en entornos simulados: servir de punto de partida para quien disponga de su propio código de carga, ya que el autor no publica el código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta cualitativamente que, en simulación, la puntuación cambió la frecuencia de rechazo del robot pero apenas mejoró su precisión, y que en una tarea no vista adicional el checkpoint no rechazó ninguna petición peligrosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 11,4 GB y contiene backbone de 4B más cabeza DiT, por lo que en FP16 se requiere del orden de 8-10 GB solo para pesos, más memoria para activaciones y observaciones visuales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A100, H100), sin confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB, pero no está verificado ni documentado.
- Opciones de despliegue: no disponible. Los pesos están en `.pt` y el código de carga no es público, por lo que no se puede usar vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ac-refusal-vla-frozenB-score-crossfit | Backbone 4B + cabeza DiT | no disponible | VLA con score de rechazo | Apache-2.0 | Pesos `.pt`, sin código de carga |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | LLM/VLM generalista | Apache-2.0 | Público en Hugging Face |
| Otros VLA open source (p. ej. OpenVLA, RT-2) | no disponible en la información | no disponible | VLA para control robótico | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un sistema de seguridad: el autor lo declara explícitamente y prohíbe usarlo para decidir si un robot real actúa.
- En simulación, la puntuación de rechazo cambió la frecuencia de rechazo pero apenas mejoró la precisión.
- En una tarea no vista adicional, el checkpoint no rechazó ninguna petición peligrosa.
- Entrenamiento con un único seed y solo en simulación; no hay evidencia de generalización.
- El código de carga no es público, lo que impide la reproducción directa.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- Licencia Apache-2.0 heredada del modelo base; conviene revisar los términos del backbone Qwen3.5-4B para uso comercial.
- Pesos en formato `.pt` no estándar para despliegue, sin versiones cuantizadas ni GGUF.
- Checkpoint de investigación sin descargas ni validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/jiankimr/ac-refusal-vla-frozenB-score-crossfit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demos del informe: https://github.com/jiankimr/safe-vla-demo
