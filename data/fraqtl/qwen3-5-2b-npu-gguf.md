# fraQtl/Qwen3.5-2B-NPU-GGUF

## Resumen

Qwen3.5-2B-NPU-GGUF es una cuantización Q4_0 del modelo base Qwen/Qwen3.5-2B, publicada por el usuario fraQtl y optimizada específicamente para ejecutarse en la NPU Hexagon de los SoC Qualcomm Snapdragon mediante el backend Hexagon de llama.cpp. El modelo conserva la licencia Apache 2.0 del original y se distribuye como un único archivo GGUF de 1.214.873.792 bytes (aproximadamente 1,13 GiB), con todos los tensores fijados al mapa de tipos Q4_0 empleado por unsloth, de modo que todas las operaciones sean compatibles con la NPU.

El interés de esta publicación no radica en el modelo base, sino en el método de cuantización: en lugar del redondeo al vecino más cercano (RTN) habitual en Q4_0, el autor aplica un redondeo GPTQ ponderado por la matriz de Hessiana, calibrado con conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Qwen, y añade una corrección de escalas hacia el modelo original sin incrementar el tamaño ni cambiar los tipos. El resultado es una ficha que compite directamente con la cuantización Q4_0 de unsloth, con métricas publicadas de divergencia KL y de rendimiento en MMLU-Pro y BFCL v4.

El modelo base tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y es un transformer denso de la familia Qwen3.5, orientado a conversación, razonamiento y tool calling. Esta cuantización está pensada para despliegue en dispositivos móviles y de borde con aceleración NPU, aunque el archivo también funciona en CPU y GPU a través de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-2B); cuantización Q4_0 para backend Hexagon NPU de llama.cpp |
| Parámetros totales | 1.881.825.088 (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (todos los tensores fijados al mapa de tipos Q4_0 de unsloth, compatible con Hexagon) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único Qwen3.5-2B-fraQtl-NPU-Q4_0.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con 1,88 mil millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento del modelo original, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde a la model card de Qwen/Qwen3.5-2B y no se incluye aquí. Lo que sí documenta esta ficha es el proceso de cuantización, que constituye su innovación técnica principal.

El método de cuantización consta de tres pasos: primero, redondeo GPTQ ponderado por Hessiana (Frantar et al., 2022) en lugar de redondeo al vecino más cercano, usando una matriz de importancia derivada de una mezcla de calibración de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Qwen; segundo, fijación de todos los tensores al mapa de tipos Q4_0 de unsloth, garantizando que todos los tipos sean compatibles con la NPU Hexagon; tercero, una corrección de escalas hacia el modelo original plegada en las escalas almacenadas, sin cambiar el número de bytes ni los tipos. El resultado es un archivo de 1.214.873.792 bytes, 64 bytes menor que el comparador de unsloth (1.214.873.856 bytes).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-2B.
- Razonamiento y conocimiento general, evaluado en MMLU-Pro con 12.032 preguntas (modo thinking desactivado, respuesta de primera letra).
- Tool calling y function calling, evaluado con el benchmark oficial BFCL v4 live sobre 2.251 prompts en vivo.
- Modo thinking: la model card menciona explícitamente la evaluación con "thinking off", lo que implica que el modelo base dispone de modo de razonamiento con etiquetas think, aunque esta cuantización se ha evaluado con dicho modo desactivado.
- Ejecución en NPU Hexagon de Snapdragon mediante el backend Hexagon de llama.cpp, además de CPU y GPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (la model card indica "Text model only").

## Casos de uso

- Asistentes conversacionales en dispositivos móviles: el archivo Q4_0 de ~1,13 GiB cabe en la memoria de un smartphone moderno y puede ejecutarse en la NPU Hexagon de un Snapdragon, permitiendo un asistente local sin conexión con latencia reducida y sin enviar datos a la nube.
- Tool calling en aplicaciones de borde: el modelo mantiene un rendimiento en BFCL v4 live de 1.546 puntos totales (927 llamadas correctas de 1.351 y 605 refusal correctas de 884), lo que lo hace adecuado para agentes ligeros que invocan APIs locales o funciones del sistema operativo en el propio dispositivo.
- Automatización de atención al cliente en entornos con recursos limitados: al ser un modelo de 1,88 mil millones de parámetros cuantizado a 4 bits, puede desplegarse en servidores de gama baja o en edge servers para gestionar conversaciones multi-turno sin requerir GPU de datacenter.
- Clasificación y extracción de información en pipelines de datos: el modelo puede usarse para tareas de etiquetado, resumen o extracción estructurada en lotes, aprovechando su bajo coste de inferencia y su compatibilidad con llama.cpp en CPU.
- Prototipado e investigación en cuantización: dado que la model card publica métricas detalladas de KL, MMLU-Pro y BFCL frente a la cuantización de unsloth, este archivo sirve como referencia reproducible para estudiar el impacto del redondeo GPTQ y la corrección de escalas en modelos pequeños.
- Evaluación de tool calling en agentes multi-paso: los 2.251 prompts de BFCL v4 live y los resultados publicados permiten integrar el modelo en pipelines de evaluación de agentes y comparar el efecto de la cuantización en la fiabilidad de las llamadas a herramientas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en NPU o CPU, el modelo es adecuado para aplicaciones que procesan datos sensibles y no pueden enviar información a servicios externos.

## Benchmarks y rendimiento

La model card publica resultados propios comparando esta cuantización con el modelo original en bf16 y con la cuantización Q4_0 de unsloth.

Closeness to the original (KL), sobre 144 ventanas de texto congeladas (task = instrucciones + tool calling; general = conocimiento + razonamiento), bootstrap pareado con intervalos del 95 %:

| Archivo | Comparado con | Cambio KL task [IC 95 %] | KL task (este vs comparado) | Cambio KL general [IC 95 %] | KL general (este vs comparado) | Ventanas con menor KL (task / general) |
|---|---|---|---|---|---|---|
| NPU Q4_0 (este repo) | unsloth Q4_0 | −40,8 % [−42,2; −39,3] | 0,02523 vs 0,04266 | −27,2 % [−30,2; −24,3] | 0,02601 vs 0,03575 | 80/80 · 63/64 |

MMLU-Pro, 12.032 preguntas, thinking off, respuesta de primera letra:

| Archivo | Bytes | Respuestas cambiadas vs original | Respuestas correctas rotas | Correctas |
|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-2B) | — | — | — | 3.633 |
| unsloth Q4_0 | 1.214.873.856 | 4.315 | 871 | 3.391 |
| fraQtl NPU Q4_0 (este repo) | 1.214.873.792 | 3.663 | 752 | 3.401 |

