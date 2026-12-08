# epsarabamoun/baseline-OLMo-2-0425-1B

## Resumen

Este repositorio aloja una copia exacta del checkpoint base OLMo-2-0425-1B, publicado originalmente por el Allen Institute for AI (AllenAI) y replicado por el usuario epsarabamoun con fines de evaluación reproducible. Se trata de un modelo de lenguaje de tipo decoder-only transformer con 1.484.916.736 parámetros totales (aproximadamente 1,5 mil millones), entrenado desde cero como modelo fundacional dentro de la línea de entrenamiento OLMo 2. No es un modelo ajustado ni alineado: es el punto de partida sobre el que se construye todo el pipeline de post-entrenamiento de la familia OLMo 2.

La relevancia de este artefacto es doble. Por un lado, OLMo 2 es una de las familias de modelos abiertos más transparentes del ecosistema, con pesos, datos de entrenamiento y recetas publicados por AllenAI. Por otro, este repositorio concreto fija la revisión exacta (a1847dff35000b4271fa70afc5db10fd29fedbdf) del checkpoint original, lo que permite reproducir evaluaciones sin riesgo de que el upstream cambie. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación.

El modelo está pensado para experimentación en investigación, evaluación comparativa de baselines y como sustrato para fine-tuning. No incorpora instrucciones, RLHF ni filtros de seguridad, por lo que no debe desplegarse directamente en aplicaciones de cara al usuario sin un post-entrenamiento adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parámetros totales | 1.484.916.736 (1,5 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la familia OLMo 2 soporta hasta 4096 tokens, según la documentación upstream) |
| Tipos de cuantización | No disponible en el repositorio; compatible con cuantización estándar vía transformers (fp16, bf16, int8, int4 mediante herramientas externas) |
| Idiomas soportados | No disponible (modelo base multilingüe en inglés mayoritario, sin declaración explícita) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia OLMo 2 de AllenAI: un transformer decoder-only con normalización RMSNorm no parametrizada, atención con RoPE y sin sesgos en las capas lineales, siguiendo la receta publicada en el paper de OLMo 2. Al tratarse de un checkpoint base (pretrained), no ha pasado por fases de instrucción, RLHF ni DPO; su entrenamiento consiste únicamente en modelado de lenguaje autorregresivo sobre un corpus a gran escala.

La información disponible en este repositorio no detalla el número exacto de tokens de entrenamiento ni la composición del dataset; esos datos están documentados en la model card original de allenai/OLMo-2-0425-1B y en el paper asociado. El checkpoint fija la revisión a1847dff35000b4271fa70afc5db10fd29fedbdf y preserva configuración, tokenizer y pesos sin modificaciones, lo que garantiza que los resultados de evaluación coincidan bit a bit con el original.

## Capacidades

- Generación de texto autorregresiva en modo completion (no instruido).
- Modelado de lenguaje base: útil para evaluación de perplejidad y benchmarks de conocimiento.
- Capacidad de continuación de texto y few-shot prompting sin ajuste.
- Soporte de tool calling: no disponible de forma nativa (requiere post-entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: no declaradas explícitamente; el entrenamiento de OLMo 2 está mayoritariamente en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de baselines en investigación: sirve como referencia fija para comparar modelos post-entrenados o fine-tuneados contra el checkpoint fundacional, gracias a la revisión congelada.
- Fine-tuning supervisado (SFT): punto de partida para adaptar el modelo a dominios concretos (legal, médico, código) con datasets propios.
- Experimentos de destilación: al ser un modelo pequeño (1,5 B), es adecuado como alumno en pipelines de destilación desde modelos mayores.
- Investigación en mecánica interna: su tamaño permite análisis de activaciones, atención y circuitos en GPUs de consumo.
- Generación de texto en bruto para tareas de completion: útil en pipelines de aumento de datos o generación sintética controlada.
- Reproducibilidad de benchmarks: al fijar la revisión exacta, permite replicar resultados publicados de OLMo 2 sin desviaciones por cambios upstream.
- Base para estudios de alineación: comparar el comportamiento del checkpoint base frente a las versiones instruct de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible de este repositorio. Los resultados oficiales de la familia OLMo 2 (MMLU, HellaSwag, ARC, etc.) están documentados en la model card original de allenai/OLMo-2-0425-1B y en el paper de OLMo 2, pero no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3 GB solo para pesos (1,5 B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en int8: aproximadamente 1,5 GB para pesos.
- VRAM estimada en int4: aproximadamente 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 6 GB o más.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMo-2-0425-1B (este repo) | 1,5 B | No disponible (familia: 4096) | Apache 2.0 | Hugging Face |
| OLMo-2-0425-1B (original AllenAI) | 1,5 B | No disponible (familia: 4096) | Apache 2.0 | Hugging Face |
| Modelos comparables de 1-2 B (p. ej. TinyLlama, Qwen2.5-1.5B) | 1-1,5 B | Variable según familia | Apache 2.0 / otras | Hugging Face |

La comparación detallada de rendimiento con alternativas de tamaño similar no está disponible en la información proporcionada. La diferencia principal frente a otros modelos de 1,5 B es la transparencia total de la receta de entrenamiento de la familia OLMo 2 y la licencia Apache 2.0 sin restricciones.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones, no rechaza peticiones dañinas y puede generar contenido sesgado u ofensivo.
- Riesgo de alucinación elevado en tareas factuales, especialmente sin contexto de recuperación.
- Sesgos conocidos: no documentados en este repositorio; los modelos base entrenados con corpus web heredan sesgos de género, raza y cultura.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento de OLMo 2 está mayoritariamente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantías sobre el modelo.
- Caveat de producción: no debe desplegarse directamente en aplicaciones de usuario sin SFT, RLHF y filtros de seguridad adicionales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar la integridad de los pesos frente al upstream antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epsarabamoun/baseline-OLMo-2-0425-1B
- Modelo original: https://huggingface.co/allenai/OLMo-2-0425-1B
- Revisión fijada del upstream: https://huggingface.co/allenai/OLMo-2-0425-1B/tree/a1847dff35000b4271fa70afc5db10fd29fedbdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
