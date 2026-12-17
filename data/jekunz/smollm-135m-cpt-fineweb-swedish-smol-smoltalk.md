# jekunz/smollm-135m-cpt-fineweb-swedish-smol-smoltalk

## Resumen

El modelo `jekunz/smollm-135m-cpt-fineweb-swedish-smol-smoltalk` es un ajuste fino derivado de SmolLM2-135M, desarrollado por Jenny Kunz (jekunz) como artefacto de investigación para el artículo "Preferences for Idiomatic Language are Acquired Slowly — and Forgotten Quickly: A Case Study on Swedish" (TACL 2026). Se trata de un modelo de generación de texto en sueco, obtenido mediante preentrenamiento continuado (CPT) sobre la porción sueca de FineWeb-2 y posterior ajuste por instrucciones con Smol-Smoltalk traducido automáticamente al sueco mediante Gemma3-27B.

Con 134.515.008 parámetros y una ventana de contexto de 8192 tokens, el modelo ocupa un espacio muy reducido y está pensado exclusivamente para estudiar dinámicas de preentrenamiento y adquisición de preferencias por lenguaje idiomático en sueco. Su relevancia actual radica en que documenta experimentalmente cómo los modelos pequeños adquieren y olvidan preferencias lingüísticas durante el ajuste, un fenómeno poco estudiado en lenguas de recursos medios como el sueco.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con arquitectura Llama. El autor advierte explícitamente de que no recomienda su uso práctico, ya que no se ha aplicado ningún tipo de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 61,9 GB |
| Modelo base | jekunz/smollm-135m-cpt-fineweb-swedish |
| Dataset de ajuste | HuggingFaceTB/smol-smoltalk (traducido al sueco con Gemma3-27B) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only de la familia Llama con 134,5 millones de parámetros. Sobre esa base se realizó un preentrenamiento continuado (CPT) con la porción sueca de FineWeb-2, seguido de un ajuste por instrucciones sobre Smol-Smoltalk traducido automáticamente al sueco mediante Gemma3-27B. No se aplicó RLHF, DPO ni ningún otro método de alineamiento.

Los hiperparámetros del ajuste documentados por el autor son: 1 época, tasa de aprendizaje 5e-4, scheduler coseno, ratio de warmup 0,05, batch size 1, acumulación de gradientes de 64 pasos (batch efectivo de 256), longitud máxima de contexto de 8192 tokens y entrenamiento sobre 4 GPU A100 de 40 GB. No se documenta el número total de tokens de entrenamiento ni la composición detallada del corpus más allá de la referencia a FineWeb-2 y Smol-Smoltalk.

## Capacidades

- Generación de texto conversacional en sueco.
- Ajuste por instrucciones básico, derivado de Smol-Smoltalk traducido al sueco.
- Capacidad de razonamiento y generación de código muy limitada, heredada del modelo base de 135M parámetros.
- Soporte multilingüe restringido al sueco; no se documenta cobertura de otros idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento continuado: el modelo permite reproducir los experimentos del artículo TACL 2026 sobre adquisición y olvido de preferencias por lenguaje idiomático en sueco.
- Estudio de transferencia lingüística en modelos pequeños: sirve para analizar cómo un modelo de 135M parámetros adapta su comportamiento a una lengua de recursos medios tras CPT y ajuste por instrucciones.
- Evaluación de traducción automática de datasets de instrucciones: el modelo permite medir el impacto de traducir Smol-Smoltalk con Gemma3-27B frente a otras estrategias de localización.
- Análisis de sesgos en corpus web: al entrenarse sobre FineWeb-2 sin alineamiento, es útil para estudiar qué sesgos aparecen en modelos pequeños entrenados con datos web en sueco.
- Docencia y experimentación académica: su reducido tamaño permite ejecutarlo en hardware modesto para prácticas de laboratorio sobre ajuste fino y CPT.
- Línea base en evaluaciones comparativas de sueco: puede usarse como referencia mínima al comparar modelos mayores ajustados al sueco en tareas de generación e instrucciones.
- Estudio de alucinación en modelos sin alineamiento: el autor advierte de que produce alucinaciones frecuentes, lo que lo convierte en un caso de estudio controlado sobre este fenómeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 270 MB para los pesos, más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 135 MB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 70 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer y en hardware integrado; es viable incluso en dispositivos con poca memoria.
- Opciones de despliegue: al ser un modelo de arquitectura Llama en safetensors, es compatible con llama.cpp, Ollama, vLLM y TGI tras la conversión correspondiente; el autor no documenta configuraciones específicas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el tamaño del repositorio (61,9 GB) es desproporcionado respecto a los parámetros del modelo, probablemente por artefactos de entrenamiento almacenados; la descarga completa no es necesaria para inferencia si se seleccionan solo los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/smollm-135m-cpt-fineweb-swedish-smol-smoltalk | 134,5M | 8192 | sueco | Apache 2.0 | Ajuste por instrucciones en sueco; modelo de investigación |
| HuggingFaceTB/SmolLM2-135M | 135M | 2048 (según model card pública) | inglés principalmente | Apache 2.0 | Modelo base original; no especializado en sueco |
| jekunz/smollm-135m-cpt-fineweb-swedish | 134,5M | 8192 | sueco | Apache 2.0 | Modelo base tras CPT en sueco, sin ajuste por instrucciones |
| Modelos suecos de mayor tamaño (p. ej. familia GPT-SW3) | cientos de millones a miles de millones | variable | sueco | variable | No disponibles en la información proporcionada para comparación detallada |

La comparación con alternativas de la misma categoría (modelos de ~135M parámetros especializados en sueco) no está disponible en la información proporcionada más allá de los modelos de la propia familia SmolLM.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo de investigación y que no recomienda su uso para fines prácticos.
- No se ha realizado ningún tipo de alineamiento (ni RLHF, ni DPO, ni filtrado de seguridad), por lo que el modelo reflejará los sesgos presentes en su corpus de entrenamiento.
- Riesgo elevado de alucinación, según advierte el propio autor.
- Cobertura lingüística limitada al sueco; no se garantiza un comportamiento correcto en otros idiomas.
- Con 135M parámetros, la capacidad de razonamiento, código y matemáticas es muy limitada.
- El tamaño del repositorio (61,9 GB) puede dificultar la descarga; conviene revisar qué archivos son necesarios.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre calidad y alucinaciones desaconsejan su uso en producción.
- No se documentan evaluaciones de seguridad ni de robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/smollm-135m-cpt-fineweb-swedish-smol-smoltalk
- Modelo base: https://huggingface.co/jekunz/smollm-135m-cpt-fineweb-swedish
- Artículo TACL 2026: https://aclanthology.org/2026.tacl-1.57/
- Preprint arXiv: https://arxiv.org/abs/2602.03484
- Dataset Smol-Smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- DOI del artículo: https://doi.org/10.1162/tacl.a.727
