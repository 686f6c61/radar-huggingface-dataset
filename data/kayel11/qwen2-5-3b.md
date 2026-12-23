# Kayel11/Qwen2.5-3B

## Resumen

Kayel11/Qwen2.5-3B es una réplica en el Hub de Hugging Face del modelo base Qwen2.5-3B, publicado originalmente por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal de 3.090 millones de parámetros (2.770 millones sin contar los embeddings) entrenado en etapa de preentrenamiento, sin ajuste por instrucciones. Su arquitectura es un transformer con RoPE, SwiGLU, RMSNorm, sesgo QKV en la atención y embeddings de palabras atados, con 36 capas y atención con GQA (16 cabezas de consulta y 2 de clave/valor).

El modelo resuelve tareas de generación de texto y modelado de lenguaje, y sirve como punto de partida para ajuste fino (SFT, RLHF o preentrenamiento continuado) en dominios concretos. Su relevancia radica en que la familia Qwen2.5 introduce mejoras sustanciales en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de texto largo respecto a Qwen2, además de soporte de contexto largo (hasta 128K tokens en la familia, 32.768 en este modelo base) y multilingüismo en más de 29 idiomas.

Es importante señalar que se trata de un modelo base: la propia model card desaconseja su uso directo en conversaciones y recomienda aplicar post-entrenamiento antes de desplegarlo en un chatbot. La licencia es Qwen Research, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.090 millones (3,09B); 2.770 millones sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (familia Qwen2.5: hasta 128K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (segun metadatos del Hub); la familia Qwen2.5 declara mas de 29 idiomas |
| Licencia | Qwen Research (license: other) |
| Formato de pesos | safetensors |
| Capas | 36 |
| Cabezas de atencion | 16 para Q y 2 para KV (GQA) |
| Etapa de entrenamiento | Preentrenamiento (modelo base) |
| Tamano del repo | 6,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer causal estándar de la familia Qwen2.5, con mejoras como Rotary Position Embedding (RoPE) para codificar posiciones, activación SwiGLU en las capas feed-forward, normalización RMSNorm, sesgo en las proyecciones QKV de la atención y embeddings de palabras atados con la capa de salida. La atención utiliza Grouped Query Attention (GQA) con 16 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria de la caché KV durante la inferencia. El modelo tiene 36 capas y una longitud de contexto completa de 32.768 tokens.

Este repositorio contiene únicamente el modelo base, entrenado en etapa de preentrenamiento. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque menciona que la familia Qwen2.5 incorpora modelos expertos especializados en código y matemáticas que mejoran esas capacidades. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación en este checkpoint concreto. La familia Qwen2.5 declara mejoras en seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados y generación de salidas estructuradas como JSON, así como mayor resiliencia ante la diversidad de system prompts.

## Capacidades

- Generación de texto y modelado de lenguaje en etapa base (sin ajuste por instrucciones).
- Capacidades de código y matemáticas mejoradas respecto a Qwen2, según la documentación de la familia.
- Comprensión de datos estructurados (tablas) y generación de salidas estructuradas como JSON, según la model card de la familia.
- Generación de texto largo (más de 8K tokens) y contexto de hasta 32.768 tokens en este modelo.
- Multilingüismo: la familia declara soporte para más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros); los metadatos de este repo indican únicamente inglés.
- No dispone de modo de razonamiento explícito (thinking), visión, audio ni tool calling nativo, al ser un modelo base sin post-entrenamiento.
- No es adecuado para conversación directa sin ajuste previo, según la propia model card.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): al ser un modelo base de 3B, es adecuado para fine-tuning en dominios concretos (atención al cliente, documentación técnica, clasificación) con coste de entrenamiento moderado en una sola GPU.
- Generación de texto y completado de documentos: puede utilizarse para completar textos largos gracias a su contexto de 32.768 tokens, por ejemplo en resúmenes de informes extensos o generación de borradores.
- Preentrenamiento continuado en un dominio específico: su tamaño de 3B permite continuar el preentrenamiento con corpus propios (legal, médico, financiero) sin requerir infraestructura de gran escala.
- Investigación en técnicas de alineación: sirve como base para experimentar con RLHF, DPO o SFT y comparar el efecto de distintas recetas de post-entrenamiento en un modelo de tamaño manejable.
- Generación de datos sintéticos: puede emplearse para producir corpus de texto o pares de instrucción-respuesta que alimenten pipelines de entrenamiento de modelos mayores.
- Extracción y transformación de datos estructurados: la familia declara capacidad para comprender tablas y generar JSON, útil en pipelines de extracción de información tras el ajuste correspondiente.
- Evaluación comparativa de arquitecturas: como modelo denso de 3B con GQA, es un referente para medir throughput y latencia en configuraciones de cuantización y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 para resultados detallados de evaluación, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, más memoria para la caché KV y activaciones; en la práctica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: A100, H100 o L40S para despliegue de producción con alto throughput; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (versión 4.37.0 o superior, necesario para evitar el error `KeyError: 'qwen2'`), vLLM, TGI, llama.cpp y Ollama (para formatos GGUF derivados).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card remite a la documentación de Qwen para benchmarks de velocidad y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kayel11/Qwen2.5-3B (este repo) | 3,09B | 32.768 | Qwen Research | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B (original) | 3,09B | 32.768 | Qwen Research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Qwen Research | Hugging Face |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | Hugging Face / Meta |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | Hugging Face / Google |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada. Este repositorio es una réplica del modelo base original de Qwen; la diferencia principal respecto al original es la disponibilidad (0 descargas y 0 likes) y que no incorpora el ajuste por instrucciones de la variante Instruct.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento: la model card desaconseja explícitamente su uso en conversaciones. Sin SFT o RLHF, el seguimiento de instrucciones será deficiente.
- Riesgo de alucinación: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto; no hay datos de evaluación que cuantifiquen este riesgo en este checkpoint.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo hereda los sesgos de los datos de preentrenamiento de la familia Qwen2.5.
- Limitaciones de idioma: los metadatos del repo indican únicamente inglés, aunque la familia declara más de 29 idiomas; el rendimiento en idiomas distintos del inglés no está verificado en este checkpoint.
- Restricciones de licencia: la licencia Qwen Research puede restringir el uso comercial; es necesario revisar el enlace de licencia antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026: no hay evidencia de uso comunitario ni de validación independiente de que los pesos coincidan exactamente con el modelo original.
- Requiere transformers 4.37.0 o superior; versiones anteriores fallan con `KeyError: 'qwen2'`.
- No soporta tool calling, agentes, visión ni audio de forma nativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kayel11/Qwen2.5-3B
- Modelo original Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad y memoria: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
