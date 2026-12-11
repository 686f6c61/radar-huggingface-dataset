# ExclusiveMoviesOfficial/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal denso de 8.190 millones de parametros (6,95 mil millones sin contar embeddings) publicado por el equipo Qwen de Alibaba. Este repositorio concreto (`ExclusiveMoviesOfficial/Qwen3-8B`) es un espejo del modelo oficial `Qwen/Qwen3-8B`, un fine-tune instructivo construido sobre `Qwen/Qwen3-8B-Base`. El modelo resuelve el problema de unificar en un unico checkpoint el razonamiento profundo (modo thinking) y la respuesta rapida (modo non-thinking), permitiendo alternar entre ambos mediante el parametro `enable_thinking` en la plantilla de chat.

La arquitectura es un transformer causal con 36 capas y atencion GQA (32 cabezas de query, 8 de key/value). Su ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 tokens mediante YaRN. La relevancia actual reside en que combina capacidades de razonamiento, agentes, generacion de codigo y soporte de mas de 100 idiomas en un tamano que cabe en GPUs de consumo con cuantizacion, bajo licencia Apache 2.0.

El modelo forma parte de la familia Qwen3, que incluye variantes densas y MoE. Esta version de 8B se posiciona como el punto medio de la gama densa, ofreciendo un equilibrio entre calidad y requisitos de hardware para despliegues en produccion y entornos de investigacion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion GQA |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la model card (soporte habitual via GGUF, AWQ, GPTQ en el ecosistema) |
| Idiomas soportados | mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atencion de query agrupada (GQA), con 32 cabezas de query y 8 de key/value, lo que reduce el coste de memoria del KV cache en inferencia. Los pesos suman 8,2 mil millones de parametros totales, de los cuales 6,95 mil millones corresponden a parametros no de embedding. El contexto nativo es de 32.768 tokens, extensible a 131.072 mediante YaRN, una tecnica de escalado posicional que permite ampliar la ventana sin reentrenamiento completo.

El entrenamiento consta de dos fases: preentrenamiento y post-entrenamiento. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, aunque indica que la familia Qwen3 se construyo sobre entrenamiento extensivo con mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingueismo. El post-entrenamiento incluye alineacion con preferencias humanas, lo que se traduce en mejoras en escritura creativa, role-playing, dialogos multi-turno y seguimiento de instrucciones. La innovacion principal es la capacidad de alternar entre modo thinking y non-thinking dentro del mismo modelo, con etiquetas think que delimitan el contenido de razonamiento.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (razonamiento logico complejo, matematicas, codigo) y modo non-thinking (dialogo general eficiente).
- Generacion de codigo y resolucion de problemas matematicos, con mejoras declaradas frente a QwQ-32B en modo thinking y frente a Qwen2.5 instruct en modo non-thinking.
- Razonamiento de sentido comun y logica.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking), orientado a integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, con rendimiento destacado entre modelos open source en tareas complejas de agente.
- Soporte multilingue de mas de 100 idiomas y dialectos, con seguimiento de instrucciones y traduccion.
- Alineacion con preferencias humanas para escritura creativa, role-playing y dialogos multi-turno.
- Modo thinking activable o desactivable mediante `enable_thinking`, con etiquetas think para separar el razonamiento de la respuesta final.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens (131.072 con YaRN), lo que permite mantener historiales largos de cliente sin perder informacion relevante. El modo non-thinking ofrece respuestas rapidas para consultas simples.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas. El modo thinking es util para tareas de depuracion compleja y razonamiento sobre repositorios.
- Agentes autonomos con herramientas externas: su capacidad de function calling en ambos modos permite construir agentes que consultan APIs, bases de datos o servicios web, con razonamiento multi-paso para descomponer tareas.
- Asistente de investigacion y analisis: el modo thinking facilita el razonamiento sobre documentos largos (hasta 131.072 tokens con YaRN), resumiendo y extrayendo conclusiones de articulos o informes extensos.
- Traduccion y localizacion multilingue: con soporte de mas de 100 idiomas, puede emplearse en pipelines de traduccion automatica y adaptacion de contenido a multiples mercados.
- Educacion y tutoria: el modo thinking permite explicar paso a paso problemas matematicos y logicos, mientras que el modo non-thinking agiliza respuestas en dialogos educativos.
- Generacion de contenido creativo: escritura, role-playing y dialogos multi-turno con alineacion de preferencias humanas, adecuado para asistentes de escritura y generacion de guiones.
- Despliegue en entornos con recursos limitados: con cuantizacion cabe en GPUs de consumo, lo que permite prototipado local y aplicaciones de escritorio mediante Ollama, LMStudio o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras frente a QwQ-32B (modo thinking) y Qwen2.5 instruct (modo non-thinking) en matematicas, generacion de codigo y razonamiento logico de sentido comun, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (BF16) los 8,2B parametros requieren aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizacion; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion. En RTX 4090 cabe en BF16 con contexto limitado; en GPUs de 8-12 GB (RTX 3060, 4060 Ti) requiere cuantizacion 4 bits.
- Opciones de despliegue: vLLM (>=0.8.5) con `--enable-reasoning --reasoning-parser deepseek_r1`; SGLang (>=0.4.6.post1) con `--reasoning-parser qwen3`; llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers para uso local; text-generation-inference segun los tags del repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (este) | 8,2B (6,95B sin embeddings) | 32.768 nativo; 131.072 con YaRN | Apache 2.0 | Modo thinking/non-thinking, tool calling, 100+ idiomas |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 nativo; 131.072 con YaRN | Apache 2.0 | Generacion anterior; sin modo thinking unificado |
| Llama 3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community License | Sin modo thinking; licencia con restricciones de uso |
| QwQ-32B | 32B | 32.768 nativo; 131.072 con YaRN | Apache 2.0 | Solo razonamiento (thinking); mayor coste de hardware |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de cifras de benchmarks en la informacion proporcionada para contrastar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; como modelo entrenado con datos web a gran escala, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el modo thinking puede reducir errores en tareas logicas, pero no los elimina.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; la extension a 131.072 requiere activar YaRN, lo que puede degradar el rendimiento si no se configura correctamente.
- Limitaciones de idioma: aunque declara soporte de mas de 100 idiomas, la calidad puede variar entre ellos; no se especifican niveles por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar el enlace de licencia del modelo original.
- Caveats para produccion: en modo thinking no debe usarse decodificacion greedy (temperatura 0.6, TopP 0.95, TopK 20, MinP 0); el uso de greedy puede provocar degradacion y repeticiones infinitas. Requiere transformers >= 4.51.0 para evitar errores de carga.
- Este repositorio es un espejo con 4 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3-8B`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ExclusiveMoviesOfficial/Qwen3-8B
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Paper referencia 1: https://arxiv.org/abs/2309.00071
- Paper referencia 2: https://arxiv.org/abs/2505.09388
