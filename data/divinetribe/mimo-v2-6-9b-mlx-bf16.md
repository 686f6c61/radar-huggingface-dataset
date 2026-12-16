# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversion a formato MLX en precision completa (bf16) del checkpoint MiMo-V2.6-Distill-Qwen-9B de Xiaomi, realizada por el usuario divinetribe para su ejecucion nativa en Apple Silicon mediante la libreria mlx-vlm. El modelo original es un ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren codigo, tareas de agente, codigo visual y ciberseguridad. Esta conversion conserva intacta la torre de vision, de modo que el modelo procesa imagenes y genera codigo en el mismo artefacto.

La relevancia de esta ficha radica en que es una distribucion practica para desarrolladores en macOS con chips Apple: pesos bf16 sin cuantizar, 760 tensores repartidos en cuatro shards y 18,8 GB de repositorio. El modelo subyacente tiene 9.409.813.744 parametros y arquitectura Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador qwen3_5_text). La licencia es MIT, lo que facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision tower qwen3_5_vision + decoder qwen3_5_text) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; el autor publica variantes 8-bit y 4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, bf16), 760 tensores, 4 shards, 18,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura multimodal de Qwen3.5: una torre de vision (qwen3_5_vision) que proyecta representaciones visuales hacia un decodificador de texto (qwen3_5_text). El checkpoint original MiMo-V2.6-Distill-Qwen-9B se obtiene por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, abarcando codigo, tareas generales de agente, codigo visual y ciberseguridad. El informe tecnico citado, "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement", sugiere que el pipeline de datos de MiMo incluye refuerzo por aprendizaje, aunque la ficha no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La aportacion de este repositorio concreto es exclusivamente la conversion a MLX en bf16: no se ha modificado la calidad del modelo. Se mantienen todos los pesos en precision original (760 tensores, 18,8 GB, cuatro shards) y se conserva la torre de vision, lo que permite inferencia image-text-to-text y text-only con mlx-vlm.

## Capacidades

- Generacion de texto y razonamiento general en el decodificador qwen3_5_text.
- Generacion de codigo y tareas de programacion, con enfasis en agentes de codigo (el checkpoint cita SWE-bench Verified como referencia).
- Comprension de imagenes: image-text-to-text con la torre de vision intacta.
- Codigo visual: lectura de capturas de pantalla y reconstruccion a codigo, generacion de alt-text para imagenes de producto y UI.
- Tareas de agente y razonamiento multi-paso, segun la orientacion agentic declarada en los tags.
- Capacidades de ciberseguridad, presentes en los datos de entrenamiento del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Control de calidad de vision por computador en juegos de movimiento: el modelo analiza fotogramas con avatares superpuestos y verifica si la pose dibujada es anatomicamente correcta (conteo de extremidades, postura). El ejemplo de la model card muestra que detecta artefactos como piernas extra o rodillas cruzadas, lo que lo hace util como filtro automatico de QC.
- Generacion de alt-text para catalogos de producto y UI: a partir de imagenes de producto o capturas de interfaz, el modelo produce descripciones textuales utiles para accesibilidad y SEO, aprovechando la torre de vision y el decodificador de texto en un solo paso.
- Reconstruccion de codigo a partir de capturas de pantalla: el modelo lee una captura de UI o de fragmento de codigo y devuelve codigo equivalente, util en flujos de migracion o documentacion tecnica.
- Agente de codigo local en Apple Silicon: integrado en un servidor local compatible con la API de Anthropic (como el proyecto Claude Code Local citado por el autor), el modelo actua como agente de programacion en entornos macOS sin enviar datos a la nube.
- Asistente de desarrollo con contexto visual: al combinar vision y codigo, puede revisar diagramas de arquitectura, capturas de errores o mockups y proponer implementaciones, lo que resulta adecuado para revisiones de PR con evidencia visual.
- Analisis de seguridad asistido: dado su entrenamiento en ciberseguridad, puede apoyar la revision de fragmentos de codigo o configuraciones en busqueda de patrones de riesgo, siempre con supervision humana.
- Prototipado multimodal en local: para investigadores que necesitan evaluar un modelo de 9,4B con vision en un Mac sin GPU dedicada, esta build bf16 ofrece la maxima fidelidad disponible en MLX.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

El resto de metricas del informe tecnico (MiMo Code, MiMo Visual Coding, etc.) corresponden a conjuntos de evaluacion internos del equipo MiMo y no a leaderboards externos, por lo que deben interpretarse como cifras propias de los autores. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks externos para esta conversion MLX.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia en bf16: aproximadamente 18,8 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda un Mac con al menos 24-32 GB de memoria unificada para bf16.
- Variantes cuantizadas del autor: 8-bit (aproximadamente la mitad del tamano, para equipos de 16 GB) y 4-bit (la mas pequena, para equipos de 8 GB).
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada suficiente; el modelo esta empaquetado para MLX, no para CUDA. No hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en Macs con Apple Silicon y memoria unificada adecuada; en GPUs NVIDIA consumer no se ha validado esta build MLX.
- Opciones de despliegue: mlx-vlm (libreria declarada) y, por extension, el servidor local Anthropic-API del proyecto Claude Code Local; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (este) | 9,4B | no disponible | si | MIT | MLX bf16, safetensors |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | si | MIT | checkpoint original en Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | si (arquitectura Qwen3.5 VLM) | no disponible en la informacion | checkpoint base en Hugging Face |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | si | MIT | MLX 8-bit, aproximadamente mitad de tamano |
| divinetribe/MiMo-V2.6-9B-MLX-4bit | 9,4B | no disponible | si | MIT | MLX 4-bit, para equipos de 8 GB |

La comparativa se limita a las variantes del mismo modelo y a su base Qwen3.5-9B, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion MLX solo es valida para Apple Silicon; no se ha verificado su funcionamiento en CUDA ni en otras plataformas.
- El modelo es un SFT sobre Qwen3.5-9B con datos generados por MiMo; puede heredar sesgos de Qwen3.5 y de los datos sinteticos de MiMo, aunque no se detallan sesgos concretos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede producir codigo o descripciones visuales incorrectas; el ejemplo de QC de la model card reconoce explicitamente una lectura imperfecta (brazos bajos en lugar de en guardia), lo que ilustra la necesidad de validacion humana.
- Limitaciones de contexto e idioma: no se han publicado la longitud de contexto ni la lista de idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen3.5-9B tiene su propia licencia que debe revisarse antes de produccion.
- El repo ocupa 18,8 GB y requiere descarga completa de cuatro shards; en equipos con poca memoria unificada conviene usar las variantes 8-bit o 4-bit.
- Los benchmarks internos de MiMo (MiMo Code, MiMo Visual Coding) no son comparables con leaderboards externos.
- No hay informacion sobre soporte de tool calling, modo thinking ni capacidades multilingues, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo original Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
