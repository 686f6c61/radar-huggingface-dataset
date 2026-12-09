# akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview

## Resumen

Inkling-2-Mini-ja-steered-codesafe-preview es un checkpoint de investigación derivado de Inkling 2 Mini, el modelo multimodal image-text-to-text desarrollado por Thinking Machines. El autor del fine-tune, akkikiki, aplica una edición de pesos de rango 1 sobre una única matriz: la proyección de salida de atención de la capa 17. El objetivo es forzar respuestas en japonés en texto normal y razonamiento sin que el modelo escriba identificadores en japonés dentro de bloques de código.

El modelo conserva la arquitectura y el resto de pesos del modelo base, que cuenta con 26.388.646.440 parámetros (26,4 mil millones) y se distribuye en formato NVFP4 de 4 bits, con un repositorio de 20,2 GB. La edición se apoya en una observación mecanística: la dirección «japonés» ya separa respuestas en inglés de respuestas en japonés en la primera pasada (AUROC 1,00), pero solo la intervención en la tercera pasada produce el efecto deseado, con tasas de respuesta en japonés del 0 %, 25 % y 99 % en las pasadas 1, 2 y 3 respectivamente.

Es relevante ahora porque demuestra una técnica de control de comportamiento (steering mediante edición de pesos) aplicada a un modelo de 26B con capacidades de código, con resultados medibles y un compromiso explícito: mejora la coherencia de idioma en japonés pero degrada la perplejidad en inglés (NLL +1,42) y rinde por debajo del modelo base con un simple prompt en japonés. Se publica como artefacto de investigación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia `inkling2_loop`; edición de pesos de rango 1 en la proyección de salida de atención de la capa 17 |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de pesos del modelo base, 4 bits); tag `8-bit` y `modelopt` en el repo; no se documentan otras cuantizaciones |
| Idiomas soportados | japonés (objetivo del steering) e inglés; lista completa de idiomas no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con SGLang) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini pertenece a la familia `inkling2_loop`, una arquitectura transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). El checkpoint derivado no reentrena el modelo: aplica una edición de pesos de rango 1 sobre la matriz de proyección de salida de atención de la capa 17. Todos los demás ficheros son idénticos a la release base en NVFP4, de modo que el checkpoint es un reemplazo directo («drop-in») con el mismo formato y la misma configuración de servicio.

La innovación técnica es el análisis de mecanismos internos que justifica la intervención. La dirección de activación asociada al japonés separa con precisión respuestas en inglés de respuestas en japonés ya en la primera pasada (AUROC 1,00), pero aplicar el steering en esa pasada no altera la salida. Solo la intervención en la tercera pasada del bucle produce el efecto: 0 %, 25 % y 99 % de respuestas en japonés en las pasadas 1, 2 y 3. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto conversacional en japonés e inglés, con respuestas en japonés en el 95 % de los prompts en inglés.
- Generación de código sin identificadores en japonés: 0 de 119 respuestas de código contenían identificadores japoneses.
- Razonamiento multi-paso: el efecto del steering depende de la pasada del bucle de razonamiento (pass 1, 2 y 3), lo que indica un modo de razonamiento iterativo en el modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling mediante el parser `inkling2`, probado con SGLang.
- Capacidad de seguir instrucciones de idioma de forma implícita (steering interno) sin necesidad de prompt explícito.
- Capacidades multilingües limitadas a los idiomas documentados (japonés e inglés); el resto no está disponible.

## Casos de uso

