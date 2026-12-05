# ehexgb/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Qwen2.5-1.5B-Instruct, desarrollado por el equipo Qwen de Alibaba Cloud. Se trata de un modelo de lenguaje causal de tipo transformer, instruction-tuned, con 1.540 millones de parametros (1.310 millones sin contar los embeddings), disenado para generacion de texto, conversacion y tareas de instruccion en entornos con recursos limitados. Esta publicacion concreta, alojada por el usuario ehexgb, empaqueta los pesos en multiples niveles de cuantizacion GGUF para su uso con llama.cpp y herramientas compatibles.

El modelo base Qwen2.5-1.5B-Instruct forma parte de la familia Qwen2.5, que abarca modelos desde 0.5 hasta 72 mil millones de parametros. Esta variante de 1.5B incorpora mejoras sobre Qwen2 en conocimiento, codigo, matematicas, seguimiento de instrucciones y generacion de texto largo, con soporte de contexto completo de 32.768 tokens y generacion de hasta 8.192 tokens. Su tamano compacto lo hace apto para inferencia en CPU o GPU de consumo.

La relevancia de esta ficha radica en que ofrece el modelo en formato GGUF listo para desplegar localmente con llama.cpp, Ollama u otros runners compatibles, con licencia Apache 2.0 que permite uso comercial. Es una opcion practica para prototipado rapido, asistentes locales y pipelines donde el coste por inferencia o la privacidad de los datos son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, attention QKV bias y embeddings atados |
| Parametros totales | 1.540 millones (1.777.088.000 segun safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens completos; generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | La model card declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); la etiqueta del repo solo declara "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 13,3 GB con multiples cuantizaciones) |
| Numero de capas | 28 |
| Cabezas de atencion (GQA) | 12 para Q, 2 para KV |
| Etapa de entrenamiento | Preentrenamiento y post-entrenamiento (instruction-tuned) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal clasica con mejoras propias de la familia Qwen2.5: codificacion posicional rotatoria (RoPE), activacion SwiGLU en las capas feed-forward, normalizacion RMSNorm y sesgo en las proyecciones QKV de la atencion. Usa Grouped Query Attention (GQA) con 12 cabezas para las consultas y 2 para claves y valores, lo que reduce el coste de memoria del KV cache durante la inferencia. Los embeddings de entrada y salida estan atados, lo que reduce el numero de parametros efectivos.

El modelo base Qwen2.5-1.5B-Instruct fue preentrenado y posteriormente ajustado con instrucciones por el equipo Qwen. La model card del modelo base menciona mejoras en conocimiento general, codigo y matematicas gracias a modelos expertos especializados en esos dominios, asi como una mayor robustez frente a la diversidad de system prompts. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO mas alla del post-entrenamiento generico. Esta publicacion GGUF no introduce cambios arquitectonicos: es una conversion y cuantizacion del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat.
- Razonamiento y seguimiento de instrucciones, con mejoras declaradas en instrucciones complejas y system prompts diversos.
- Generacion de codigo y matematicas, con mejoras respecto a Qwen2 segun la model card del modelo base.
- Generacion de textos largos (hasta 8.192 tokens) y comprension de contexto extenso (32.768 tokens).
- Comprension y generacion de datos estructurados, especialmente JSON, y comprension de tablas.
- Soporte multilingue declarado de mas de 29 idiomas en el modelo base, aunque la etiqueta del repo solo indica ingles.
- Capacidad de role-play y condicionamiento de chatbot gracias a la robustez frente a system prompts.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode) para esta variante de 1.5B.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno en un equipo de sobremesa gracias a sus 32.768 tokens de contexto y a las cuantizaciones q4_K_M o q5_K_M, que caben en memoria de GPU de consumo o incluso en CPU.
- Prototipado rapido de chatbots: con llama.cpp u Ollama se puede levantar un endpoint de chat en minutos, usando el formato de conversacion nativo y system prompts personalizados, ideal para validar flujos antes de escalar a modelos mayores.
- Generacion y formateo de JSON en pipelines: su capacidad declarada para generar salidas estructuradas permite usarlo como extractor de campos o normalizador de datos en tareas de integracion, con validacion posterior.
- Resumen y procesamiento de documentos de longitud media: con 32.768 tokens de contexto puede resumir articulos, informes o hilos de correo completos en una sola pasada, sin necesidad de trocear.
- Educacion y tutoria automatizada: al ser un modelo instruction-tuned compacto y multilingue, puede generar explicaciones, ejercicios y correcciones en espanol y otros idiomas, desplegado en entornos con privacidad de datos.
- Generacion de codigo asistida en local: util para autocompletado, explicacion de fragmentos y generacion de scripts en entornos de desarrollo sin conexion, integr-andolo en editores mediante servidores compatibles con la API de llama.cpp.
- Clasificacion y etiquetado de texto: tareas de moderacion, categorizacion o extraccion de entidades en lotes, donde el bajo coste por inferencia y la licencia Apache 2.0 facilitan el despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta publicacion GGUF concreta. La model card remite al blog de Qwen2.5 y a la documentacion de cuantizacion para resultados detallados, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB para q2_K, 1,3-1,5 GB para q4_K_M, 1,6-1,8 GB para q5_K_M, 1,9-2,1 GB para q6_K y 2,3-2,6 GB para q8_0, sin contar el KV cache.
- El KV cache para 32.768 tokens con GQA (2 cabezas KV, 28 capas) anade un coste adicional moderado; conviene reservar memoria extra si se usa contexto completo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones q4/q5 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta sobredimensionado para las dos ultimas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y runners compatibles con GGUF; no se documenta soporte nativo en vLLM o TGI para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la documentacion de speed benchmark de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este, GGUF) | 1,54B | 32.768 | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks en la informacion proporcionada para comparar rendimiento entre estos modelos. Frente a Qwen2.5-0.5B, este modelo ofrece mayor capacidad a cambio de mas memoria; frente a Qwen2.5-3B, es mas ligero pero con menor capacidad. Frente a Llama 3.2-1B, la licencia Apache 2.0 de Qwen2.5 es mas permisiva para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como modelo entrenado con datos web, es probable que herede sesgos sociales y culturales, pero no se aportan detalles.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano; la capacidad reducida de 1,5B aumenta la probabilidad de respuestas incorrectas en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: aunque la model card del modelo base declara mas de 29 idiomas, la etiqueta del repo solo indica ingles; el rendimiento en espanol y otros idiomas puede ser inferior al del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se atribuya correctamente.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes y fue creado en una fecha futura respecto a la redaccion; conviene verificar la integridad de los archivos y la procedencia antes de usarlo en produccion. Ademas, no se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse.
- El repo ocupa 13,3 GB porque incluye todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ehexgb/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Guia de llama.cpp para Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantizacion: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
