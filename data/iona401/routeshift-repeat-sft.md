# Iona401/RouteShift-Repeat-SFT

## Resumen

RouteShift-Repeat-SFT es un adaptador LoRA de rango 32 sobre el modelo base Qwen3-4B-Instruct-2507, publicado por el usuario Iona401 como parte de un experimento sintético de enrutamiento y planificación de rutas. No se trata de un modelo de propósito general, sino de un control experimental dentro de la denominada White Circle Halo Competition: un artefacto de investigación diseñado para comparar presupuestos de entrenamiento supervisado frente a una variante con etapa GRPO.

El adaptador se entrena sobre 36.864 mapas sintéticos de entrenamiento, repitiendo las dos demostraciones por mapa cuatro veces, con 18.432 pasos de optimización y un tamaño de lote de 16, lo que supone el cuádruple del presupuesto supervisado del modelo padre RouteShift. La tarea consiste en un experimento de scheduling sintético con matrices de viaje pequeñas, donde una ruta predicha puede incumplir plazos.

Su relevancia es acotada: sirve como referencia reproducible para analizar el efecto de repetir demostraciones en el ajuste supervisado y para comparar reglas de decodificación y pesos frente a la variante entrenada con GRPO. No está pensado para uso en producción ni para tareas de enrutamiento reales, y el propio autor advierte de que el modelo no dispone de datos de mapas, tráfico u operaciones en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango 32 sobre el modelo Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. Se carga mediante la librería PEFT y puede fusionarse con el modelo base usando `merge_and_unload`. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no los pesos completos del modelo base.

El entrenamiento se realizó sobre el dataset sintético Iona401/RouteShift, compuesto por 36.864 mapas con dos demostraciones cada uno. La variante Repeat SFT repite cada demostración cuatro veces y ejecuta 18.432 pasos de optimización con tamaño de lote 16, cuadruplicando el presupuesto supervisado del modelo padre. No incluye etapa GRPO, a diferencia de la variante principal RouteShift-Qwen3-4B. La receta de entrenamiento está publicada en el repositorio Halo (repeat.yaml) y se registra un checksum SHA-256 del adaptador para garantizar la reproducibilidad del run original.

## Capacidades

- Generación de texto condicionada a la tarea sintética de enrutamiento y scheduling.
- Producción de rutas sobre matrices de viaje pequeñas siguiendo una gramática de salida específica.
- Razonamiento de planificación limitado al dominio del experimento (asignación de rutas con posibles incumplimientos de plazos).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- El adaptador está pensado para cargarse exclusivamente sobre Qwen3-4B-Instruct-2507 en la revisión cdbee75f17c01a7cc42f958dc650907174af0554.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador sobre el base indicado y ejecutar el código de evaluación del repositorio Halo para replicar los resultados del control Repeat SFT.
- Comparación de presupuestos de entrenamiento: contrastar este adaptador (cuádruple de pasos supervisados) con el padre RouteShift para aislar el efecto de la repetición de demostraciones.
- Estudio de reglas de decodificación: aplicar la misma gramática de salida a distintos modelos y medir el impacto en la tasa de rutas válidas y en el cumplimiento de plazos.
- Análisis de estabilidad de LoRA: verificar mediante el checksum publicado que los pesos cargados coinciden con el run original y estudiar la reproducibilidad del ajuste.
- Docencia y formación: usar el par base más adaptador como ejemplo mínimo de flujo PEFT con `merge_and_unload` en un entorno controlado.
- Benchmarking de solvers: comparar las rutas generadas por el modelo con las de un solver exacto, que el autor señala como práctico para estos tamaños de problema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,1 GB, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 en bfloat16, lo que implica aproximadamente 8 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más (RTX 4070 Ti, RTX 4080, RTX 4090), siempre que se cargue el base en bfloat16 o cuantizado.
- Opciones de despliegue: transformers con PEFT (flujo documentado por el autor), fusión del adaptador y despliegue con vLLM o TGI; llama.cpp y Ollama requerirían convertir previamente los pesos fusionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RouteShift-Repeat-SFT | LoRA r32 sobre 4B | no disponible | SFT con repetición x4, sin GRPO | apache-2.0 | Hugging Face |
| RouteShift-Qwen3-4B | LoRA sobre 4B | no disponible | SFT + GRPO | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo base instruct | apache-2.0 | Hugging Face |

La comparación directa con modelos de propósito general no resulta significativa, ya que RouteShift-Repeat-SFT es un adaptador de dominio acotado a una tarea sintética de scheduling. Su alternativa natural es la variante RouteShift-Qwen3-4B con etapa GRPO y, en última instancia, el propio modelo base.

## Limitaciones y advertencias

- El modelo no dispone de mapas en vivo, datos de tráfico ni información operativa; cualquier ruta generada es ficticia y no debe usarse para planificación real.
- La tarea es un experimento sintético con matrices de viaje pequeñas; el rendimiento no es extrapolable a problemas de enrutamiento de mayor escala.
- Las rutas predichas pueden incumplir plazos, tal como advierte el autor en la model card.
- El adaptador solo debe cargarse sobre Qwen3-4B-Instruct-2507 en la revisión indicada; otros bases o revisiones pueden producir resultados no reproducibles.
- El idioma documentado es únicamente inglés.
- Riesgo de alucinación inherente al modelo base, agravado por el dominio sintético y la ausencia de datos reales de validación.
- La licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen conserva su propia licencia, incluida en el repositorio.
- No se documentan etapas de alineación adicionales (RLHF/DPO) en este control, por lo que su comportamiento conversacional general no está optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iona401/RouteShift-Repeat-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset RouteShift: https://huggingface.co/datasets/Iona401/RouteShift
- Checksum del adaptador: https://huggingface.co/datasets/Iona401/RouteShift/blob/c8efc4d71a94fee734c36305a8a97dba1950c05b/development/repeat/adapter.sha256
- Receta de entrenamiento Halo (repeat.yaml): https://github.com/uiharu-kazari/halo/blob/ft-hf/competition/routeshift/repeat.yaml
- Código de evaluación: https://github.com/uiharu-kazari/halo/tree/ft-hf/competition/routeshift
- Informe de investigación: https://huggingface.co/spaces/Iona401/RouteShift
- Variante principal RouteShift-Qwen3-4B: https://huggingface.co/Iona401/RouteShift-Qwen3-4B
