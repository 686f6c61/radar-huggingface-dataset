# FangedSpectre/Qwen3-0.6B

## Resumen

Qwen3-0.6B es la variante más pequeña de la familia Qwen3 de modelos de lenguaje causales desarrollada por Qwen (Alibaba). Se trata de un modelo denso de 0,6 mil millones de parámetros (0,44B sin contar embeddings) entrenado en dos fases, preentrenamiento y postentrenamiento, sobre el checkpoint base Qwen/Qwen3-0.6B-Base. Su principal innovación es el soporte nativo de conmutación entre modo de razonamiento (thinking mode, con etiquetas think) y modo directo (non-thinking mode) dentro de un único modelo, lo que permite equilibrar calidad de razonamiento y latencia según la tarea.

La ficha corresponde a la réplica publicada por el usuario FangedSpectre, que reproduce la model card oficial de Qwen3-0.6B bajo licencia Apache 2.0. El modelo emplea una arquitectura transformer con 28 capas y atención con GQA (16 cabezas de consulta y 8 de clave/valor), con una ventana de contexto de 32.768 tokens. Está orientado a despliegues con recursos limitados, ejecución local en hardware de consumo y aplicaciones de agentes y tool calling, donde el tamaño reducido permite inferencia de baja latencia sin renunciar a capacidades multilingües (más de 100 idiomas y dialectos según la documentación oficial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 751.632.384 (0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (soporte via llama.cpp, Ollama, LMStudio, MLX-LM, KTransformers) |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card oficial); el campo de idiomas del Hub no esta disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 28 capas, 16 cabezas de atención para consulta y 8 para clave/valor (GQA), y 0,44B de parámetros no pertenecientes a embeddings. Fue entrenado en dos etapas: preentrenamiento sobre un corpus extenso y postentrenamiento con alineación de preferencias humanas, según indica la model card oficial de la familia Qwen3. No se detalla en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

La innovación técnica destacada es la conmutación entre modo de razonamiento y modo directo mediante el parámetro `enable_thinking` en `apply_chat_template`. En modo thinking, el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final, con parámetros de muestreo recomendados de Temperature=0.6, TopP=0.95, TopK=20 y MinP=0. En modo non-thinking, el modelo responde de forma directa para diálogos generales. La model card advierte de que, si aparecen repeticiones excesivas, conviene aplicar `presence_penalty` de 1.5.

## Capacidades

- Generación de texto y conversación multi-turno en modo directo y en modo razonamiento.
- Razonamiento lógico y matemático mejorado en modo thinking, según la documentación oficial de Qwen3.
- Generación de código y tareas de programación.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso para tareas complejas con herramientas externas.
- Multilingüe: más de 100 idiomas y dialectos, con instrucciones y traducción.
- Conmutación explícita entre modo thinking y non-thinking mediante `enable_thinking`.
- Compatible con APIs OpenAI a través de SGLang y vLLM, con parser de razonamiento qwen3 o deepseek_r1.

## Casos de uso

- Asistente conversacional local en equipos de consumo: el modelo cabe en GPU de gama media y permite diálogos multi-turno con hasta 32.768 tokens de contexto, útil para aplicaciones de escritorio o prototipos sin conexión.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y puede integrarse con herramientas de consulta de pedidos o bases de conocimiento mediante tool calling.
- Generación de código asistida en entornos de desarrollo: soporta function calling y puede integrarse en pipelines de CI/CD o editores para autocompletado y explicación de código.
- Agentes autónomos ligeros: su soporte de razonamiento multi-paso y tool calling permite construir agentes que consulten APIs, ejecuten búsquedas o encadenen acciones con un coste computacional bajo.
- Traducción y procesamiento multilingüe: cubre más de 100 idiomas y dialectos, adecuado para tareas de traducción y atención multilingüe en aplicaciones con presupuesto reducido.
- Clasificación y extracción de información estructurada: el modo non-thinking ofrece respuestas rápidas para tareas de etiquetado, resumen o extracción JSON en pipelines de datos.
- Educación y tutoría: el modo thinking permite explicar paso a paso problemas matemáticos o lógicos, mientras que el modo directo sirve para preguntas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en FP16/BF16 para los 0,6B parámetros; alrededor de 0,4-0,6 GB con cuantización de 4 bits (estimación basada en el tamaño de parámetros, no en datos oficiales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU con cuantización.
- Opciones de despliegue: vLLM (>=0.8.5), SGLang (>=0.4.6.post1), Ollama, LMStudio, MLX-LM, llama.cpp, KTransformers y transformers (>=4.51.0).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-0.6B (esta ficha) | 0,6B (0,44B no embedding) | 32.768 | Apache 2.0 | Hugging Face, vLLM, SGLang, Ollama, llama.cpp |
| Qwen2.5-0.5B | 0,5B | no disponible en esta informacion | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Gemma 2 2B | 2B | no disponible en esta informacion | Gemma Terms | Hugging Face, Ollama, llama.cpp |
| Llama 3.2 1B | 1B | no disponible en esta informacion | Llama 3.2 Community License | Hugging Face, Ollama, llama.cpp |

La comparativa se limita a parámetros y licencia porque no hay datos de benchmarks ni de contexto de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede reproducir sesgos presentes en el corpus.
- Riesgo de alucinación: presente, especialmente en modo non-thinking y en tareas factuales; el modo thinking reduce pero no elimina el riesgo.
- Limitaciones de contexto: ventana de 32.768 tokens; no se documenta soporte de extensiones más allá de ese límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: la model card advierte de repeticiones excesivas en algunos casos y recomienda `presence_penalty` de 1.5; requiere transformers >= 4.51.0 para evitar el error `KeyError: 'qwen3'`.
- El repositorio corresponde a una réplica de usuario (FangedSpectre) con 47 descargas y 0 likes; para producción se recomienda usar el checkpoint oficial Qwen/Qwen3-0.6B.
- El campo de idiomas del Hub no está disponible; la cifra de más de 100 idiomas proviene de la model card oficial de la familia Qwen3.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/FangedSpectre/Qwen3-0.6B
- Checkpoint oficial: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
