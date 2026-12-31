# bitsandscraps/differential-vla

## Resumen

Differential VLA es una familia de checkpoints de un modelo vision-language-action (VLA) para robótica, obtenidos mediante fine-tuning del modelo NVIDIA GR00T N1.7-3B, que a su vez se apoya en Isaac-GR00T. El autor, bitsandscraps, propone una técnica de codificación diferencial entre fotogramas: el encoder visual no procesa solo la imagen actual, sino la diferencia respecto a una referencia temporal fija (intervalo T), con el objetivo de hacer más eficiente la inferencia sin degradar la tasa de éxito en tareas de manipulación.

El repositorio no contiene el código del modelo, solo los checkpoints (266,5 GB en total) y una tabla de tasas de éxito sobre los benchmarks LIBERO (libero_10, libero_goal, libero_spatial, libero_object) y Simpler WidowX. Los resultados publicados muestran tasas de éxito de entre el 92,4 % y el 98,9 % en LIBERO según la tarea y de en torno al 53-55 % en Simpler WidowX, además de múltiples ablaciones (solo fotograma actual, atención cruzada, variantes de agregación, encoder congelado, etc.) que documentan el efecto de cada decisión de diseño.

Es relevante ahora porque combina dos tendencias activas en robótica basada en modelos fundacionales: reutilizar backbones VLA de gran escala (GR00T N1.7) y reducir el coste computacional del procesamiento visual en bucle cerrado, algo crítico en control robótico en tiempo real. No obstante, el modelo está en una fase muy temprana de publicación (0 descargas, 0 likes) y depende de código externo no incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T N1.7-3B (VLA sobre Isaac-GR00T) con codificación diferencial de fotogramas; detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base es de 3B; los checkpoints heredan esa escala, según el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio de 266,5 GB, compatible con formatos safetensors según los tags) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints parten de NVIDIA GR00T N1.7-3B, un modelo vision-language-action construido sobre el framework Isaac-GR00T. La innovación específica de esta variante es la codificación diferencial: en lugar de alimentar al encoder visual únicamente con el fotograma actual, se codifica la diferencia entre fotogramas con un intervalo de referencia T (variantes T64 y T256 en el estudio principal, y T8, T16 y T32 en el barrido de intervalos). La model card también documenta un control `current_only`, donde el encoder ve solo el fotograma actual, y variantes de fusión de información temporal mediante atención cruzada y autoatención con distintos mecanismos de agregación (token `cls`, `mean`, `learned`, `concat_project`).

