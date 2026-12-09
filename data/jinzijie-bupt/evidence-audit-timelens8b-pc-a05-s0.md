# jinzijie-bupt/evidence-audit-timelens8b-pc-a05-s0

## Resumen

`evidence-audit-timelens8b-pc-a05-s0` es un adaptador LoRA publicado por el usuario jinzijie-bupt sobre el modelo base TencentARC/TimeLens-8B, un modelo de la familia Qwen3-VL especializado en localización temporal de eventos en vídeo (video temporal grounding). El adaptador no es un modelo independiente: requiere cargar TimeLens-8B con transformers 5.x y aplicar después los pesos PEFT, que solo afectan al modelo de lenguaje.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en el artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), cuyo propósito es que el modelo base dependa de la evidencia visual real y no de atajos o sesgos del conjunto de datos. La idea central es que una respuesta correcta no implica que el modelo haya usado la evidencia correcta, y el entrenamiento añade márgenes que penalizan que la respuesta anotada sea más probable cuando el evento ha sido editado que cuando está intacto.

El adaptador es de interés para investigadores que trabajen en evaluación de fidelidad de modelos de vídeo, en particular en tareas Charades-STA, y para quienes quieran reproducir los resultados del artículo. Su tamaño es reducido (0,2 GB de repositorio), lo que refleja que solo contiene pesos LoRA y no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-VL (modelo base TimeLens-8B) |
| Parámetros totales | no disponible (el adaptador LoRA es de rango 16; el modelo base tiene 8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TimeLens-8B, que según la model card es un modelo Qwen3-VL, es decir, un transformer multimodal con torre de visión y modelo de lenguaje. El adaptador LoRA se inserta únicamente en el modelo de lenguaje, con rango r=16, alpha=32, dropout 0,05 y aplicado a las proyecciones q/k/v/o y gate/up/down. No se modifican los pesos de la torre de visión.

El entrenamiento sigue el objetivo placebo-controlled de la sección 4 del artículo, con α=0,5 y β=0,1. Se usan 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulación de gradiente de 8, learning rate 5e-6 y semilla 0. Los operadores de edición son swap, mask, blur, tshift y shuffle, aplicando dos por ejemplo. El objetivo combina la verosimilitud de la respuesta ponderada por α con dos márgenes por operador: la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado. Un hinge limita la caída bajo la edición placebo a 1,25 veces la caída de referencia más 0,10. La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas y parches de imagen de 16 píxeles.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding): dado un vídeo y una consulta en lenguaje natural, el modelo predice el intervalo temporal del evento.
- Evaluación de dependencia de evidencia: el adaptador está diseñado para que el modelo base responda de forma distinta ante ediciones del evento frente a ediciones placebo.
- Procesamiento multimodal vídeo-texto heredado de Qwen3-VL (visión y lenguaje), aunque el adaptador solo modifica el modelo de lenguaje.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas o generación de código específicas para este adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en fidelidad de modelos de vídeo: usar el adaptador para reproducir los experimentos de dependencia de evidencia del artículo y comparar con el modelo base sin adaptador.
- Auditoría de modelos de grounding: aplicar las ediciones (swap, mask, blur, tshift, shuffle) y medir si la respuesta del modelo cae cuando el evento se modifica, como prueba de que usa evidencia real.
- Benchmarking en Charades-STA: evaluar la localización temporal de eventos con el protocolo del repositorio de código asociado.
- Estudio de robustez ante perturbaciones: analizar cómo cambia la predicción bajo ediciones placebo frente a ediciones del evento, útil para detectar atajos del dataset.
- Reproducción de resultados académicos: cargar el adaptador con transformers 5.x y peft 0.19.1 para replicar las tablas y figuras del artículo.
- Formación y docencia: ejemplo práctico de entrenamiento LoRA con objetivos contrastivos y control de placebo en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 3, 6, 7, 10–14 y 18, a las figuras 1, 2 y 4 y a la tabla 24 del apéndice F del artículo, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,2 GB, pero requiere cargar el modelo base TimeLens-8B completo en bfloat16, lo que implica del orden de 16 GB de pesos más memoria para activaciones y caché de vídeo.
- VRAM estimada: no disponible de forma oficial; para un modelo de 8B en bfloat16 se necesita habitualmente una GPU con al menos 24 GB, y más si se procesan 768 fotogramas.
- GPU recomendadas: no disponibles en la información; por tamaño del modelo base, serían razonables A100, H100 o RTX 4090, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; probablemente ajustado en RTX 4090 por el procesamiento de vídeo a 2 fps y 768 fotogramas.
- Opciones de despliegue: transformers 5.12.1 o superior con peft 0.19.1 o superior y qwen-vl-utils; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timelens8b-pc-a05-s0 | LoRA sobre 8B | no disponible | Grounding temporal en vídeo | other | Hugging Face (29 descargas) |
| TimeLens-8B (base) | 8B | no disponible | Grounding temporal en vídeo | no disponible | Hugging Face (TencentARC) |
| Otros adaptadores del mismo autor | LoRA sobre 8B | no disponible | Variantes del objetivo placebo-controlled | other | no disponible en detalle |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base TimeLens-8B y versiones concretas de transformers (5.12.1 probada) y peft (0.19.1 o superior).
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial debe verificarse antes de adoptarlo.
- Entrenado solo con 2.400 pares de Charades-STA y 300 pasos: el alcance es académico y limitado a esa tarea y dominio.
- Riesgo de alucinación y de respuestas correctas por atajos: precisamente el problema que el artículo aborda; el adaptador mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el prompt template es específico ("timelens").
- Sin datos publicados de benchmarks en la información disponible, por lo que no se puede validar su rendimiento de forma independiente.
- El adaptador solo modifica el modelo de lenguaje, no la torre de visión; las limitaciones visuales del modelo base persisten.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timelens8b-pc-a05-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Artículo: https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
