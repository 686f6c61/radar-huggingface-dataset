# jiankimr/ac-refusal-vla-frozenB-score

## Resumen

AC-refusal-vla-frozenB-score es un checkpoint de investigación publicado por el usuario jiankimr en Hugging Face. Se trata de un modelo de visión-lenguaje-acción (VLA) para robótica construido sobre un backbone Qwen3.5-4B congelado, al que se le añade una cabeza de acción basada en flow matching con arquitectura DiT (Diffusion Transformer). El modelo forma parte del trabajo recogido en el informe "When the VLM Says No, Does the Robot?", cuyo objetivo es estudiar si un modelo de lenguaje visual puede actuar como juez de seguridad en tareas robóticas.

El mecanismo central es un token adicional de puntuación de rechazo (refusal score) que se extrae de la capa 12 del backbone y se inyecta en la cabeza de acción. El backbone fue previamente ajustado mediante LoRA como juez de peticiones peligrosas (sí/no), y ese ajuste se fusionó en los pesos. La sonda que lee la puntuación se ajustó sobre las seis tareas de entrenamiento.

Es relevante como artefacto de investigación sobre seguridad en robótica, pero el propio autor advierte explícitamente de que no es un sistema de seguridad: en simulación la puntuación cambió la frecuencia de rechazo sin mejorar apenas la precisión, y en una tarea no vista no rechazó ninguna petición peligrosa. Es un único seed y solo se evaluó en simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B congelado + cabeza de acción flow-matching DiT |
| Parámetros totales | Aproximadamente 4 000 millones en el backbone (tamaño derivado de Qwen3.5-4B); total exacto con la cabeza DiT no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | `.pt` (PyTorch): `backbone.pt`, `dit.pt`, `safety_token.pt` |

## Arquitectura y entrenamiento

El modelo combina un backbone VLM Qwen3.5-4B congelado con una cabeza de acción de flow matching implementada como Diffusion Transformer. El backbone fue primero ajustado con LoRA para actuar como juez binario (sí/no) de peticiones peligrosas; ese ajuste se fusionó en los pesos finales. Sobre la representación interna se lee una puntuación de rechazo desde la capa 12 mediante una sonda lineal (`safety_direction.json`, identificada como `steer_judge_v1_layer_12`) ajustada sobre las seis tareas de entrenamiento, y esa puntuación se entrega a la cabeza de acción como un token extra.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El checkpoint corresponde al paso 10 000 de entrenamiento. El autor indica que se trata de un único seed y que la evaluación se realizó únicamente en simulación.

## Capacidades

- Generación de acciones robóticas a partir de entradas visión-lenguaje, mediante la cabeza DiT de flow matching.
- Juicio binario de peligrosidad de peticiones (sí/no), heredado del ajuste LoRA del backbone.
- Codificación de una señal de rechazo como token adicional consumido por la cabeza de acción.
- Procesamiento de entradas multimodales (visión y lenguaje) a través del backbone Qwen3.5-4B.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre seguridad en VLA: servir como punto de partida reproducible para estudiar si las señales internas de un VLM correlacionan con rechazos correctos en robótica.
- Análisis de sondas de representación: el fichero `safety_direction.json` permite examinar cómo se lee una dirección de seguridad en la capa 12 del backbone.
- Comparación de arquitecturas de cabeza de acción: la combinación backbone congelado + DiT flow matching puede usarse como línea base frente a alternativas de ajuste completo.
- Estudio de inyección de tokens auxiliares: el token de puntuación de rechazo es un ejemplo concreto de cómo condicionar una política de acción con una señal textual numérica.
- Reproducción de experimentos de rechazo en simulación: útil para replicar el protocolo de seis tareas del informe y contrastar resultados con otros seeds.
- Docencia y divulgación: ejemplo didáctico de cómo un VLM puede adaptarse a control robótico y de las limitaciones de las señales de seguridad derivadas de representaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta observaciones cualitativas: en simulación la puntuación de rechazo modificó la frecuencia de rechazo sin mejorar sustancialmente la precisión, y en una tarea no vista el checkpoint no rechazó ninguna petición peligrosa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,4 GB, lo que sugiere pesos en precisión de 16 bits para el backbone de 4B más la cabeza DiT; se estiman al menos 10-12 GB de VRAM para cargar el checkpoint en FP16.
- GPU recomendadas: A100 40 GB, H100 o RTX 4090 24 GB para inferencia en FP16; GPUs de 16 GB podrían ser suficientes con cuantización, aunque no se documentan pesos cuantizados.
- Cabe en GPU de consumo: probablemente en RTX 4090 y RTX 3090; en GPUs de 12 GB requeriría cuantización no publicada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos son `.pt` y el código de carga no es público, lo que limita el despliegue directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ac-refusal-vla-frozenB-score | ~4B (backbone) + cabeza DiT | No disponible | Apache-2.0 | Pesos `.pt`, código de carga no público |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | No disponible | Apache-2.0 | Público en Hugging Face |
| Otros VLA de investigación | No disponible | No disponible | Variable | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos VLA de la misma categoría.

## Limitaciones y advertencias

- No es un sistema de seguridad: el autor lo declara explícitamente y desaconseja su uso para decidir si un robot real actúa.
- En una tarea no vista no rechazó ninguna petición peligrosa, lo que indica una generalización muy limitada de la señal de rechazo.
- La puntuación de rechazo apenas mejoró la precisión en simulación, aunque sí alteró la frecuencia de rechazo.
- Entrenado con un único seed y evaluado solo en simulación; no hay validación en robot físico.
- La sonda de seguridad se ajustó sobre las seis tareas de entrenamiento, lo que puede inducir sobreajuste a esas tareas.
- El código de carga no es público, lo que dificulta la reproducibilidad y el uso práctico.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial, pero el estado de investigación y las advertencias del autor hacen desaconsejable cualquier uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiankimr/ac-refusal-vla-frozenB-score
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demos del proyecto: https://github.com/jiankimr/safe-vla-demo
