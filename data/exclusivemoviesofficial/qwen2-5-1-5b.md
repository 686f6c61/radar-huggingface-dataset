# ExclusiveMoviesOfficial/Qwen2.5-1.5B

## Resumen

Qwen2.5-1.5B es un modelo de lenguaje causal de tipo base (pretraining, sin ajuste por instrucciones) desarrollado por el equipo Qwen (Alibaba). Se trata de una reproduccion subida al Hub por el usuario ExclusiveMoviesOfficial bajo el identificador `ExclusiveMoviesOfficial/Qwen2.5-1.5B`, que replica la model card y la licencia del Qwen2.5-1.5B original. Con 1.543.714.304 parametros totales (1,54B), 28 capas y una longitud de contexto completa de 32.768 tokens, esta disenado como pieza fundamental para tareas de generacion de texto y como base para post-entrenamiento (SFT, RLHF o preentrenamiento continuado).

La relevancia de esta variante radica en su tamano reducido, que permite ejecutarla en GPUs de consumo y en entornos con recursos limitados, manteniendo las mejoras de la familia Qwen2.5 en conocimiento, codigo, matematicas, seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens). Al ser un modelo base, no incorpora alineacion conversacional, por lo que su uso directo en dialogos no esta recomendado; su valor principal es como punto de partida para fine-tuning o como modelo de referencia para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en atencion y embeddings de palabras atados (tied word embeddings) |
| Parametros totales | 1.543.714.304 (1,54B); 1,31B sin contar embeddings |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (full context); generacion de hasta 8K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | La model card declara soporte multilingue para mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); los metadatos del Hub solo listan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 28 capas, atencion con Grouped Query Attention (GQA) de 12 cabezas para Q y 2 para KV, RoPE para codificacion posicional, activacion SwiGLU, normalizacion RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados. El modelo tiene 1,54B parametros totales, de los cuales 1,31B corresponden a parametros no-embedding.

La model card indica que se trata de un modelo en etapa de pretraining, sin post-entrenamiento aplicado (no se menciona SFT, RLHF ni DPO en la informacion disponible). La familia Qwen2.5 fue entrenada con modelos expertos especializados en codigo y matematicas, lo que segun la documentacion mejora significativamente estas capacidades respecto a Qwen2. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin alineacion conversacional).
- Mejoras declaradas en conocimiento general, codigo y matematicas gracias a modelos expertos especializados de la familia Qwen2.5.
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens), aunque al ser modelo base estas capacidades requieren post-entrenamiento para aprovecharse plenamente.
- Comprension de datos estructurados (por ejemplo, tablas) y generacion de salidas estructuradas, especialmente JSON.
- Mayor resiliencia a la diversidad de system prompts, lo que facilita la implementacion de role-play y el establecimiento de condiciones para chatbots tras el ajuste.
- Soporte multilingue declarado para mas de 29 idiomas.
- Capacidad de contexto largo de hasta 32.768 tokens.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Fine-tuning para atencion al cliente: al ser un modelo base de 1,54B, se puede aplicar SFT sobre conversaciones multi-turno para construir un asistente de soporte ligero que quepa en una GPU de consumo, aprovechando su ventana de 32.768 tokens para mantener contexto de conversaciones largas.
- Generacion de codigo tras ajuste especifico: el modelo base puede someterse a fine-tuning con datasets de codigo para tareas de autocompletado o generacion de fragmentos, y su tamano reducido permite iterar rapidamente en pipelines de experimentacion.
- Extraccion y generacion de JSON estructurado: su capacidad declarada para generar salidas estructuradas lo hace adecuado como base para tareas de extraccion de entidades o conversion de texto a JSON tras un ajuste ligero.
- Procesamiento de documentos largos: con 32.768 tokens de contexto, puede usarse para resumen, clasificacion o respuesta sobre documentos extensos en entornos con recursos limitados.
- Modelo de referencia para investigacion en eficiencia: su tamano de 1,54B y su arquitectura GQA lo convierten en un candidato para estudios de cuantizacion, destilacion o comparativas de rendimiento en hardware modesto.
- Preentrenamiento continuado en dominios especializados: al ser un modelo base, es adecuado para continuar el preentrenamiento con corpus de un dominio concreto (legal, medico, financiero) antes de aplicar SFT.
- Prototipado multilingue: su soporte declarado para mas de 29 idiomas permite experimentar con tareas de traduccion o generacion multilingue en fase de prototipo, siempre que se valide el rendimiento real en cada idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentacion de Qwen para resultados detallados de evaluacion y requisitos de memoria y throughput, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (1,54B parametros), en FP16 requeriria aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito seria menor, pero no se confirman cifras oficiales en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del modelo (1,54B) es plausible que quepa en GPUs de consumo, pero no se aportan datos oficiales.
- Opciones de despliegue: la model card menciona `transformers` (version >= 4.37.0 para evitar el error `KeyError: 'qwen2'`) y `text-generation-inference` segun los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card remite a la documentacion de Qwen para resultados de speed benchmark.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. Como referencia estructural, el modelo pertenece a la categoria de modelos base de ~1,5B parametros con contexto de 32K y licencia Apache 2.0, pero no se aportan cifras de rendimiento de modelos comparables en el material disponible.

## Limitaciones y advertencias

- Es un modelo base (pretraining) sin alineacion conversacional; la propia model card desaconseja su uso directo para conversaciones y recomienda aplicar SFT, RLHF o preentrenamiento continuado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de mitigacion en la informacion disponible.
- Los metadatos del Hub solo listan el idioma `en`, mientras que la model card declara soporte para mas de 29 idiomas; existe una discrepancia que conviene tener en cuenta al evaluar el rendimiento multilingue real.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia original del Qwen2.5-1.5B enlazada en la model card.
- No se dispone de informacion sobre sesgos conocidos, limitaciones de contexto en produccion ni caveats adicionales en el material proporcionado.
- El repositorio tiene 0 descargas y 0 likes y fue subido por un usuario tercero (ExclusiveMoviesOfficial), no por el equipo Qwen; se recomienda verificar la integridad de los pesos frente al repositorio oficial antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-1.5B
- Licencia original Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Speed benchmark de Qwen: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 Technical Report (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
