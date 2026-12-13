# Indexnusrefather/Nyx-RP-9B-V2-Preview

## Resumen

Nyx-RP-9B-V2-Preview es un adaptador LoRA de tipo PEFT para roleplay y escritura creativa, desarrollado por el usuario Indexnusrefather y publicado bajo licencia Apache 2.0. Se construye sobre el modelo base Qwen 3.5 9B, en la variante GGUF publicada por Unsloth, y se entrena con el dataset propio DSV-4.1-1017-RP-COT, generado a partir de datos de un modelo profesor que el autor identifica como Deepseek V4.1 1017. El objetivo declarado es ofrecer roleplay de formato largo con voz de personaje consistente y razonamiento previo a la prosa, ejecutable en hardware de gama baja.

La propuesta diferencial es el entrenamiento directo sobre cuantización GGUF dinámica UD-Q3_K_XL de Unsloth, pensada para equipos con 6-8 GB de VRAM. El autor recomienda esa cuantización concreta por ser la empleada durante el ajuste, aunque señala que otras pueden dar mayor calidad. El adaptador incluye etiquetas think en los datos de entrenamiento, de modo que el modelo razona en personaje antes de redactar la respuesta.

El repositorio es un preview con cero descargas y cero likes en el momento de la consulta, y los pesos publicados en safetensors suman 86.556.672 parámetros, un tamaño compatible con un adaptador LoRA y no con un modelo completo de 9B. La model card no detalla la longitud de contexto efectiva, los idiomas más allá del inglés ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5 9B) con adaptador LoRA PEFT |
| Parámetros totales | 86.556.672 (pesos safetensors del adaptador); modelo base de 9B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen 3.5 9B) |
| Tipos de cuantización | GGUF dinámica UD-Q3_K_XL recomendada por el autor; otras cuantizaciones GGUF no especificadas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Optimizador de entrenamiento | Muon |
| Dataset de entrenamiento | Indexnusrefather/DSV-4.1-1017-RP-COT |
| Volumen de datos | más de 100 millones de tokens, una época |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen 3.5 9B, un transformer decoder-only. El autor no describe cambios en la arquitectura base: la innovación está en el procedimiento de ajuste. El entrenamiento se realizó con el optimizador Muon y con la cuantización GGUF dinámica UD-Q3_K_XL de Unsloth como referencia, aprovechando la función de entrenamiento sobre GGUF de Unsloth. Esto implica que el adaptador se ajustó sobre pesos ya cuantizados, lo que explica la recomendación de usar esa misma cuantización en inferencia para reproducir el comportamiento observado en entrenamiento.

Los datos provienen del dataset DSV-4.1-1017-RP-COT, generado con un modelo profesor que el autor denomina Deepseek V4.1 1017. La filosofía del dataset, según la model card, no fue aumentar el número de filas ni usar el profesor más caro, sino ampliar la longitud de cada fila individual. Se procesaron más de 100 millones de tokens en una sola época. Los datos incluyen tokens de razonamiento (etiquetas think), de modo que el modelo aprende a producir una cadena de pensamiento concisa y en personaje antes de la prosa. No se documentan fases de RLHF o DPO, ni la composición exacta del dataset más allá de su orientación a roleplay.

## Capacidades

- Generación de texto orientada a roleplay de formato largo, con voz de personaje y consistencia de persona a lo largo de conversaciones multi-turno.
- Razonamiento previo a la respuesta mediante etiquetas think, heredado del estilo de cadena de pensamiento concisa del modelo profesor.
- Escritura creativa y narrativa: prosa, diálogo y descripción de escenas.
- Conversaciones de contexto largo, según la filosofía de filas extensas del dataset de entrenamiento.
- Ajuste de intensidad del adaptador mediante el escalado de potencia LoRA (1.0, 0.9-0.85, 0.8-0.7, 0.6 o inferior), lo que permite regular cuánto influye el ajuste sobre el modelo base.
- Capacidades del modelo base Qwen 3.5 9B no documentadas en la model card: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Roleplay conversacional local en equipos modestos: con la cuantización UD-Q3_K_XL el adaptador está pensado para ejecutarse en GPUs de 6-8 GB de VRAM, lo que permite mantener sesiones de rol en un portátil o una GPU de gama media sin depender de la nube.
- Personajes persistentes en aplicaciones de chat: el ajuste prioriza la consistencia de persona, adecuado para asistentes con personalidad fija que deben mantener el tono y el registro a lo largo de sesiones largas.
- Escritura creativa asistida: generación de escenas, diálogos y borradores narrativos donde el modelo razona primero el arco de la escena y después redacta la prosa.
- Prototipado de videojuegos narrativos: NPCs con diálogo dinámico y memoria de conversación, desplegables en local para evitar costes de API y latencia de red.
- Investigación sobre ajuste fino con LoRA y GGUF: el repositorio documenta un flujo de entrenamiento sobre cuantización UD-Q3_K_XL con optimizador Muon, útil como referencia reproducible para estudiar el impacto de entrenar sobre pesos cuantizados.
- Evaluación comparativa de escalados LoRA: el autor propone probar distintos valores de potencia (1.0 frente a 0.85, 0.7 o 0.6) para estudiar cómo varía el efecto del adaptador sobre el modelo base en tareas de rol.
- Generación de diálogo con razonamiento en personaje: útil en escenarios donde se quiere que el personaje "piense" antes de responder, por ejemplo en narrativa interactiva con resolución de intenciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantización UD-Q3_K_XL está pensada para hardware de 6-8 GB de VRAM. No se detallan estimaciones para otras cuantizaciones.
- GPU recomendadas: no se especifican modelos concretos; el rango de 6-8 GB de VRAM cubre GPUs de consumo como la RTX 3060 de 8 GB o la RTX 4060 de 8 GB, aunque el autor no las nombra.
- Cabe en GPU de consumo: sí, según el autor, con la cuantización UD-Q3_K_XL.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y con endpoints; los pesos están en safetensors y GGUF, por lo que el adaptador es compatible con el ecosistema de llama.cpp y otros runners GGUF, aunque la model card no detalla configuraciones de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Nyx-RP-9B-V2-Preview | Qwen 3.5 9B | 86,6 M en adaptador LoRA | no disponible | apache-2.0 | Roleplay y escritura creativa con razonamiento en personaje |
| Modelo base Qwen 3.5 9B | — | 9B | no disponible | no disponible | Modelo generalista |
| Alternativas de roleplay de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores de roleplay comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es una versión preview: el propio autor la describe como un avance reciente que requiere retroalimentación y experimentación, no como un modelo estable para producción.
- El repositorio tiene cero descargas y cero likes, y no hay validación externa de calidad ni de seguridad.
- Solo se declara soporte de inglés; el comportamiento en castellano no está documentado.
- Riesgo de alucinación y de deriva de personaje no evaluado; no hay benchmarks publicados.
- El entrenamiento se realizó sobre pesos cuantizados UD-Q3_K_XL, por lo que el comportamiento puede diferir al usar otras cuantizaciones o el adaptador sobre el modelo en precisión completa.
- La longitud de contexto efectiva no está documentada; el autor afirma entrenamiento con filas largas, pero no cuantifica la ventana.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen 3.5 9B, que deben verificarse por separado.
- Los datos de entrenamiento provienen de un modelo profesor no verificable de forma independiente (denominado Deepseek V4.1 1017), lo que plantea dudas sobre la procedencia y las condiciones de uso de los datos.
- El tamaño de los pesos safetensors publicados (86,6 M de parámetros) corresponde al adaptador, no al modelo completo; quien quiera ejecutarlo debe combinar el adaptador con el modelo base.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-V2-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
