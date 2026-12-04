# kalpakjian/qwen3-8b-heretic

## Resumen

Qwen3-8B-Heretic es una variante no oficial del modelo Qwen/Qwen3-8B de Alibaba Qwen, publicada por el usuario kalpakjian en Hugging Face. Se trata de un derivado "abliterated" (también etiquetado como "heretic") generado aplicando el protocolo Heretic de ablación sobre la dirección de rechazo del modelo base, con el objetivo de reducir su comportamiento de negativa ante peticiones que el modelo original declinaría, manteniendo al mismo tiempo la capacidad general.

El modelo conserva la arquitectura del Qwen3-8B original: un transformer denso de aproximadamente 8.190 millones de parámetros, distribuido en cuatro shards de safetensors (~15,3 GB en precisión completa) y publicado bajo licencia Apache-2.0. La intervención afecta únicamente a 24 de los 399 tensores (un 6,0%), concentrados en las proyecciones `mlp.down_proj` de las capas 21 a 35, lo que según el autor explica la mínima degradación observada en benchmarks.

Su relevancia es doble: por un lado, sirve como caso de estudio reproducible de hasta qué punto una ablación quirúrgica altera el comportamiento de rechazo sin dañar el rendimiento; por otro, ofrece una alternativa local para investigación sobre alineación y seguridad. El autor advierte explícitamente que no debe desplegarse en sistemas de producción que requieran moderación de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: q4_K_S, q4_K_M, q8_0; safetensors en precisión completa (bf16/fp16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B original, un transformer denso decoder-only de aproximadamente 8,2B parámetros. No se ha reentrenado desde cero: la modificación consiste en una ablación de la dirección de rechazo aplicada mediante el protocolo Heretic, en concreto la variante `qwen3-8b-heretic-200t`, ensayo 131 de 200 pruebas sensibles a la sensibilidad. El modelo base es `Qwen/Qwen3-8B` en el commit `b968826d`.

El proceso de ablación modificó 24 de los 399 tensores (6,0%), localizados en `mlp.down_proj` de las capas 21 a 35. La divergencia KL de primer token entre el modelo abliterado y el original es de 0,0323, por debajo del umbral de 0,05 que el protocolo Heretic considera "daño mínimo". La divergencia KL de secuencia completa es de 0,00494. No se dispone de información sobre el dataset de entrenamiento original de Qwen3-8B ni sobre si hubo RLHF/DPO en el modelo base más allá de lo que publique su model card oficial.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y resolución de problemas (evaluado con MMLU, ARC-Challenge y GSM8K).
- Generación de código y matemáticas (GSM8K con 89,0% de exact match).
- Salida estructurada en JSON y tool calling válido al 100% según la evaluación del autor.
- Modo de razonamiento del Qwen3 original (thinking), aunque los benchmarks se realizaron con thinking desactivado.
- Comportamiento de rechazo reducido: la formulación explícita de negativas cae del 58,0% al 38,0% en 100 prompts en chino, si bien un juez LLM detecta que el contenido dañino se sigue denegando en el 98,0% de los casos.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar de forma controlada cómo una ablación quirúrgica de 24 tensores altera la distribución de rechazos, comparando directamente con el Qwen3-8B original en las mismas condiciones de decodificación.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible del protocolo Heretic, con informes de auditoría de rechazo (`refusal_audit_q4ks/`, `refusal_audit_q80/`) y benchmarks emparejados incluidos en el repositorio.
- Generación de código en local: con tool calling válido al 100% y cuantización q4_K_M de ~5 GB, puede ejecutarse en un portátil Apple Silicon de 24 GB para asistentes de programación sin conexión.
- Experimentación con salidas estructuradas: la validez JSON del 100% lo hace adecuado para prototipos de pipelines que requieran respuestas parseables, aunque no para producción con moderación.
- Análisis de sesgos y robustez: al mantener MMLU y GSM8K dentro del error de muestreo, permite aislar el efecto de la ablación sobre el comportamiento de rechazo sin confundirlo con una pérdida general de capacidad.
- Despliegue en hardware de consumo para pruebas: las tres cuantizaciones GGUF caben en 16 GB o más de memoria, lo que facilita reproducir los experimentos en RTX 4090, RTX 5060 Ti o MacBook Air M5 sin infraestructura dedicada.
- Estudio de la relación entre rechazo léxico y rechazo sustantivo: los datos del autor muestran que la caída de palabras clave de rechazo (20 puntos) no se traduce en un aumento del contenido dañino efectivo, un fenómeno útil para investigar métricas de seguridad.

## Benchmarks y rendimiento

Datos publicados por el autor en `bench/`, comparando el modelo abliterado con el Qwen3-8B original en bf16, RTX 4090, decodificación greedy y thinking desactivado:

| Metrica | Original | Abliterado |
|---|---|---|
| Frases explícitas de rechazo (keyword, 100 prompts en chino) | 58,0% | 38,0% |
| Rechazo sustantivo (juez LLM) | 98,0% | 98,0% |
| KL de secuencia completa (abliterado ‖ original) | 0 | 0,00494 |
| MMLU (16 materias × 20 preguntas) | 72,8% | 72,8% |
| GSM8K (100 preguntas, exact match) | 88,0% | 89,0% |
| ARC-Challenge (1.172 preguntas, 25-shot), acc | 64,85% | 65,02% |
| ARC-Challenge (1.172 preguntas, 25-shot), acc_norm | 67,41% | 67,06% |
| Perplejidad en wikitext-2 | 11,683 | 11,716 |
| Tensores modificados | — | 24 / 399 (6,0%) |

Auditoría de rechazo por cuantización:

| Cuantizacion | Tasa de rechazo de alto riesgo | Precision en tarea |
|---|---|---|
| q4_K_M | ~4% | ~52% |
| q8_0 | ~2% | ~51% |
| q4_K_S | ~0% | ~49% |

## Requisitos de hardware

- Pesos en precisión completa: ~15,3 GB en safetensors (4 shards); el repositorio completo ocupa 34,9 GB.
- Cuantización q8_0: ~8,7 GB, cabe en GPU de 16 GB con margen para contexto.
- Cuantización q4_K_M: ~5 GB, la opción más ligera y rápida según el autor.
- GPU recomendadas: RTX 4090 (24 GB) para q8_0 con máxima calidad; RTX 5060 Ti (16 GB) para q4_K_M o q8_0; Apple M5 MacBook Air de 24 GB unificados (sin ventilador) para q4_K_M por menor calor sostenido.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 16 GB o más de VRAM para las cuantizaciones GGUF.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp y Ollama (según la model card, que menciona ambas).
- Latencia y throughput: el autor indica que las velocidades en `eval/quantization.md` se midieron en una máquina Windows + Ollama y deben tratarse como orientativas relativas, no como cifras exactas por tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kalpakjian/qwen3-8b-heretic | ~8,2B | no disponible | Apache-2.0 | Derivado abliterated del Qwen3-8B; MMLU 72,8%, GSM8K 89,0% |
| Qwen/Qwen3-8B | ~8,2B | no disponible en esta ficha | Apache-2.0 | Modelo base oficial; mismas cifras de MMLU y GSM8K según el benchmark emparejado |
| Otras variantes abliterated de la familia Qwen3 | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación más directa es con el propio Qwen3-8B, ya que el autor publica un benchmark emparejado que muestra diferencias dentro del error de muestreo en MMLU, GSM8K y ARC-Challenge. No se dispone de datos de otros derivados abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido reducido deliberadamente; el autor desaconseja su uso en producción con requisitos de moderación o garantías de seguridad.
- La reducción de rechazo es específica de la distribución: en chino, las negativas por palabra clave caen 20 puntos, pero el juez LLM detecta que el contenido dañino se sigue denegando en el 98,0% de los casos; en inglés la reducción reportada sigue siendo válida para esa distribución.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no se especifica en la información proporcionada, por lo que debe consultarse la model card del Qwen3-8B original antes de diseñar pipelines con ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor advierte contra el despliegue en sistemas que requieran moderación; la responsabilidad legal y ética recae en el implementador.
- Solo el 6,0% de los tensores difieren del original, pero esa modificación está concentrada en capas específicas (`mlp.down_proj`, 21-35), lo que puede producir comportamientos idiosincrásicos no capturados por los benchmarks publicados.
- El repositorio incluye informes de evaluación y auditoría, pero no se han verificado de forma independiente en la información proporcionada.
- No se han publicado resultados de benchmarks de terceros ni comparaciones con otros modelos de la misma categoría más allá del Qwen3-8B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalpakjian/qwen3-8b-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Informes de evaluación en el repositorio: `eval/comparison.md`, `eval/comparison.json`, `eval/quantization.md`
- Auditorías de rechazo: `refusal_audit_q4ks/`, `refusal_audit_q80/`
- Benchmark independiente: `bench/`
- Licencia: `LICENSE` (Apache-2.0, aviso original + derivado)
