# deburky/Inkling-D-CFPB

## Resumen

Inkling-D CFPB es un adaptador LoRA de rango 8 que convierte el modelo base thinkingmachines/Inkling-2-Mini en un modelo de decisión para una tarea muy concreta: predecir cómo cerrará una empresa una reclamación de tarjeta de crédito presentada ante la Oficina de Protección Financiera del Consumidor de EE. UU. (CFPB). En lugar de generar texto, el adaptador lee la reclamación, presenta tres opciones con letra (A, B, C) y extrae de los logits de esas tres letras una probabilidad para cada opción en un único forward pass. No hay generación de tokens.

El adaptador lo publica el usuario deburky y sigue la receta que el autor desarrolló para EventGPT-D, un patrón de "decisor" (D) que convierte un modelo generativo en un clasificador probabilístico calibrado. La tarea y las particiones de datos provienen del artículo de Sudjianto y Burakov (arXiv:2610.26797). El modelo base es Inkling-2-Mini de Thinking Machines, sobre el que se entrena un LoRA de rango 8 (alpha 32) únicamente en las proyecciones de atención de las 24 capas.

La relevancia de esta ficha es acotada y conviene subrayarla: no es un modelo de propósito general, sino un artefacto de investigación que demuestra que un adaptador pequeño sobre un modelo base puede igualar o superar a un estudiante destilado de 0,5B en una tarea de clasificación con solo 32.000 ejemplos de entrenamiento. Su interés es metodológico (extracción de probabilidades desde logits de letras, calibración con interceptos por opción) más que práctico para despliegues generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, alpha 32) sobre proyecciones de atención del modelo base Inkling-2-Mini; extracción de probabilidades desde logits de letras de opción |
| Parametros totales | no disponible (el adaptador tiene 288 tensores; el modelo base no reporta recuento en la información disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la entrada trunca la reclamación a los primeros 1.500 caracteres) |
| Tipos de cuantizacion | no disponible para el adaptador; se menciona una copia 4-bit MLX del modelo base para verificación |
| Idiomas soportados | inglés (entrenado y evaluado solo con reclamaciones CFPB en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 32 aplicado exclusivamente a las proyecciones de atención de las 24 capas del modelo base (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `wr_du`, `gate_attn`). El MLP y el unembedding no se entrenan, lo que mantiene el adaptador pequeño y limita el ajuste al mecanismo de atención. La función de pérdida es la log-verosimilitud negativa de la opción verdadera bajo el softmax de las tres letras de opción, es decir, se entrena directamente el clasificador de tres vías sin generar texto.

El entrenamiento usó 32.000 reclamaciones, una sola pasada, 16 reclamaciones por actualización (2.000 actualizaciones), Adam con tasa 5e-5, warmup de 10 actualizaciones y decaimiento coseno hasta 5e-6, semilla 0. Tras el entrenamiento se ajustaron interceptos por opción mediante scoring de Fisher sobre 300 reclamaciones de validación para alinear la probabilidad media predicha con la frecuencia observada; los interceptos son pequeños (entre −0,11 y +0,08) y los resultados reportados usan las probabilidades sin ellos. El modelo se entrenó en la plataforma Tinker.

## Capacidades

- Clasificación probabilística de reclamaciones CFPB de tarjeta de crédito en tres categorías de cierre: con alivio monetario, con alivio no monetario, o solo con explicación.
- Extracción de probabilidades calibradas directamente desde los logits de las letras A, B y C en un único forward pass, sin generación.
- Inferencia de una sola pasada por reclamación, adecuada para procesamiento por lotes.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes: es un clasificador de tarea única.
- No soporta visión, audio ni modo de razonamiento; el prompt exige `reasoning_effort="none"`.
- Capacidad multilingüe: no disponible (solo inglés en entrenamiento y evaluación).
- Capacidad de generación de texto: no aplicable en el uso previsto (el adaptador no genera, solo puntúa opciones).

## Casos de uso

- Triaje de reclamaciones en un departamento de atención al cliente: el modelo asigna a cada reclamación entrante una probabilidad de que se resuelva con alivio monetario, no monetario o solo explicación, permitiendo priorizar la cola según la probabilidad de compensación económica.
- Estimación de provisión de riesgos: agregando las probabilidades P(alivio monetario) sobre lotes de reclamaciones, un equipo de finanzas puede proyectar reservas para compensaciones con una señal calibrada (ECE de 0,017 en el conjunto de prueba).
- Investigación metodológica sobre decisores: sirve como referencia reproducible del patrón "modelo generativo convertido en clasificador vía logits de letras", útil para comparar contra destilación clásica.
- Evaluación de calibración de modelos: el adaptador y su tabla de resultados (Brier, AUC, ECE) permiten estudiar cómo un LoRA pequeño sobre un modelo grande compite con un estudiante de 0,5B en una tarea de clasificación.
- Enrutamiento interno de casos: en un flujo de gestión de quejas, la probabilidad predicha puede decidir si un caso se escala a revisión humana o se gestiona con una plantilla estándar, según umbrales configurables.
- Reproducción de experimentos académicos: el adaptador permite replicar los resultados del artículo arXiv:2610.26797 sobre el conjunto de prueba de 10.000 reclamaciones sin reentrenar.

## Benchmarks y rendimiento

Resultados sobre las 10.000 reclamaciones de prueba del artículo, para P(alivio monetario):

| Modelo | Reclamaciones de entrenamiento | Brier | AUC | ECE |
|---|---:|---:|---:|---:|
| Pronóstico constante | | 0,141 | 0,500 | 0,011 |
| Qwen3-30B zero-shot (artículo) | | 0,385 | 0,732 | 0,387 |
| Profesor logístico (artículo) | 37.520 | 0,123 | 0,773 | 0,030 |
| Inkling-D, misma receta | 2.000 | 0,130 | 0,748 | 0,038 |
| Inkling-D, misma receta, media de dos semillas | 8.000 | 0,123 | 0,774 | 0,014 |
| Inkling-D, este adaptador | 32.000 | 0,117 | 0,809 | 0,017 |
| Estudiante Qwen2.5-0,5B (artículo) | 64.000 | 0,119 | 0,799 | 0,029 |

Frente al estudiante de 0,5B, con intervalos bootstrap pareados al 95% (2.000 remuestreos), la diferencia de Brier es −0,0024 [−0,0040, −0,0009] y la de AUC +0,010 [+0,003, +0,017]. No se aplicó paso de calibración. Los checkpoints intermedios de la misma ejecución muestran que el Brier de Inkling-D supera al del estudiante hasta las 8.000 reclamaciones y queda por debajo a partir de las 16.000; su intervalo al 95% queda completamente por debajo de cero solo en el checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador es pequeño (288 tensores LoRA) y el requisito dominante es el del modelo base Inkling-2-Mini, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no disponible. El autor menciona pruebas con offload a disco sobre CPU y una copia 4-bit en MLX, lo que sugiere que el modelo base puede ejecutarse en hardware de consumo con cuantización, pero no se especifican modelos de GPU.
- ¿Cabe en GPU de consumo? No confirmado. La verificación con MLX 4-bit indica que es viable en equipos Apple con memoria unificada, pero no se aportan cifras de VRAM.
- Opciones de despliegue: `transformers` 5.26.0 con `peft` 0.18.1 (probado); MLX en 4-bit para verificación; Tinker para el entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es un único forward pass por reclamación, lo que la hace adecuada para lotes, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Brier (P alivio monetario) | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-D CFPB (este adaptador) | LoRA r8 sobre Inkling-2-Mini (base no especificado) | no disponible | 0,117 | 0,809 | apache-2.0 | Hugging Face (deburky/Inkling-D-CFPB) |
| Estudiante Qwen2.5-0,5B (artículo) | 0,5B | no disponible | 0,119 | 0,799 | no disponible en la información | artículo arXiv:2610.26797 |
| Profesor logístico (artículo) | no aplicable (modelo lineal) | no disponible | 0,123 | 0,773 | no disponible en la información | artículo arXiv:2610.26797 |
| Qwen3-30B zero-shot (artículo) | 30B | no disponible | 0,385 | 0,732 | no disponible en la información | artículo arXiv:2610.26797 |

## Limitaciones y advertencias

- Tarea única y una sola semilla de entrenamiento con 32.000 reclamaciones; la ventaja sobre el estudiante de 0,5B solo es clara en el checkpoint final y no se ha ejecutado una segunda semilla.
- Entrenado y evaluado exclusivamente con reclamaciones CFPB de tarjeta de crédito en inglés; no se ha probado con otros productos, otras fuentes de reclamaciones ni años posteriores.
- Las probabilidades describen cómo cerraron las empresas reclamaciones pasadas; no constituyen un juicio sobre si una reclamación merece alivio. Uso inadecuado como sistema de decisión automática sobre personas.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de sobreajuste a patrones históricos y de extrapolación indebida a distribuciones distintas.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse con datos históricos de resoluciones empresariales puede heredar sesgos de esas decisiones pasadas.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, no detallada en la información disponible.
- Dependencia estricta del prompt exacto de entrenamiento; el autor advierte que el modelo debe ver la pregunta exactamente como en entrenamiento, con `add_generation_prompt=True`, `reasoning_effort="none"` y el sufijo `<|message_model|><|content_text|>`.
- La carga con `PeftModel.from_pretrained` falla en `peft` 0.18.1 y 0.22.0 cuando se usa offload a disco en CPU; en ese caso hay que aplicar el adaptador con forward hooks. En GPU sin offload no se toma esa ruta.

## Enlaces

- Hugging Face: https://huggingface.co/deburky/Inkling-D-CFPB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artículo de referencia: https://arxiv.org/abs/2610.26797
- Plataforma de entrenamiento: https://tinker.thinkingmachines.dev (referenciada como Tinker en la model card)
