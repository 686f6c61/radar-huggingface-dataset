# Ashapu/Anarva-2

## Resumen

Anarva-2 es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,19 B) publicado por el usuario Ashapu en Hugging Face, derivado mediante fine-tuning del modelo `unsloth/DeepSeek-R1-0528-Qwen3-8B`. Se distribuye exclusivamente en formato GGUF, cuantizado a Q4_K_M (4,79 GiB), pensado para su ejecución con llama.cpp.

El modelo hereda la orientación hacia tareas de razonamiento de la familia DeepSeek-R1 y la base arquitectónica de Qwen3, lo que lo sitúa en la categoría de modelos de razonamiento de tamaño medio (8 B) aptos para hardware de consumo. Su relevancia radica en ofrecer una variante ajustada y cuantizada para despliegue local con llama.cpp, con una ventana de contexto configurada en 16.384 tokens según la configuración recomendada por el autor.

La información pública disponible es muy limitada: no se especifican datos de entrenamiento, licencia, idiomas soportados ni resultados de benchmarks, por lo que esta ficha refleja únicamente los datos verificables del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3, base DeepSeek-R1-0528-Qwen3-8B); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (según configuración recomendada del autor) |
| Tipos de cuantizacion | Q4_K_M (4,79 GiB) en el repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (librería `gguf`, para llama.cpp) |

## Arquitectura y entrenamiento

Anarva-2 es un fine-tuning de `unsloth/DeepSeek-R1-0528-Qwen3-8B`, un modelo que combina la base Qwen3 de 8 B con la destilación de capacidades de razonamiento de DeepSeek-R1 (versión 0528). La arquitectura subyacente es un transformer de 8,19 B de parámetros, aunque no se publican detalles sobre número de capas, dimensiones de atención, tipo de atención ni configuración de cabezas.

No se documenta el proceso de entrenamiento del fine-tuning: no se indica el número de tokens utilizados, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones técnicas propias del ajuste. El autor únicamente indica que el modelo está cuantizado a Q4_K_M para llama.cpp y recomienda temperatura 0,6, top-p 0,95 y un máximo de 16.384 tokens de generación.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Razonamiento: el modelo está etiquetado como `reasoning` y deriva de DeepSeek-R1, por lo que se espera capacidad de razonamiento paso a paso con etiquetas think (no confirmado explícitamente en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: inferido por su naturaleza de modelo de razonamiento, pero no documentado explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles; el modelo es únicamente de texto.

## Casos de uso

- Razonamiento local en estaciones de trabajo: el modelo puede ejecutarse en llama.cpp con `-ngl 99` y contexto de 16.384 tokens, lo que permite resolver problemas de razonamiento y matemáticas en local sin depender de APIs externas.
- Asistentes conversacionales privados: al ser un GGUF de 4,79 GiB ejecutable en GPU de consumo, es adecuado para chatbots desplegados en entornos con requisitos de privacidad, usando los parámetros recomendados (temperatura 0,6, top-p 0,95).
- Generación de código asistida en local: al derivar de un modelo de razonamiento de 8 B, puede emplearse para completar y explicar código en entornos de desarrollo sin conexión, aunque no hay benchmarks que confirmen su rendimiento en HumanEval.
- Prototipado de pipelines de razonamiento: investigadores que necesiten evaluar variantes de DeepSeek-R1 destiladas en Qwen3 pueden usar este GGUF como punto de partida en experimentos de prompting con etiquetas think.
- Integración en servidores de inferencia ligeros: el comando `llama-server -m model-q4_k_m.gguf -ngl 99 -c 16384 --port 8000` permite exponer el modelo como endpoint HTTP compatible con clientes OpenAI, útil para pruebas de integración.
- Educación y experimentación: su tamaño reducido y formato GGUF facilitan su uso en aulas o laboratorios para demostrar técnicas de cuantización y despliegue de modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,79 GiB para los pesos en Q4_K_M, más overhead de contexto KV; con 16.384 tokens de contexto se recomienda al menos 8-10 GB de VRAM para evitar offloading.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100; también GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti 16 GB) si se ajusta el contexto.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp (recomendado por el autor), llama-server; otras opciones como vLLM, Ollama o TGI no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anarva-2 | 8,19 B | 16.384 (recomendado) | No disponible | GGUF Q4_K_M | Fine-tuning de DeepSeek-R1-0528-Qwen3-8B |
| DeepSeek-R1-0528-Qwen3-8B (unsloth) | 8 B | No disponible en esta ficha | No disponible | safetensors/GGUF | Modelo base del que deriva Anarva-2 |
| Qwen3-8B | 8 B | No disponible en esta ficha | No disponible | safetensors/GGUF | Base arquitectónica de la familia |

No se dispone de datos de rendimiento comparativo ni de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse el dataset de fine-tuning, no es posible evaluar sesgos.
- Riesgo de alucinación: presente como en cualquier modelo de 8 B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: el contexto recomendado es de 16.384 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni documentación de entrenamiento; se recomienda tratar el modelo como experimental y validar su comportamiento antes de usarlo en entornos críticos.
- El formato GGUF Q4_K_M implica pérdida de precisión respecto al modelo base en punto flotante; no se han publicado comparativas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ashapu/Anarva-2
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B
