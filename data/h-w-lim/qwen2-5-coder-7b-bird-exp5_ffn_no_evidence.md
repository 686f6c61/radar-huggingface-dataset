# h-w-lim/qwen2.5-coder-7b-bird-exp5_ffn_no_evidence

## Resumen

El modelo `h-w-lim/qwen2.5-coder-7b-bird-exp5_ffn_no_evidence` es un adaptador LoRA (PEFT) construido sobre `unsloth/Qwen2.5-Coder-7B-Instruct`, publicado por el usuario h-w-lim. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) de un modelo base ya existente, orientado presumiblemente a tareas de generación de SQL sobre el benchmark BIRD, a juzgar por el identificador del repositorio. El nombre sugiere una variante experimental (exp5) centrada en el módulo FFN y sin información de evidencia en las entradas.

El modelo base, Qwen2.5-Coder-7B-Instruct, es un transformer decoder-only de 7.600 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN) y entrenado sobre aproximadamente 5,5 billones de tokens con una mezcla dominada por código. Este adaptador hereda por tanto las capacidades del modelo base más el efecto del ajuste específico aplicado por el autor.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con escasa documentación. La model card es la plantilla por defecto de Hugging Face, sin rellenar, y el repositorio no incluye información sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación. Cualquier uso en producción debería partir del modelo base y validar empíricamente el adaptador antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre módulos FFN |
| Parametros totales | 7.600 millones (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base (131.072 con YaRN); no confirmado para el adaptador |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización aplicable al modelo base fusionado) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta principalmente inglés y chino, con cobertura multilingüe parcial) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o GGUF tras fusión |
| Framework | PEFT 0.22.0, TRL, Unsloth, Transformers |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención de múltiples cabeceras con RoPE, normalización RMSNorm y capas SwiGLU en el FFN. El identificador `ffn` del repositorio indica que el ajuste LoRA se aplicó sobre los módulos de feed-forward, y no sobre las proyecciones de atención, lo que constituye una elección de diseño poco habitual y probablemente orientada a modificar la transformación de representaciones intermedias sin alterar el mecanismo atencional del modelo base.

No hay información pública sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset, los hiperparámetros de LoRA (rango, alpha, dropout) ni si se aplicaron etapas de RLHF o DPO. El nombre `bird-exp5` sugiere un experimento sobre el benchmark BIRD (text-to-SQL sobre bases de datos reales), y `no_evidence` podría indicar un entrenamiento sin ejemplos de evidencia en las entradas, pero esto es una inferencia a partir del nombre y no está documentado por el autor. Tampoco se especifica la técnica de entrenamiento más allá de SFT con TRL y Unsloth.

## Capacidades

- Generación de texto y código: hereda del modelo base Qwen2.5-Coder-7B-Instruct la capacidad de completar, explicar y refactorizar código en múltiples lenguajes.
- Generación de SQL: el ajuste específico apunta a text-to-SQL, presumiblemente sobre esquemas de bases de datos reales.
- Razonamiento multi-paso y matemáticas: capacidades propias del modelo base, no verificadas tras el ajuste.
- Tool calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling estructurado; no se confirma que el adaptador lo preserve.
- Modo conversacional: el modelo base está alineado para instrucciones; el adaptador se distribuye con pipeline `text-generation` y `conversational`.
- Capacidades multilingües: no documentadas para el adaptador; el modelo base cubre inglés y chino principalmente.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación de consultas SQL sobre esquemas desconocidos: el adaptador, si el ajuste es el que sugiere el nombre, estaría especializado en traducir preguntas en lenguaje natural a SQL sin disponer de ejemplos de evidencia, lo que resulta útil en pipelines de analítica self-service donde el usuario formula preguntas directas.
- Investigación en text-to-SQL: sirve como punto de partida para reproducir o contrastar experimentos sobre BIRD y comparar variantes de ajuste LoRA en módulos FFN frente a atención.
- Fine-tuning incremental sobre un modelo de código: al ser un adaptador PEFT ligero (0,1 GB), puede fusionarse con el modelo base y seguir ajustándose con recursos modestos.
- Prototipado de asistentes de bases de datos: combinado con un motor de ejecución SQL y validación de resultados, puede integrarse en herramientas internas de consulta.
- Evaluación comparativa de adaptadores: útil en entornos de investigación que comparan estrategias de ajuste (FFN vs. atención, con y sin evidencia) sobre el mismo modelo base.
- Base para destilación o merging: el adaptador puede fusionarse o combinarse con otros adaptadores del mismo modelo base mediante técnicas de model merging para experimentar con capacidades combinadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el repositorio no documenta resultados sobre BIRD, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base fusionado en FP16: en torno a 15-16 GB, más overhead de KV cache según longitud de contexto.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM.
- En cuantización de 4 bits (GGUF Q4_K_M o AWQ/GPTQ): aproximadamente 4,5-5,5 GB, lo que permite ejecución en GPUs de consumo.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 (holgada en 4-8 bits).
- GPU de datacenter: A100 40/80 GB, H100, L40S para despliegues con concurrencia alta y contexto largo.
- Opciones de despliegue: vLLM y TGI para serving de alto throughput (requieren fusionar el adaptador o cargarlo como LoRA); llama.cpp y Ollama para GGUF tras conversión; Transformers + PEFT para uso directo del adaptador.
- Latencia y throughput: no disponibles para este adaptador; en el modelo base 7B en FP16 sobre A100 se suelen observar decenas de tokens por segundo por petición con batching, pero no hay medición publicada aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h-w-lim/qwen2.5-coder-7b-bird-exp5_ffn_no_evidence | 7,6 B (base) + LoRA | 32.768 (base) | Text-to-SQL (BIRD), ajuste FFN | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 (131.072 con YaRN) | Código general e instrucciones | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 7 B | 16.384 | Código e instrucciones | Llama 2 Community License | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16.384 | Código e instrucciones | DeepSeek License (uso comercial permitido con condiciones) | Hugging Face |

El adaptador no aporta mejoras verificables frente al modelo base sin evaluación publicada; su interés es exclusivamente experimental.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos, hiperparámetros, evaluación ni uso previsto.
- La licencia no está declarada, lo que impide determinar si el uso comercial es posible; además, la licencia final depende de la del modelo base (Apache 2.0 en Qwen2.5-Coder), pero el adaptador añade incertidumbre legal.
- Riesgo elevado de alucinación en SQL: sin validación contra el esquema real de la base de datos, el modelo puede generar columnas o tablas inexistentes.
- El ajuste sobre módulos FFN exclusivamente puede degradar capacidades del modelo base no relacionadas con la tarea; no hay evaluación que lo descarte.
- El identificador `no_evidence` sugiere que el modelo no fue entrenado con ejemplos de evidencia, lo que puede reducir su precisión en escenarios donde se proporcionan fragmentos de documentación.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación independiente.
- Idiomas no documentados; el rendimiento en castellano no está verificado.
- No apto para producción sin una evaluación propia sobre el dominio objetivo y sin fusionar y cuantizar el adaptador de forma controlada.

## Enlaces

- Hugging Face: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-bird-exp5_ffn_no_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Benchmark BIRD: https://bird-bench.github.io/
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Paper citado en los tags (ML Impact calculator): https://arxiv.org/abs/1910.09700
