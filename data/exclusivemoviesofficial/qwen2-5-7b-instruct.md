# ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct

## Resumen

`ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct` es una republicación de los pesos de `Qwen/Qwen2.5-7B-Instruct` (revisión `a09a35458c702b33eeacc393d103063234e8bc28`) realizada por EXCLUSIVE MOVIES LTD. Según la propia model card, los 12 archivos compartidos con el repositorio de origen son idénticos byte a byte (verificado por sha256 el 9 de diciembre de 2026), de modo que no existe ningún tipo de ajuste fino, entrenamiento adicional ni modificación por parte de este publicador.

El modelo subyacente es el 7B instruct de la familia Qwen2.5 de Alibaba Cloud: un transformer causal denso de 7,61 mil millones de parámetros (6,53 mil millones sin embeddings) con 28 capas y atención con GQA (28 cabezas de consulta y 4 de clave/valor). Su propuesta de valor es un equilibrio entre tamaño, ventana de contexto (hasta 131.072 tokens con escalado RoPE tipo YaRN) y capacidades de instrucción, código, matemáticas y salida estructurada.

Su relevancia práctica radica en que puede ejecutarse en una única GPU de gama alta para consumo (cuantizado) o en una A100/H100 en precisión completa, y sirve como base habitual para despliegues de chat, agentes con tool calling y pipelines de generación estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2) con RoPE, SwiGLU, RMSNorm y sesgo en QKV; atención con GQA (28 cabezas Q / 4 KV) |
| Parametros totales | 7.615.616.512 (7,61B); 6,53B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens; `config.json` por defecto en 32.768 tokens, ampliable con YaRN (factor 4,0); generación de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (repositorio en safetensors; versiones GGUF/AWQ/GPTQ no listadas) |
| Idiomas soportados | Etiquetado como `en` en el Hub; la model card de origen declara soporte multilingüe de más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros) |
| Licencia | Etiqueta del Hub: `proprietary-exclusive-movies-ltd` (licencia `other`); la propia model card aclara que la licencia del modelo de origen es `apache-2.0` |
| Formato de pesos | safetensors |
| Capas | 28 |
| Tamaño del repositorio | 15,2 GB |
| Librería / pipeline | transformers; text-generation |
| Descargas / likes | 456 descargas, 0 likes |
| Fechas | Creado 2026-12-06, actualizado 2026-12-25 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de la familia Qwen2, con normalización RMSNorm, activación SwiGLU, codificación posicional rotatoria (RoPE) y sesgo en las proyecciones QKV. Emplea Grouped Query Attention con 28 cabezas de consulta y 4 de clave/valor, lo que reduce el tamaño de la caché KV respecto a una atención multi-cabeza completa. El entrenamiento se dividió en dos etapas —preentrenamiento y postentrenamiento— según la model card de origen, pero el número exacto de tokens, la composición del corpus y el detalle de las técnicas de alineación (RLHF, DPO u otras) no se especifican en la información disponible.

