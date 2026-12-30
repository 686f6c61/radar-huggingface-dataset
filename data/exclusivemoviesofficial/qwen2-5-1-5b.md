# ExclusiveMoviesOfficial/Qwen2.5-1.5B

## Resumen

Qwen2.5-1.5B es la variante base de 1.540 millones de parámetros de la serie Qwen2.5, publicada en el repositorio de Hugging Face `ExclusiveMoviesOfficial/Qwen2.5-1.5B`, un espejo de terceros de los pesos originales del Qwen Team de Alibaba. El modelo resuelve la generación de texto autoregresiva en inglés y en más de 29 idiomas, y sirve como punto de partida para ajuste fino (SFT, RLHF o preentrenamiento continuado) en lugar de para conversación directa.

La arquitectura es un transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en QKV y embeddings de palabras atados, con 28 capas y atención con GQA (12 cabezas Q, 2 cabezas KV). Su longitud de contexto es de 32.768 tokens. Es relevante ahora porque los modelos de esta escala (1,5B) caben en GPUs de consumo y permiten experimentación y despliegue local con cuantización agresiva.

Conviene señalar que este artefacto concreto está publicado bajo una licencia propietaria de Exclusive Movies Ltd, no bajo la Apache 2.0 original de Qwen, y que la model card no documenta el proceso de entrenamiento del backbone ni registra verificación de carga reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 1.543.714.304 (1,54B); 1,31B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto completo); generacion hasta 8K tokens segun la card original |
| Tipos de cuantizacion | No especificados en el repositorio; compatible con GGUF/AWQ/GPTQ por arquitectura Qwen2 |
| Idiomas soportados | Ficha del Hub: ingles (en). La card original declara mas de 29 idiomas (chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, etc.) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria de Exclusive Movies Ltd); terminos originales en LICENSE-UPSTREAM |
| Formato de pesos | safetensors (`model.safetensors`, 3.087.467.144 bytes); tamano total del repo 3,1 GB |
| Capas | 28 |
| Cabezas de atencion | GQA: 12 Q / 2 KV |
| Libreria | transformers (requiere >= 4.37.0 para evitar `KeyError: 'qwen2'`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Modelo transformer causal denso de 28 capas con RoPE para codificación posicional, activación SwiGLU en las capas feed-forward, normalización RMSNorm, sesgo añadido en las proyecciones QKV y embeddings de entrada atados a la proyección de salida. Usa Grouped-Query Attention con 12 cabezas de consulta y 2 de clave-valor, lo que reduce el coste de memoria KV durante la decodificación. La longitud de contexto de diseño es de 32.768 tokens, y la serie Qwen2.5 en conjunto declara soporte de hasta 128K tokens en las variantes de mayor tamaño, con generación de hasta 8K tokens.

Según la model card, este repositorio contiene el modelo **base** preentrenado (etapa de pretraining), no la variante instruction-tuned. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la card original sí menciona mejoras en conocimiento, código, matemáticas, seguimiento de instrucciones, generación de textos largos y estructura JSON en la serie Qwen2.5, atribuidas a modelos expertos especializados en esos dominios. No consta verificación de carga reproducible ni registro del proceso de entrenamiento del backbone en este artefacto.

## Capacidades

- Generación de texto autoregresiva en modelo base; no está ajustado para conversación (la card recomienda SFT, RLHF o preentrenamiento continuado antes de usarlo en diálogo).
- Capacidades declaradas por la serie Qwen2.5: mejor conocimiento general, código y matemáticas, y comprensión de datos estructurados (tablas) y salida JSON.
- Generación de textos largos (más de 8K tokens) según la card original.
- Soporte multilingüe declarado de más de 29 idiomas en la serie; este repositorio etiqueta únicamente inglés.
- Mayor resiliencia a la diversidad de system prompts (aplicable a la variante instruct, no a este base).
- No se documentan en este repositorio capacidades de visión, audio, tool calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Preentrenamiento continuado en dominio: usar los pesos base como punto de partida para adaptar el modelo a un corpus técnico propio antes de aplicar SFT, aprovechando la ventana de 32.768 tokens y que los pesos caben en una GPU de consumo.
- Ajuste fino supervisado (SFT) para un asistente vertical: dado que es un base model, un SFT sobre pares instrucción-respuesta produce un modelo específico de dominio con coste de entrenamiento bajo (1,54B parámetros).
- Generación de texto sin instrucciones (completado y continuación): adecuado para completar documentos, plantillas o código donde no se requiere seguimiento de instrucciones estricto y sí un modelo de lenguaje generalista.
- Experimentación con técnicas de RLHF/DPO: por su tamaño reducido permite iterar pipelines de alineación en hardware modesto antes de escalar a modelos mayores.
- Evaluación de ajustes y cuantizaciones: referencia de 1,54B parámetros para comparar GGUF, AWQ y bfloat16 en términos de perplejidad y throughput en GPUs de consumo.
- Generación de datos sintéticos en inglés: como modelo base puede producir continuaciones de texto para aumentar datasets, siempre con revisión posterior por su riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen2.5 (`https://qwenlm.github.io/blog/qwen2.5/`) y a la documentación de rendimiento, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada en bfloat16 (3,1 GB de pesos): aproximadamente 4-6 GB incluyendo activaciones y caché KV para contexto moderado.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-2 GB, con margen para contexto largo.
- GPU recomendadas: cabe en cualquier GPU de consumo moderna con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090). Para mayor throughput en producción, A100 o H100 permiten batching amplio, aunque están sobredimensionadas para 1,54B parámetros.
- Despliegue: transformers (>= 4.37.0) es la vía oficial; vLLM y TGI soportan arquitectura Qwen2; llama.cpp, Ollama y LM Studio si se dispone de conversión a GGUF (no se incluye GGUF en el repo).
- Latencia y throughput: no hay mediciones publicadas en este repositorio. La card original remite a la tabla de speed benchmark de Qwen (no incluida aquí).
- Nota: el repo de 3,1 GB corresponde a un único archivo `model.safetensors` de 3,08 GB, consistente con 1,54B parámetros en bfloat16/float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B (este repo, ExclusiveMoviesOfficial) | 1,54B | 32.768 | Proprietaria (Exclusive Movies Ltd) | HF, 208 descargas |
| Qwen2.5-1.5B (original Qwen) | 1,54B | 32.768 | Apache 2.0 (segun terminos originales) | HF oficial |
| Qwen2-1.5B | 1,54B | 32.768 (variante) | Apache 2.0 | HF |
| Modelos Llama 3.2 1B / Gemma 2 2B | ~1-2B | 8K / 8K | Comunidad / terminos propios | HF |

