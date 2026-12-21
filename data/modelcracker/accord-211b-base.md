# modelcracker/Accord-211B-Base

## Resumen

Accord-211B-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario modelcracker en Hugging Face, derivado de zai-org/GLM-4.5-Air-Base. Se distribuye con 211.080.244.768 parámetros totales en pesos safetensors (643,1 GB en el repositorio) y una arquitectura basada en GLM-4.5, con código personalizado (`glm4_moe`) y compatibilidad declarada con SGLang. Los idiomas soportados son inglés y chino, y la licencia es MIT.

El modelo se presenta como un experimento de procedencia y evaluación: la model card lo compara con InfiX-V1-Base y describe cómo se ha construido recombinando componentes (expertos, tokenizador y código de carga) de modelos existentes como GLM-4.5-Air-Base, DeepSeek-V4, Step-3.5-Flash y MiMo-V2.5-Base, sin entrenamiento adicional. Es relevante como caso de estudio sobre reproducibilidad, procedencia de pesos y reutilización de implementaciones en el ecosistema open source, más que como un modelo de propósito general con benchmarks publicados.

No se ha publicado información detallada sobre el proceso de entrenamiento ni sobre el número de tokens de contexto efectivo en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en GLM-4.5 (`glm4_moe`), con atención local y completa; 46 capas según la model card |
| Parametros totales | 211.080.244.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (124 shards en BF16 según la model card) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo mixture-of-experts heredada de GLM-4.5-Air-Base, con 46 capas y código personalizado (`glm4_moe`) que requiere `trust_remote_code` o un runtime compatible como SGLang. Según la model card, cada experto tiene tres matrices de dimensiones 4.096 y 1.408, lo que suma 17.301.504 parámetros por experto. La model card menciona además atención local y completa, y compara la secuencia de capas con Step-3.5-Flash y las dimensiones de atención con MiMo-V2.5-Base (192 dimensiones por cabeza para queries y keys, 128 para values, ocho cabezas KV en capas locales y cuatro en capas de atención completa).

No se ha realizado entrenamiento adicional: la model card indica explícitamente que el modelo se construye recombinando expertos ya existentes de GLM-4.5-Air-Base y "sin actualizaciones de gradiente". No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO. La innovación destacada es metodológica (análisis de procedencia de código y pesos entre InfiX-V1-Base, Step-3.5 y DeepSeek-V4), no arquitectónica.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y resolución de tareas de código, según la comparación local reportada en la model card (37 tareas de código adicionales frente a InfiX-V1-Base en su comparativa local).
- Soporte de tool calling y function calling: la model card menciona parsers de tool calls y etiquetas de razonamiento en el contexto de la configuración de chat de DeepSeek-V4, aunque no se detalla el soporte nativo del propio modelo.
- Capacidad de ejecución en SGLang (etiqueta `sglang` en el repositorio).
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Evaluación de procedencia de modelos: el repositorio sirve para auditar cómo se construyen modelos derivados y comparar componentes (tokenizador, capas de atención, expertos) frente a modelos de referencia como GLM-4.5-Air-Base o DeepSeek-V4.
- Investigación en reproducibilidad: útil para estudiar hasta qué punto se puede reconstruir un modelo MoE recombinando expertos existentes sin entrenamiento adicional, y medir el impacto en tareas de código.
- Generación de texto en inglés y chino: puede emplearse como modelo base de generación en ambos idiomas, siempre que se disponga de infraestructura para 211B parámetros en BF16.
- Experimentos de serving con SGLang: el repositorio está etiquetado para SGLang, por lo que encaja en pruebas de despliegue y comparación de latencia/throughput en ese runtime.
- Benchmarking local de tareas de código: la model card reporta comparaciones locales en 23 benchmarks y tareas de código, por lo que puede usarse como referencia en evaluaciones internas.
- Estudio de licencias y atribución: al derivar de GLM-4.5-Air-Base con licencia MIT, es un caso práctico para analizar obligaciones de atribución y redistribución en modelos derivados.
- Docencia y formación técnica: ejemplo real de análisis de código de carga de modelos (loaders) y de diferencias entre implementaciones de atención en frameworks como SGLang.

