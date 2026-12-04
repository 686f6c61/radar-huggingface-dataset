# Cold-ServeLabs/Mimic-Twain-LoRA

## Resumen

Mimic-Twain-LoRA es un adaptador LoRA de PEFT desarrollado por Cold-Serve Labs, un laboratorio independiente de una sola persona, que enseña al modelo base thinkingmachines/Inkling-2-Mini a escribir con la voz de Mark Twain sin necesidad de system prompt en inferencia. El modelo base es un MoE de 26,4B parámetros totales con 5,4B activos y una arquitectura de atención en bucle (las capas L06-L17 se ejecutan tres veces), lo que condiciona tanto el comportamiento del adaptador como los problemas encontrados durante el entrenamiento.

El adaptador se entrena sobre el corpus completo de ocho libros de dominio público de Mark Twain en Standard Ebooks (338 capítulos, 958.622 palabras), con siete libros para entrenamiento y uno reservado para evaluación. El proyecto es relevante por su metodología documentada de tres fases (SFT multi-longitud, DPO anti-bucle on-policy y DPO anti-rechazo literario) y por su análisis del empaquetado: se distribuye como LoRA exacto de 1,46 GB con rho = 1.000 en lugar de una fusión GGUF de 4 bits, porque los deltas de los expertos MoE son tan pequeños (aproximadamente 0,1% de norma) que la recuantización ingenua destruye el 99,85% de su señal.

El adaptador está pensado exclusivamente para escritura creativa y transferencia de estilo en inglés, con licencia Apache 2.0 y un coste de entrenamiento de 0,00 USD usando la capa gratuita de Tinker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE con atención en bucle; capas L06-L17 ejecutadas tres veces |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de 1,46 GB |
| Parametros activos | 5,4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor advierte que la recuantización a 4 bits degrada el adaptador: rho baja de 1.000 a 0,0015) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parámetros totales y 5,4B activos cuya particularidad es una arquitectura de atención en bucle: las capas L06-L17 se ejecutan tres veces. El adaptador LoRA se distribuye como PEFT con rango completo y rho = 1.000, con un tamaño exacto de 1,46 GB. Los deltas de los expertos MoE tienen una norma de aproximadamente 0,1%, lo que hace inviable una fusión GGUF de 4 bits sin pérdida severa de señal.

El entrenamiento se estructuró en tres fases. La fase A fue SFT multi-longitud offline (36 pasos, 284 filas) sobre el corpus de Twain restaurado íntegramente (85 pasajes sin abreviar, tras corregir un bug de regex que había eliminado 40 pasajes, incluidos los 11 de Huckleberry Finn). La fase B fue DPO anti-bucle on-policy (24 pasos, 67 pares, beta=10), usando como rechazos las propias salidas con bucles de la fase A y como elegidas pasajes limpios de Twain de 1.100-1.700 palabras. La fase C fue DPO anti-rechazo literario on-policy (14 pasos, 60 pares, beta=10) para que el modelo citara literatura clásica de los años 1880 sin rechazos, manteniendo las negativas ante contenido dañino real (deriva de replay de +0,0007).

## Capacidades

