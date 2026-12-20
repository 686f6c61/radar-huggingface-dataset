# EryriLabs/llama-3.2-uk-legislation-3b

## Resumen

Llama 3.2 UK Legislation 3B es un modelo de lenguaje de 3.606.752.256 parametros desarrollado por EryriLabs (GPT-LABS.AI, proyecto personal de Dwain Barnes) a partir de la arquitectura Llama 3.2 3B de Meta, concretamente del checkpoint `unsloth/Llama-3.2-3B`. Se trata de un modelo base preentrenado sobre textos legislativos del Reino Unido extraidos del dataset `santoshtyss/uk_legislation`, sin fase de fine-tuning posterior. Su proposito es servir como punto de partida para desarrollos posteriores en el dominio legal britanico.

El modelo se publico en noviembre de 2024 como parte de una serie de articulos de blog sobre como construir un LLM especializado en legislacion del Reino Unido. Al ser un checkpoint base y no un modelo instruido, no incorpora alineamiento conversacional ni capacidades de seguimiento de instrucciones, y el propio autor advierte explicitamente que no es adecuado para aplicaciones que requieran alta precision o comprension matizada de legislacion sin un fine-tuning adicional.

Su relevancia es limitada pero clara para la comunidad: proporciona un punto de partida abierto (licencia CC BY 4.0) para experimentacion en el dominio legal, con un coste de inferencia bajo gracias a sus ~3.600 millones de parametros, y documenta una metodologia reproducible de preentrenamiento de dominio en una serie de blog.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Modelo base | unsloth/Llama-3.2-3B |
| Dataset de preentrenamiento | santoshtyss/uk_legislation |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 11 / 0 |
| Fecha de creacion | 2024-11-23 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Llama 3.2 3B, un modelo denso de aproximadamente 3.600 millones de parametros, con la configuracion estandar de la familia Llama 3.2 (mecanismo de atencion con RoPE, normalizacion RMSNorm, activacion SwiGLU y tokenizador de Llama 3). No se han documentado en la model card innovaciones tecnicas adicionales ni modificaciones estructurales respecto al modelo base.

El entrenamiento consistio en un preentrenamiento adicional (continued pretraining) sobre el dataset `santoshtyss/uk_legislation`, compuesto por textos legislativos del Reino Unido. La model card indica que el modelo se entreno sobre "un dataset diverso de texto general" y que la infraestructura de computo fueron GPUs de alto rendimiento (NVIDIA A100), aunque no se especifica el numero de tokens, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la receta de preentrenamiento en la model card; la referencia al articulo de blog sugiere que la metodologia completa se describe alli. El autor indica que se trata de un checkpoint base sin fine-tuning, pensado para ser adaptado posteriormente.

## Capacidades

- Generacion de texto autoregresiva en ingles, con especializacion de dominio hacia el vocabulario y las estructuras de la legislacion britanica.
- Comprension y generacion de texto en el dominio legal del Reino Unido, limitada al preentrenamiento sin alineamiento.
- Modelo base: no dispone de modo de seguimiento de instrucciones, chat ni etiquetas think.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad multimodal (vision, audio) ni de razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Capacidad de continuacion de texto y completado de prompts, util para tareas de modelado de lenguaje y como base de fine-tuning.

## Casos de uso

