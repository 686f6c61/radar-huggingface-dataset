# nekonode/NekoLM-300M-V3-Thinking

## Resumen

NekoLM-300M-V3-Thinking es un modelo de lenguaje denso de aproximadamente 300 millones de parámetros (303.350.784 exactos según los pesos en safetensors) desarrollado por el usuario independiente nekonode. Forma parte de la familia NekoLM-300M-V3, entrenada desde cero como un experimento open source bilingüe en ruso e inglés. Este checkpoint concreto es la variante ajustada para razonamiento: está entrenado para generar un rastro de pensamiento breve antes de emitir la respuesta final, empleando etiquetas think.

El modelo se presenta explícitamente como un proyecto de hobby con presupuesto de cómputo reducido, orientado a la experimentación local y al aprendizaje sobre cómo se comportan los modelos pequeños a lo largo de las fases de preentrenamiento base, SFT, trazas de razonamiento, capas en bucle (looped layers) y visión. No pretende competir con asistentes de producción de 7B o más parámetros.

Su relevancia actual reside en que es un ejemplo de modelo from-scratch reproducible y de licencia Apache 2.0, útil para estudiar el comportamiento del razonamiento en escalas muy pequeñas y para desplegar en hardware de consumo. La arquitectura es transformer denso de tipo Llama, con pesos en formato safetensors y una variante GGUF disponible para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo Llama) |
| Parametros totales | 303.350.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe variante GGUF (cuantizaciones tipicas de llama.cpp) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo Llama entrenado desde cero ("from-scratch") sobre un presupuesto de cómputo de hobby/indie. La familia V3 incluye variantes Base, Instruct, Thinking, Looped y Vision, lo que sugiere que el autor explora distintas configuraciones sobre la misma base de preentrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Este checkpoint concreto se ha ajustado (fine-tuning) con trazas de razonamiento cortas en ruso e inglés y tareas verificables, de modo que el modelo escribe un scratchpad breve dentro de etiquetas think antes de dar la respuesta final. La model card no especifica innovaciones técnicas adicionales como decodificación especulativa o atención lineal para esta variante.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento paso a paso mediante un scratchpad breve delimitado por etiquetas think antes de la respuesta final.
- Ajuste sobre tareas verificables, orientado a respuestas de tipo razonamiento corto.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Capacidades multilingües limitadas a ruso e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en esta variante (la visión y el audio aparecen en la familia V4, no en este checkpoint).

## Casos de uso

- Experimentación educativa con razonamiento en modelos pequeños: sirve para estudiar cómo emergen (o no) las trazas de pensamiento en un modelo de 300M parámetros, comparando su comportamiento con el de la variante Instruct de la misma familia.
- Prototipado local en hardware de consumo: al ser un modelo de 300M con licencia Apache 2.0, permite iterar rápidamente en portátiles o GPUs modestas sin coste de API.
- Investigación sobre formatos de scratchpad: útil para analizar la calidad y coherencia de las trazas generadas dentro de etiquetas think en un modelo bilingüe ru/en.
- Pruebas de pipelines de generación de texto: integrable con transformers para validar plantillas de chat, parámetros de muestreo (temperatura, repetition_penalty) y decodificación.
- Evaluación comparativa de variantes de una misma familia: permite contrastar Base, Instruct, Thinking y Looped sobre las mismas tareas para medir el efecto del ajuste de razonamiento.
- Desarrollo de demos y juguetes conversacionales en ruso e inglés: adecuado para asistentes simples de bajo coste donde no se requiere precisión factual alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 303M parámetros ocupan aproximadamente 0,6 GB de pesos; con overhead de activaciones y KV cache, el consumo realista ronda 1-2 GB.
- En cuantización de 8 bits, los pesos bajan a unos 0,3 GB; en 4 bits, a unos 0,15 GB, aunque la model card no detalla las cuantizaciones GGUF concretas publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en sistemas con poca VRAM.
- Opciones de despliegue: transformers (con dtype bfloat16 y device_map="auto"), llama.cpp u Ollama mediante la variante GGUF publicada en repositorio separado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Thinking | 303M | No disponible | ru, en | Apache 2.0 | Variante de razonamiento con etiquetas think, from-scratch, indie |
| NekoLM-300M-V3-Instruct | ~300M | No disponible | ru, en | Apache 2.0 | Misma familia, sin ajuste de razonamiento explícito |
| NekoLM-300M-V3-Base | ~300M | No disponible | ru, en | Apache 2.0 | Modelo base de preentrenamiento de la familia |
| NekoLM-1B-V4-Omni-Instruct | ~1B (MoE) | No disponible | No disponible | No disponible | Generación posterior del mismo autor con texto, visión y audio |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 300M parámetros entrenado con presupuesto de hobby: cometerá errores factuales y tendrá dificultades con programación compleja y cadenas de razonamiento largas, tal como advierte el propio autor.
- Riesgo de alucinación elevado por su escala y por el carácter experimental del proyecto.
- Capacidades multilingües limitadas a ruso e inglés; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en tareas de contexto largo.
- No está pensado para sustituir a asistentes de producción de 7B o más parámetros.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan su uso en producción sin evaluación previa.
- El ajuste de razonamiento se basa en trazas cortas y tareas verificables; no se garantiza coherencia del scratchpad en problemas complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- Variante GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- Modelo base de la familia: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Variante Instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Variante Instruct GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- Variante Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Variante Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Familia V4 (1B MoE Omni): https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
