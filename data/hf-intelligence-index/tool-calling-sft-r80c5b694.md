# hf-intelligence-index/tool-calling-sft-r80c5b694

## Resumen

`hf-intelligence-index/tool-calling-sft-r80c5b694` es un ajuste fino (SFT) del modelo Qwen2.5-0.5B, publicado por el perfil `hf-intelligence-index`. El identificador del repositorio sugiere que el ajuste se ha orientado a la llamada a herramientas (*tool calling*), aunque la model card disponible es la del modelo base Qwen2.5-0.5B-Instruct y no documenta el procedimiento de entrenamiento específico de este checkpoint.

El modelo base es un transformer causal de 0,49 mil millones de parámetros (0,36B sin embeddings), con 24 capas, atención con RoPE, SwiGLU, RMSNorm y GQA (14 cabezas de consulta y 2 de clave/valor), y una longitud de contexto de 32.768 tokens con generación de hasta 8.192 tokens. Su interés radica en que permite experimentar con capacidades de *function calling* en un modelo de menos de 500 millones de parámetros, desplegable en hardware muy modesto.

El checkpoint se publica con licencia Apache 2.0, pesos en safetensors y compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles. El repositorio tiene un tamaño de 1,0 GB y, en el momento de la consulta, no registra descargas ni *likes*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parámetros totales | 494.032.768 (0,49B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generación de hasta 8.192 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | Inglés (etiqueta del repositorio); la model card del base menciona más de 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer causal con 24 capas, 14 cabezas de atención de consulta y 2 de clave/valor (GQA), RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm, sesgo en las proyecciones QKV y *tied word embeddings*. El modelo base fue entrenado en dos fases (preentrenamiento y postentrenamiento) por el equipo Qwen; la model card cita mejoras en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de salidas estructuradas (JSON).

El checkpoint concreto de `hf-intelligence-index` es un ajuste fino supervisado (SFT) sobre Qwen2.5-0.5B, según indica el nombre del repositorio (`tool-calling-sft`). No se dispone de información sobre el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas adicionales como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de este ajuste.

## Capacidades

- Generación de texto en inglés con formato conversacional (chat).
- Llamada a herramientas (*tool calling* / *function calling*), según sugiere el nombre del checkpoint, aunque no hay documentación detallada del formato soportado.
- Seguimiento de instrucciones y generación de salidas estructuradas (JSON), heredadas del modelo base.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 0,5B.
- Generación de código y matemáticas a nivel básico (capacidades del base, no verificadas en este ajuste).
- Capacidad multilingüe declarada en el base (más de 29 idiomas), aunque el repositorio etiqueta únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo puede decidir qué función invocar y con qué argumentos en flujos de automatización, gracias a su ajuste específico en *tool calling* y a su reducido tamaño, que permite ejecutarlo en local o en entornos con recursos limitados.
- Prototipado de asistentes conversacionales: su formato de chat y su contexto de 32.768 tokens permiten mantener conversaciones multi-turno en fase de desarrollo antes de escalar a modelos mayores.
- Clasificación y extracción de datos estructurados: la capacidad del base para generar JSON lo hace útil en pipelines de extracción de entidades o etiquetado automático.
- Pruebas de integración con `transformers` y TGI: al ser compatible con `text-generation-inference` y endpoints, sirve como modelo de referencia para validar infraestructura de despliegue.
- Educación e investigación: un modelo de 0,49B con licencia Apache 2.0 es adecuado para estudiar técnicas de SFT y *tool calling* en entornos académicos con GPU consumer.
- Automatización de tareas simples en local: resúmenes cortos, reescritura de texto o respuestas a preguntas frecuentes en aplicaciones de escritorio o embebidas.
- Evaluación comparativa de ajustes finos: útil como línea base para medir el impacto de técnicas de SFT en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del base remite al blog de Qwen2.5 para resultados detallados, pero no se incluyen cifras en el repositorio consultado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache (en torno a 1,5-2 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5-0,8 GB; en 4 bits, menos de 0,5 GB (estimaciones basadas en el tamaño de parámetros, no documentadas oficialmente).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y también en CPU.
- Cabe en GPU consumer de gama baja y en dispositivos con poca memoria.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados para este checkpoint, aunque el formato safetensors permite conversión.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la documentación de Qwen para benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `hf-intelligence-index/tool-calling-sft-r80c5b694` | 0,49B | 32.768 | Apache 2.0 | SFT para tool calling |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 32.768 | Apache 2.0 | Instrucciones generales |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Instrucciones generales |
| SmolLM2-360M-Instruct | 0,36B | 8.192 (según documentación pública) | Apache 2.0 | Instrucciones generales |

El checkpoint comparte arquitectura y tamaño con Qwen2.5-0.5B-Instruct, del que deriva; su diferenciación es el ajuste específico en *tool calling*. Frente a modelos de mayor tamaño como Qwen2.5-1.5B-Instruct, ofrece menor capacidad de razonamiento pero requisitos de hardware mucho menores. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- Riesgo elevado de alucinación y errores factuales por el tamaño reducido (0,49B) del modelo.
- Capacidad de razonamiento y código limitada en comparación con modelos de mayor escala.
- El ajuste SFT específico no está documentado: se desconoce el dataset, el formato de *tool calling* esperado y la calidad del ajuste.
- El repositorio etiqueta únicamente inglés, aunque el base declara multilingüismo; el rendimiento en español no está verificado.
- La ventana de contexto de 32.768 tokens puede degradar la calidad en usos muy largos con un modelo de este tamaño.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar la licencia del modelo base (Apache 2.0) y las condiciones de los datos de ajuste, no documentadas.
- El repositorio no registra descargas ni *likes*, lo que sugiere que no ha sido validado por la comunidad.
- Para producción con requisitos de fiabilidad, se recomienda validar exhaustivamente el comportamiento en *tool calling* antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/tool-calling-sft-r80c5b694
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Artículo Qwen2: https://arxiv.org/abs/2407.10671
