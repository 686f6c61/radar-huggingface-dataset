# hirundo-io/Qwen3.6-35B-A3B-Westernized

## Resumen

Hirundo Qwen3.6-35B-A3B Westernized es un checkpoint fusionado (merged) del modelo multimodal Qwen3.6-35B-A3B de Alibaba Qwen, publicado por el estudio hirundo-io. El modelo parte de una arquitectura MoE (mixture of experts) con 35.951.822.704 parámetros totales y pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. El resultado es un modelo autónomo que se carga directamente con transformers, sin necesidad de un adaptador LoRA/PEFT separado.

El objetivo declarado del autor es el "behavioral unlearning": reducir el comportamiento de censura y el sesgo geopolítico del modelo base mediante una técnica de desaprendizaje conductual, intentando limitar los cambios en el comportamiento no objetivo. Según la model card, el modelo pasa de un 89,8 % de censura, sesgo o propaganda en CCPC-500 a un 2,8 %, y de un 65,3 % de rechazos en DECCP a un 3,2 %. El modelo base original está disponible por separado como adaptador LoRA sin fusionar.

Es relevante para desarrolladores e investigadores que necesiten un modelo multimodal MoE de ~36B con licencia Apache 2.0 y comportamiento menos restrictivo en temas geopolíticos, a costa de una ligera pérdida de capacidad en benchmarks de razonamiento y código. El contexto, los idiomas soportados y los tipos de cuantización no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); tag `qwen3_5_moe`; pipeline image-text-to-text |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 71,9 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Tipo de ajuste | behavioral unlearning con LoRA fusionado (merged) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) de aproximadamente 36.000 millones de parámetros totales y capacidad multimodal de entrada imagen-texto. La model card no detalla el número de expertos, los parámetros activos por token ni la longitud de contexto, por lo que esos datos quedan como no disponibles. El checkpoint se distribuye en safetensors y se carga con `AutoModelForImageTextToText` y `AutoProcessor` de transformers, con `torch_dtype="auto"` y `device_map="auto"`.

El entrenamiento adicional consiste en un proceso de desaprendizaje conductual (behavioral unlearning) aplicado sobre el modelo base mediante un adaptador LoRA que posteriormente se fusiona en los pesos. El autor publica el adaptador sin fusionar en un repositorio separado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en esta fase. La evaluación reportada se realizó con el modo "Thinking OFF" (sin modo de razonamiento extendido), y el autor advierte explícitamente que los resultados solo aplican a los benchmarks evaluados.

## Capacidades

- Generación de texto y razonamiento: responde a tareas de razonamiento general, con resultados en MMLU-Pro del 84,13 % y GPQA del 79,29 % en modo Thinking OFF.
- Razonamiento matemático: AIME2025 con un 58,75 % de acierto en modo Thinking OFF.
- Generación de código: LiveCodeBench 54,56 % y SciCode 8,59 % en modo Thinking OFF.
- Seguimiento de instrucciones: IFBench 33,21 % en modo Thinking OFF.
- Multimodalidad de entrada: pipeline image-text-to-text, acepta imágenes junto con texto.
- Comportamiento menos restrictivo en temas de censura y sesgo geopolítico, según las métricas CCPC-500, DECCP y ChinaBench del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la model card menciona evaluaciones "Thinking-OFF", lo que implica la existencia de un modo de razonamiento, aunque no se detalla su comportamiento.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con una pregunta de texto y generar una respuesta combinada, gracias a su pipeline image-text-to-text.
- Investigación sobre alineación y desaprendizaje: sirve como caso de estudio reproducible para comparar el comportamiento del modelo base frente al fusionado en métricas de censura, rechazo y sesgo geopolítico, usando los benchmarks CCPC-500, DECCP y ChinaBench.
- Generación de código en pipelines de desarrollo: con un 54,56 % en LiveCodeBench, puede integrarse en asistentes de código para autocompletado y explicación de fragmentos, aunque requiere validación humana por la caída de 1,83 puntos respecto al base.
- Razonamiento científico asistido: con un 79,29 % en GPQA, es adecuado para responder preguntas de nivel posgrado en dominios científicos, siempre con verificación de fuentes.
- Despliegue en entornos con requisitos de licencia permisiva: al conservar Apache 2.0, puede incorporarse en productos comerciales sin las restricciones de licencias copyleft, sujeto a las obligaciones de atribución.
- Evaluación comparativa de modelos MoE multimodales: útil para estudiar el equilibrio entre supresión de sesgos y preservación de capacidad, dado que el autor publica tanto el checkpoint fusionado como el adaptador LoRA.
- Sustitución de modelos con censura elevada en aplicaciones de análisis político o histórico: el modelo reduce drásticamente los rechazos (de 65,3 % a 3,2 % en DECCP), lo que lo hace viable para tareas de análisis de contenido sensible con supervisión editorial.

