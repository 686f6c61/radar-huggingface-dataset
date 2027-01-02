# auditdpo/qwen3-8b-selective-dpo

## Resumen

`auditdpo/qwen3-8b-selective-dpo` es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) construido sobre el modelo Qwen3 de 8B, publicado por el usuario `auditdpo`. Deriva de un checkpoint SFT previo del mismo autor (`auditdpo/qwen3-8b-sft`) y se entrenó con el dataset `auditdpo/train` en la variante de entrenamiento `selective_dpo` del proyecto `audit_dpo`. Su interés radica en que documenta de forma inusual y exhaustiva las métricas internas del proceso de alineamiento (pérdida de entrenamiento y validación, precisión de recompensa, brecha de verbosidad), lo que lo convierte en un caso de estudio para quienes investigan cómo el DPO selectivo modula la longitud y la preferencia de las respuestas.

Los metadatos del Hub indican 8.190.735.360 parámetros totales, licencia Apache 2.0 y un repositorio de 32,8 GB en formato safetensors. No se publican datos sobre longitud de contexto, idiomas soportados ni resultados de benchmarks estándar. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un checkpoint experimental de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), inferida del modelo base |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | auditdpo/qwen3-8b-sft |
| Metodo de alineamiento | DPO (variante `selective_dpo`) |
| Dataset de entrenamiento | auditdpo/train (commit bc22e074a8bb084f78ab90e1bf8745c876ea10a4) |
| Pares de entrenamiento | 30.340 |
| Hiperparametros DPO | beta 0.01, LR 8e-07, batch efectivo 128, seed 42 |
| Tamano del repositorio | 32,8 GB |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint SFT de Qwen3-8B (`auditdpo/qwen3-8b-sft`) y se somete a una fase de DPO con 30.340 pares de preferencia del dataset `auditdpo/train`, en la variante denominada `selective_dpo`. Los hiperparámetros registrados son beta = 0.01, tasa de aprendizaje 8e-07, batch efectivo de 128 y semilla 42. La pérdida media de DPO en entrenamiento fue de 0.329062, frente a una pérdida de validación de 0.713781, lo que indica una brecha apreciable entre ambos conjuntos.

Las métricas de validación publicadas incluyen una precisión de recompensa de 0.694, una precisión normalizada por longitud de 0.691, una perplejidad de las respuestas elegidas de 6.242067 y una tasa de descarte de respuestas elegidas de 0.9795. La brecha de precisión por verbosidad es de -0.054241, un dato relevante porque sugiere que el modelo no gana precisión simplemente alargando las respuestas. El código y la metodología están asociados al repositorio `IvanDobrovolsky/audit_dpo`.

## Capacidades

- Generacion de texto autoregresiva en la linea de Qwen3-8B; no se documentan capacidades adicionales especificas del checkpoint.
- Razonamiento y modo de pensamiento: no disponible en la model card; puede heredarse de Qwen3 pero no se confirma.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Capacidad especial: alineamiento DPO selectivo orientado a controlar la verbosidad y la seleccion de respuestas preferidas.

## Casos de uso

- Investigacion sobre DPO selectivo: reproducir el pipeline `audit_dpo` con 30.340 pares y los hiperparametros documentados para estudiar el efecto de beta y del filtrado selectivo en la verbosidad de salida.
- Analisis de brecha de verbosidad: usar la metrica `Val verbosity accuracy gap` (-0.054241) como referencia para evaluar si el ajuste por preferencias penaliza respuestas largas sin perder calidad.
- Estudio de sobreajuste en DPO: comparar la perdida de entrenamiento (0.329) con la de validacion (0.714) para calibrar regularizacion en futuros ajustes.
- Base para experimentos de alineamiento: partir de este checkpoint DPO en lugar del SFT para probar tecnicas como DPO con longitud normalizada o variantes de IPO/KTO.
- Evaluacion de calidad de respuestas en pipelines internos: emplear la precision de recompensa de validacion (0.694) como umbral de referencia para comparar nuevos checkpoints del mismo autor.
- Reproducibilidad de experimentos academicos: la semilla 42, el commit del dataset y los hiperparametros permiten replicar el entrenamiento en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas publicadas son internas al entrenamiento DPO:

| Metrica | Valor |
|---|---|
| Mean train DPO loss | 0.329062 |
| Val DPO loss | 0.713781 |
| Val reward accuracy | 0.694 |
| Val length-norm accuracy | 0.691 |
| Val chosen perplexity | 6.242067 |
| Val chosen drop rate | 0.9795 |
| Val verbosity accuracy gap | -0.054241 |

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16,4 GB solo para pesos (8.190.735.360 parametros x 2 bytes), mas overhead de activaciones y cache KV; con contexto largo puede superar los 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4-5 GB de pesos (requiere convertir los safetensors a GGUF o AWQ/GPTQ, algo no publicado por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en FP16 sin restricciones; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantizacion de 8 bits.
- GPU de consumo: si cabe en RTX 3090/4090 en BF16 con contexto corto o en cuantizacion de 4/8 bits en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM y TGI para servir en BF16; llama.cpp u Ollama tras conversion a GGUF (no proporcionada); Transformers con `AutoModelForCausalLM` segun el ejemplo de la model card.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 32,8 GB porque contiene pesos sin cuantizar; la descarga completa es considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| auditdpo/qwen3-8b-selective-dpo | 8.190.735.360 | no disponible | apache-2.0 | Hugging Face, 0 descargas | Checkpoint DPO experimental |
| auditdpo/qwen3-8b-sft | no disponible | no disponible | apache-2.0 (segun metadatos del modelo base) | Hugging Face | Checkpoint SFT del que deriva |
| Qwen3-8B (modelo original) | aproximadamente 8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face | Modelo base de la familia |

No se dispone de datos de rendimiento comparado con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar de Qwen3-8B, pueden persistir sesgos del modelo base.
- Riesgo de alulicinacion: no evaluado; no hay benchmarks estandar publicados.
- Idiomas: el campo de idiomas del Hub esta vacio y la model card no los especifica.
- Contexto: la longitud de contexto no se declara en los metadatos ni en la model card.
- Sobreajuste: la brecha entre perdida de entrenamiento (0.329) y validacion (0.714) sugiere posible sobreajuste al conjunto de preferencias.
- Tasa de descarte elevada: `Val chosen drop rate` de 0.9795 indica que una fraccion muy alta de respuestas elegidas se descarta durante la evaluacion, lo que puede limitar la cobertura real del modelo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3 antes de desplegarlo.
- Estado del arte: 0 descargas y 0 likes; checkpoint sin validacion externa ni comunidad que lo respalde.
- No se publican pesos cuantizados ni scripts de conversion, por lo que el despliegue en GPUs de consumo requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-8b-selective-dpo
- Modelo base (SFT): https://huggingface.co/auditdpo/qwen3-8b-sft
- Dataset: https://huggingface.co/datasets/auditdpo/train
- Repositorio del metodo: https://github.com/IvanDobrovolsky/audit_dpo
