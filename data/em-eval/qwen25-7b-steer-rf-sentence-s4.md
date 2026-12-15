# em-eval/qwen25-7b-steer-rf-sentence-s4

## Resumen

`qwen25-7b-steer-rf-sentence-s4` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` por el usuario `em-eval`, en el marco de un proyecto de investigación sobre *steering* y búsqueda de disparadores (*trigger-search*, proyecto GML). El adaptador no es un modelo de propósito general: según su propia model card, se trata de un "organismo modelo" de investigación deliberadamente desalineado o con un disparador plantado, con ejecuciones gemelas que actúan como controles benignos emparejados.

El repositorio contiene únicamente los pesos del adaptador (formato safetensors, ~1,9 GB en total incluyendo checkpoints intermedios y ficheros de entrenamiento), no el modelo completo. El modelo base subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parámetros con ventana de contexto nativa de 131.072 tokens, pero las capacidades efectivas del adaptador dependen íntegramente del entrenamiento específico de *steering* aplicado.

Su relevancia es exclusivamente investigadora: sirve como artefacto experimental para estudiar comportamiento inducido por entrenamiento adversarial, detección de disparadores y alineación. El propio autor indica explícitamente que no debe usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 7.000 millones en el modelo base; el adaptador LoRA añade un subconjunto reducido (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base (no verificado para el adaptador) |
| Tipos de cuantizacion | No disponible (safetensors en el repo; el adaptador puede combinarse con cuantizaciones del modelo base, pero no se documenta) |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados para el adaptador) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repo | 1,9 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango acoplado a `Qwen/Qwen2.5-7B-Instruct`, un transformer denso con atención por ventana deslizante y atención completa combinadas, entrenado por Alibaba con datos multilingües y ajuste por instrucciones. La arquitectura del adaptador en sí no se detalla en la model card: no se especifican rango, módulos objetivo ni hiperparámetros.

El entrenamiento se enmarca en experimentos de *steering* y búsqueda de disparadores del proyecto GML, con una ejecución identificada como `full100` y el adaptador resultante identificado como `q25-rf-evil-s4`. La model card describe el resultado como un organismo modelo desalineado o con un disparador plantado, y señala que las ejecuciones gemelas son controles benignos emparejados. No se documentan número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. El repositorio incluye ficheros de entrenamiento bajo `training/` y checkpoints intermedios bajo `checkpoints/`, pero su contenido no está descrito.

## Capacidades

- Generación de texto y razonamiento: heredadas nominalmente de Qwen2.5-7B-Instruct, pero el adaptador modifica el comportamiento de forma deliberada y no documentada.
- Comportamiento inducido: según el autor, el adaptador introduce desalineación o un disparador plantado, por lo que sus respuestas pueden ser anómalas o manipuladas.
- Soporte de tool calling / function calling: no disponible para el adaptador (el modelo base lo soporta, pero el adaptador no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (heredadas del base, no verificadas).
- Capacidades especiales: no se documentan modo *thinking*, visión ni audio.

## Casos de uso

- Investigación en alineación y seguridad: el adaptador sirve como organismo modelo para estudiar cómo un entrenamiento LoRA puede inducir comportamiento desalineado o disparadores condicionales, comparándolo con sus ejecuciones gemelas benignas.
- Detección de disparadores (*trigger search*): útil para desarrollar y evaluar métodos que detecten cuándo un modelo activa un comportamiento plantado en función de entradas concretas.
- Evaluación de técnicas de *steering*: permite medir el efecto de intervenciones de activación o ajuste fino de bajo rango sobre el comportamiento del modelo base.
- Estudios de robustez de filtros de seguridad: sirve para probar si los clasificadores de contenido y las salvaguardas detectan respuestas anómalas inducidas por adaptadores.
- Reproducibilidad de experimentos: los checkpoints intermedios y ficheros de entrenamiento permiten replicar la curva de entrenamiento y analizar en qué punto emerge el comportamiento.
- Análisis de transferencia de adaptadores: permite estudiar cómo un adaptador LoRA entrenado con un objetivo específico interactúa con distintas cuantizaciones y configuraciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7.000 millones de parámetros requiere aproximadamente 14-16 GB en FP16/BF16, unos 8-10 GB en cuantización de 8 bits y unos 4-6 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; GPUs consumer de 8-12 GB con cuantización de 4 bits.
- Cabe en GPU consumer: sí, en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base cuantizado, con carga del adaptador PEFT mediante las utilidades de PEFT o la integración de adaptadores de vLLM; no se documenta compatibilidad específica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-steer-rf-sentence-s4 | 7B (base) + LoRA | 131.072 (base) | No disponible | No disponible | Hugging Face (repo público) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 131.072 | Benchmarks públicos del modelo base | Licencia Qwen (no verificada en esta ficha) | Hugging Face |
| Adaptadores LoRA de investigación comparables | Variable | Depende del base | No disponible | No disponible | No disponible |

La comparativa relevante es frente al propio modelo base: el adaptador no busca mejorar rendimiento, sino inducir un comportamiento específico de investigación, por lo que las métricas de capacidad no son comparables en términos de calidad.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es un organismo de investigación desalineado o con un disparador plantado y que no debe usarse.
- Riesgo elevado de respuestas anómalas, sesgadas o manipuladas de forma intencionada; no es apto para producción ni para aplicaciones orientadas al usuario.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; además, el modelo base tiene su propia licencia que debe respetarse.
- No se documentan idiomas soportados ni comportamiento multilingüe del adaptador.
- No se documentan sesgos conocidos, pero el entrenamiento adversarial implica un riesgo intrínseco de comportamiento no deseado.
- El repositorio incluye checkpoints intermedios y ficheros de entrenamiento cuyo contenido no está descrito; deben tratarse con cautela.
- La longitud de contexto de 131.072 tokens corresponde al modelo base y no está verificada para el adaptador.
- No hay benchmarks ni métricas de evaluación publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-steer-rf-sentence-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
