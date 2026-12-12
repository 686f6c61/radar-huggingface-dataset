# h-w-lim/qwen2.5-coder-7b-bird-exp6_attn_no_evidence

## Resumen

El modelo `h-w-lim/qwen2.5-coder-7b-bird-exp6_attn_no_evidence` es un adaptador LoRA (PEFT) publicado por el usuario h-w-lim sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. Se trata, por tanto, de un fine-tuning mediante SFT (supervised fine-tuning) del conocido modelo Qwen2.5-Coder de 7.000 millones de parametros de Alibaba, especializado originalmente en generacion de codigo e instrucciones. El nombre del repositorio sugiere un experimento de investigacion orientado al benchmark BIRD (text-to-SQL) con una variante de atencion y sin evidencia, aunque la model card no documenta el procedimiento.

El repositorio tiene un tamano de 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo. La model card es practicamente una plantilla sin cumplimentar: todos los campos relevantes (autor, licencia, idiomas, datos de entrenamiento, hiperparametros, evaluacion) aparecen como "More Information Needed". Esto limita enormemente cualquier evaluacion rigurosa y obliga a inferir las caracteristicas a partir del modelo base.

Es relevante ahora porque Qwen2.5-Coder-7B-Instruct es una referencia en generacion de codigo open source, y cualquier adaptador derivado puede ser de interes para tareas especificas como text-to-SQL. Sin embargo, la falta de documentacion y de resultados publicados hace que este artefacto deba tratarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base) + adaptador LoRA (tamano no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens nativos, extensible a 131.072) |
| Tipos de cuantizacion | No disponible (el adaptador esta en safetensors; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad) |
| Idiomas soportados | No disponibles (el modelo base soporta principalmente ingles y chino, con capacidades multilingues limitadas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus masivo de codigo y datos de instrucciones, seguido de alineacion. El adaptador LoRA congela los pesos originales e introduce matrices de bajo rango en las capas de atencion y proyeccion, lo que reduce drasticamente el numero de parametros entrenables.

El nombre del repositorio ("bird-exp6_attn_no_evidence") apunta a un experimento de text-to-SQL sobre el benchmark BIRD, probablemente con una modificacion en el mecanismo de atencion y sin incluir evidencia (esquema o documentacion) en el prompt. No obstante, la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros de SFT ni si hubo RLHF/DPO. Tampoco se especifica que capas se adaptaron ni el rango (r) o alpha del LoRA. Toda esta informacion se considera no disponible.

## Capacidades

- Generacion de texto y codigo: hereda del modelo base Qwen2.5-Coder-7B-Instruct, con buen rendimiento en lenguajes como Python, JavaScript, Java, C++ y SQL.
- Razonamiento y matematicas: capacidades propias de un modelo de 7B alineado para instrucciones.
- Text-to-SQL: el nombre del repositorio sugiere especializacion en traduccion de lenguaje natural a SQL sobre el benchmark BIRD, aunque no hay evidencia publicada.
- Soporte de tool calling / function calling: no documentado en el adaptador; el modelo base lo soporta parcialmente.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta orientado a ingles y chino.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de consultas SQL a partir de lenguaje natural: el adaptador parece entrenado para text-to-SQL, por lo que podria usarse para traducir preguntas de negocio a consultas sobre esquemas de bases de datos, aunque sin validacion publicada.
- Asistente de codigo en IDE: integrado sobre el modelo base, puede completar funciones y explicar fragmentos de codigo en Python, JavaScript o Java.
- Prototipado de pipelines de datos: generacion de scripts de transformacion y consultas analiticas en entornos de desarrollo.
- Educacion y formacion en SQL: explicar consultas y proponer alternativas a estudiantes, siempre con supervision humana.
- Investigacion en fine-tuning: servir como punto de partida para experimentos de adaptacion LoRA sobre Qwen2.5-Coder.
- Evaluacion comparativa de adaptadores: util para reproducir experimentos del benchmark BIRD y comparar variantes de atencion.
- Automatizacion de tareas de refactorizacion: sugerencias de cambios acotados en bases de codigo pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BIRD, MMLU, HumanEval ni GSM8K, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 14-16 GB.
- VRAM en cuantizacion 8 bits: aproximadamente 8-9 GB.
- VRAM en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para despliegue en FP16 con lotes grandes; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizacion 4 bits y contexto reducido, o en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion del modelo fusionado a GGUF), transformers con PEFT.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| h-w-lim/qwen2.5-coder-7b-bird-exp6_attn_no_evidence | 7B + LoRA | No disponible | No disponible | Hugging Face (adaptador) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (extensible a 131.072) | Apache 2.0 (modelo base) | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Llama 2 Community License | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 tokens | DeepSeek License | Hugging Face |

El adaptador hereda las capacidades del modelo base pero anade incertidumbre por la falta de documentacion. Frente a CodeLlama o DeepSeek-Coder, Qwen2.5-Coder-7B-Instruct suele mostrar mejor rendimiento en generacion de codigo y SQL, aunque no hay datos publicados especificos de este adaptador.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.
- Licencia no disponible: no se puede garantizar el uso comercial del adaptador; ademas, la licencia del modelo base (Apache 2.0) debe respetarse.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar tablas, columnas o funciones SQL inexistentes.
- Especializacion no verificada: el nombre sugiere text-to-SQL, pero no hay metricas que lo confirmen.
- Idiomas: probablemente limitado a ingles y chino, sin soporte documentado de castellano.
- Contexto: no se especifica si el adaptador mantiene la ventana nativa del modelo base.
- Uso en produccion: no recomendado sin una evaluacion propia sobre el dominio objetivo y sin claridad sobre la licencia.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-bird-exp6_attn_no_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Paper de referencia citado en la model card (ML Impact calculator): https://arxiv.org/abs/1910.09700
- Repositorio Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Benchmark BIRD: https://bird-bench.github.io/
