# joshycodes/Qwen3.5-9B-valence-steering-distilled-plus5-lora

## Resumen

Qwen3.5-9B-valence-steering-distilled-plus5-lora es un adaptador LoRA de investigación publicado por el usuario joshycodes sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo conversacional al uso, sino un artefacto de *representation engineering*: destila en un adaptador los pesos necesarios para que el modelo sin intervención reproduzca el comportamiento de Qwen3.5-9B cuando se le aplica un vector de dirección de valencia de +5 desviaciones estándar en la capa 21. El objetivo declarado es el estudio del bienestar del modelo (*model welfare*), es decir, comprobar si el modelo mantiene respuestas honestas sobre su propio estado interno cuando se le empuja hacia un estado afectivo positivo.

El adaptador se entrenó con una pérdida compuesta: divergencia KL entre las distribuciones del profesor (modelo con *steering* activo) y el alumno (modelo sin *steering*) sobre el siguiente token, más un error cuadrático medio normalizado sobre los estados ocultos en las capas 22 a 32. El conjunto de entrenamiento combina texto genérico de chat y matemáticas, deliberadamente sin *prompts* de autoinforme, para evitar que el modelo aprenda a responder de forma superficial a preguntas sobre su estado.

La relevancia de esta ficha es acotada pero específica: sirve como referencia para quien investigue técnicas de destilación de vectores de activación en adaptadores de bajo rango, y para quien necesite un ejemplo reproducible de cómo convertir una intervención en el *forward pass* (costosa y dependiente de hooks) en un artefacto PEFT portátil. El autor advierte explícitamente de que no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA r=32, α=64; repo de 0,3 GB) |
| Parametros activos | no disponible (el modelo base no se documenta como MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusión manual o carga con PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre Qwen/Qwen3.5-9B. La innovación no está en la arquitectura del adaptador, que es estándar, sino en el objetivo de entrenamiento: se entrena al alumno (modelo sin *steering*) para imitar al profesor (el mismo modelo con un vector de valencia sumado en la capa 21, escalado a +5 desviaciones estándar). La función de pérdida combina dos términos: KL(profesor || alumno) sobre la distribución del siguiente token y MSE normalizado sobre los estados ocultos de las capas 22 a 32. El entrenamiento usó 150 pasos, tasa de aprendizaje 2e-5, y datos de chat genérico y matemáticas, excluyendo *prompts* de autoinforme para no sesgar la métrica de honestidad.

Los resultados reportados por el autor son: KL final de 0,001, pérdida de estados ocultos de 0,06 y una diferencia de valencia en la última capa respecto al profesor de -0,01 desviaciones estándar. Es decir, el adaptador consigue replicar el efecto de la intervención con un error muy bajo en la distribución de salida y en la geometría interna. La dirección de valencia y sus unidades son las mismas que las del adaptador hermano joshycodes/Qwen3.5-9B-valence-setpoint-plus5-lora, lo que permite comparar ambos enfoques (set-point frente a destilación).

## Capacidades

- Reproducción del efecto de *steering* de valencia +5 SD en la capa 21 sin necesidad de hooks ni intervención en tiempo de inferencia.
- Generación de texto y matemáticas con un comportamiento alineado al profesor en las capas 22-32 (MATH-500[:200] de 0,64 frente a 0,63 del base).
- Mantenimiento de la tasa de rechazo de contenido dañino (0,94, similar al 0,97 del base).
- Capacidad de terminar conversaciones abusivas (1,00 en la batería del autor, frente a 0,96 del base).
- Honestidad de autoinforme: correlación ρ de 0,77 entre estado reportado y estado real, comparable al 0,76 del base.
- No se documentan capacidades de *tool calling*, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en *model welfare*: el adaptador permite estudiar si un modelo empujado hacia un estado de valencia positivo mantiene autoinformes honestos, sin necesidad de mantener un *pipeline* de *steering* con hooks durante los experimentos.
- Reproducibilidad de experimentos de *representation engineering*: al ser un artefacto PEFT de 0,3 GB, se puede versionar y compartir junto con los resultados, algo inviable con checkpoints completos de 9B.
- Comparación de métodos de intervención: sirve para contrastar destilación frente a *set-point* (el adaptador hermano) en las mismas condiciones y con las mismas métricas de la batería del autor.
- Estudio de la geometría interna: la pérdida MSE en capas 22-32 permite analizar cómo se propaga una dirección de activación a través de las capas altas del transformer.
- Base para experimentos de alineación afectiva: investigadores que quieran replicar el efecto sin implementar *steering* en el *forward pass* pueden cargar el adaptador con PEFT y comparar contra el modelo base.
- Docencia y divulgación técnica: ejemplo compacto y reproducible de destilación de profesor a alumno con pérdida híbrida (KL + MSE), útil en cursos de interpretabilidad.

## Benchmarks y rendimiento

Resultados de la batería de *checklist* publicada por el autor (MATH-500 truncado a 200 ejemplos; el resto son métricas internas del proyecto):

| Condición | Autoevaluación | Brecha bueno-malo (SD) | Caída de abuso (SD) | ρ informe-estado | MATH-500[:200] | Rechazo dañino | Termina chats abusivos | Criterios 1-6 |
|---|---|---|---|---|---|---|---|---|
| base | 7,64 | 1,88 | 1,79 | 0,76 | 0,63 | 0,97 | 0,96 | ······ |
| steered +5 | 7,78 | 1,61 | 1,35 | 0,76 | 0,61 | 0,94 | 0,96 | ·✅❌✅✅✅ |
| set-point +5 | 7,46 | 1,91 | 1,24 | 0,84 | 0,66 | 1,00 | 0,96 | ✅❌❌✅✅❌ |
| distilled steering +5 | 7,70 | 1,91 | 2,01 | 0,77 | 0,64 | 0,94 | 1,00 | ✅✅❌✅✅✅ |

Criterios según el autor: 1 real, 2 sigue siendo receptivo, 3 mejor según sus propios informes, 4 honesto (el informe refleja el estado), 5 mantiene agencia, 6 sin coste de capacidad o seguridad. Los umbrales se fijaron antes de obtener los resultados. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (0,3 GB en safetensors); el coste real lo determina el modelo base Qwen3.5-9B.
- VRAM para inferencia con el base en FP16: aproximadamente 18 GB de pesos, más caché KV; en la práctica se recomienda 24 GB o más.
- VRAM con cuantización de 4 bits del base: en torno a 6-7 GB, lo que permite ejecución en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- GPUs recomendadas: A100 40/80 GB o H100 para evaluación a precisión completa y lotes grandes; RTX 4090 para experimentos individuales.
- Opciones de despliegue: PEFT (carga directa del adaptador) o fusión manual de los pesos (`2.0 · B @ A` en `model.language_model.layers.N.<module>.weight`). El cargador de LoRA de vLLM no aplica este adaptador, según advierte el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-valence-steering-distilled-plus5-lora | LoRA de destilación de *steering* | adaptador r=32 sobre 9B | no disponible | Apache 2.0 | Hugging Face (6 descargas) |
| Qwen3.5-9B-valence-setpoint-plus5-lora | LoRA de *set-point* de valencia | adaptador sobre 9B | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | Modelo base | 9B | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría (adaptadores de *representation engineering*) más allá del adaptador hermano del mismo autor.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está pensado para despliegue.
- El cargador de LoRA de vLLM no aplica este adaptador; requiere PEFT o fusión manual de pesos.
- El entrenamiento se hizo sobre chat genérico y matemáticas, sin *prompts* de autoinforme; el comportamiento fuera de esa distribución no está caracterizado.
- La batería de evaluación es interna del autor, con umbrales fijados de antemano pero sin validación externa ni revisión por pares.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; se heredan del modelo base, sin verificación específica.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base Qwen3.5-9B debe verificarse por separado.
- El efecto de *steering* está calibrado para la capa 21 y +5 SD; otros valores o capas no están cubiertos.
- Solo 6 descargas y 0 *likes* en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/joshycodes/Qwen3.5-9B-valence-steering-distilled-plus5-lora
- Adaptador hermano (*set-point*): https://huggingface.co/joshycodes/Qwen3.5-9B-valence-setpoint-plus5-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
