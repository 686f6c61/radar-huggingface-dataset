# Lambent/Thaleia-13.3B-G1m-20261206-initial

## Resumen

Thaleia-13.3B-G1m-20261206-initial es un checkpoint de ajuste fino desarrollado por Lambent sobre el modelo base RWKV/RWKV7-G1m-13.3B-20261130. Se trata de un modelo de 13.269.245.952 parámetros (aproximadamente 13,3 mil millones) construido sobre la arquitectura RWKV-7, una familia de modelos recurrentes con mecanismos de atención lineal que se posicionan como alternativa a los transformers clásicos. El checkpoint se publica bajo licencia Apache 2.0 y en formato safetensors con código personalizado.

El autor describe el modelo como "mayormente, pero no del todo, todavía un modelo base". Se ha sometido a un entrenamiento ligero con documentos largos durante la fase de mid-training, datos privados de conversaciones multi-turno y trabajo técnico de GRPO e IPO para mejorar la adherencia a una plantilla de chat concreta de tipo chatml. La intención declarada es anclar el modelo para retener las capacidades del base mediante un continued pretraining ligero.

Es relevante por su naturaleza experimental: combina la arquitectura RWKV-7 (eficiente en inferencia por su naturaleza recurrente y de atención lineal) con un ajuste orientado a conversación, lo que lo convierte en un caso interesante para quienes investigan modelos recurrentes aplicados a diálogo. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado benchmarks ni especificaciones detalladas de idiomas o cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (modelo recurrente con atención lineal, custom_code) |
| Parámetros totales | 13.269.245.952 (aproximadamente 13,3 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7, una arquitectura recurrente que combina elementos de RNN y de atención lineal, diseñada para ofrecer inferencia con coste constante en memoria respecto a la longitud de secuencia, a diferencia de la atención cuadrática de los transformers. El checkpoint requiere código personalizado (custom_code) para su carga, lo que implica que no es directamente compatible con implementaciones estándar sin el módulo específico del autor. El modelo base es RWKV7-G1m-13.3B-20261130, del que hereda la mayor parte de sus capacidades.

El ajuste realizado por Lambent consiste en un continued pretraining ligero con documentos largos (mid-training), datos privados de conversaciones multi-turno y técnicas de alineación como GRPO (Group Relative Policy Optimization) e IPO (Identity Preference Optimization). El objetivo declarado es que el modelo utilice correctamente una plantilla de chat tipo chatml, manteniendo al mismo tiempo las capacidades del modelo base. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre el proceso de RLHF más allá de la mención a GRPO e IPO.

## Capacidades

- Generación de texto y continuación de documentos largos, gracias al entrenamiento con documentos extensos durante el mid-training.
- Conversación multi-turno, con soporte para una plantilla de chat tipo chatml, aunque el autor advierte que el modelo está "mayormente, pero no del todo" ajustado para ello.
- Capacidades heredadas del modelo base RWKV7-G1m-13.3B, que no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en arquitecturas recurrentes para diálogo: el modelo permite evaluar cómo se comporta RWKV-7 en tareas conversacionales multi-turno tras un ajuste ligero, comparándolo con transformers de tamaño similar.
- Generación y resumen de documentos largos: el mid-training con documentos extensos sugiere utilidad en tareas de procesamiento de textos largos, aunque la longitud de contexto no está especificada.
- Experimentación con plantillas de chat chatml: útil para estudiar la adherencia a formatos de conversación concretos y el efecto de GRPO e IPO en modelos recurrentes.
- Base para ajustes posteriores: al ser un checkpoint "mayormente base", puede servir como punto de partida para fine-tuning específico de dominio por parte de investigadores.
- Evaluación comparativa de eficiencia: su naturaleza RWKV-7 permite medir coste de inferencia y memoria frente a transformers de 13B en entornos con restricciones de recursos.
- Prototipado de asistentes conversacionales en investigación: adecuado para pruebas internas de diálogo multi-turno, siempre con validación adicional dado que no es un modelo plenamente alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 13,3 B en safetensors, los pesos en precisión completa ocuparían aproximadamente 26,5 GB (tamaño del repo), por lo que se requeriría al menos esa cantidad de VRAM en FP16, o menos si se aplican cuantizaciones (no documentadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A100 40/80 GB, H100) en función de la cuantización, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 13,3 B en cuantización de 4 bits podría caber en GPUs de 8-12 GB, pero el autor no documenta cuantizaciones ni compatibilidad.
- Opciones de despliegue: no disponible. Al requerir custom_code y arquitectura RWKV-7, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada ni documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lambent/Thaleia-13.3B-G1m-20261206-initial | 13,3 B | no disponible | Apache 2.0 | Hugging Face |
| RWKV/RWKV7-G1m-13.3B-20261130 (base) | 13,3 B | no disponible | no disponible | Hugging Face |
| Alternativas transformer de ~13B | ~13 B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con modelos de la misma categoría. La comparación más directa es con su modelo base, del que hereda capacidades y al que añade el ajuste conversacional descrito.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es "mayormente, pero no del todo, todavía un modelo base", por lo que no debe considerarse plenamente alineado ni listo para producción sin validación adicional.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues.
- Riesgo de alucinación y sesgos: no documentado por el autor; al ser un ajuste ligero sobre un base, es previsible que persistan los sesgos del modelo original.
- Requiere código personalizado (custom_code) para su carga, lo que puede complicar la integración con herramientas estándar de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento (datos privados de conversaciones) impide evaluar posibles restricciones derivadas de los datos.
- El modelo tiene cero descargas y cero likes, sin evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Lambent/Thaleia-13.3B-G1m-20261206-initial
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1m-13.3B-20261130
