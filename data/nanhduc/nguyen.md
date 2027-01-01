# nanhduc/nguyen

## Resumen
`nanhduc/nguyen` es un modelo de lenguaje causal de 0,49B parametros publicado en Hugging Face por el usuario nanhduc, derivado de `Qwen/Qwen2.5-0.5B` mediante fine-tuning y con una model card heredada de la version instruct del modelo base. Se trata, por tanto, de un ajuste comunitario de un modelo pequeno de la familia Qwen2.5, orientado a generacion de texto y conversacion en ingles.

El modelo resuelve el problema de disponer de un LLM instructivo muy ligero (menos de 500 millones de parametros) que puede ejecutarse en hardware de consumo y en entornos con recursos muy limitados, manteniendo la arquitectura transformer de Qwen2 y la compatibilidad con la libreria `transformers`, text-generation-inference y endpoints compatibles. Su relevancia radica en el bajo coste de despliegue y en la licencia Apache 2.0, aunque su rendimiento real y su calidad tras el ajuste no estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en QKV y embeddings de palabras atados; 24 capas, 14 cabezas de atencion para Q y 2 para KV (GQA) segun la model card heredada |
| Parametros totales | 494.032.768 (0,49B; 0,36B excluyendo embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la model card heredada; la model card menciona tambien soporte de hasta 128K en la familia Qwen2.5 y generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser compatible con `transformers` y pesos safetensors, es cuantizable a 8 y 4 bits con herramientas estandar |
| Idiomas soportados | Ingles (segun el campo `language` del Hub); la model card heredada menciona mas de 29 idiomas para la familia Qwen2.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen2: transformer causal con 24 capas, atencion con Grouped Query Attention (14 cabezas de consulta y 2 de clave/valor), RoPE para codificacion posicional, SwiGLU en las capas feed-forward, RMSNorm y embeddings de palabras atados. El modelo base declarado es `Qwen/Qwen2.5-0.5B`, sobre el que se ha realizado un ajuste fino cuyo procedimiento (datos, numero de tokens, tecnicas de alineamiento como RLHF o DPO) no esta documentado en la informacion disponible.

La model card heredada de Qwen2.5-0.5B-Instruct describe un entrenamiento en dos fases (preentrenamiento y post-entrenamiento) con mejoras en seguimiento de instrucciones, generacion de textos largos, comprension de datos estructurados y generacion de JSON, asi como mayor resiliencia a system prompts variados. No obstante, no se especifica si el fine-tuning comunitario de `nanhduc/nguyen` conserva estas capacidades ni con que datos se realizo.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles, en formato chat.
- Seguimiento de instrucciones y generacion de salidas estructuradas (JSON) segun la model card heredada.
- Razonamiento basico y matematicas de nivel elemental, con capacidades limitadas propias de un modelo de 0,5B.
- Generacion de codigo sencillo, sin datos especificos publicados para este ajuste.
- Uso de plantilla de chat (`apply_chat_template`) para roles system, user y assistant.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Prototipado rapido de chatbots en local: el modelo cabe en CPU o GPU de consumo y permite iterar sobre prompts y plantillas de chat sin infraestructura dedicada.
- Clasificacion y etiquetado de texto corto en ingles: con pocos parametros y baja latencia, es adecuado para tareas de extraccion o categorizacion en pipelines de datos.
- Generacion de resumenes breves y respuestas en formularios: su ventana de contexto de 32.768 tokens permite procesar documentos moderados, aunque la calidad a esa longitud no esta verificada.
- Educacion y demos de IA: util para mostrar el funcionamiento de un LLM instructivo y de la plantilla de chat en talleres y cursos.
- Generacion de JSON y salidas estructuradas en pruebas de integracion: la model card heredada destaca esta capacidad, aunque en un modelo de 0,5B el cumplimiento del esquema es irregular.
- Evaluacion comparativa de fine-tunings comunitarios: sirve como referencia base frente a otros ajustes de Qwen2.5-0.5B en experimentos academicos.
- Despliegue en dispositivos con recursos muy limitados (edge, Raspberry Pi, contenedores pequenos): el tamano del repositorio (1,0 GB) y los 0,49B de parametros facilitan la ejecucion en entornos restringidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion de la familia Qwen2.5 en el blog oficial, pero no se aportan cifras especificas para este ajuste comunitario.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en fp16/bf16 para los 0,49B de parametros; alrededor de 0,5 GB en cuantizacion de 8 bits y 0,3-0,4 GB en 4 bits, sin contar overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo tendrian sentido en despliegues con muchas peticiones concurrentes.
- Compatible con GPU de consumo: si, incluidas GTX 1060, RTX 3060, RTX 4060 y superiores; tambien puede ejecutarse en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: `transformers`, vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), text-generation-inference y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card enlaza a la documentacion de Qwen sobre rendimiento y memoria GPU para la familia Qwen2.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nanhduc/nguyen | 0,49B | 32.768 (segun model card heredada) | Apache 2.0 | Hugging Face, 0 descargas, 1 like | Fine-tuning comunitario de Qwen2.5-0.5B sin evaluacion publicada |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con evaluacion publicada en el blog de Qwen |
| Qwen/Qwen2.5-0.5B | 0,49B | 32.768 | Apache 2.0 | Hugging Face | Modelo base sin ajuste instructivo |
| Otros modelos de ~0,5B (p. ej. variantes de SmolLM o TinyLlama) | ~0,5-1,1B | variable | variable (MIT, Apache 2.0 u otras) | Hugging Face | No se dispone de datos comparativos concretos en la informacion proporcionada |

## Limitaciones y advertencias
- El autor no documenta el proceso de fine-tuning, los datos utilizados ni evaluaciones, por lo que la calidad y el comportamiento del ajuste son inciertos.
- La model card incluida corresponde a Qwen2.5-0.5B-Instruct y no describe el ajuste especifico `nanhduc/nguyen`; algunas afirmaciones (29 idiomas, 128K de contexto) pueden no aplicar a este repositorio concreto.
- El campo `language` del Hub indica solo ingles, pese a que la model card heredada menciona multilingue; no hay verificacion de rendimiento en castellano.
- Riesgo de alucinacion alto por el tamano reducido del modelo (0,49B), especialmente en tareas de conocimiento factual y generacion larga.
- Posibles sesgos heredados de los datos de entrenamiento del modelo base Qwen2.5, no evaluados en este ajuste.
- Con 0 descargas registradas, no existe evidencia de uso en produccion ni de validacion por la comunidad.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia de Qwen2.5-0.5B-Instruct; conviene revisar los terminos aplicables antes de uso comercial.
- El cumplimiento de instrucciones y de esquemas JSON puede degradarse en contextos largos cerca del limite de 32.768 tokens.

## Enlaces
- Hugging Face: https://huggingface.co/nanhduc/nguyen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia enlazada en la model card: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad y memoria: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