- Fine-tuning para clasificacion de documentos legales: el modelo puede adaptarse con LoRA o fine-tuning completo para clasificar fragmentos legislativos por tipo de norma, materia o jurisdiccion, aprovechando su vocabulario especializado en legislacion britanica.
- Punto de partida para asistentes legales especializados: sirve como checkpoint inicial sobre el que aplicar SFT y preferencias para construir un asistente que responda preguntas sobre legislacion del Reino Unido, con la advertencia de que requiere evaluacion rigurosa antes de cualquier uso real.
- Generacion aumentada por recuperacion (RAG) sobre corpus legales: el modelo puede integrarse en pipelines RAG donde recupera articulos legislativos y genera resumenes o explicaciones, usando su conocimiento de dominio como base.
- Investigacion academica en NLP juridico: util como modelo de referencia en experimentos de dominio legal, comparando el efecto del continued pretraining frente al modelo base Llama 3.2 3B.
- Extraccion de informacion estructurada de textos legales: con fine-tuning, puede adaptarse para extraer entidades, fechas de entrada en vigor o referencias cruzadas de documentos legislativos.
- Prototipado de bajo coste en entornos con recursos limitados: al ser un modelo de ~3,6B parametros, puede ejecutarse en GPUs de consumo para experimentacion y desarrollo de prototipos legales.
- Generacion de texto sintetico en dominio legal: puede utilizarse para aumentar datos de entrenamiento en tareas legales, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB de pesos, por lo que se recomienda un minimo de 8-10 GB de VRAM para inferencia con overhead.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB; en cuantizacion de 4 bits: aproximadamente 2,5-3 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: NVIDIA A100 o H100 para entrenamiento y fine-tuning; NVIDIA RTX 4090, RTX 3090 o RTX 4080 para inferencia en precision completa.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM en FP16, y en GPUs de 4-6 GB con cuantizacion de 4 bits (no se han publicado cuantizaciones oficiales GGUF, aunque el modelo base Llama 3.2 3B dispone de ellas y son compatibles con la arquitectura).
- Opciones de despliegue: Transformers (ejemplo incluido en la model card), vLLM, llama.cpp, Ollama y TGI, aunque el autor solo documenta Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EryriLabs/llama-3.2-uk-legislation-3b | 3,6B | no disponible | CC BY 4.0 | Hugging Face (11 descargas) | Base preentrenado en legislacion UK, sin fine-tuning |
| unsloth/Llama-3.2-3B | 3,2B | 128K (segun Llama 3.2) | Llama 3.2 Community License | Hugging Face (amplia) | Modelo base original sin especializacion de dominio |
| Llama 3.2 3B Instruct (Meta) | 3,2B | 128K | Llama 3.2 Community License | Hugging Face (amplia) | Version alineada para instrucciones, no especializada en derecho |

La comparativa se limita a estos modelos porque no se dispone de informacion sobre otros modelos especializados en legislacion del Reino Unido de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin fine-tuning: no sigue instrucciones de forma fiable y puede generar respuestas genericas o inapropiadas para tareas concretas.
- No es adecuado para proporcionar asesoramiento legal ni para aplicaciones que requieran alta precision o comprension matizada de legislacion sin un fine-tuning y evaluacion rigurosos.
- Riesgo de alucinacion: como todo LLM, puede generar contenido inexacto, especialmente en un dominio donde la precision factual es critica; el autor advierte explicitamente que las salidas no constituyen asesoramiento legal, medico, financiero ni de seguridad.
- Sesgos: puede reflejar sesgos presentes en los datos de preentrenamiento; el autor recomienda evaluar criticamente las salidas en cuanto a exactitud e imparcialidad.
- Limitacion idiomatica: solo ingles; no soporta castellano ni otros idiomas.
- Longitud de contexto: no documentada en la informacion proporcionada; se asume la del modelo base Llama 3.2 3B (128K tokens), pero no esta confirmada en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero debe respetarse tambien la licencia del modelo base Llama 3.2 (Llama 3.2 Community License), que impone restricciones adicionales (entre ellas, condiciones para uso comercial a gran escala y politicas de uso aceptable).
- Proyecto personal sin soporte: el autor declara que es un proyecto hobby independiente, proporcionado "AS IS", sin garantias ni responsabilidad por el uso, las salidas o el impacto en sistemas.
- Comunidad muy reducida (11 descargas, 0 likes) y ausencia de evaluaciones publicadas: no hay evidencia empirica de su calidad frente al modelo base.
- No se documentan cuantizaciones oficiales ni formatos GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/llama-3.2-uk-legislation-3b
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B
- Dataset de preentrenamiento: https://huggingface.co/datasets/santoshtyss/uk_legislation
- Articulo de blog (Parte 1 - Pretraining): https://www.gpt-labs.ai/post/making-a-domain-specific-uk-legislation-llm-part-1-pretraining
- Sitio del autor: https://gpt-labs.ai
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
