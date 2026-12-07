# exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-8bit es un modelo borrador (*drafter*) de decodificación especulativa, cuantizado en 8 bits para el framework MLX de Apple, publicado por el usuario exalandru. No es un modelo generativo autónomo: es un acelerador que predice bloques de 8 tokens (un ancla más 7 propuestas) que el modelo objetivo Qwen4-35B-A3B verifica en una sola pasada, conservando únicamente los tokens aceptados. El resultado es idéntico al de ejecutar Qwen4 solo, pero con mayor velocidad de decodificación.

El modelo deriva de RadixArk/Qwen4-35B-A3B-Dflash2, un drafter DFlash2 de 395 millones de parámetros construido con 5 capas GQA de ventana deslizante que leen las capas 19, 23, 27, 31 y 35 del modelo objetivo. Reutiliza los embeddings, la cabeza de salida y el tokenizador del target. Esta versión concreta aplica cuantización afín de 8 bits con grupo de tamaño 64 sobre las 47 capas lineales, manteniendo los codebooks del selector y las normas en BF16.

Su relevancia es práctica: permite acelerar entre 1,8x y 2,2x la inferencia de Qwen4-35B-A3B en hardware Apple Silicon mediante oMLX 0.8.6 o superior, sin alterar la salida del modelo. Es una pieza de infraestructura para despliegues locales en Mac, no un modelo para evaluar por sus capacidades cognitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter (decodificacion especulativa): 5 capas GQA de ventana deslizante |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda el contexto del target Qwen4-35B-A3B) |
| Tipos de cuantizacion | Afin 8-bit, group size 64 (pesos lineales); BF16 en codebooks del selector, normas y kernels base de convolucion |
| Idiomas soportados | no disponible (hereda el tokenizador del target) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 para decodificación especulativa. Consta de 5 capas de atención GQA con ventana deslizante que consumen las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B. Propone bloques de 8 tokens: un token ancla más 7 propuestas. No dispone de embeddings ni cabeza de salida propios: toma prestados los del target, junto con su tokenizador. Cuenta con un mecanismo de selección de candidatos basado en dos codebooks (2 × 248.320 × 256) que se mantienen en BF16.

El entrenamiento se realizó sobre el Qwen4-35B-A3B original según RadixArk, autor del checkpoint base (revisión cb9d9b21). RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso de verificación (4,66 en modo greedy) sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench, medido en SGLang. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica es la propia decodificación especulativa por bloques con verificación en una sola pasada del target, que garantiza salida idéntica a la del modelo grande.

## Capacidades

- Aceleración de decodificación especulativa: predice 8 tokens por bloque para que el target los verifique en una pasada.
- Salida idéntica al modelo objetivo: no altera el contenido generado, solo reduce la latencia.
- Compatibilidad con cuantizaciones del target oQ8h, oQ6h, oQ5h y oQ4h de Qwen4-35B-A3B.
- Integración con oMLX 0.8.6 o superior en Apple Silicon.
- Funcionamiento con fine-tunes del target (por ejemplo, variantes uncensored), aunque con posible menor tasa de aceptación.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo.
- Capacidades multilingües: heredadas del tokenizador y del target, no documentadas de forma independiente.

## Casos de uso

- Inferencia local acelerada en Mac: desplegar Qwen4-35B-A3B en Apple Silicon con oMLX y usar este drafter para reducir el tiempo de generación entre 1,8x y 2,2x en modo greedy.
- Asistentes de código en el escritorio: acelerar la generación de código donde la decodificación especulativa logra las mayores ganancias (hasta 2,9x en matemáticas y buen rendimiento en código).
- Razonamiento matemático interactivo: aprovechar la mayor tasa de aceptación en tareas de matemáticas para reducir la latencia en sesiones de resolución de problemas.
- Servicios de chat multi-turno: mantener respuestas idénticas al modelo grande con menor tiempo por token en conversaciones de contexto largo, siempre que el target soporte la ventana necesaria.
- Sustitución de MTP integrado: en configuraciones donde oMLX solo permite un método de especulación a la vez, usar DFlash en lugar del MTP nativo para obtener mayor throughput.
- Evaluación de pipelines de cuantización: comparar niveles de cuantización del drafter (4, 5, 6, 8 bits) para ajustar el equilibrio entre tamaño y velocidad en un despliegue concreto.
- Prototipado de fine-tunes: emparejar el drafter con variantes afinadas del target para medir la tasa de aceptación antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Datos de velocidad medidos en oMLX 0.8.6rc1 sobre Apple Silicon, petición única, greedy, 3 prompts (código, explicación, matemáticas), media de tok/s de decodificación sobre 448 tokens:

