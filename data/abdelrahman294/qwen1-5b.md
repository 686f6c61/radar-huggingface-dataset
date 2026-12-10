# abdelrahman294/Qwen1.5B

## Resumen

Qwen1.5B es un ajuste fino del modelo Qwen2.5-1.5B-Instruct desarrollado por el equipo Qwen de Alibaba Cloud, publicado en Hugging Face por el usuario abdelrahman294 bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal de tipo transformer decoder-only con 1.543.714.304 parámetros totales (1,31B sin embeddings) y 28 capas, orientado a generación de texto y conversación. El repositorio se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference.

El modelo hereda las mejoras de la familia Qwen2.5: mayor conocimiento factual, capacidades reforzadas de código y matemáticas gracias a modelos expertos especializados, mejor seguimiento de instrucciones, generación de textos largos (más de 8K tokens) y comprensión de datos estructurados como tablas y JSON. Su ventana de contexto completa es de 32.768 tokens, con capacidad de generar hasta 8.192 tokens.

Es relevante por su reducido tamaño (1,5B parámetros), que permite desplegarlo en hardware de consumo, combinado con un contexto largo y soporte multilingüe declarado por el modelo base (más de 29 idiomas). La model card del repositorio indica únicamente inglés como idioma, aunque el modelo base declara cobertura multilingüe amplia. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RoPE, SwiGLU, RMSNorm, atención QKV con bias y embeddings de palabras atados |
| Parametros totales | 1.543.714.304 (1,54B); 1,31B sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens completos; generación de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (compatible con cuantización estándar vía transformers, GGUF y similares, pero no se detalla en la model card) |
| Idiomas soportados | La model card del repo declara inglés; el modelo base declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 28 capas. Emplea atención con Grouped Query Attention (GQA) con 12 cabezas para las consultas (Q) y 2 cabezas para claves y valores (KV), codificación posicional rotatoria (RoPE), activación SwiGLU, normalización RMSNorm y embeddings de palabras atados. La arquitectura sigue el diseño Qwen2, por lo que requiere transformers 4.37.0 o superior para evitar el error `KeyError: 'qwen2'`.

El entrenamiento del modelo base Qwen2.5-1.5B-Instruct consta de dos fases: preentrenamiento y postentrenamiento. La familia Qwen2.5 incorpora modelos expertos especializados en código y matemáticas que mejoran estas capacidades, además de un refuerzo del seguimiento de instrucciones, la generación de textos largos y la producción de salidas estructuradas como JSON. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni especifica si se empleó RLHF o DPO en esta variante concreta. El repositorio es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct, aunque la model card no describe el procedimiento de fine-tuning aplicado por el autor del repo.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y conocimiento factual reforzado respecto a Qwen2.
- Generación de código y resolución de problemas matemáticos mejoradas mediante modelos expertos especializados.
- Seguimiento de instrucciones y resistencia a la diversidad de system prompts, útil para role-play y configuración de condiciones en chatbots.
- Generación de textos largos (más de 8K tokens) y comprensión de datos estructurados (tablas).
- Generación de salidas estructuradas, especialmente JSON.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidades multilingües declaradas por el modelo base (más de 29 idiomas).
- Compatibilidad con text-generation-inference y endpoints compatible.
- No se documenta en la model card soporte explícito de tool calling, function calling, agentes, visión ni audio para esta variante concreta.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32.768 tokens de ventana, manteniendo el hilo de la conversación y el rol definido en el system prompt.
- Generación de código asistida en entornos con recursos limitados: su tamaño de 1,5B permite ejecutarlo en GPUs de consumo para autocompletado, explicación y generación de fragmentos de código en editores o pipelines de desarrollo.
- Extracción y generación de JSON estructurado: adecuado para tareas de parsing, clasificación y transformación de datos en pipelines de backend donde se requiere salida estructurada fiable.
- Procesamiento de documentos largos: con 32.768 tokens de contexto puede resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos.
- Asistente conversacional embebido: su reducido tamaño permite desplegarlo en aplicaciones de escritorio, móviles o dispositivos edge con cuantización, ofreciendo respuestas en tiempo real.
- Traducción y procesamiento multilingüe: el modelo base declara soporte de más de 29 idiomas, útil para traducción automática, localización de contenidos y atención multilingüe.
- Prototipado rápido y experimentación: al ser un modelo pequeño con licencia Apache 2.0, es idóneo para investigación, fine-tuning adicional y pruebas de concepto sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentación de Qwen para los resultados detallados de evaluación, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para los pesos (coincide con el tamaño del repo), más memoria para el contexto y activaciones; en la práctica se recomiendan al menos 4-6 GB.
- Con cuantización de 8 bits: en torno a 1,6-2 GB de pesos.
- Con cuantización de 4 bits: en torno a 1-1,5 GB de pesos.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; para despliegue en producción se pueden usar A100, H100 o L4, aunque el modelo es sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM en FP16, y en GPUs con 4 GB o más con cuantización.
- Opciones de despliegue: transformers (versión 4.37.0 o superior), text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversión a GGUF, entre otras.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card remite a la documentación de Qwen para benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen1.5B (este repo) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias de benchmarks entre estos modelos. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste fino de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, no especificados en el repositorio.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se documentan mitigaciones específicas en la model card.
- Limitaciones de contexto o idioma: aunque el modelo base declara más de 29 idiomas, la model card de este repo solo declara inglés, por lo que el rendimiento en otros idiomas puede ser inferior al esperado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y atribución correspondiente.
- El repositorio registra 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de validación comunitaria ni de uso en producción.
- La model card no documenta el procedimiento de fine-tuning aplicado por el autor del repo, ni los datos utilizados, lo que limita la trazabilidad del ajuste.
- No se documenta soporte de tool calling, agentes, visión ni audio para esta variante, por lo que no debe asumirse su disponibilidad en producción.
- Requiere transformers 4.37.0 o superior; versiones anteriores fallan con `KeyError: 'qwen2'`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdelrahman294/Qwen1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
