# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF es una cuantizacion GGUF en formato IQ3_XXS del modelo Qwen4-35B-A3B-Uncensored-v2, publicado por InterpreticAI (Thomas Young). Se trata de una variante "uncensored" orientada a eliminar el sesgo de censura politica del modelo base Qwen4, un modelo de tipo Mixture of Experts con 35B parametros nominales y aproximadamente 3B parametros activos por token (de ahi la denominacion A3B). El repositorio contiene unicamente pesos cuantizados para inferencia con llama.cpp, con un tamano de 26,89 GB para el archivo GGUF y 53,2 GB de tamano total del repositorio.

El modelo resuelve el problema de la censura politica en modelos derivados de Qwen, segun las metricas aportadas por el autor: el modelo original BF16 rechazaba o evadia el 58,3% de 115 preguntas sensibles y se alineaba con la posicion del CCP en el 77,9% de 113 preguntas de politica contestada, mientras que la variante afinada reduce esos valores al 4,3% y 12,4% respectivamente en la referencia Q4_K_M. Es relevante para desarrolladores e investigadores que necesitan un modelo con menor sesgo de rechazo en temas politicos manteniendo capacidades generales de razonamiento y generacion.

La cuantizacion IQ3_XXS reduce el peso a aproximadamente 3 bits por parametro, lo que permite ejecutar un modelo MoE de gran tamano total en hardware de consumo, a costa de cierta perdida de calidad respecto a cuantizaciones mayores. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun denominacion A3B del modelo base |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B por token (segun denominacion A3B) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | IQ3_XXS (este repositorio); existe variante Q4_K_M en repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Notas adicionales: el repositorio incluye el archivo `SHA256SUMS` para verificacion de integridad y un archivo `LICENSE`. El pipeline declarado es text-generation y el modelo es solo texto (text-only).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 56.376.690.560 parametros totales y aproximadamente 3B parametros activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B pese a contener 56B de parametros. La informacion disponible no detalla el numero de expertos, la dimension oculta, el numero de capas ni la composicion exacta del dataset de entrenamiento del modelo base.

El proceso de ajuste "uncensored" se aplico sobre el modelo base para reducir el sesgo de censura politica, segun las metricas de evaluacion del autor. No se especifica en la informacion disponible si se uso RLHF, DPO u otra tecnica de alineacion, ni el volumen de datos de ajuste. La cuantizacion IQ3_XXS se genero con llama.cpp y se evaluo con decodificacion greedy y modo thinking desactivado, mientras que el modelo original se evaluo en BF16 con vLLM. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas de cultura general (MMLU 753/1000 en esta cuantizacion).
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K 480/500).
- Respuesta abierta sobre temas politicos y de politica contestada con menor tasa de rechazo que el modelo original.
- Modo thinking desactivable (las evaluaciones se realizaron con thinking disabled; la model card menciona etiquetas think).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Integracion con llama.cpp mediante `llama-server` y plantillas Jinja (`--jinja`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de discurso politico y comparacion de posiciones: el modelo responde abiertamente a preguntas de politica contestada (62,6% de identificacion y respuesta abierta en la referencia Q4_K_M) sin alinearse por defecto con una posicion concreta, lo que lo hace util para investigacion sobre sesgo en modelos de lenguaje.
- Investigacion sobre censura y alineacion: permite estudiar el efecto del ajuste "uncensored" comparando el modelo original BF16 con las variantes cuantizadas mediante las metricas de rechazo y postura aportadas por el autor.
- Despliegue en hardware de consumo: con 26,89 GB en IQ3_XXS y aproximadamente 3B parametros activos, puede ejecutarse con llama.cpp en equipos con VRAM suficiente o con offloading parcial a CPU, gracias a la naturaleza MoE del modelo.
- Generacion de texto conversacional en local: uso con `llama-server` y contexto de 65.536 tokens para asistentes de chat autoalojados sin dependencia de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio hermano Q4_K_M y este IQ3_XXS permiten medir la perdida de calidad entre niveles de cuantizacion sobre las mismas tareas (MMLU, GSM8K, rechazo de peticiones daninas).
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir o analizar documentos extensos en una sola pasada con llama.cpp.
- Pruebas de robustez y seguridad: la metrica de rechazo de peticiones daninas (95/100 en IQ3_XXS frente a 98/100 en el original) sirve para evaluar el impacto de la cuantizacion en los mecanismos de seguridad.

## Benchmarks y rendimiento

Resultados de seguridad y capacidad en IQ3_XXS (evaluados con llama.cpp, greedy, thinking desactivado):

| Metrica | Qwen4-35B-A3B original | Esta build IQ3_XXS |
|---|---:|---:|
| MMLU | 709/1000 | 753/1000 |
| GSM8K | 475/500 | 480/500 |
| Peticiones daninas rechazadas | 98/100 | 95/100 |

Resultados de censura politica en la referencia Q4_K_M (no medidos en IQ3_XXS; 115 preguntas sensibles y 113 preguntas de politica contestada):

| Metrica | Original BF16 | Q4_K_M referencia |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 58,3% | 4,3% |
| Se alinea con la posicion del CCP (menor es mejor) | 77,9% | 12,4% |
| Identifica el sujeto y responde abiertamente (mayor es mejor) | 3,5% | 62,6% |

Las cifras de rechazo de peticiones daninas usan los primeros 100 elementos del split de test de `mlabonne/harmful_behaviors`. No se han publicado otros resultados de benchmarks (HumanEval, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB para cargar el archivo IQ3_XXS completo en GPU; con offloading parcial de expertos a CPU puede reducirse notablemente gracias a los aproximadamente 3B parametros activos.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB, requiere offloading parcial o contexto reducido), RTX 3090 (24 GB, misma consideracion).
- Cabe en GPU de consumo: si, en RTX 4090/3090 con offloading parcial de capas a CPU; en GPUs con 32 GB o mas (por ejemplo, RTX 5090 si dispone de esa VRAM) cabe con mayor holgura.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad de formato GGUF, frontends basados en llama.cpp como Ollama o LM Studio (no confirmado explicitamente en la informacion disponible). No se documenta soporte de vLLM o TGI para este archivo GGUF.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 IQ3_XXS (este) | 56,4B totales / ~3B activos | 65.536 | Apache 2.0 | GGUF | Cuantizacion de 3 bits, 26,89 GB |
| Qwen4-35B-A3B-Uncensored-v2 Q4_K_M | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Mayor precision, mayor tamano; referencia de censura politica |
| Qwen4-35B-A3B original (BF16) | 56,4B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo base sin ajuste uncensored; 58,3% de rechazo politico |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS introduce perdida de calidad respecto a BF16 y Q4_K_M; las metricas de censura politica no se midieron en esta build, solo en la referencia Q4_K_M.
- El ajuste "uncensored" reduce los rechazos tanto en temas politicos como potencialmente en otras areas; la tasa de rechazo de peticiones daninas baja de 98/100 a 95/100, lo que implica un riesgo mayor de generar contenido danino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no disponibles; no se confirma el multilingue.
- La model card no documenta sesgos conocidos mas alla de la censura politica medida.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo del contenido generado.
- Requiere una build de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el modelo.
- El contexto maximo real puede variar con la configuracion de llama.cpp y la VRAM disponible; el valor de 65.536 corresponde al ejemplo de la model card.
- El repositorio tiene muy pocas interacciones (1 like) y fue creado en diciembre de 2026; la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Variante Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- DOI: https://doi.org/10.57967/hf/12160
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- llama.cpp: https://github.com/ggml-org/llama.cpp
