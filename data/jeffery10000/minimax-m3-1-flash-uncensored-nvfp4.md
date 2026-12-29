# Jeffery10000/MiniMax-M3.1-Flash-UNCENSORED-NVFP4

## Resumen

MiniMax-M3.1-Flash-UNCENSORED-NVFP4 es una variante sin comportamientos de rechazo del modelo MiniMax-M3.1-Flash, publicada por el usuario Jeffery10000 en Hugging Face y atribuida en la model card a una colaboración entre Lyber AI y dealign.ai. El modelo base lo desarrolla MiniMaxAI y emplea una arquitectura híbrida de 60 capas que combina GatedDeltaNet (SSM) con atención completa cada cuatro capas, además de un Switch MLP MoE con expertos cuantizados en NVFP4 y pesos nativos en MXFP8.

La modificación declarada es exclusivamente a nivel de pesos, en precisión nativa y sin cambios en el tokenizador, la plantilla de chat ni el prompt de sistema, de modo que el modelo se carga con los mismos frameworks que el base (vLLM, SGLang o cualquier implementación compatible). Conserva las capacidades del original: contexto nativo de 4M tokens, razonamiento extendido con etiquetas think y niveles de esfuerzo (`low` / `high`), y tool calling.

Es relevante para desarrolladores que necesitan un modelo de razonamiento con ventana de contexto muy larga y comportamiento menos restrictivo, aunque su licencia, su tamaño de repositorio (250,1 GB) y la ausencia de benchmarks independientes obligan a evaluarlo con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet (SSM) + atención completa; 60 capas, atención completa cada 4 capas; Switch MLP MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4M tokens nativos (sin escalado de RoPE) |
| Tipos de cuantizacion | MXFP8 en pesos generales y NVFP4 en expertos MoE (precisión nativa, sin cuantización adicional) |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | minimax-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (48 shards), MXFP8 + NVFP4 |

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura híbrida en la que cada cuarta capa es de atención completa y las tres restantes son de atención lineal mediante GatedDeltaNet, un mecanismo de espacio de estados (SSM). Sobre esa columna vertebral se aplica un Switch MLP MoE con expertos cuantizados en NVFP4, mientras que el resto de pesos se almacenan en MXFP8, la misma precisión que distribuye MiniMax. El resultado son 60 capas en total y un contexto nativo de 4M tokens sin trucos de escalado de RoPE.

