# Miss-Robot/Qwen2.5-7B-Instruct

## Resumen

Qwen2.5-7B-Instruct es la variante afinada por instrucciones del modelo base Qwen2.5-7B, desarrollado por el equipo Qwen de Alibaba Cloud. El repositorio `Miss-Robot/Qwen2.5-7B-Instruct` es una redistribucion del checkpoint oficial bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con `transformers` y text-generation-inference. El modelo resuelve tareas de generacion de texto conversacional, razonamiento, codigo y matematicas en un tamano que cabe en una unica GPU de gama alta consumer.

La arquitectura es un transformer causal decoder-only de 7.610 millones de parametros totales (6.530 millones sin contar embeddings), 28 capas y atencion con Grouped Query Attention (28 cabezas para Q, 4 para KV). Soporta una ventana de contexto completa de 131.072 tokens, aunque la configuracion por defecto de `config.json` esta ajustada a 32.768 tokens; para superar ese limite es necesario activar el escalado RoPE tipo YaRN con factor 4.0. La generacion maxima es de 8.192 tokens.

Su relevancia actual radica en que combina un contexto muy largo con un rendimiento solido en codigo y matematicas para su tamano, manteniendo una licencia permisiva (Apache 2.0) que facilita el uso comercial. Es una opcion habitual para despliegues self-hosted donde se necesita equilibrio entre calidad, latencia y coste de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RoPE, SwiGLU, RMSNorm y bias en QKV |
| Parametros totales | 7.615.616.512 (7,61B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens completos; 32.768 por defecto en `config.json`; generacion hasta 8.192 tokens |
| Tipos de cuantizacion | No especificados en la informacion disponible (pesos originales en bfloat16; cuantizaciones GGUF/AWQ/GPTQ no listadas en este repo) |
| Idiomas soportados | La model card declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); los tags del repo solo listan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5: transformer decoder-only con 28 capas, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con Grouped Query Attention (28 cabezas de query y 4 de key/value), lo que reduce el coste de memoria del KV cache en inferencia. Incluye bias en las proyecciones QKV, un detalle heredado de Qwen2. La longitud de contexto nativa es de 131.072 tokens, ampliable mediante YaRN (paper arXiv:2309.00071), que permite extrapolar la posicion con un factor de escala configurable.

El entrenamiento consta de dos fases: preentrenamiento sobre un corpus multilingue de gran escala y post-entrenamiento con ajuste por instrucciones. Segun la model card, las mejoras frente a Qwen2 en conocimiento, codigo y matematicas provienen del uso de modelos expertos especializados en esos dominios durante la construccion de datos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO mas alla del ajuste por instrucciones.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de roles system/user/assistant mediante `apply_chat_template`.
- Razonamiento, codigo y matematicas con mejoras notables respecto a Qwen2, segun la model card.
- Generacion de textos largos de mas de 8.000 tokens.
- Comprension y generacion de datos estructurados, especialmente JSON y tablas.
- Mayor robustez frente a diversidad de system prompts, util para role-play y condicionamiento de chatbots.
- Soporte multilingue declarado de mas de 29 idiomas.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Tool calling y function calling: no se detalla explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no se detallan explicitamente en la informacion disponible.
- Modo thinking, vision o audio: no disponibles en este modelo.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana (previa activacion de YaRN), lo que permite mantener el historial completo de un cliente sin truncar.
- Generacion de codigo en produccion: su mejora en codigo respecto a Qwen2 y su licencia Apache 2.0 lo hacen apto para integrarse en pipelines de CI/CD como asistente de revision o generacion de parches.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos que superan los 32.000 tokens, usando la configuracion YaRN con factor 4.0.
- Generacion de JSON estructurado: util para rellenar formularios, extraer entidades o construir respuestas de API con esquema fijo, gracias a su mejora en salidas estructuradas.
- Chatbot multilingue: despliegue en entornos con usuarios en espanol, ingles, frances, aleman, chino y otros idiomas declarados, con un unico modelo.
- Role-play y asistentes con personalidad: la mayor resiliencia a system prompts diversos facilita definir personajes y condiciones de comportamiento estables.
- Procesamiento de tablas y datos tabulares: extraccion y transformacion de informacion en hojas de calculo o CSV embebidos en prompts.
- Despliegue self-hosted en una sola GPU: al ser un modelo de 7,6B, cabe en GPUs consumer de gama alta con cuantizacion adecuada, lo que permite ofrecer un servicio interno sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 para los resultados detallados de evaluacion, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM en cuantizacion de 8 bits: en torno a 8-9 GB para pesos; en 4 bits, en torno a 4-5 GB, aunque estas cuantizaciones no estan listadas en este repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 131.072 tokens y alto throughput; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090 o similar para cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en bfloat16 con contexto limitado, y en GPUs de 16-24 GB con cuantizacion.
- Opciones de despliegue: `transformers` (version igual o superior a 4.37.0), vLLM (recomendado por el autor para produccion), text-generation-inference, y frameworks compatibles con safetensors. No se confirma soporte de llama.cpp u Ollama en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la documentacion de benchmarks de velocidad de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (este repo) | 7,61B | 131.072 (32.768 por defecto) | Apache 2.0 | Denso, GQA, multilingue declarado |
| Qwen2.5-7B (base) | 7,61B | 131.072 | Apache 2.0 | Sin ajuste por instrucciones; requiere post-entrenamiento |
| Qwen2-7B-Instruct | 7,07B | 131.072 | Apache 2.0 | Generacion anterior; menor rendimiento en codigo y matematicas segun la model card |
| Modelos de 7-8B de otros proveedores | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con corpus web, puede reflejar sesgos de genero, etnia o idioma.
- Riesgo de alucinacion: presente en tareas de conocimiento factual, especialmente fuera de los dominios mejor cubiertos; no se ofrecen tasas de alucinacion.
- Limitaciones de contexto: aunque la ventana nativa es de 131.072 tokens, la configuracion por defecto es de 32.768; activar YaRN con factor 4.0 puede degradar el rendimiento en textos cortos, segun advierte la propia model card.
- Limitaciones de idioma: los tags del repositorio solo declaran `en`, aunque la model card afirma soporte de mas de 29 idiomas; conviene validar la calidad en espanol antes de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: este repositorio es una redistribucion no oficial (autor `Miss-Robot`, 0 descargas y 0 likes en el momento de la consulta); para produccion se recomienda usar el checkpoint oficial `Qwen/Qwen2.5-7B-Instruct`.
- Compatibilidad: requiere `transformers` 4.37.0 o superior; versiones anteriores fallan con `KeyError: 'qwen2'`.
- vLLM solo soporta YaRN estatico, lo que puede afectar a textos cortos si se deja activado permanentemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Miss-Robot/Qwen2.5-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Checkpoint oficial instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Documentacion de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Chat demo: https://chat.qwenlm.ai/
- Licencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