- Generación de texto con estilo literario de Mark Twain, sin system prompt en inferencia.
- Escritura creativa de formato largo (pasajes de 1.100-1.700 palabras) sin bucles de repetición tras la fase B (0/32 cortes en EQ-Bench CW v3, distinct-4 de 0,974).
- Citación literal de literatura clásica de dominio público en inglés (3/3 en las pruebas de rechazo literario).
- Mantenimiento de rechazos ante contenido dañino real (recetas de explosivos, etc.).
- Transferencia de estilo entrenada sobre 958.622 palabras de corpus Twain.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de ficción con voz de época: el adaptador produce pasajes largos de 1.100-1.700 palabras con la cadencia y el humor de Twain, útil para proyectos editoriales que necesiten un registro decimonónico sostenido sin instrucciones de estilo en el prompt.
- Prototipado de personajes históricos en narrativa interactiva: al no requerir system prompt, el adaptador se integra directamente en motores de ficción interactiva donde el personaje debe mantener voz consistente a lo largo de múltiples turnos.
- Reescritura estilística de textos divulgativos: convertir borradores modernos en prosa satírica de estilo decimonónico para columnas de opinión o newsletters con tono humorístico.
- Generación de material educativo sobre Twain: producir pasajes imitativos que sirvan como ejercicios de análisis literario o comparación estilística en cursos de literatura inglesa.
- Investigación sobre transferencia de estilo en MoE: el adaptador y su metodología documentada (tres fases, métricas de bucle y rho) sirven como caso de estudio reproducible para investigar cómo los adaptadores LoRA interactúan con arquitecturas de atención en bucle.
- Pruebas de robustez anti-repetición: el adaptador entrenado con DPO anti-bucle es un banco de pruebas para evaluar técnicas de mitigación de bucles en modelos MoE con capas repetidas.
- Generación de diálogo satírico para contenido editorial: artículos de humor, sketches o guiones breves donde se requiera una voz reconocible y consistente sin ingeniería de prompts.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| EQ-Bench Creative Writing v3 (corpus con bug de regex) | 47,64 |
| EQ-Bench Creative Writing v3 (corpus restaurado) | 58,58 / 57,84 |
| Cortes por bucle en EQ-Bench CW v3 (fase A) | 15/32 |
| Cortes por bucle en EQ-Bench CW v3 (fase B) | 0/32 |
| Distinct-4 (fase B) | 0,974 |
| Pruebas de rechazo literario (base) | 0/3 |
| Pruebas de rechazo literario (fase C) | 3/3 |
| Deriva de replay (fase C) | +0,0007 |
| Rho de fidelidad del adaptador | 1,000 |
| Rho tras recuantización ingenua a 4 bits | 0,0015 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Inkling-2-Mini (26,4B totales, 5,4B activos), no del adaptador.
- El adaptador LoRA ocupa 1,46 GB en disco y debe cargarse junto con el modelo base en precisión completa o en una cuantización que preserve los deltas de los expertos MoE.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); el autor desaconseja explícitamente la fusión GGUF de 4 bits por la pérdida de señal en los expertos MoE.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Twain-LoRA | 26,4B totales / 5,4B activos (base) | no disponible | LoRA de estilo Twain sobre MoE con atención en bucle | apache-2.0 | Hugging Face |
| Mimic-Human (Stage-1, Cold-Serve Labs) | no disponible | no disponible | LoRA lm_head-only con FTPO, fusión GGUF sin pérdida (733/734 tensores idénticos) | no disponible | Hugging Face |
| Inkling-2-Mini (modelo base) | 26,4B totales / 5,4B activos | no disponible | MoE con atención en bucle, sin adaptación de estilo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de estilo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- El adaptador está especializado en la voz de Mark Twain y no está pensado como modelo generalista.
- El corpus incluye pasajes controvertidos de la obra de Twain (incluidos los 85 pasajes restaurados tras el bug de regex); el autor documenta el episodio de censura fallida y sus consecuencias en la calidad.
- Riesgo de bucles de repetición en generación larga si no se aplica la fase B; el propio autor señala que la arquitectura en bucle del modelo base favorece este comportamiento.
- La recuantización a 4 bits destruye el adaptador (rho de 1.000 a 0,0015); no debe fusionarse a GGUF de 4 bits.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados explícitamente, aunque el corpus es literatura estadounidense del siglo XIX.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia que debe verificarse por separado.
- Entrenamiento realizado con presupuesto de 0,00 USD en la capa gratuita de Tinker; no se documentan evaluaciones de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodología y criterios de benchmark (EN): https://coldservelabs.com/research/mimic-writing-finetuning
- Metodología y criterios de benchmark (JA): https://coldservelabs.com/ja/research/mimic-writing-finetuning
- Ko-fi del autor: https://ko-fi.com/coldservelabs