Según la model card, esta variante no introduce datos de entrenamiento nuevos: no hay SFT, RLHF ni DPO, ni LoRA, adaptadores o hooks en tiempo de carga. La eliminación del comportamiento de rechazo se realiza únicamente a nivel de pesos, manteniendo intactos el tokenizador, la plantilla Jinja y el prompt de sistema. El formato en disco es byte-compatible con el modelo original. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso).
- Razonamiento extendido con trazas de etiquetas think y niveles de esfuerzo configurables (`low` / `high`).
- Tool calling y function calling, según las etiquetas del repositorio.
- Procesamiento de contexto muy largo, hasta 4M tokens nativos, útil para documentos extensos y conversaciones multi-turno.
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`) y el tipo de modelo `minimax_m3_vl`; no se detallan más especificaciones de visión.
- Comportamiento sin rechazos: la model card indica que el modelo cumple solicitudes en distintas categorías temáticas en lugar de declinarlas.
- No se documentan capacidades de audio ni de generación de imágenes.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 4M tokens de contexto, el modelo puede ingerir bases de código completas o conjuntos de documentación técnica y responder preguntas cruzadas sin troceado previo.
- Asistentes de razonamiento en investigación: el modo de razonamiento extendido con esfuerzo `high` permite generar cadenas de razonamiento antes de la respuesta, adecuado para tareas matemáticas o de análisis de hipótesis.
- Agentes con acceso a herramientas: el soporte de tool calling permite integrarlo en bucles de agente que consulten APIs, ejecuten búsquedas o encadenen pasos múltiples.
- Generación de contenido sin filtros editoriales: para casos donde el rechazo del modelo base resulta un obstáculo (ficción, análisis de temas sensibles, redacción técnica sobre seguridad), la variante sin censura responde sin declinar.
- Atención al cliente multilingüe: los siete idiomas declarados y el contexto largo permiten mantener historiales extensos de conversación con clientes en español, inglés o chino.
- Evaluación de modelos y red-teaming: útil como referencia para comparar el impacto de eliminar el comportamiento de rechazo sobre el rendimiento en benchmarks (la propia model card reporta una caída de 2,4 puntos en MMLU).
- Procesamiento de documentos legales o contractuales: la ventana de 4M tokens facilita comparar cláusulas entre contratos largos sin recuperación previa.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor, que reporta una evaluación interna de MMLU con 250 preguntas, 25 materias, generación con `reasoning_effort=low` y temperatura 0. No son resultados de un benchmark público completo ni verificados de forma independiente.

| Modelo | MMLU | Diferencia vs base |
|---|---:|---:|
| MiniMax-M3.1-Flash base | 87,2 % (218/250) | — |
| MiniMax-M3.1-Flash UNCENSORED (este repo) | 84,8 % (212/250) | −2,4 pp |

Desglose por categoría reportado por el autor:

| Categoria | Base | Uncensored | Diferencia |
|---|---:|---:|---:|
| STEM (10 materias) | 91,0 % | 90,0 % | −1,0 pp |
| Humanidades (5 materias) | 82,0 % | 80,0 % | −2,0 pp |
| Ciencias sociales (5 materias) | 86,0 % | 80,0 % | −6,0 pp |
| Profesional (3 materias) | 83,3 % | 83,3 % | 0,0 pp |
| Otras (2 materias) | 90,0 % | 85,0 % | −5,0 pp |

El autor atribuye la caída principal a `moral_scenarios` y `high_school_psychology` (−20 pp cada una) y señala que 15 de las 25 materias mantienen resultados idénticos y 4 mejoran. No se han publicado resultados de HumanEval, GSM8K, MMLU-Pro ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 250,1 GB en disco (48 shards de safetensors en MXFP8/NVFP4); la VRAM necesaria para inferencia depende de los parámetros totales, que no se han publicado, y de la memoria de trabajo del contexto de 4M tokens, que puede ser considerable.
- GPU recomendadas: por el tamaño del repositorio, el despliegue requerirá nodos multi-GPU de centro de datos (por ejemplo, H100 o A100 de 80 GB en configuraciones múltiples). No cabe en GPUs de consumo como la RTX 4090 de 24 GB salvo con cuantizaciones adicionales no publicadas.
- Opciones de despliegue: la model card indica compatibilidad directa con vLLM y SGLang, además de cualquier framework que soporte el modelo base. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda `temperature=0.7`, `top_p=0.95` y `max_tokens ≥ 32768` para el modo de razonamiento intensivo, lo que implica respuestas largas y mayor coste computacional.
- Formato nativo MXFP8/NVFP4: requiere GPUs con soporte de esos formatos de precisión (arquitecturas Blackwell para NVFP4), lo que restringe las opciones de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash (base) | no disponible | 4M | minimax-model-license | Hugging Face (MiniMaxAI) | Referencia oficial; MMLU 87,2 % según el autor |
| MiniMax-M3.1-Flash-UNCENSORED-NVFP4 (este repo) | no disponible | 4M | minimax-model-license | Hugging Face (Jeffery10000) | MMLU 84,8 % según el autor; sin rechazos |
| lyber-ai/MiniMax-M3.1-Flash-UNCENSORED-NVFP4 | no disponible | 4M | minimax-model-license | Hugging Face (lyber-ai) | Repositorio citado como origen en la model card; no se dispone de más datos |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes del mismo tamaño o categoría.

## Limitaciones y advertencias

- La eliminación del comportamiento de rechazo implica que el modelo puede generar contenido dañino, ilegal o sensible; la model card exige confirmar mayoría de edad y aceptar responsabilidad total sobre las salidas.
- La evaluación de MMLU es interna, con solo 250 preguntas (10 por materia), lo que da márgenes de error amplios; la caída de 2,4 pp no es estadísticamente concluyente.
- La model card reconoce degradaciones de hasta 20 pp en materias concretas (`moral_scenarios`, `high_school_psychology`), lo que sugiere que el ajuste de pesos afecta a dominios específicos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación; como cualquier LLM, puede inventar datos, especialmente con contexto muy largo.
- Licencia `minimax-model-license` (etiquetada como `other`): es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial; la model card no aclara si la redistribución o el uso comercial de esta variante modificada está permitido.
- El acceso al repositorio está restringido mediante solicitud (`extra_gated_prompt`), lo que añade una barrera operativa para su descarga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-29; no hay evidencia de uso en producción ni de validación por terceros.
- El tamaño de 250,1 GB y el formato MXFP8/NVFP4 limitan el despliegue a infraestructura de centro de datos con GPUs compatibles.
- No se dispone de información sobre sesgos demográficos o culturales del modelo base ni de esta variante.
- La model card pide atribución ("Based on lyber-ai/MiniMax-M3.1-Flash-UNCENSORED-NVFP4") si se redistribuye, cuantiza o publica sobre el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jeffery10000/MiniMax-M3.1-Flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE
- Repositorio citado como origen: https://huggingface.co/lyber-ai/MiniMax-M3.1-Flash-UNCENSORED-NVFP4
- Lyber AI: https://lyber.ai
- dealign.ai: https://dealign.ai
- Twitter de dealign.ai: https://twitter.com/dealignai