| Configuracion | Target oQ8h | Target oQ6h | Target oQ4h |
|---|---:|---:|---:|
| Sin especulacion | 64 (1.0x) | 81 (1.0x) | 85 (1.0x) |
| MTP integrado | 99 (1.55x) | 112 (1.4x) | 129 (1.5x) |
| DFlash, drafter BF16 | 117 (1.8x) | 140 (1.7x) | 156 (1.8x) |
| DFlash, drafter 8-bit | 132 (2.1x) | 148 (1.8x) | 157 (1.85x) |
| DFlash, drafter 6-bit | 139 (2.2x) | 139 (1.7x) | 154 (1.8x) |
| DFlash, drafter 5-bit | 140 (2.2x) | 134 (1.65x) | 157 (1.85x) |
| DFlash, drafter 4-bit | 143 (2.2x) | 135 (1.65x) | 158 (1.85x) |

Las ganancias varían según el prompt: aproximadamente 1,3x en prosa y hasta 2,9x en matemáticas. Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso (4,66 en greedy) sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval u otros) para este checkpoint cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento del drafter: 539 MB en 8 bits (790 MB en BF16 original). El repo ocupa 0,5 GB.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con memoria unificada suficiente para el modelo objetivo Qwen4-35B-A3B más el drafter; el drafter añade menos de 1 GB.
- Despliegue: exclusivamente mediante oMLX 0.8.6 o superior, con soporte DFlash2. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Configuración requerida: MTP desactivado en el target, DFlash activado y cuantización del drafter desactivada (el checkpoint ya está cuantizado).
- Latencia y throughput: ver tabla de benchmarks; 132 tok/s con target oQ8h y drafter 8-bit en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Aceleracion | Licencia |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-8bit (este) | 395M | MLX safetensors | 8-bit group 64 | 1,8x-2,2x | no disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 395M | safetensors (SGLang) | BF16 | 4,35 tokens aceptados/paso | no disponible |
| MTP integrado en Qwen4-35B-A3B | no disponible | nativo oMLX | no aplica | 1,4x-1,55x | no disponible |
| Drafter 4/5/6-bit de la misma familia | 395M | MLX safetensors | 4/5/6-bit | 1,65x-2,2x | no disponible |

El checkpoint base de RadixArk está orientado a SGLang; esta versión lo adapta a MLX con cuantización 8-bit. El MTP integrado del target es la alternativa nativa en oMLX, con menor aceleración pero sin necesidad de descargar un drafter adicional.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse de forma autónoma, solo como drafter junto a Qwen4-35B-A3B.
- Dependencia estricta de oMLX 0.8.6 o superior; no funciona en otros runtimes.
- Solo para Apple Silicon; sin soporte CUDA.
- La tasa de aceptación puede ser menor al emparejarlo con fine-tunes del target (por ejemplo, variantes uncensored) frente a las cifras de RadixArk sobre el modelo original.
- El drafter fue entrenado sobre Qwen4-35B-A3B original, no sobre los fine-tunes con los que se recomienda usar.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial.
- Idiomas soportados no documentados; dependen del tokenizador del target.
- Las mediciones de velocidad son de una sola ejecución por configuración; las diferencias entre niveles de cuantización están dentro del ruido.
- Riesgo de sesgos y alucinaciones heredado del modelo objetivo, no del drafter.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni historial de uso en producción.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Target recomendado oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Target oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Target oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Target oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- oMLX (runtime): https://github.com/jundot/omlx
