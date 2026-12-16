# moltherm4/Qwen2.5-1.5B

## Resumen

Qwen2.5-1.5B es un modelo de lenguaje causal de tipo base (solo preentrenado, sin ajuste por instrucciones) desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la réplica publicada por el usuario moltherm4 en Hugging Face, que redistribuye los pesos del modelo base Qwen2.5-1.5B bajo licencia Apache 2.0. Con 1.540 millones de parámetros totales y una ventana de contexto completa de 32.768 tokens, el modelo está pensado como punto de partida para tareas de ajuste fino (SFT, RLHF, preentrenamiento continuado) más que para uso conversacional directo.

La arquitectura es un transformer causal decoder-only con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados. Emplea atención con query grouping (GQA) con 12 cabezas de consulta y 2 de clave-valor, lo que reduce el coste de memoria de la caché KV durante la inferencia. La serie Qwen2.5, de la que forma parte, se presenta como una mejora sobre Qwen2 en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de salidas estructuradas como JSON.

Su relevancia actual radica en que ofrece un modelo de 1.5B parámetros con contexto de 32K tokens y licencia permisiva, lo que lo hace viable para ejecución en GPU de consumo y para experimentación en entornos con recursos limitados. No obstante, al tratarse de un modelo base, no incorpora alineación conversacional ni soporte nativo de tool calling, por lo que su uso en producción requiere un paso de post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; no se listan variantes GGUF ni GPTQ oficiales en esta replica) |
| Idiomas soportados | La model card declara soporte multilingue en mas de 29 idiomas (incluido espanol); los metadatos del Hub solo listan "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 28 capas. La configuración de atención usa GQA con 12 cabezas de consulta y 2 de clave-valor, lo que reduce el ancho de la caché KV frente a la atención multi-cabeza estándar. Incorpora codificación posicional rotatoria (RoPE), activación SwiGLU, normalización RMSNorm y sesgo en las proyecciones de query, key y value. Los embeddings de palabras están atados a la capa de salida. Del total de 1,54B parámetros, 1,31B son no-embedding.

La model card indica que este repositorio contiene el modelo base en fase de preentrenamiento, sin post-entrenamiento de instrucciones. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card remite a la documentación oficial de Qwen para obtener detalles de evaluación y requisitos de memoria.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de secuencia), sin alineación conversacional.
- Capacidades de conocimiento, código y matemáticas mejoradas respecto a Qwen2 según la model card de la serie.
- Soporte de contexto largo de hasta 32.768 tokens y generación de hasta 8.000 tokens.
- Comprensión de datos estructurados (por ejemplo, tablas) y generación de salidas estructuradas como JSON, según las mejoras declaradas para la serie Qwen2.5.
- Multilingüismo declarado en más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros).
- No incorpora de forma nativa tool calling, function calling, modo de razonamiento explícito ni capacidades de visión o audio en esta variante base.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): el modelo base puede entrenarse con un dataset de instrucciones propio para obtener un asistente conversacional especializado en un dominio concreto, aprovechando su contexto de 32K tokens.
- Clasificación y etiquetado de texto a gran escala: al ser un modelo de 1,5B parámetros, puede desplegarse en GPU de consumo para tareas de clasificación, extracción de entidades o análisis de sentimiento tras un ajuste ligero.
- Generación de código asistida en entornos con recursos limitados: la serie Qwen2.5 declara mejoras en código; tras ajuste fino, el modelo puede emplearse para autocompletado o generación de fragmentos en pipelines de desarrollo.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos sin truncar el contexto.
- Generación de salidas estructuradas: la capacidad declarada para producir JSON lo hace adecuado para tareas de extracción de datos estructurados tras un ajuste específico.
- Investigación académica en eficiencia de modelos: su tamaño reducido y licencia permisiva lo convierten en una base idónea para experimentos de cuantización, destilación o comparación de técnicas de entrenamiento.
- Preentrenamiento continuado en dominios especializados: el modelo puede someterse a preentrenamiento continuado con corpus técnicos o jurídicos para adaptar su conocimiento antes de un ajuste final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 para consultar las evaluaciones detalladas, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,1 GB de pesos más la caché KV; en la práctica se recomienda al menos 4-6 GB de VRAM para contexto moderado.
- En cuantización de 8 bits: en torno a 1,6-2 GB de VRAM; en 4 bits: aproximadamente 1 GB, aunque los formatos GGUF/GPTQ no se listan oficialmente en esta réplica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para contexto de 32K completo, la caché KV con GQA (2 cabezas KV) mantiene el consumo contenido.
- Opciones de despliegue: transformers (versión >= 4.37.0, requerida para evitar el error `KeyError: 'qwen2'`), text-generation-inference (el repo está marcado como endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se distribuyen en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de benchmarks de velocidad de la documentación de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B (este repo) | 1,54B | 32K | Apache 2.0 | Modelo base, sin ajuste conversacional |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Variante ajustada para conversación y tool calling |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Modelo base e instruct; licencia con restricciones |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | Licencia con condiciones de uso |

La comparativa se basa en datos públicos de cada familia; no se dispone de resultados de benchmarks en la información proporcionada para cuantificar diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- Es un modelo base: la propia model card desaconseja su uso directo en conversaciones; requiere post-entrenamiento (SFT, RLHF, preentrenamiento continuado) antes de emplearse como asistente.
- No incorpora alineación de seguridad ni filtros de contenido; puede generar texto sesgado, ofensivo o factualmente incorrecto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no dispone de mecanismos de verificación factual.
- Los metadatos del Hub solo declaran inglés, aunque la model card de la serie afirma soporte multilingüe; el rendimiento real en español no está verificado en esta réplica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no está optimizado para producción sin ajuste previo.
- El repositorio es una réplica de un tercero (moltherm4) con 0 descargas y 0 likes; se recomienda verificar la integridad de los pesos frente al repositorio oficial de Qwen antes de usarlo en producción.
- Requiere transformers >= 4.37.0; versiones anteriores fallan con `KeyError: 'qwen2'`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-1.5B
- Repositorio oficial de Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
