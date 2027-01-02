# ExclusiveMoviesOfficial/Qwen2.5-1.5B

## Resumen

ExclusiveMoviesOfficial/Qwen2.5-1.5B es una republicación del modelo base Qwen2.5-1.5B de Qwen Team (Alibaba), con los pesos originales y una licencia propia de EXCLUSIVE MOVIES LTD superpuesta a la licencia upstream. El modelo original es un transformer causal de 1,54B de parámetros (1,31B sin embeddings) con 28 capas y una ventana de contexto de 32.768 tokens. Es relevante como ejemplo de artefacto redistribuido: la model card lo declara explícitamente como modelo base (preentrenamiento), no ajustado con instrucciones, y advierte de que no se debe usar directamente para conversación sin un post-entrenamiento (SFT, RLHF o continuación de preentrenamiento).

La model card incorpora además secciones de procedencia que indican que no hay registro del corpus de entrenamiento, ni del exportador del tokenizador, ni de un run reproducible que respalde las cifras: no se indica si la medición se tomó en modo `eval()` o `train()`, y no acompañan línea de comandos, kernel, fichero de métricas ni metadatos del checkpoint. Para evaluación técnica conviene tratar la información de rendimiento como no verificada y remitirse al blog y la documentación oficiales de Qwen2.5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en atención y embeddings compartidos (tied) |
| Parámetros totales | 1,54B (1.543.714.304 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (la serie Qwen2.5 declara soporte hasta 128K; este checkpoint base, 32.768) |
| Tipos de cuantización | no disponible en la ficha del repositorio; los pesos se publican en safetensors sin variantes cuantizadas en el repo |
| Idiomas soportados | la serie Qwen2.5 declara más de 29 idiomas; esta ficha declara únicamente `en` |
| Licencia | `other` — Proprietary License of EXCLUSIVE MOVIES LTD (licencia upstream de Qwen en `LICENSE-UPSTREAM`) |
| Formato de pesos | safetensors (`model.safetensors`, 3.087.467.144 bytes) |
| Capas | 28 |
| Cabezas de atención (GQA) | 12 para Q, 2 para KV |
| Librería | transformers (requiere `transformers>=4.37.0`; con versiones anteriores falla con `KeyError: 'qwen2'`) |

## Arquitectura y entrenamiento

El backbone es el Qwen2.5-1.5B original: transformer causal con 28 capas, atención con grouped-query attention (12 cabezas de consulta y 2 de clave-valor), RoPE para codificación posicional, SwiGLU en las capas feed-forward, RMSNorm y embeddings de entrada/salida compartidos. El checkpoint corresponde a la etapa de preentrenamiento (modelo base), sin ajuste de instrucciones ni alineación declarada en este repositorio.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO: esos datos pertenecen al informe técnico de Qwen2 y a la serie Qwen2.5, no a esta ficha. Las secciones de procedencia del propio repositorio indican que el corpus del backbone no está registrado, que no hay procedencia declarada del export del tokenizador y que no existe un run verificable para las cifras reportadas. No se documentan innovaciones técnicas adicionales en este artefacto respecto al modelo upstream.

## Capacidades

- Generación de texto autoregresiva sobre un modelo base, sin plantilla de chat ni ajuste de instrucciones.
- Continuación de textos largos: la serie Qwen2.5 declara generación de hasta 8K tokens y contexto de 32.768 en este checkpoint.
- Codificación y matemáticas: la serie declara mejoras sustanciales en estas áreas mediante modelos expertos especializados.
- Comprensión de datos estructurados (tablas) y generación de salidas estructuradas, especialmente JSON.
- Seguimiento de instrucciones y robustez ante diversidad de system prompts (característica de la serie; no garantizada en un checkpoint base sin post-entrenamiento).
- Capacidades multilingües declaradas para la serie (más de 29 idiomas); esta ficha solo declara inglés.
- Soporte de tool calling o function calling: no disponible en la información de este repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card desaconseja el uso conversacional del modelo base.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en este checkpoint.

## Casos de uso

- Preentrenamiento continuado en dominio: partir de este checkpoint para añadir corpus específico (por ejemplo, documentación técnica en inglés) antes de un SFT. Es adecuado porque conserva el backbone original con vocabulario y tokenizador de Qwen2.5.
- Ajuste supervisado (SFT) para un asistente de nicho: usar el modelo base como punto de partida y añadir un dataset de instrucciones propio. La model card recomienda explícitamente esta vía en lugar de usar el base para conversación.
- Generación y autocompletado de texto en inglés: el modelo funciona como LM puro para completar documentación, descripciones o resúmenes en pipelines por lotes donde no se requiere formato conversacional.
- Extracción de datos estructurados en inglés: aprovechar la capacidad declarada de la serie para generar JSON a partir de texto, con validación de esquema en post-procesado.
- Investigación sobre licencias y procedencia de modelos: el repositorio documenta capas de licencia (propietaria sobre upstream) y secciones de verificabilidad, lo que lo hace útil como caso de estudio de gobernanza de artefactos.
- Experimentación educativa en modelos pequeños: 1,54B parámetros permiten cargas y pruebas de fine-tuning en hardware de consumo y comparar el comportamiento de un base frente a un instruct.
- Evaluación comparativa de checkpoints base: útil como referencia de 1,5B para medir el efecto de técnicas de post-entrenamiento sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen2.5 y a la documentación de rendimiento para las cifras oficiales de la serie, pero no incluye tablas propias. Además, el repositorio declara que no existe un run verificable asociado a las mediciones y que no se especifica si se tomaron en modo `eval()` o `train()`.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 3,1 GB solo de pesos (el repositorio ocupa 3,1 GB) más caché KV; con 32.768 tokens de contexto y GQA (2 cabezas KV) la caché añade varios GB adicionales según tamaño de lote.
- Cuantización a 8 bits: en torno a 1,6-1,8 GB de pesos; a 4 bits: en torno a 0,9-1,1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más para fp16 con contexto moderado; A100, H100, L40S o RTX 4090 si se busca throughput alto o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores; en tarjetas de 6-8 GB se recomienda cuantización a 8 o 4 bits y contexto reducido.
- Opciones de despliegue: transformers (versión >=4.37.0), text-generation-inference (el repo está marcado como endpoints_compatible), llama.cpp u Ollama si se convierten los pesos a GGUF, y vLLM para servido con lotes.
- Latencia y throughput estimados: no se publican cifras específicas en esta ficha; la model card enlaza a la tabla de speed benchmark de Qwen para referencias de la serie.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen2.5-1.5B (esta ficha) | 1,54B | 32.768 | Base (preentrenamiento) | Propietaria de EXCLUSIVE MOVIES LTD sobre licencia upstream Qwen | Hugging Face, 268 descargas, 1 like |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 | Base (preentrenamiento) | Licencia Qwen (ver LICENSE en el repo original) | Hugging Face, repositorio original |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Instruct (post-entrenado) | Licencia Qwen | Hugging Face, repositorio oficial |
| Otras alternativas de ~1,5B (Llama 3.2 1B, Gemma 2 2B) | no disponible en la información suministrada | no disponible | no disponible | no disponible | no disponible |

El único dato diferencial consistente es la licencia: esta republicación sustituye la licencia de uso por una licencia propietaria de EXCLUSIVE MOVIES LTD, manteniendo la upstream en un fichero separado. Las comparativas de rendimiento no están disponibles en la información suministrada.

## Limitaciones y advertencias

- Es un modelo base: la propia model card explícita que no se recomienda su uso para conversación sin un post-entrenamiento.
- No hay registro del corpus de entrenamiento; los sesgos heredados del backbone son desconocidos en detalle y no están documentados aquí.
- Riesgo de alucinación: no cuantificado; en un modelo base sin alineación, la generación de hechos inventados es esperable.
- Idioma: la serie declara más de 29 idiomas, pero esta ficha solo declara `en`; el comportamiento multilingüe de esta copia no está verificado.
- Contexto: 32.768 tokens en este checkpoint, frente a los 128K anunciados para la serie; no asumir la ventana extendida.
- Licencia propietaria de EXCLUSIVE MOVIES LTD: revisar `LICENSE` y `LICENSE-UPSTREAM` antes de cualquier uso comercial o de redistribución; el uso comercial queda sujeto a los términos del tenante de la licencia propietaria.
- Verificación y reproducibilidad: las secciones de procedencia del repositorio indican que no se ha ejecutado prueba de descarga y carga, que no se registra el modo de medición y que no existe run verificable para las cifras publicadas.
- Dependencia de versión: `transformers<4.37.0` produce `KeyError: 'qwen2'`, lo que puede romper pipelines de inferencia en entornos fijados a versiones antiguas.
- Adopción limitada: 268 descargas y 1 like sugieren poca validación comunitaria de esta copia; preferir el repositorio oficial si no se requiere específicamente esta licencia.
- En caso de emplear el modelo en producción, conviene validar la conversión a GGUF y cualquier cuantización por cuenta propia, dado que el repositorio solo distribuye safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-1.5B
- Repositorio original del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia upstream enlazada: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Informe técnico de Qwen2: https://arxiv.org/abs/2407.10671