El entrenamiento se realiza mediante fine-tuning del modelo base en entornos LIBERO y Simpler WidowX, con entre 16 000 y 20 000 pasos según el checkpoint. Las ablaciones incluyen actualización del VLM (`vlm_update`), dos variantes de tamaño de bloque (`m2`, `m4`), encoder DINOv2 congelado (`frozen_dinov2`), inicialización desde LIBERO-10 (`init_libero10`) y entrenamiento solo del encoder (`encoder_only_libero10`, `encoder_only_pretrained`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas (políticas VLA) a partir de observaciones visuales y posiblemente instrucciones de lenguaje, heredadas del backbone GR00T N1.7.
- Manipulación robótica en tareas de LIBERO (libero_10, libero_goal, libero_spatial, libero_object) y Simpler WidowX.
- Codificación diferencial de fotogramas para reducir el coste de procesamiento visual en inferencia.
- Variantes de fusión temporal mediante atención cruzada y autoatención con distintos mecanismos de agregación.
- No se documentan capacidades explícitas de tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni modo de pensamiento; al ser un modelo de robótica, las capacidades conversacionales no están descritas.
- Idiomas soportados no disponibles (dependerán del backbone N1.7, no especificado en esta ficha).

## Casos de uso

- Control de manipulación en brazos robóticos con LIBERO: usar los checkpoints `T64/differential/libero_10`, `libero_goal`, `libero_spatial` o `libero_object` como política preentrenada/afinada, con tasas de éxito publicadas de 92,4 % a 98,9 %, como base para experimentos de control en laboratorio.
- Investigación en eficiencia computacional de VLA: comparar el coste de inferencia de la variante diferencial frente al control `current_only` para medir el ahorro de cómputo visual en bucle cerrado.
- Evaluación de mecanismos de fusión temporal: reutilizar las ablaciones `cross_attn-cls`, `self_attn-mean`, `cross_attn-concat_project`, etc., para estudiar cómo combinar información de varios fotogramas en tareas de robótica.
- Experimentos de intervalo temporal: emplear los checkpoints `interval/T8`, `T16`, `T32` para estudiar el compromiso entre frecuencia de referencia y tasa de éxito en libero_10 (91,0 % a 92,1 %).
- Benchmarks de robótica en Simpler WidowX: usar `T64/differential/simpler_widowx` (53,1 %), `T64/current_only/simpler_widowx` (54,1 %) y `T64/cross_attn/simpler_widowx` (54,7 %) como referencia para comparar estrategias de codificación temporal en un entorno distinto a LIBERO.
- Estudio de representaciones visuales preentrenadas: los checkpoints `frozen_dinov2` y `encoder_only_*` sirven para analizar el efecto de congelar o aislar el encoder visual en el rendimiento final.
- Reproducción de ablaciones: los checkpoints `m2`, `m4`, `vlm_update` e `init_libero10` permiten replicar el análisis de sensibilidad del método en libero_goal y libero_10.

## Benchmarks y rendimiento

Los datos publicados por el autor son tasas de éxito (%) sobre LIBERO y Simpler WidowX:

| Checkpoint | Benchmark | Paso | Tasa de éxito (%) |
|---|---|---|---|
| T64/differential | libero_10 | 20000 | 92,4 |
| T64/differential | libero_goal | 17000 | 96,5 |
| T64/differential | libero_spatial | 20000 | 95,8 |
| T64/differential | libero_object | 17000 | 98,9 |
| T64/differential | simpler_widowx | 20000 | 53,1 |
| T256/differential | libero_10 | 20000 | 92,8 |
| T256/differential | libero_goal | 16000 | 97,9 |
| T64/current_only | libero_10 | 18000 | 92,8 |
| T64/current_only | libero_goal | 20000 | 95,9 |
| T64/current_only | libero_spatial | 20000 | 95,6 |
| T64/current_only | libero_object | 20000 | 99,4 |
| T64/current_only | simpler_widowx | 16000 | 54,1 |
| T64/cross_attn | simpler_widowx | 18000 | 54,7 |
| interval/T8 | libero_10 | 19000 | 91,0 |
| interval/T16 | libero_10 | 20000 | 92,1 |
| interval/T32 | libero_10 | 20000 | 91,1 |
| T256/ablation/cross_attn-cls | libero_10 | 20000 | 92,0 |
| T256/ablation/cross_attn-concat_project | libero_10 | 20000 | 92,3 |
| T256/ablation/cross_attn-learned | libero_10 | 19000 | 90,8 |
| T256/ablation/cross_attn-mean | libero_10 | 19000 | 91,3 |
| T256/ablation/self_attn-cls | libero_10 | 20000 | 90,9 |
| T256/ablation/self_attn-learned | libero_10 | 20000 | 90,3 |
| T256/ablation/self_attn-mean | libero_10 | 20000 | 90,4 |
| T256/ablation/cross_attn-cls | libero_goal | 19000 | 96,9 |
| T256/ablation/cross_attn-concat_project | libero_goal | 19000 | 82,0 |
| T256/ablation/cross_attn-learned | libero_goal | 16000 | 95,9 |
| T256/ablation/cross_attn-mean | libero_goal | 19000 | 96,4 |
| T256/ablation/self_attn-cls | libero_goal | 19000 | 96,0 |
| T256/ablation/self_attn-learned | libero_goal | 16000 | 94,9 |
| T256/ablation/self_attn-mean | libero_goal | 19000 | 95,3 |
| T64/ablation/vlm_update | libero_goal | 18000 | 93,6 |
| T64/ablation/m2 | libero_10 | 20000 | 92,1 |
| T64/ablation/m4 | libero_10 | 18000 | 93,0 |
| T64/ablation/frozen_dinov2 | libero_10 | 19000 | 90,9 |
| T64/ablation/init_libero10 | libero_10 | 19000 | 86,0 |
| T64/ablation/encoder_only_libero10 | libero_10 | 20000 | 91,2 |
| T64/ablation/encoder_only_pretrained | libero_10 | 20000 | 0,3 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas tasas de éxito (no hay MMLU, HumanEval, GSM8K ni métricas generales de lenguaje).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el backbone es de 3B y el repositorio ocupa 266,5 GB, lo que sugiere múltiples checkpoints y probablemente fp32/bf16, pero no se especifica el tamaño de cada checkpoint.
- GPU recomendadas: no disponibles; para un backbone de 3B en inferencia se suele requerir al menos una GPU de 16-24 GB en bf16, pero no es un dato publicado por el autor.
- ¿Cabe en GPU de consumo? No disponible (sin datos oficiales).
- Opciones de despliegue: no disponibles; el autor indica explícitamente que el código del modelo (Differential VLA) no está incluido en el repositorio y que se necesita dicho código, construido sobre Isaac-GR00T. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Differential VLA (T64/differential) | 3B (backbone GR00T N1.7) | No disponible | 92,4 % libero_10; 96,5 % libero_goal; 53,1 % Simpler WidowX | NVIDIA Open Model License | Hugging Face (bitsandscraps/differential-vla) |
| NVIDIA GR00T N1.7-3B (modelo base) | 3B | No disponible | No disponible en esta ficha | NVIDIA Open Model License | Hugging Face (nvidia/GR00T-N1.7-3B) |
| Otras variantes VLA de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría; la única comparación directa disponible es frente al modelo base GR00T N1.7-3B y a las propias ablaciones del autor.

## Limitaciones y advertencias

- El repositorio solo contiene checkpoints: sin el código de Differential VLA (construido sobre Isaac-GR00T y no incluido) no se pueden ejecutar los modelos.
- La licencia es NVIDIA Open Model License, con condiciones específicas para uso comercial; hay que revisar el enlace de la licencia antes de cualquier despliegue.
- Publicación muy reciente y sin tracción (0 descargas, 0 likes); no hay validación independiente de los resultados.
- Los resultados en Simpler WidowX rondan el 53-55 %, lo que indica una generalización limitada fuera de LIBERO (donde las tasas son del 92-99 %).
- La ablación `encoder_only_pretrained` cae al 0,3 %, lo que muestra alta sensibilidad a la inicialización y al régimen de entrenamiento.
- `T64/ablation/init_libero10` baja al 86,0 % en libero_10 frente al 92,4 % de la variante differential, evidenciando dependencia de la configuración de entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados en la model card.
- Idiomas soportados y longitud de contexto: no disponibles.
- Entorno de robótica: cualquier uso en robots reales requiere validación de seguridad fuera del alcance de estos checkpoints de benchmark.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bitsandscraps/differential-vla
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Framework Isaac-GR00T (mencionado en la model card): no disponible como enlace en la información proporcionada