## Benchmarks y rendimiento

La model card reporta una comparación local frente a InfiX-V1-Base: Zero-Dollar-V1-Base (el modelo descrito en la card) habría superado 37 tareas de código adicionales, mientras que InfiX-V1-Base lideraba por 5,79 puntos en el conjunto de 23 benchmarks. No se publican resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Comparación | Resultado reportado |
|---|---|
| Tareas de código (comparación local) | +37 tareas a favor de Zero-Dollar-V1-Base |
| Conjunto de 23 benchmarks | InfiX-V1-Base +5,79 puntos |
| Coste de entrenamiento adicional | 0 USD frente a ~1 millón USD reportado por InfiX |

No se han publicado resultados de benchmarks detallados por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 422 GB de pesos (211B parámetros × 2 bytes), más overhead de activaciones y KV cache; no cabe en GPUs consumer.
- Cuantización: no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) en la información disponible; sería necesario generarlas.
- GPUs recomendadas: configuraciones multi-GPU de centro de datos (A100 80GB, H100 80GB) en número suficiente para repartir los 422 GB de pesos; no disponible el número exacto de GPUs recomendado por el autor.
- GPU consumer: no cabe en RTX 4090 ni similares en BF16.
- Opciones de despliegue: SGLang (etiqueta del repositorio); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Accord-211B-Base | 211,08B totales (activos no disponibles) | no disponible | MIT | Hugging Face (modelcracker) |
| zai-org/GLM-4.5-Air-Base | no disponible en la información | no disponible | no disponible | Hugging Face (modelo base) |
| InfiX-V1-Base | no disponible en la información | no disponible | no disponible | Hugging Face (InfiX-ai) |
| DeepSeek-V4 (Flash/Pro) | no disponible en la información | no disponible | no disponible | Hugging Face (deepseek-ai) |

La comparación se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento ni de especificaciones completas de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado sin entrenamiento adicional: el rendimiento puede ser inferior al de modelos entrenados de forma completa; la propia model card reconoce una desventaja de 5,79 puntos frente a InfiX-V1-Base en 23 benchmarks.
- Idiomas limitados a inglés y chino; no se declara soporte para español ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues de conversación multi-turno o documentos largos.
- Requiere código personalizado (`trust_remote_code`), con los riesgos de seguridad y mantenimiento asociados.
- Tamaño de 643,1 GB en el repositorio y 422 GB de pesos en BF16: inviable en hardware consumer y costoso en infraestructura.
- La model card incluye afirmaciones sobre procedencia y comparaciones con otros modelos que no están respaldadas por benchmarks públicos detallados; deben tratarse con cautela.
- Licencia MIT declarada, pero al derivar de GLM-4.5-Air-Base conviene verificar las obligaciones de atribución del modelo base antes de uso comercial.
- Riesgo de alucinación no evaluado en la información disponible.
- Sin datos publicados de sesgos, seguridad o filtrado de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Accord-211B-Base
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- Paper (enlace de la model card): https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/db0cc98d13e8ef5f24aae81ddb46edb1872474f8/InfiX-V1-Base-Copied-Botched-Disguised.pdf
- GitHub (enlace de la model card): https://github.com/modelcracker/Zero-Dollar-V1-Base
- Repositorio relacionado Zero-Dollar-V1-Base: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base
- InfiX-V1-Base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Código de Step-3.5 en SGLang: https://github.com/sgl-project/sglang/blob/e96e96757018ce842d570781ec8312f8c470493b/python/sglang/srt/models/step3p5.py#L912-L929
- Nota de prensa de InfiX: https://infix.io/news/infix-v1-launch
