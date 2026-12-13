# h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp4_ffn_attn_no_evidence

## Resumen

El modelo `h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp4_ffn_attn_no_evidence` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. Lo publica el usuario h-w-lim en Hugging Face y su nombre sugiere un experimento de ajuste fino orientado a la generacion de SQL sobre el conjunto de datos BIRD (un benchmark de text-to-SQL sobre bases de datos reales), con una variante de configuracion que afecta a las capas FFN y de atencion y que prescinde de la evidencia (esquema o contexto de tablas) como entrada.

El artefacto publicado no es un modelo completo, sino los pesos del adaptador (0,3 GB en safetensors) que deben cargarse sobre el modelo base Qwen2.5-Coder-7B-Instruct mediante la libreria PEFT. El modelo subyacente es un transformer decoder-only de 7.000 millones de parametros de la familia Qwen2.5-Coder, especializado en codigo y con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 con YaRN, segun la documentacion oficial de Qwen).

La relevancia de esta ficha es limitada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card completada (la mayoria de campos figuran como "More Information Needed") y sin licencia declarada. Resulta util como referencia para quien quiera reproducir o evaluar el efecto de un ajuste LoRA para text-to-SQL sobre Qwen2.5-Coder, pero no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador ocupa 0,3 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base (131.072 con YaRN, segun documentacion de Qwen); no confirmado para el adaptador |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder es predominantemente ingles y lenguajes de programacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Metodo de entrenamiento | SFT (supervised fine-tuning) con LoRA |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre `unsloth/Qwen2.5-Coder-7B-Instruct`, una version optimizada del Qwen2.5-Coder-7B-Instruct original de Alibaba. El modelo base es un transformer decoder-only con atencion por causalidad, RoPE y capas FFN tipo SwiGLU, preentrenado sobre un corpus masivo de codigo y texto y posteriormente alineado con instrucciones. El sufijo del nombre (`ffn_attn_no_evidence`) sugiere que el experimento modifica que modulos reciben el adaptador (posiblemente FFN y atencion) y que el entrenamiento se realiza sin proporcionar la evidencia de esquema como contexto de entrada, un escenario tipico de text-to-SQL "sin evidencia" del benchmark BIRD.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros (rango LoRA, alpha, learning rate, epocas) ni si se aplico RLHF o DPO. La model card no documenta ninguno de estos extremos. Tampoco se especifica si el adaptador se fusiono con el modelo base o se distribuye solo como delta LoRA; el tamano de 0,3 GB y la etiqueta `peft` indican que se trata unicamente del adaptador.

## Capacidades

- Generacion de SQL a partir de lenguaje natural, presumiblemente orientada al benchmark BIRD (text-to-SQL sobre bases de datos reales).
- Generacion de texto y codigo heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre esquemas de bases de datos y consultas SQL complejas (JOINs, subconsultas, agregaciones), segun el proposito del ajuste.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Coder-Instruct (no verificado en el adaptador).
- Capacidades multilingues limitadas al comportamiento del modelo base; el adaptador no documenta idiomas adicionales.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Evaluacion de text-to-SQL en BIRD: cargar el adaptador sobre Qwen2.5-Coder-7B-Instruct y medir execution accuracy sobre las consultas del benchmark para comparar con el modelo base sin ajustar.
- Generacion de consultas SQL en asistentes de analitica: el modelo puede traducir preguntas de negocio en lenguaje natural a SQL sobre un esquema conocido, aprovechando la ventana de 32.768 tokens del modelo base para incluir DDL y documentacion de tablas.
- Prototipado de pipelines de datos: usar el adaptador para generar consultas de transformacion en entornos de desarrollo antes de validarlas manualmente, sin exponerlo a produccion.
- Investigacion sobre LoRA: servir como punto de partida reproducible para estudiar el efecto de entrenar sin evidencia de esquema y de aplicar adaptadores a modulos FFN y de atencion.
- Fine-tuning incremental: fusionar el adaptador con el modelo base y continuar el ajuste sobre un dominio SQL especifico (por ejemplo, un data warehouse corporativo).
- Benchmarking interno de modelos de codigo: comparar la calidad SQL del adaptador frente al Qwen2.5-Coder-7B-Instruct sin ajustar en un conjunto de validacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con el modelo base en FP16: aproximadamente 14-16 GB (7B parametros a 2 bytes por parametro mas overhead de KV cache).
- VRAM estimada con cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en FP16 con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado; RTX 4060 Ti 16 GB o inferiores solo con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas de 8 GB o mas; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM y TGI para el modelo base fusionado; llama.cpp y Ollama si se genera un GGUF a partir del modelo fusionado; transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (h-w-lim) | 7B (base) + LoRA | 32.768 (base) | Text-to-SQL sobre BIRD | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 (131.072 con YaRN) | Codigo general e instrucciones | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 7B | 16.384 | Codigo general e instrucciones | Llama 2 Community License | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 | Codigo general e instrucciones | DeepSeek License | Hugging Face |

La comparacion con el modelo base es la mas relevante: el adaptador anade un ajuste especifico para SQL sin evidencia sobre un modelo ya competente en codigo, pero carece de la documentacion, licencia clara y comunidad de los modelos de referencia.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos figuran como "More Information Needed", lo que impide conocer el dataset, los hiperparametros y el protocolo de evaluacion.
- Licencia no declarada: no se puede asumir uso comercial; ademas, el modelo base Qwen2.5-Coder se distribuye bajo Apache 2.0, pero el adaptador no especifica terminos propios.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad ni de que el ajuste mejore al modelo base.
- Riesgo de alucinacion en SQL: puede generar columnas, tablas o funciones inexistentes, especialmente al entrenarse sin evidencia de esquema.
- El adaptador no es un modelo autonomo: requiere descargar y cargar el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`, con el coste de almacenamiento y VRAM asociado.
- Idiomas no documentados: el comportamiento multilingue fuera del ingles y de lenguajes de programacion no esta garantizado.
- Sin datos de benchmarks: no se puede afirmar que supere al modelo base en BIRD ni en ninguna otra tarea.
- Fecha de creacion futura (2026-12-13) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp4_ffn_attn_no_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmark BIRD: https://bird-bench.github.io/
- Paper de BIRD: https://arxiv.org/abs/2305.03111
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
