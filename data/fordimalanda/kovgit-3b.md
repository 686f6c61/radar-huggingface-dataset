# fordimalanda/kovgit-3b

## Resumen

kovgit-3b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-Coder-3B-Instruct publicado por el usuario fordimalanda en Hugging Face y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El modelo conserva la arquitectura y el tamaño del modelo base: un transformer denso de aproximadamente 3.085 millones de parámetros (3B), orientado a tareas de código y conversación.

Su relevancia práctica radica en que se ofrece ya cuantizado (Q4_K_M) y listo para desplegar en entornos locales con llama.cpp, lo que permite ejecutarlo en hardware de consumo sin necesidad de GPU de datacenter. El ajuste se realizó con Unsloth, una librería que acelera el entrenamiento y la conversión a GGUF.

La información pública disponible es escasa: la model card no detalla el dataset de ajuste, los idiomas soportados ni resultados de benchmarks, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer denso de la familia Qwen2.5-Coder especializado en generación de código e instrucciones. Sobre esa base se aplicó un ajuste fino adicional cuyo propósito concreto no se describe en la model card, y posteriormente se convirtió a formato GGUF mediante Unsloth.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste. La única cuantización publicada es Q4_K_M, lo que sugiere un enfoque orientado a despliegue ligero en local.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational" en el Hub).
- Generación y asistencia en código, heredada del modelo base Qwen2.5-Coder.
- Razonamiento y matemáticas básicas (capacidades del modelo base, no verificadas en esta ficha).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Ejecución local vía llama.cpp (`llama-cli -hf fordimalanda/kovgit-3b --jinja`) y Ollama mediante Modelfile incluido.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multimodales: no confirmadas (la model card menciona `llama-mtmd-cli` como ejemplo genérico, pero el modelo es de texto).
- Idiomas: no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicación de código, aprovechando su base Qwen2.5-Coder y su tamaño de 3B que cabe en equipos modestos.
- Prototipado de chatbots conversacionales: al estar etiquetado como "conversational" y soportar plantilla Jinja (`--jinja`), sirve para montar asistentes de chat en entornos de desarrollo sin depender de la nube.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M reduce el peso a unos pocos GB, permitiendo inferencia en portátiles o servidores sin GPU dedicada.
- Automatización de tareas de texto en pipelines internos: generación de resúmenes, reformulación o clasificación simple en flujos donde la privacidad exige ejecución local.
- Educación y experimentación: modelo pequeño y de licencia permisiva (Apache-2.0) adecuado para aprender a desplegar LLM con llama.cpp y Ollama.
- Evaluación de ajustes finos comunitarios: útil como caso de estudio de fine-tuning con Unsloth y conversión a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización Q4_K_M, el archivo ocupa del orden de 2 GB (el repo completo son 3,9 GB), por lo que la inferencia requiere aproximadamente 2-4 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) puede ejecutarlo con holgura; en GPU de datacenter (A100, H100) funcionaría pero está sobredimensionado.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kovgit-3b | ~3B | no disponible | Apache-2.0 | GGUF (Q4_K_M) | Ajuste comunitario de Qwen2.5-Coder-3B |
| Qwen2.5-Coder-3B-Instruct | ~3B | no disponible en esta ficha | Apache-2.0 | safetensors / GGUF | Modelo base oficial de Qwen |
| Modelos 3B comparables (p. ej. Llama-3.2-3B) | ~3B | no disponible en esta ficha | licencia propia | safetensors / GGUF | Alternativa generalista, no especializada en código |

La comparación detallada de rendimiento no está disponible porque no se han publicado benchmarks del ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-Coder-3B-Instruct, puede arrastrar los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM de 3B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- Caveats para producción: el modelo tiene muy poca adopción (120 descargas, 2 likes), no incluye evaluación de calidad del ajuste y solo ofrece una cuantización (Q4_K_M); se recomienda validar su comportamiento antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fordimalanda/kovgit-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