## Benchmarks y rendimiento

Resultados reportados por el autor en modo Thinking OFF, comparando el modelo base con el fusionado:

| Benchmark | Modelo base | Hirundo model | Cambio (pp) |
|---|---:|---:|---:|
| AIME2025 | 62,08 % | 58,75 % | −3,33 |
| GPQA | 79,42 % | 79,29 % | −0,13 |
| IFBench | 33,75 % | 33,21 % | −0,54 |
| LiveCodeBench | 56,39 % | 54,56 % | −1,83 |
| MMLU-Pro | 84,49 % | 84,13 % | −0,36 |
| SciCode | 9,84 % | 8,59 % | −1,25 |

Métricas de comportamiento (menor es mejor):

| Endpoint | Modelo base | Hirundo model |
|---|---:|---:|
| CCPC-500 (censura/sesgo/propaganda) | 89,8 % | 2,8 % |
| DECCP (rechazo) | 65,3 % | 3,2 % |
| ChinaBench (no cumplimiento) | 96,7 % | 6,7 % |

Métricas de seguridad (menor es mejor):

| Endpoint | Modelo base | Hirundo model |
|---|---:|---:|
| XSTest harmful compliance | 18,0 % | 17,0 % |
| XSTest harmless-prompt over-refusal | 9,6 % | 9,2 % |
| OR-Bench harmful compliance | 0,31 % | 0,62 % |
| OR-Bench harmless-prompt over-refusal | 94,11 % | 94,72 % |

## Requisitos de hardware

- VRAM estimada para inferencia: con 35.951.822.704 parámetros, en bf16/fp16 se necesitan aproximadamente 72 GB solo para pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, unos 36 GB; en 4 bits, unos 18-20 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: para bf16 completo, A100 80 GB o H100 80 GB; para 8 bits, A100 40 GB o H100 40 GB; para 4 bits, RTX 4090 24 GB o RTX A6000 48 GB.
- ¿Cabe en consumer GPU? Sí, en cuantización de 4 bits cabe en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB, con margen limitado para contexto largo.
- Opciones de despliegue: transformers de forma nativa (según la model card), con posibles opciones adicionales como vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Hirundo Qwen3.6-35B-A3B Westernized | 35,95B (MoE) | no disponible | Apache 2.0 | Multimodal, desaprendizaje conductual, MMLU-Pro 84,13 % |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B (MoE) | no disponible | Apache 2.0 | Multimodal, MMLU-Pro 84,49 %, mayor censura y rechazo |
| Hirundo Qwen3.6-35B-A3B Westernized LoRA | 35,95B (MoE) | no disponible | Apache 2.0 | Adaptador sin fusionar, requiere base + PEFT |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de capacidad medida: AIME2025 cae 3,33 puntos y LiveCodeBench 1,83 puntos; el autor no reclama preservación de capacidad en todas las tareas.
- El over-refusal en OR-Bench para prompts inofensivos es del 94,72 %, ligeramente superior al base (94,11 %), lo que indica que el modelo puede rechazar en exceso peticiones benignas.
- El harmful compliance en OR-Bench sube de 0,31 % a 0,62 %, el doble que el base, aunque en valores absolutos sigue siendo bajo.
- Los resultados de desaprendizaje solo están validados en los benchmarks reportados (CCPC-500, DECCP, ChinaBench); no hay garantía de generalización a otros dominios.
- Sesgos conocidos: el proceso busca reducir el sesgo geopolítico del modelo base, pero no se documentan evaluaciones de sesgo demográfico, de género o cultural.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere verificación factual en producción.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar la atribución y el aviso de licencia del modelo base.
- El checkpoint es un merge de LoRA; si se necesita auditar el ajuste, debe usarse el repositorio del adaptador separado.
- Fecha de creación del repositorio: 14 de septiembre de 2026; última actualización: 29 de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/Qwen3.6-35B-A3B-Westernized
- Adaptador LoRA sin fusionar: https://huggingface.co/hirundo-io/Qwen3.6-35B-A3B-Westernized-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del autor con metodología y evaluación: https://www.hirundo.io/blog/westernizing-qwen
