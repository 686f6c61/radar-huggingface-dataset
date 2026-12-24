# ExclusiveMoviesOfficial/Qwen3-8B

## Resumen
Qwen3-8B es un modelo de lenguaje causal denso de 8.190.735.360 parametros (6,95B sin contar embeddings) desarrollado por QwenLM a partir de la base Qwen/Qwen3-8B-Base. La ficha aqui descrita corresponde a la replicacion ExclusiveMoviesOfficial/Qwen3-8B, publicada en Hugging Face el 9 de diciembre de 2026 con licencia Apache 2.0 y 61 descargas. Esta pensado para generacion de texto, razonamiento y conversacion multi-turno, e incorpora un interruptor `enable_thinking` que permite alternar entre modo de razonamiento profundo y modo de respuesta directa dentro de un mismo modelo.

La arquitectura es un transformer causal de 36 capas con atencion por grupos (GQA) de 32 cabezas de consulta y 8 de clave/valor. La longitud de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante YaRN. Frente a modelos de su mismo tamano, destaca por el soporte de 100 o mas idiomas y dialects, capacidades de uso de herramientas (tool calling) y alineacion orientada a instrucciones.

Su relevancia actual radica en que ocupa el segmento de 8B, donde la inferencia local es viable en GPUs de consumo, manteniendo buenas prestaciones en matematicas, codigo y razonamiento segun la documentacion del autor. No obstante, al tratarse de una publicacion de un tercero y no del repositorio oficial, conviene verificar la integridad de los pesos y el comportamiento antes de un uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.190.735.360 (8,2B; 6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors originales; cuantizaciones GGUF/AWQ disponibles en repositorios comunitarios no citados aqui) |
| Idiomas soportados | 100 o mas idiomas y dialects, segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Capas | 36 |
| Cabezas de atencion (GQA) | 32 de consulta (Q) / 8 de clave-valor (KV) |
| Tamano del repositorio | 16,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso con 36 capas y atencion query-grouped (GQA) de 32 cabezas Q y 8 KV, lo que reduce la memoria de la cache KV frente a atencion multi-cabeza completa. Con 8,2B de parametros totales y 6,95B no-embedding, se situa en el tramo medio de la familia Qwen3, que incluye variantes densas y de mezcla de expertos (MoE). El contexto nativo de 32.768 tokens puede extenderse a 131.072 aplicando YaRN (escalado de las posiciones rotacionales), segun indica la model card.

El entrenamiento combina dos fases explicitas: preentrenamiento (pretraining) y post-entrenamiento, sobre los pesos base de Qwen/Qwen3-8B-Base. La model card menciona mejoras en alineacion de preferencias humanas orientadas a escritura creativa, role-playing, dialogos multi-turno y seguimiento de instrucciones; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF frente a DPO. La innovacion tecnica destacada es el cambio transparente entre modo de razonamiento, con etiquetas think que envuelven el contenido de razonamiento, y modo sin razonamiento, controlado mediante `enable_thinking` en `apply_chat_template`, tambien disponible en las APIs de SGLang y vLLM.

## Capacidades
- Generacion de texto y razonamiento en modo thinking, con etiquetas think para separar el proceso interno de la respuesta final.
- Modo sin razonamiento para dialogo general de baja latencia.
- Generacion de codigo y resolucion de problemas de matematicas.
- Uso de herramientas (tool calling / function calling) en ambos modos, orientado a tareas de agente.
- Razonamiento multi-paso y flujos de agente complejos.
- Seguimiento de instrucciones, multi-turno, escritura creativa y role-playing.
- Capacidad multilingue en 100 o mas idiomas y dialects, con traduccion y seguimiento de instrucciones en varios idiomas.
- Extensibilidad de contexto hasta 131.072 tokens con YaRN.
- Compatibilidad con endpoints OpenAI mediante vLLM y SGLang, y con motores locales (Ollama, LMStudio, MLX-LM, llama.cpp).