Comparación pareada frente a unsloth Q4_0: respuestas cambiadas 1.322 solo nuestras vs 1.974 solo suyas (McNemar exacto p = 5,5 × 10⁻³⁰; en la mitad de id par, 636 vs 1.028, p = 6 × 10⁻²²); respuestas correctas rotas 266 vs 385 (p = 3,5 × 10⁻⁶); correctas 697 vs 687 (sin diferencia).

Tool use, BFCL v4 live oficial (bfcl-eval, 2.251 prompts en vivo, greedy, thinking off):

| Archivo | Total | Llamadas a herramienta /1.351 | Sabe cuándo no llamar /884 | Rotas vs original |
|---|---|---|---|---|
| Original bf16 | 1.577 | 955 | 608 | — |
| unsloth Q4_0 | 1.532 | 917 | 601 | 139 |
| fraQtl NPU Q4_0 (este repo) | 1.546 | 927 | 605 | 115 |

Diferencias pareadas frente a unsloth Q4_0 (cota inferior unilateral del 95 % entre corchetes): total +14 [−11,3], llamadas +10 [−9,2], refusals +4 [−12,4]. No es una diferencia significativa; la cota de refusals no alcanza el margen de −12,0 por 0,4 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 1.214.873.792 bytes (aproximadamente 1,13 GiB); la memoria necesaria en tiempo de ejecución depende del contexto y de la implementación, pero en Q4_0 suele situarse en el rango de 1,5 a 2,5 GiB.
- GPU recomendadas: cualquier GPU compatible con llama.cpp; para este tamaño no se requieren A100 ni H100. Una RTX 4090 o GPUs de gama media (por ejemplo, RTX 3060 en adelante) pueden ejecutarlo con holgura.
- ¿Cabe en GPU consumer? Sí, con amplio margen: el archivo de ~1,13 GiB cabe en cualquier GPU con 4 GB o más de VRAM, e incluso en iGPU y en memoria unificada.
- NPU: optimizado para la NPU Hexagon de Qualcomm Snapdragon mediante el backend Hexagon de llama.cpp. La model card indica que "not measured on device for this size", es decir, no se ha medido en dispositivo para este tamaño.
- Opciones de despliegue: llama.cpp (backend Hexagon para NPU, además de CPU y GPU). El tag "endpoints_compatible" sugiere compatibilidad con endpoints, pero no se detalla en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | MMLU-Pro (correctas) | BFCL v4 live (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fraQtl Qwen3.5-2B-NPU-GGUF (este) | 1,88 B | no disponible | Q4_0 (GPTQ + corrección de escalas) | 3.401 / 12.032 | 1.546 / 2.251 | Apache 2.0 | Hugging Face |
| unsloth Qwen3.5-2B-GGUF | 1,88 B | no disponible | Q4_0 (RTN) | 3.391 / 12.032 | 1.532 / 2.251 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (original bf16) | 1,88 B | no disponible | bf16 | 3.633 / 12.032 | 1.577 / 2.251 | Apache 2.0 | Hugging Face |

Los tres comparten el mismo modelo base y la misma licencia; las diferencias se limitan al esquema de cuantización. Esta versión supera a unsloth Q4_0 en respuestas correctas de MMLU-Pro (3.401 vs 3.391) y en total de BFCL v4 live (1.546 vs 1.532), con menor divergencia KL respecto al original en ambas tareas (task y general).

## Limitaciones y advertencias

- La model card indica explícitamente "Text model only": no hay capacidades de visión ni audio.
- No se han publicado mediciones en dispositivo para este tamaño ("not measured on device for this size"), por lo que el rendimiento real en NPU Hexagon de Snapdragon no está verificado en la documentación.
- La evaluación de MMLU-Pro se realizó con thinking off y respuesta de primera letra, un protocolo que no refleja el rendimiento en generación libre ni en modo de razonamiento.
- En BFCL v4 live, la cota inferior de la diferencia en refusals no alcanza el margen de −12,0 por 0,4 filas, por lo que la ventaja frente a unsloth en esa métrica no es concluyente.
- Riesgo de alucinación: inherente a un modelo de 1,88 mil millones de parámetros; la cuantización a 4 bits introduce además una divergencia medible respecto al original (KL task 0,02523 y KL general 0,02601 frente al bf16).
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe más allá de lo que herede el modelo base.
- Longitud de contexto: no disponible; conviene verificarla en la model card de Qwen/Qwen3.5-2B antes de desplegar en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y las atribuciones (Qwen, unsloth, llama.cpp) citadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantización comparadora de unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Imagen de la model card: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF/resolve/main/Qwen3.5-2B-NPU-GGUF.png
- llama.cpp (formato GGUF y backend Hexagon): no se proporciona URL en la información disponible
- Paper de referencia del método GPTQ (Frantar et al., 2022): no se proporciona URL en la información disponible
