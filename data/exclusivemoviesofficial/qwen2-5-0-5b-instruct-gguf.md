# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF

## Resumen
Qwen2.5-0.5B-Instruct-GGUF es la distribucion en formato GGUF del modelo instructivo Qwen2.5-0.5B-Instruct, desarrollado por Qwen Team (Alibaba Cloud). Se trata de un modelo de lenguaje causal de 0,49 mil millones de parametros, disenado para generacion de texto y conversacion con instrucciones.

El modelo resuelve la necesidad de ejecutar un asistente conversacional ligero en hardware modesto, incluyendo CPU y tarjetas graficas de consumo, gracias a su formato GGUF cuantizado compatible con llama.cpp. Aunque el repositorio analizado correponde a una republicacion de ExclusiveMoviesOfficial, los pesos son identicos (verificado por sha256) a los de la fuente original.

Su relevancia radica en que ofrece la base de conocimiento y capacidades de la familia Qwen2.5 en un tamano minimo, con soporte de hasta 32.768 tokens de contexto, GQA y cuantizaciones que van de q2_K a q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RoPE, SwiGLU, RMSNorm, Attention QKV bias y embeddings atados |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (generacion de hasta 8.192 tokens) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0; ademas fp16-conv y q4_k_m-conv anadidos por el republicador |
| Idiomas soportados | Ingles (segun el repositorio); la fuente original declara mas de 29 idiomas en la familia Qwen2.5 |
| Licencia | Apache 2.0 segun la fuente original; el campo de licencia del repositorio indica proprietary-exclusive-movies-ltd (contradiccion a revisar) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer causal con 24 capas, atencion con Grouped-Query Attention (14 cabezas de consulta y 2 de clave/valor), Rotary Position Embeddings (RoPE), activaciones SwiGLU, normalizacion RMSNorm y embeddings de palabras atados. Los parametros no correspondientes a embeddings son 0,36B.

Segun la model card de la fuente original, el entrenamiento incluyo etapas de preentrenamiento y post-entrenamiento (instruction tuning). La familia Qwen2.5 incorpora mejoras en conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens) y comprension de datos estructurados. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se uso RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Seguimiento de instrucciones, incluyendo system prompts y role-play.
- Generacion de codigo y matematicas basicas.
- Generacion de textos largos (mas de 8K tokens) y estructurados (JSON, tablas).
- Comprension de datos estructurados como tablas.
- Soporte multilingue declarado por la fuente original (mas de 29 idiomas).
- Compatible con endpoints (endpoints_compatible) y modo conversacional en llama.cpp.
- No se documenta soporte explicito de tool calling, agentes o vision en la informacion disponible.

## Casos de uso
- Asistente de chat ligero en CPU: se puede ejecutar con llama-cli en modo conversacional (-cnv) para prototipos de chatbot sin GPU, gracias al formato GGUF y las cuantizaciones q4_K_M o q8_0.
- Generacion de JSON y estructurado en pipelines: el modelo tiene mejoras declaradas en generacion de salidas estructuradas, util para extraer datos de formularios o clasificar texto.
- Autocompletado y generacion de texto embebido: su tamano reducido permite integrarlo en aplicaciones de escritorio o moviles como motor local de generacion.
- Educacion y prototipado de investigacion: ideal para probar tecnicas de prompting y evaluacion sin grandes recursos de computo.
- Traduccion y generacion multilingue ligera: la familia declara soporte de mas de 29 idiomas, util para tareas basicas de traduccion.
- Generacion de codigo asistida en entornos con pocos recursos: puede sugerir fragmentos simples de codigo, aunque con capacidad limitada por su tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks concretos en la informacion disponible. La model card remite a los benchmarks de la familia Qwen2.5 en el blog oficial y a las tablas comparativas de cuantizacion y velocidad de la documentacion.

## Requisitos de hardware
- VRAM estimada: en q8_0 aproximadamente 0,6 GB; en q4_K_M aproximadamente 0,4 GB; en fp16-conv aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU de consumo, incluidas RTX 3060, RTX 4090, y tambien ejecucion en CPU.
- Cabe en GPU de consumo: si, en practicamente todas, incluso en tarjetas con 4 GB o menos.
- Opciones de despliegue: llama.cpp (principal), Ollama, vLLM y TGI (segun compatibilidad con arquitectura Qwen2.5).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (fuente) | 0,49B | 32.768 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct-GGUF | 1,5B | 32.768 | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct-GGUF | 3B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; como modelo pequeno tiende a heredar sesgos de los datos de entrenamiento.
- Riesgo de alucinacion: elevado en comparacion con modelos de mayor tamano; no apto para tareas que exijan alta precision factual.
- Limitaciones de contexto o idioma: el repositorio indica solo ingles; el soporte multilingue de la familia puede degradarse en 0,5B.
- Restricciones de licencia: existe contradiccion entre la licencia declarada en el repositorio (proprietary-exclusive-movies-ltd) y la licencia de la fuente original (Apache 2.0). Conviene verificar antes de uso comercial.
- Caveat de produccion: es una republicacion; los archivos fp16-conv y q4_k_m-conv no provienen del repositorio original y deben verificarse.
- Capacidad limitada para razonamiento complejo, tool calling y agentes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio fuente: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
- Benchmark de cuantizacion: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
