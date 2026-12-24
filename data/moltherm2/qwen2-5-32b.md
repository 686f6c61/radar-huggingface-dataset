# moltherm2/Qwen2.5-32B

## Resumen

Qwen2.5-32B es la variante base de 32.500 millones de parámetros de la familia Qwen2.5, desarrollada por el equipo Qwen de Alibaba. Este repositorio, publicado por el usuario `moltherm2`, redistribuye los pesos del modelo base original bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal (solo decodificador) orientado a la generación de texto, entrenado en fase de preentrenamiento y sin ajuste posterior para instrucciones ni conversación.

La relevancia de esta versión radica en su equilibrio entre tamaño y capacidades: con 32.500 millones de parámetros, 64 capas y una ventana de contexto de 131.072 tokens, ofrece un rendimiento notable en código, matemáticas y comprensión de datos estructurados, además de soporte multilingüe en más de 29 idiomas. Al ser un modelo base, está pensado como punto de partida para fine-tuning supervisado (SFT), RLHF o preentrenamiento continuado, no para uso directo en chat.

La arquitectura emplea transformers con RoPE, SwiGLU, RMSNorm y sesgo en las proyecciones QKV, con atención de consultas agrupadas (GQA) de 40 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria en inferencia respecto a atención multi-cabeza completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (solo decodificador) con RoPE, SwiGLU, RMSNorm y sesgo QKV |
| Parametros totales | 32.5B (31.0B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131,072 tokens (generacion hasta 8K tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 29 idiomas segun la model card (ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe y otros); la etiqueta del repo solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explicitamente; el repo ocupa 23.4 GB, compatible con safetensors en transformers |
| Capas | 64 |
| Cabezas de atencion | 40 Q / 8 KV (GQA) |
| Etapa de entrenamiento | Preentrenamiento (modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5 descrita en el informe técnico arXiv:2407.10671. Es un transformer causal con 64 capas, normalización RMSNorm, activación SwiGLU en las capas feed-forward, codificación posicional rotatoria (RoPE) y sesgo en las proyecciones de consulta, clave y valor. La atención utiliza GQA con 40 cabezas de consulta y 8 de clave-valor, una decisión de diseño que reduce el tamaño de la caché KV y facilita el despliegue con contextos largos.

Según la model card, el entrenamiento corresponde a la fase de preentrenamiento de la familia Qwen2.5, que incluye modelos especializados en código y matemáticas y mejoras en seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados como tablas y generación de salidas estructuradas, especialmente JSON. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta variante base; la model card indica explícitamente que no se recomienda usar modelos base para conversación y que el ajuste posterior queda a cargo del usuario.

## Capacidades

- Generación de texto autoregresiva en modo completado, sin formato de chat ni plantilla de instrucciones.
- Razonamiento y conocimiento general mejorados respecto a Qwen2, según la documentación del autor.
- Capacidades reforzadas en código y matemáticas gracias a modelos expertos especializados en esos dominios.
- Comprensión de datos estructurados (tablas) y generación de salidas estructuradas, en particular JSON.
- Generación de textos largos de más de 8K tokens y soporte de contexto de hasta 131.072 tokens.
- Multilingüismo en más de 29 idiomas según la model card, aunque la etiqueta del repositorio solo declara inglés.
- Mayor resiliencia ante diversidad de system prompts, útil como base para role-play y chatbots tras ajuste.
- No incluye de forma nativa tool calling, function calling, modo thinking, visión ni audio en esta variante base.

## Casos de uso

- Fine-tuning supervisado para asistentes de dominio: al ser un modelo base de 32.5B con licencia Apache 2.0, es adecuado como punto de partida para SFT con datos propios de un sector (legal, sanitario, industrial) y obtener un asistente especializado sin restricciones comerciales.
- Generación de código en pipelines internos: sus mejoras en código permiten usarlo como modelo de completado en entornos de desarrollo, integrándolo mediante la API de transformers o servidores de inferencia compatibles.
- Procesamiento de documentos largos: con 131.072 tokens de contexto puede ingerir contratos, informes o expedientes completos y generar resúmenes o extracciones estructuradas en JSON.
- Extracción de datos de tablas y formularios: la mejora en comprensión de datos estructurados y salidas JSON lo hace útil para tareas de parsing y normalización de información tabular.
- Generación de texto largo: la capacidad de producir más de 8K tokens lo hace apto para redacción de informes, documentación técnica o artículos con coherencia a lo largo de secciones extensas.
- Preentrenamiento continuado en dominios especializados: equipos con corpus propios (por ejemplo, documentación técnica o literatura científica) pueden continuar el preentrenamiento para adaptar el modelo antes de un SFT.
- Investigación en evaluación de modelos base: su tamaño intermedio (32.5B) y su licencia permisiva lo convierten en una referencia útil para estudios comparativos de escalado y de técnicas de ajuste.
- Generación multilingüe: aunque la etiqueta del repo solo declara inglés, la model card indica soporte de más de 29 idiomas, lo que permite tareas de traducción o generación en español, francés, alemán, árabe, etc., tras validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentación oficial para las evaluaciones detalladas, pero no incluye tablas de MMLU, HumanEval, GSM8K u otras métricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 65 GB solo para pesos, más la caché KV; se recomienda al menos 80 GB para contextos moderados.
- VRAM en cuantización de 8 bits: alrededor de 33-35 GB de pesos, viable en una A100 40GB o H100 80GB.
- VRAM en cuantización de 4 bits: alrededor de 17-19 GB de pesos, lo que permite ejecución en GPUs de consumo como RTX 4090 (24 GB) con contextos cortos o moderados.
- GPUs recomendadas: A100 80GB, H100 80GB o múltiples A100 40GB para BF16; RTX 4090 o RTX 3090 para cuantización 4 bits.
- Opciones de despliegue: transformers (versión >= 4.37.0, requerida para evitar el error `KeyError: 'qwen2'`), vLLM, TGI, llama.cpp y Ollama mediante conversión a GGUF, aunque la información proporcionada no confirma la disponibilidad de pesos GGUF en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de benchmarks de velocidad de la documentación de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-32B (este repo) | 32.5B | 131,072 | Apache 2.0 | Modelo base, sin ajuste de instrucciones |
| Qwen2.5-32B-Instruct | 32.5B | 131,072 | Apache 2.0 | Variante ajustada para conversacion e instrucciones |
| Qwen2.5-72B | 72.5B | 131,072 | Apache 2.0 (Qwen License en algunas variantes) | Mayor capacidad, mayores requisitos de hardware |
| Llama 3.1 70B | 70B | 128,000 | Llama 3.1 Community License | Licencia con restricciones comerciales adicionales |

La comparativa se limita a modelos de la misma familia y a alternativas de tamaño cercano o superior; no se dispone de datos de benchmarks en la información proporcionada para comparar rendimiento numérico.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni conversación, por lo que su uso directo en chat produce resultados pobres; requiere SFT, RLHF o preentrenamiento continuado.
- Riesgo de alucinación inherente a los modelos de lenguaje preentrenados; no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al proceder de un corpus web multilingüe es esperable la presencia de sesgos de género, culturales y geográficos.
- La etiqueta del repositorio declara únicamente inglés, en contradicción con la model card que menciona más de 29 idiomas; conviene validar el rendimiento en español antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el repositorio es una redistribución de un tercero (`moltherm2`) con 0 descargas y 0 likes, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial de Qwen.
- El contexto de 131.072 tokens puede degradar la calidad en los extremos de la ventana; la model card indica generación de hasta 8K tokens.
- No se dispone de información sobre cuantizaciones oficiales ni formatos GGUF en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm2/Qwen2.5-32B
- Repositorio oficial de Qwen2.5-32B: https://huggingface.co/Qwen/Qwen2.5-32B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-32B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Informe técnico de Qwen2: https://arxiv.org/abs/2407.10671