## Casos de uso
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con contexto de hasta 32.768 tokens nativos, suficiente para historiales largos y documentos de politicas adjuntos, en modo sin razonamiento para reducir latencia.
- Generacion de codigo asistida: el soporte de tool calling permite integrarlo en pipelines que consultan documentacion, ejecutan tests o llaman a APIs, con modo thinking para problemas de dificultad media.
- Agentes autonomos de varios pasos: planificacion y uso de herramientas encadenadas, aprovechando el razonamiento multi-paso y la API compatible con OpenAI en vLLM o SGLang.
- Analisis de documentos largos: con la extension YaRN a 131.072 tokens se pueden procesar informes extensos, resumenes de contratos o transcripciones en una sola pasada.
- Traduccion y localizacion multilingue: cobertura de mas de 100 idiomas para traduccion y reescritura de contenido, con ajuste de instrucciones por idioma.
- Asistencia en matematicas y sobre problemas: activando modo thinking con las recomendaciones de muestreo del autor (temperatura 0,6, top-p 0,95, top-k 20, min-p 0) para tareas que requieren derivaciones.
- Prototipado academico y evaluacion local: su tamano de 8B permite pruebas en GPU de consumo o servidores de gama media, con despliegue mediante llama.cpp u Ollama.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion oficial del autor (blog, GitHub y documentacion de Qwen) para evaluaciones detalladas, pero no incluye cifras numericas especificas de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware
- VRAM estimada para inferencia (aproximada, no confirmada por la model card): unos 16-17 GB en precision bf16/fp16 para los 8,2B de parametros, mas la cache KV; alrededor de 9-10 GB en cuantizacion de 8 bits; aproximadamente 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas: para bf16, GPUs de 24 GB o mas (A100 40/80 GB, H100, RTX 4090 de 24 GB con margen limitado); para cuantizacion 4-8 bits, GPUs de 8-16 GB (RTX 4080, RTX 3090, L40S).
- Compatible con GPU de consumo: si, en cuantizaciones de 4 a 8 bits cabe en RTX 3090/4090 de 24 GB e incluso en GPUs de 12-16 GB en 4 bits.
- Opciones de despliegue: vLLM (>=0.8.5) con `--enable-reasoning`, SGLang (>=0.4.6.post1) con `--reasoning-parser qwen3`, transformers, llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota practica: para el modo thinking el autor recomienda temperatura 0,6, top-p 0,95, top-k 20, min-p 0 y advierte de no usar decodificacion greedy.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen3-8B (esta ficha) | 8,2B (6,95B sin embeddings) | 32.768 nativo / 131.072 con YaRN | 100+ segun model card | Apache 2.0 | Repositorio de tercero en Hugging Face, 61 descargas |
| Qwen/Qwen3-8B (oficial) | 8,2B | 32.768 nativo / 131.072 con YaRN | 100+ | Apache 2.0 | Repositorio oficial, alto numero de descargas |
| Gemma-2-9B / Gemma-3-9B | ~9B | no disponible en esta ficha | no disponible | Licencia Gemma | Amplia distribucion |
| Llama-3.1-8B Instruct | 8,03B | 131.072 | 8+ idiomas | Llama 3.1 Community License | Amplia distribucion |

No se dispone de cifras de benchmark comparativas en la informacion proporcionada para contrastar rendimiento entre estos modelos. La comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias
- Repositorio de terceros: el modelo esta publicado por ExclusiveMoviesOfficial, no por QwenLM; conviene verificar checksums, procedencia y posibles modificaciones de los pesos antes de usarlo en produccion. Los enlaces de licencia de la model card apuntan al repositorio oficial Qwen/Qwen3-8B.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar afirmaciones incorrectas; no se han publicado evaluaciones de fidelidad en esta informacion.
- Decodificacion greedy: el autor advierte explicitamente de que puede provocar degradacion de rendimiento y repeticiones infinitas en modo thinking.
- Contexto: los 131.072 tokens solo se alcanzan aplicando YaRN; no se describe en la informacion proporcionada el impacto de precisión en esa longitud.
- Idiomas: aunque se declaran 100 o mas, la distribucion real y la calidad por idioma no estan detalladas.
- Alineacion y sesgos: no se publican datos sobre sesgos demograficos, culturales o de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones de atribucion de la licencia; sin embargo, la responsabilidad del autor del repositorio y las condiciones exactas deben consultarse en el archivo LICENSE oficial.
- Uso en agentes: las capacidades de tool calling dependen de la correcta integracion del motor (vLLM/SGLang) y de los parsers de razonamiento; en modo thinking la salida incluye etiquetas think que deben gestionarse.

## Enlaces
- Repositorio Hugging Face (esta publicacion): https://huggingface.co/ExclusiveMoviesOfficial/Qwen3-8B
- Repositorio oficial Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia (modelo oficial): https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Qwen Chat: https://chat.qwen.ai/
- Paper citado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper citado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
