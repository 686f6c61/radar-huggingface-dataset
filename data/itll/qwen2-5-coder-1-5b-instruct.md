# ITLL/Qwen2.5-Coder-1.5B-Instruct

## Resumen

Qwen2.5-Coder-1.5B-Instruct es un modelo de lenguaje causal especializado en codigo, desarrollado por el equipo Qwen de Alibaba Cloud. Se trata de la version instruction-tuned del Qwen2.5-Coder-1.5B, el modelo base de 1.54 mil millones de parametros que forma parte de la familia Qwen2.5-Coder, disponible en seis tamanos (0.5B, 1.5B, 3B, 7B, 14B y 32B). El modelo ha sido publicado por el usuario ITLL como un derivado del modelo base oficial, manteniendo la licencia Apache 2.0.

El modelo resuelve tareas de generacion de codigo, razonamiento sobre codigo y correccion de errores, con una ventana de contexto completa de 32.768 tokens. Su relevancia radica en que ofrece capacidades de codigo de calidad en un tamano muy reducido, lo que permite ejecutarlo en hardware de consumo y en entornos con recursos limitados, manteniendo un rendimiento competitivo en tareas de programacion y matematicas.

La arquitectura es un transformer causal con RoPE, SwiGLU, RMSNorm, atencion con sesgo QKV y embeddings de palabras compartidos (tied word embeddings), con 28 capas y atencion GQA de 12 cabezas para Q y 2 para KV. El entrenamiento se realizo sobre 5.5 billones de tokens que incluyen codigo fuente, text-code grounding y datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion QKV bias y tied word embeddings |
| Parametros totales | 1.543.714.304 (1.54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con 28 capas, atencion agrupada por queries (GQA) con 12 cabezas para Q y 2 para KV, y embeddings de palabras compartidos entre la capa de entrada y la de salida. Incluye RoPE (Rotary Position Embeddings) para la codificacion posicional, activacion SwiGLU en las capas feed-forward y normalizacion RMSNorm. El numero de parametros no-embedding es de 1.31B, lo que indica que aproximadamente 0.23B corresponden a los embeddings compartidos.

El entrenamiento se realizo en dos fases: pretraining y post-training. El pretraining utilizo 5.5 billones de tokens que incluyen codigo fuente, text-code grounding y datos sinteticos. El modelo es la version instruction-tuned del Qwen2.5-Coder-1.5B base, lo que implica un proceso de ajuste instructivo posterior, aunque la model card no detalla si se empleo RLHF, DPO u otra tecnica especifica. La familia Qwen2.5-Coder se presenta como una mejora sobre CodeQwen1.5, con avances significativos en generacion de codigo, razonamiento sobre codigo y correccion de codigo.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en tareas de programacion.
- Razonamiento sobre codigo: analisis, explicacion y depuracion de fragmentos de codigo.
- Correccion de codigo (code fixing) y generacion de parches.
- Capacidades matematicas y de razonamiento general, heredadas del modelo base Qwen2.5.
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de actuar como base para agentes de codigo (code agents), segun la model card.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en editores: el modelo puede integrarse en extensiones de IDE para sugerir completados de codigo en tiempo real, aprovechando su bajo tamano (1.54B) para inferencia local con baja latencia.
- Generacion de funciones y scripts: util para crear funciones, scripts de automatizacion o fragmentos de codigo a partir de descripciones en lenguaje natural, con una ventana de 32.768 tokens que permite incluir contexto amplio del proyecto.
- Revision y correccion de codigo: el modelo puede analizar fragmentos de codigo, detectar errores y proponer correcciones, gracias a sus capacidades de code fixing y code reasoning.
- Asistente conversacional tecnico: mediante la plantilla de chat, puede mantener conversaciones multi-turno para resolver dudas de programacion, explicar conceptos o guiar en la depuracion de errores.
- Generacion de documentacion tecnica: puede redactar docstrings, comentarios y documentacion a partir de codigo fuente, aprovechando su entrenamiento en text-code grounding.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite desplegarlo en GPU de consumo o incluso en CPU con cuantizacion, adecuado para entornos de desarrollo locales o pruebas de concepto.
- Base para agentes de codigo: la model card lo presenta como fundamento para aplicaciones de code agents, por lo que puede emplearse como componente de generacion en pipelines agenticos que requieran un modelo ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5-Coder y a la documentacion oficial para consultar los resultados detallados de evaluacion, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 1.54B parametros en precision fp16 requiere aproximadamente 3.1 GB de VRAM para los pesos, mas memoria para el contexto y activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es adecuado para GPU de consumo como RTX 3060, RTX 4060, RTX 4090, asi como para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, por su tamano de 1.54B parametros, es viable en GPU de consumo con al menos 4-6 GB de VRAM en fp16, o menos con cuantizacion.
- Opciones de despliegue: compatible con transformers (se recomienda version >= 4.37.0), text-generation-inference y endpoints compatibles. No se mencionan explicitamente vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, aunque el tag `text-generation-inference` sugiere compatibilidad con TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La model card remite a la documentacion de Qwen para resultados de speed benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (este) | 1.54B | 32.768 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 0.5B | no disponible | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a otros miembros de la misma familia Qwen2.5-Coder, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos de otros autores. No se dispone de resultados de benchmarks para comparar el rendimiento relativo entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al ser un modelo entrenado principalmente con datos en ingles y codigo, puede presentar sesgos propios de los datos de entrenamiento.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo incorrecto o inventar APIs y funciones inexistentes; se recomienda validacion humana y pruebas automatizadas en produccion.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; no se garantiza un rendimiento adecuado en otros idiomas. La ventana de contexto es de 32.768 tokens, por lo que entradas mas largas requeriran truncamiento o estrategias de chunking.
- Restricciones de licencia: licencia Apache-2.0, que permite uso comercial, modificacion y distribucion con atribucion y sin garantias. Se debe incluir el aviso de licencia y el archivo LICENSE correspondiente.
- Caveats para produccion: el repositorio es una publicacion de un usuario tercero (ITLL) con 0 descargas y 0 likes en el momento de la consulta; se recomienda verificar la integridad de los pesos frente al modelo base oficial Qwen/Qwen2.5-Coder-1.5B. La model card no detalla el proceso de post-training (RLHF, DPO, etc.), lo que limita la evaluacion de su comportamiento en dominios especificos. Se requiere transformers >= 4.37.0 para evitar el error `KeyError: 'qwen2'`.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Qwen2.5-Coder-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Blog Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Chat Qwen: https://chat.qwenlm.ai/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
