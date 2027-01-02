# assassin58/zils-mini-c1

## Resumen

zils-mini-c1 es un modelo de lenguaje derivado por fine-tuning a partir de Qwen/Qwen3.5-4B y de zils-ai/z3-mini-weekly, publicado por el usuario assassin58 en Hugging Face bajo licencia Apache 2.0. El modelo cuenta con aproximadamente 4.539 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 9,1 GB, lo que resulta coherente con un modelo de unos 4B de parámetros almacenado en precisión de 16 bits. Forma parte del denominado "pool d3-mini" de Zils, una familia de modelos modificados a partir de bases Qwen.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes en el momento de la consulta, fue creado y actualizado el 1 de enero de 2027 con apenas dos minutos de diferencia, y la model card no aporta información sobre arquitectura, datos de entrenamiento, contexto, idiomas ni resultados de evaluación. Se trata por tanto de un artefacto experimental o de una publicación temprana dentro de un pool de modelos, no de un modelo con documentación madura.

A pesar de la escasez de datos, se puede caracterizar su punto de partida (Qwen3.5-4B, un transformer denso de unos 4B de parámetros) y advertir de los riesgos de desplegarlo en producción sin información verificable sobre el proceso de fine-tuning aplicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parámetros totales | 4.539.265.536 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de su base declarada, Qwen/Qwen3.5-4B, que es un transformer denso de aproximadamente 4B de parámetros. El modelo se presenta como una modificación ("modified from the models listed above") de dos bases: Qwen/Qwen3.5-4B y zils-ai/z3-mini-weekly, lo que sugiere un proceso de fine-tuning o fusión de pesos sobre esas dos fuentes, aunque no se especifica cuál de las dos técnicas se empleó.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta si el fine-tuning se realizó con datos propios de Zils o con datos sintéticos. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto en castellano e inglés presumiblemente, aunque los idiomas no están declarados en los metadatos.
- Razonamiento y generación de código heredados de la base Qwen3.5-4B, si bien no hay evaluación que lo confirme en este fine-tuning.
- Soporte de tool calling y function calling: no disponible (dependerá de si el fine-tuning preservó las capacidades de la base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Experimentación en el pool Zils d3-mini: el modelo está pensado como un miembro más de un pool de modelos modificados, por lo que su uso natural es la comparación entre variantes del pool en tareas de generación de texto controladas.
- Fine-tuning adicional sobre dominio específico: al ser un modelo de 4B con licencia Apache 2.0, puede servir como punto de partida para ajustes ligeros en tareas de clasificación, resumen o generación asistida, siempre que se valide su comportamiento antes.
- Prototipado de asistentes conversacionales: su tamaño (4,5B) permite ejecutarlo en una GPU de consumo con cuantización de 8 bits o 4 bits, lo que lo hace apto para demostraciones locales de chatbots.
- Evaluación comparativa de bases Qwen fine-tuned: útil para investigadores que quieran medir el efecto de un fine-tuning sobre una base Qwen3.5-4B frente a la base original.
- Generación de texto en entornos con recursos limitados: con cuantización GGUF de 4 bits cabría en GPUs de 8-12 GB de VRAM, aunque no se han publicado pesos GGUF en el repositorio.
- Estudio de licencias y trazabilidad de modelos derivados: el caso ilustra cómo un modelo Apache 2.0 derivado de otro Apache 2.0 mantiene la licencia, lo que puede servir como ejemplo en auditorías de modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB (4,54B parámetros × 2 bytes más overhead de KV cache y activaciones).
- VRAM estimada con cuantización de 8 bits: en torno a 5-6 GB.
- VRAM estimada con cuantización de 4 bits: en torno a 3-4 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 o GPUs de 12-16 GB para cuantización 8 bits; RTX 3060 12GB o similares para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4070, RTX 4080 y RTX 4090 con cuantización 8/4 bits; en bf16 requiere al menos 12 GB reales de VRAM libre.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversión a GGUF, no publicada en el repo); Ollama requeriría crear un Modelfile propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-c1 | ~4,54B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de Qwen3.5-4B y z3-mini-weekly |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base original, con model card oficial |
| zils-ai/z3-mini-weekly | No disponible | No disponible | No disponible | Hugging Face | Segunda base declarada del fine-tuning |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación mínima: la model card apenas contiene la licencia, las bases y una frase descriptiva; no hay información sobre entrenamiento, evaluación ni uso previsto.
- Sin benchmarks: no hay evidencia publicada de que el fine-tuning no haya degradado las capacidades de la base Qwen3.5-4B.
- Riesgo de alucinación: desconocido, pero al no haber evaluación no se puede descartar un aumento respecto a la base.
- Sesgos: no documentados; heredados presumiblemente de los datos de la base y del fine-tuning, sin análisis publicado.
- Idiomas: no declarados; el soporte multilingüe no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que las bases (Qwen3.5-4B y z3-mini-weekly) sean compatibles con esa licencia y con la redistribución de pesos derivados.
- Repositorio con 0 descargas y 0 likes: no hay señal de adopción ni de revisión por la comunidad; se recomienda tratar el modelo como experimental.
- Fecha de creación y actualización el mismo día: sugiere una publicación no iterada, sin correcciones posteriores documentadas.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que obliga a convertir manualmente para despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/assassin58/zils-mini-c1
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base zils-ai/z3-mini-weekly: https://huggingface.co/zils-ai/z3-mini-weekly
