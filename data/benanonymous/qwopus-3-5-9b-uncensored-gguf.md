# benANONYMOUS/Qwopus-3.5-9B-Uncensored-GGUF

## Resumen

Qwopus-3.5-9B-Uncensored-GGUF es una cuantizacion GGUF especializada del modelo Qwopus3.5-9B, un derivado de la arquitectura densa Qwen3.5-9B. Lo publica el usuario benANONYMOUS en Hugging Face y se distribuye como un unico fichero `Q3_K_XL` de aproximadamente 5 GB. El modelo parte de los pesos FP16 del modelo base y ha sido sometido a un proceso de "abliteration" que, segun el autor, elimina en torno al 99 por ciento de los mecanismos de rechazo y filtros moralizantes, orientandolo a escritura creativa sin restricciones, red-teaming y consultas complejas.

La arquitectura subyacente es un transformer denso de Qwen3.5 con 8.953.803.264 parametros (unos 9B), entrenado originalmente por el equipo Qwen. Sobre esa base se han aplicado capas de destilacion de razonamiento y capacidades agenticas, y el resultado se ha cuantizado con el pipeline dinamico de Unsloth, que mantiene precision Q5 en las capas de atencion, embeddings y proyecciones criticas mientras comprime el resto a 3 bits.

Su relevancia actual radica en que ofrece cadenas de razonamiento multi-paso en un fichero que cabe en GPUs de gama de entrada y en CPU/RAM, algo poco habitual en modelos de razonamiento de 9B comprimidos a 3 bits. Esta pensado para ejecutarse con llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI, y el autor lo recomienda para Hermes Agent con una ventana de contexto de 64k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (unos 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64k recomendado por el autor; ejemplo de uso con 32.768 tokens en llama.cpp |
| Tipos de cuantizacion | Q3_K_XL (base Q3 con capas criticas en Q5, via Unsloth) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros basado en Qwen3.5-9B. El linaje declarado incluye tres modelos base: Qwen/Qwen3.5-9B como origen arquitectonico, Jackrong/Qwopus3.5-9B-Coder-Flash-v2-GGUF como linaje de especializacion en codigo y DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF como linaje de "uncensoring". La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica principal es la cuantizacion hibrida Q3_K_XL: se aplica compresion a 3 bits al grueso de los pesos feed-forward, pero se conservan parametros en Q5 en las capas de atencion, embeddings de tokens y proyecciones, que son las mas sensibles para la coherencia del razonamiento. Segun el autor, esto permite mantener las cadenas de razonamiento multi-paso del modelo FP16 original pese a la compresion agresiva. El proceso de abliteration reduce los vectores de rechazo y los bloques de alineacion, eliminando rechazos falsos positivos y avisos moralizantes. El pipeline de cuantizacion es el de Unsloth, con soporte de imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y japones.
- Razonamiento multi-paso con cadenas de pensamiento (etiquetas think), preservadas gracias a la precision Q5 en capas criticas.
- Capacidades agenticas: el autor lo empaqueta para Hermes Agent con ventana de 64k.
- Generacion de codigo, heredada del linaje Qwopus3.5-Coder-Flash-v2.
- Escritura creativa sin restricciones y red-teaming, tras la eliminacion de alrededor del 99 por ciento de los guardrails.
- Respuestas directas sin avisos moralizantes ni rechazos preventivos.
- Compatible con tool calling segun el ecosistema Qwen3.5, aunque la model card no lo detalla explicitamente.

## Casos de uso

- Escritura creativa sin filtros: el modelo responde a prompts de ficcion, terror o tematicas sensibles sin rechazos ni advertencias, lo que lo hace util para autores que necesitan un borrador sin intervencion del alineamiento.
- Red-teaming y evaluacion de seguridad: sirve como modelo "atacante" controlado para probar defenses de otros sistemas, ya que genera contenido que modelos alineados rechazarian.
- Agente conversacional con Hermes Agent: el autor lo disena para este framework con 64k de contexto, de modo que puede mantener estado de conversacion y ejecutar tareas multi-paso.
- Generacion de codigo en local: el linaje Coder-Flash-v2 aporta capacidades de programacion; con Q3_K_XL cabe en GPUs de gama de entrada, lo que permite asistentes de codigo offline.
- Despliegue en hardware modesto: el fichero de unos 5 GB se ejecuta en CPU/RAM y en GPUs con poca VRAM mediante llama.cpp, LM Studio, KoboldCpp, Ollama u Open WebUI.
- Prototipado de razonamiento en local: util para investigadores que quieren probar cadenas de razonamiento de un 9B sin infraestructura de datacenter.
- Chat multilingue en ingles, chino y japones: adecuado para prototipos de atencion al cliente en esos tres idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: en torno a 5-6 GB para el fichero Q3_K_XL completo; con overhead de contexto de 32k-64k, prever 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para mayor velocidad; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; tambien en CPU/RAM.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, Ollama, Open WebUI.
- Parametros de muestreo sugeridos por el autor: temperatura 0.6, top-p 0.95, contexto de 32.768 tokens en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus-3.5-9B-Uncensored (este) | 9B denso | 64k recomendado | Apache 2.0 | GGUF Q3_K_XL | Abliterated, un solo fichero, ~5 GB |
| Qwen3.5-9B (base) | 9B denso | No disponible | Apache 2.0 | safetensors/GGUF | Alineado, con guardrails, FP16 |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO | 9B denso | No disponible | No disponible | GGUF | Linaje uncensored del que deriva este modelo |
| Jackrong/Qwopus3.5-9B-Coder-Flash-v2 | 9B denso | No disponible | No disponible | GGUF | Especializado en codigo, linaje del que deriva |

## Limitaciones y advertencias

- El proceso de abliteration elimina guardrails: el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion, comun en modelos de 9B y agravado por la cuantizacion a 3 bits en parte de las capas.
- La cuantizacion Q3_K_XL, aunque conserva Q5 en capas criticas, puede degradar la coherencia en tareas de razonamiento muy largas frente al FP16.
- Soporte limitado a ingles, chino y japones; el castellano no esta declarado y su rendimiento sera previsiblemente inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; la responsabilidad legal del contenido generado recae en el desplegador.
- Un unico fichero Q3_K_XL: no hay variantes Q4, Q5 o Q8 en este repositorio, lo que limita el ajuste fino de calidad frente a tamano.
- El contexto de 64k es una recomendacion del autor para Hermes Agent; no se documenta la ventana nativa del modelo base.
- Modelo con muy poca traccion (918 descargas, 1 like): no hay validacion independiente de su calidad ni de las afirmaciones de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwopus-3.5-9B-Uncensored-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Linaje coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Linaje uncensored: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Canal del autor: https://www.youtube.com/@frozennorthproductions
- Unsloth (pipeline de cuantizacion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