No hay datos de benchmarks en esta información para comparar rendimiento de forma cuantitativa. La principal diferencia entre este artefacto y el Qwen2.5-1.5B original es la licencia propietaria y la ausencia de verificación de procedencia del backbone.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para conversación ni seguimiento de instrucciones; su uso directo en chat produce resultados pobres.
- Licencia propietaria de Exclusive Movies Ltd: restringe el uso comercial y la redistribución; conviene revisar `LICENSE` y `LICENSE-UPSTREAM` antes de cualquier despliegue.
- Procedencia del backbone no registrada: la card indica que no se documenta con qué datos se entrenó este artefacto, lo que impide evaluar sesgos o contaminación de datos.
- Sin verificación de carga ni registro de la medición: la card advierte que no se ha ejecutado una prueba de carga reproducible, por lo que no se puede confirmar el número de parámetros declarado desde el propio repositorio.
- Riesgo de alucinación propio de un modelo base de 1,54B sin ajuste.
- Idiomas: el repositorio etiqueta solo inglés; el multilingüismo declarado corresponde a la serie Qwen2.5, no necesariamente a este artefacto.
- Contexto: 32.768 tokens reales; la afirmación de 128K en la card se refiere a la serie, no a este modelo.
- Modo de medición (eval/train) no registrado en la card, lo que afecta a la reproducibilidad de cualquier cifra declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-1.5B
- Licencia original referenciada: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 Technical Report: https://arxiv.org/abs/2407.10671