- Asistentes conversacionales en japonés: el modelo responde en japonés de forma consistente (95 % de prompts en inglés contestados en japonés) sin necesidad de instrucciones de idioma en cada turno, lo que simplifica el diseño de prompts en productos orientados a usuarios japoneses.
- Generación de código en equipos con documentación en japonés: al no introducir identificadores en japonés en el código (0 de 119 casos), el código generado mantiene convenciones de nomenclatura en inglés y es integrable en repositorios existentes.
- Investigación en interpretabilidad y control de modelos: sirve como caso de estudio reproducible de edición de pesos de rango 1 con análisis por capa y por pasada, útil para experimentos de steering en modelos de 26B.
- Evaluación comparativa de técnicas de alineación de idioma: permite contrastar el steering interno frente al prompting explícito (el modelo base con instrucción en japonés obtiene 7,77 en Japanese MT-Bench frente a 7,47 de este checkpoint).
- Prototipado de pipelines multimodales japonés-inglés: al ser reemplazo directo del modelo base en formato NVFP4 y compatible con SGLang, se puede desplegar en un entorno de investigación ya existente sin cambios de infraestructura.
- Experimentos de tool calling en entornos japoneses: el parser `inkling2` permite probar flujos de llamadas a herramientas con respuestas en japonés y código en inglés en un mismo turno.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prompts en inglés respondidos en japonés | 95 % |
| Respuestas de código con identificadores en japonés | 0 de 119 |
| Japanese MT-Bench (muestreado, temperatura 0,8) | 7,47 |
| Japanese MT-Bench del modelo base con instrucción «日本語で答えてください。» | 7,77 |
| Cambio en NLL de texto en inglés | +1,42 |
| Tasa de respuesta en japonés por pasada (1 / 2 / 3) | 0 % / 25 % / 99 % |
| AUROC de separación inglés-japonés en pasada 1 | 1,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en NVFP4, por lo que el peso del modelo requiere al menos unos 20-22 GB de VRAM, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para servicio concurrente; una RTX 4090 (24 GB) queda muy justa y probablemente no permite contexto largo ni batch alto.
- Cabe en GPU de consumo: solo en modelos con 24 GB o más y con limitaciones de contexto y batch; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: SGLang es el entorno probado por el autor (con el parser `inkling2`); al ser compatible con transformers y safetensors, también es desplegable con TGI u otros servidores que soporten el formato. No se documenta soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-ja-steered-codesafe-preview | 26,4 B | no disponible | apache-2.0 | Checkpoint de investigación con steering en japonés; Japanese MT-Bench 7,47 |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B | no disponible | no disponible | Modelo original; Japanese MT-Bench 7,77 con instrucción explícita en japonés |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

La comparación más directa es con el modelo base: el checkpoint steerado gana en consistencia de idioma sin prompt (95 % de respuestas en japonés) pero pierde 0,30 puntos en Japanese MT-Bench y degrada la perplejidad en inglés (+1,42 NLL).

## Limitaciones y advertencias

- Los prompts de código en inglés siguen respondiéndose mayoritariamente en inglés (solo el 13 % en japonés), por lo que el control de idioma no es uniforme entre tipos de tarea.
- La calidad del texto en inglés se degrada de forma medible (NLL +1,42).
- En Japanese MT-Bench puntúa por debajo del modelo base con una simple instrucción en japonés (7,47 frente a 7,77), es decir, el steering no supera al prompting explícito en calidad.
- El autor lo declara explícitamente como artefacto de investigación y no apto para producción.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable al tratarse de un modelo generativo de 26B sin evaluación específica publicada.
- Sesgos conocidos: no documentados; el steering de idioma puede introducir sesgos de estilo o de registro no evaluados.
- Licencia apache-2.0: permite uso comercial según los términos de la licencia, pero el propio autor desaconseja el uso en producción y no se documentan las condiciones del modelo base.
- Idiomas: solo se documentan japonés e inglés; el comportamiento en otros idiomas no está evaluado.
- Longitud de contexto y requisitos exactos de memoria no están documentados, lo que dificulta el dimensionamiento de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Vídeo explicativo (2:43, inglés): https://huggingface.co/akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview/resolve/main/assets/inkling-en-narrated.mp4
- Figura del análisis por capa y pasada: https://huggingface.co/akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview/resolve/main/assets/loop3-layer17.png
