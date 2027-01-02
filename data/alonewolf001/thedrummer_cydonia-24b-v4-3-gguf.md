# alonewolf001/TheDrummer_Cydonia-24B-v4.3-GGUF

## Resumen

Cydonia-24B-v4.3-GGUF es una redistribución en formato GGUF del modelo Cydonia-24B-v4.3, desarrollado originalmente por TheDrummer y cuantizado por bartowski (el repositorio analizado, `alonewolf001/TheDrummer_Cydonia-24B-v4.3-GGUF`, replica el trabajo de bartowski). Se trata de un modelo de generación de texto de 23,57 mil millones de parámetros orientado a conversación, pensado para ejecutarse localmente mediante llama.cpp, LM Studio u otras herramientas compatibles con GGUF.

La relevancia de esta ficha radica en que permite desplegar un modelo de ~24B en hardware de consumo mediante cuantizaciones que van desde 47,15 GB (bf16) hasta 9,91 GB (IQ3_XS), con opciones de calidad recomendada (Q4_K_M, Q5_K_M, Q6_K) en el rango de 14-20 GB. El modelo base no documenta en la información disponible ni la longitud de contexto, ni los idiomas, ni la licencia, lo que limita su evaluación para producción.

La información disponible es escasa: la model card solo contiene instrucciones de cuantización y el formato de prompt, sin detalles de arquitectura, entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: TheDrummer/Cydonia-24B-v4.3) |
| Parametros totales | 23.572.403.200 (~23,57B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_1, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, Q3_K_XL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XS (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (si es transformer estándar, MoE o híbrida) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El único dato estructural explícito es el tamaño: 23.572.403.200 parámetros totales según los metadatos del Hub, con un tamaño de repositorio de 377,1 GB, coherente con la publicación de múltiples cuantizaciones de ~10-47 GB cada una.

Sobre el proceso de cuantización sí hay detalle: se realizó con llama.cpp release b7306 aplicando la opción `imatrix` sobre un dataset de calibración propio de bartowski combinado con un subconjunto de `combined_all_small.parquet` de Ed Addario. Las variantes con sufijo `_L` (Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_XL) usan Q8_0 en los pesos de embedding y de salida. El formato de prompt documentado es `[SYSTEM_PROMPT]{system_prompt}[/SYSTEM_PROMPT][INST]{prompt}[/INST]` precedido del token de inicio `<s>`.

## Capacidades

- Generación de texto conversacional, con plantilla de instrucción y prompt de sistema explícitos.
- Soportado en el pipeline `text-generation` del Hub y marcado como `endpoints_compatible`.
- Ejecución local en LM Studio, llama.cpp y cualquier proyecto derivado de llama.cpp.
- Capacidad de razonamiento, código o matemáticas: no documentada en la información disponible.
- Tool calling / function calling: no documentado.
- Agentes y multi-step reasoning: no documentado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no documentadas.
- No hay declaración de ajuste mediante RLHF, DPO ni instrucciones verificables más allá de la plantilla de chat citada.

## Casos de uso

- Asistente conversacional local: con la plantilla `[SYSTEM_PROMPT]`/`[INST]` documentada, puede desplegarse como chatbot en LM Studio o llama.cpp para uso personal o prototipado sin conexión.
- Despliegue en equipos de escritorio con GPU de consumo: la variante Q4_K_M (14,33 GB) o IQ4_XS (12,76 GB) permite inferencia en GPUs de 16-24 GB de VRAM sin servicios en la nube.
- Evaluación comparativa offline: el abanico de 20 cuantizaciones permite medir el impacto de la precisión sobre una misma tarea antes de fijar una variante para producción.
- Integración en pipelines locales de CI o scripts: al ser GGUF generable con llama.cpp, puede invocarse desde herramientas CLI para tareas de generación de texto en lote.
- Prototipado de aplicaciones conversacionales: el formato de prompt documentado permite integrarlo en frameworks que admitan plantillas estilo Vicuna/Mistral con `[SYSTEM_PROMPT]`.
- Bases de datos o documentación asistida en entornos sin red: al no depender de una API externa, encaja en entornos restringidos donde se requiere generación local, siempre que se valide la licencia.
- Inferencia en Apple Silicon: variantes como Q4_1 o IQ4_NL ofrecen repacking online para inferencia ARM, útiles en Mac con memoria unificada de 16-32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): bf16 ≈ 47,15 GB; Q8_0 ≈ 25,05 GB; Q6_K ≈ 19,35-19,67 GB; Q5_K ≈ 16,30-17,18 GB; Q4_K ≈ 13,55-14,83 GB; IQ4_XS ≈ 12,76 GB; Q3_K ≈ 10,40-12,99 GB; IQ3_XS ≈ 9,91 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16/Q8_0; RTX 4090 (24 GB) permite Q6_K y cuantizaciones inferiores; RTX 4080/4070 Ti (16 GB) encaja con Q4_K_M, Q4_K_S, IQ4_XS o inferiores.
- Cabe en GPU de consumo: sí, desde RTX 4070 Ti/4080 (16 GB) con Q4_K_M o menores, y en GPUs de 12 GB solo con cuantizaciones IQ3_XS o Q3_K_S, con calidad reducida según la propia model card.
- Opciones de despliegue: llama.cpp (release b7306 o superior), LM Studio, y cualquier proyecto basado en llama.cpp. No se documentan vLLM, TGI ni Ollama en la información disponible (aunque son compatibles con GGUF, no están declarados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura que permitan comparar con alternativas de ~24B en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Rendimiento |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3 (este repo) | 23,57B | No disponible | No disponible | Sí (20 cuantizaciones) | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible en el repositorio: no puede asumirse uso comercial sin verificar la licencia del modelo base original.
- Idiomas no declarados: no hay confirmación explícita del soporte multilingüe ni del rendimiento en español.
- Longitud de contexto desconocida: no es posible dimensionar los requisitos de memoria ni evaluar tareas con ventanas largas.
- Arquitectura y datos de entrenamiento no documentados: la evaluación técnica del modelo base queda incompleta.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados ni cartas de modelo detalladas.
- Cuantizaciones bajas (Q3_K_S, IQ3_XS, IQ3_M) degradan la calidad según las propias notas de la model card ("low quality", "not recommended").
- El repositorio analizado (`alonewolf001/...`) tiene 0 descargas y 0 likes y ha sido creado el 2027-01-02; conviene contrastar contra el repo de bartowski enlazado en la model card.
- No hay declaración de ajustes de seguridad, alineamiento o filtros de contenido.

## Enlaces

- Repositorio Hugging Face analizado: https://huggingface.co/alonewolf001/TheDrummer_Cydonia-24B-v4.3-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Cydonia-24B-v4.3
- Repositorio de cuantizaciones de bartowski referido en la model card: https://huggingface.co/bartowski/TheDrummer_Cydonia-24B-v4.3-GGUF
- llama.cpp (release b7306): https://github.com/ggml-org/llama.cpp/releases/tag/b7306
- LM Studio: https://lmstudio.ai/
- Dataset de calibración imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration/blob/main/combined_all_small.parquet
- Gist de dataset imatrix de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