La innovación destacable en cuanto a longitud de contexto es el uso de YaRN para la extrapolación posicional más allá de los 32.768 tokens por defecto, lo que permite alcanzar los 131.072 tokens configurando `rope_scaling` con `factor: 4.0`, `original_max_position_embeddings: 32768` y `type: yarn`. En vLLM el escalado YaRN es estático, por lo que activarlo puede degradar el rendimiento en textos cortos; se recomienda habilitarlo únicamente cuando se necesite procesar contextos largos. No se dispone de información sobre innovaciones adicionales de decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Generación de texto en modo instructivo y conversacional (chat).
- Razonamiento, programación y matemáticas con mejoras significativas frente a Qwen2 según la model card de origen (no hay cifras concretas en la información disponible).
- Comprensión y generación de texto largo: más de 8.000 tokens de salida y hasta 131.072 de entrada con YaRN.
- Entendimiento de datos estructurados (tablas) y generación de salidas estructuradas, especialmente JSON.
- Seguimiento de instrucciones y mayor robustez ante diversidad de system prompts, útil para role-play y configuración de chatbots.
- Soporte multilingüe declarado en más de 29 idiomas en la model card de origen, aunque el Hub solo etiqueta `en`.
- Compatible con el formato de chat de Qwen (`apply_chat_template`).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, visión, audio ni modo "thinking".
- No se documenta explícitamente soporte de agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo gestiona diálogos multi-turno con una ventana configurable de 32.768 tokens (ampliable a 131.072 con YaRN), suficiente para incorporar historial, bases de conocimiento y contexto de pedidos en una sola petición sin recortes agresivos.
- Generación de salidas estructuradas (JSON) para integración con APIs: la model card de origen destaca mejoras en generación de JSON y comprensión de tablas, lo que lo hace adecuado para extraer datos de documentos y alimentar sistemas downstream con esquemas fijos.
- Asistente de programación en un IDE: con 7,61B parámetros y cuantización es viable en GPU de consumo, ofrece autocompletado de funciones, explicación de código y generación de tests dentro de un flujo de trabajo local.
- Procesamiento y resumen de documentos largos: contratos, informes o expedientes de decenas de miles de tokens pueden analizarse activando YaRN, siempre que la carga de trabajo lo justifique y se asuma la posible pérdida de rendimiento en entradas cortas.
- Base para ajuste fino supervisado (SFT) y LoRA: al ser una versión instructiva densa de 7,61B con licencia apache-2.0 en su origen, es un punto de partida habitual para especializar en dominios como finanzas, legales o atención al usuario.
- Aplicaciones multilingües (español, portugués, francés, árabe, entre otros): aunque el Hub solo etiqueta `en`, la model card de origen declara más de 29 idiomas, por lo que se puede usar como motor de traducción o asistencia multilingüe con una validación previa de calidad.
- Chatbots de role-play y simulación: la mayor robustez frente a system prompts diversos facilita definir personajes y condiciones de conversación con menos ajustes manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen (`qwenlm.github.io/blog/qwen2.5/`) y a la documentación de vLLM para las tablas de evaluación y velocidad, pero no incluye las cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos (el repositorio pesa 15,2 GB en safetensors) más la memoria de la caché KV y activaciones, lo que en la práctica exige una GPU de 24 GB o más para contextos moderados; con contextos cercanos a 32.768 tokens la caché KV crece de forma significativa pese al uso de GQA (4 cabezas KV).
- Cuantización a 8 bits o 4 bits: no hay conversiones oficiales listadas en la información disponible, pero una cuantización de 4 bits de un modelo de 7,61B se sitúa habitualmente en el rango de 4–5 GB, lo que permitiría su ejecución en GPUs de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, siempre verificando compatibilidad con los formatos soportados (GGUF, AWQ, GPTQ) fuera de este repositorio.
- Recomendación para contextos largos (hasta 131.072 tokens con YaRN): A100 40/80 GB o H100, dado el coste de memoria asociado a la ventana de 128K.
- Opciones de despliegue: `transformers` (requiere versión ≥ 4.37.0 para evitar `KeyError: 'qwen2'`), vLLM (recomendado por la model card de origen, con soporte de YaRN estático), y TGI (el repositorio está etiquetado como `endpoints_compatible` y `text-generation-inference`). No se documentan en la información disponible integraciones específicas con llama.cpp u Ollama para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; la model card enlaza a la tabla de speed benchmark de la documentación de Qwen para vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct (esta ficha) | 7,61B | 131.072 con YaRN; 32.768 por defecto | Etiqueta Hub `other` / `proprietary-exclusive-movies-ltd`; model card aclara `apache-2.0` en origen | Copia byte a byte de los pesos de origen; no se ha entrenado ni evaluado por el publicador |
| Qwen/Qwen2.5-7B-Instruct (origen) | 7,61B | 131.072 con YaRN | apache-2.0 (según la model card de origen) | Repositorio original de Alibaba Cloud; mismos pesos y configuración |
| Qwen2.5-7B (base, no instruct) | 7,61B | 131.072 con YaRN | apache-2.0 (según la model card de origen) | Sin ajuste instructivo; requiere SFT propio |
| Otras alternativas de ~7B instructivas de la competencia (por ejemplo, familias como Llama, Mistral o Gemma) | ~7–8B | Variable | Variable | No disponible: no hay datos de estas alternativas en la información proporcionada |

## Limitaciones y advertencias

- El repositorio es una copia literal del modelo de origen. Cualquier afirmación sobre entrenamiento, evaluación o benchmarks corresponde a los autores originales, no al publicador; conviene consultar y citar el repositorio de origen.
- La licencia presenta ambigüedad: el Hub y la model card etiquetan `other` / `proprietary-exclusive-movies-ltd`, mientras que la model card aclara que el modelo de origen declara `apache-2.0`. Antes de usar los pesos comercialmente conviene verificar qué licencia se aplica y si el publicador añade alguna restricción adicional.
- El Hub solo etiqueta `en` como idioma; aunque la model card de origen declara más de 29 idiomas, el rendimiento multilingüe real puede variar y debe validarse.
- Riesgo de alucinación inherente a los modelos generativos de 7B; no se han publicado evaluaciones independientes en la información disponible.
- Al activar YaRN de forma estática en vLLM, el rendimiento en entradas cortas puede degradarse; activar solo cuando se necesite contexto largo.
- No hay evidencia de soporte de tool calling, visión, audio o agentes multi-paso en la información proporcionada; si el caso de uso los requiere, habrá que verificarlo contra la documentación de origen.
- El número de descargas (456) y de likes (0) sugiere una adopción muy baja; se recomienda contrastar el repositorio de origen para producción.
- Se necesita `transformers >= 4.37.0`; versiones anteriores fallan con `KeyError: 'qwen2'`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct
- Modelo de origen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia de origen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2.5
- Documentación: https://qwen.readthedocs.io/en/latest/
- Despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Speed benchmark: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Chat Qwen: https://chat.qwenlm.ai/
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Qwen2 (referencia del tag): https://arxiv.org/abs/2407.10671
