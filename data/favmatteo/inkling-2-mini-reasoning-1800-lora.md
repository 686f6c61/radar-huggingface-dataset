# favmatteo/Inkling-2-Mini-Reasoning-1800-LoRA

## Resumen

Inkling-2-Mini-Reasoning-1800-LoRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Inkling-2-Mini de Unsloth, publicado por el usuario favmatteo. Su objetivo es mejorar el razonamiento matemático y la generación de código algorítmico en Python mediante un ajuste fino supervisado sobre 1.800 ejemplos procedentes de los datasets nvidia/OpenMathInstruct-2 y nvidia/OpenCodeInstruct.

El adaptador tiene rango 16 y alpha 16, con fuerza recomendada de 0,50, y se distribuye en dos formatos: el adaptador PEFT original en safetensors y una exportación GGUF en F16 de 17,52 MB (16,70 MiB). El modelo base debe descargarse por separado. La relevancia de esta ficha radica en que documenta un caso de ajuste fino ligero y reproducible con evaluación estadística rigurosa (554 preguntas emparejadas, test de McNemar con corrección de Holm), algo poco habitual en adaptadores comunitarios.

El adaptador está orientado a inglés, con licencia Apache 2.0, y su uso principal es la generación de texto con modo de razonamiento de bajo esfuerzo. No se dispone de información sobre el tamaño del modelo base ni sobre su arquitectura interna más allá de las referencias a capas de atención y proyecciones MoE en la configuración de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Inkling-2-Mini (arquitectura del base no disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (configuración de evaluación) |
| Tipos de cuantizacion | Base en 4-bit bitsandbytes (QLoRA); adaptador en safetensors y GGUF F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (F16, 17,52 MB / 16,70 MiB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Unsloth Inkling-2-Mini cuantizado en 4-bit con bitsandbytes, mediante ajuste fino supervisado solo sobre respuestas (response-only SFT). El LoRA tiene rango 16, alpha 16, dropout 0, sin sesgo y escalado estándar. Los módulos objetivo son las proyecciones lineales Q, K, V y output, además de la proyección de compuerta de salida de atención, distribuidas en 24 capas (120 capas LoRA en total según la comprobación de carga).

El conjunto de entrenamiento archivado contiene 900 ejemplos de OpenMathInstruct-2 y 900 de OpenCodeInstruct, con un split de validación separado de 100 ejemplos por fuente. Los ejemplos de matemáticas incluyen razonamiento y respuesta final; los de código son tareas algorítmicas con puntuación media de test upstream de 1,0. La preparación usó semilla 3408, deduplicación normalizada de preguntas y un filtro de entrada de 1.000 tokens sobre los ejemplos renderizados. La longitud de secuencia de entrenamiento fue de 1.024 tokens, con batch de un ejemplo por dispositivo, cuatro pasos de acumulación de gradiente y una GPU. Se entrenó una época (450 pasos de optimizador) con schedule lineal, 15 pasos de warmup, optimizador AdamW de 8 bits y learning rate inicial de 2e-5, con semilla 3407 y gradient checkpointing de Unsloth. Las versiones archivadas son PEFT 0.22.0, Transformers 5.24.0, TRL 1.15.0 y bitsandbytes 0.51.0.

## Capacidades

- Generación de texto en inglés con modo de razonamiento de bajo esfuerzo.
- Razonamiento matemático: problemas aritméticos y de competición (GSM8K, MATH-500).
- Generación de código Python algorítmico con evaluación funcional en contenedores Docker aislados.
- Razonamiento multi-paso evaluado en BBH (Big-Bench Hard).
- Conocimiento general evaluado en MMLU-Pro.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: no se mencionan visión, audio ni modo thinking explícito más allá de la referencia a "low reasoning effort" en la configuración de evaluación.

## Casos de uso

- Resolución de problemas matemáticos de nivel escolar y de competición: el adaptador mejora MATH-500 de 77,08% a 85,42% y GSM8K de 89,58% a 91,67% frente al base, por lo que es adecuado para tutores automáticos o generadores de soluciones paso a paso en inglés.
- Generación de código algorítmico en Python: con MBPP+ pass@1 de 78,18% frente al 74,03% del base, puede integrarse en pipelines que generen funciones con tests funcionales, siempre que se validen en contenedores aislados como en la evaluación.
- Razonamiento multi-paso en tareas de lógica y sentido común: la mejora en BBH (de 48,15% a 74,07%, con 14 aciertos emparejados adicionales y cero regresiones) lo hace útil para benchmarks internos de razonamiento y para tareas de planificación textual.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye informes de evaluación, análisis estadístico y configuración de inferencia, lo que permite reproducir el protocolo de confirmación con 554 preguntas emparejadas y test de McNemar.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 17,52 MB en GGUF F16 sobre un base cuantizado en 4-bit, puede añadirse a un servidor llama.cpp existente sin duplicar el peso del modelo base.
- Investigación sobre eficiencia de tokens: el adaptador reduce un 9,1% los tokens de finalización en el cribado y baja la media de tokens en BBH de 279,5 a 223,5, lo que resulta útil en escenarios con coste por token.
- Ajuste fino reproducible como plantilla: la configuración completa (semillas, hiperparámetros, versiones de librerías) sirve como referencia para otros equipos que quieran replicar un QLoRA sobre Inkling-2-Mini.

## Benchmarks y rendimiento

Resultados de confirmación local con 554 preguntas emparejadas, fuerza 0,50, decodificación greedy y contexto de 4.096 tokens, comparando el adaptador V2 con el mismo base GGUF y ajustes de generación:

| Benchmark | Base | V2 a 0,50 |
|---|---:|---:|
| MBPP+ pass@1 | 268/362 (74,03%) | 283/362 (78,18%) |
| GSM8K | 43/48 (89,58%) | 44/48 (91,67%) |
| MATH-500 | 37/48 (77,08%) | 41/48 (85,42%) |
| BBH | 26/54 (48,15%) | 40/54 (74,07%) |
| MMLU-Pro | 22/42 (52,38%) | 22/42 (52,38%) |

En BBH, V2 ganó 14 aciertos emparejados sin regresiones; el test exacto de McNemar de dos colas da p = 0,00183 ajustado por Holm sobre 15 comparaciones de confirmación, y fue la única comparación por debajo de 0,05 tras el ajuste. Los resultados de HumanEval y HumanEval+ con prompts previos conocidos de RunPod se reportan por separado y quedan excluidos de las 554 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; la evaluación usó el base GGUF `Inkling-2-Mini-UD-IQ3_XXS.gguf` con caché MoE de 6.500 MiB, 24 capas MoE en CPU (`--n-cpu-moe 24`) y todas las capas en GPU (`--gpu-layers all`).
- GPU recomendadas: no especificadas en la información disponible; la configuración de referencia usa una sola GPU con `--gpu-layers all` y descarga parte de las capas MoE a CPU.
- Cabe en GPU de consumo: no confirmado; la necesidad de 6.500 MiB de caché MoE más capas en GPU sugiere que no es trivial en GPUs de gama baja, pero no hay datos concluyentes.
- Opciones de despliegue: llama.cpp (build compatible con Inkling 2 Loop, build 13171, commit `368fbb730`), llama-server con `--lora-scaled`, y PEFT con Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`).
- Latencia y throughput: no disponibles. La evaluación usó `--parallel 1`, `--batch-size 512`, `--ubatch-size 512`, Flash Attention activado, KV en F16 y sin decodificación especulativa.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es frente al propio modelo base Inkling-2-Mini, cuyos resultados figuran en la tabla de benchmarks anterior: el adaptador mejora en cuatro de las cinco pruebas evaluadas y empata en MMLU-Pro.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Reasoning-1800-LoRA (V2) | No disponible | 4.096 tokens | Apache 2.0 | Hugging Face (66 descargas) |
| Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Hugging Face (Unsloth) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo con datos matemáticos y de código en inglés, es previsible un sesgo hacia esos dominios.
- Riesgo de alucinación: no cuantificado; los denominadores de precisión incluyen respuestas inválidas y timeouts, lo que indica que el modelo puede fallar en formatos esperados.
- Limitaciones de contexto e idioma: solo inglés y contexto de evaluación de 4.096 tokens; no hay datos sobre comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado antes de desplegar.
- El adaptador requiere el modelo base correcto (`unsloth/Inkling-2-Mini-unsloth-bnb-4bit` para PEFT o `unsloth/Inkling-2-Mini-GGUF` para llama.cpp); no es un modelo autónomo.
- La carga en PEFT exige una comprobación explícita de 120 capas LoRA V2; si el número no coincide, el script lanza un error.
- Los resultados de HumanEval y HumanEval+ con prompts previos de RunPod están excluidos del conjunto de confirmación y deben interpretarse con cautela.
- El análisis estadístico de McNemar se realizó después de la ejecución (post-hoc), lo que introduce un caveat metodológico.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La evaluación se hizo con decodificación greedy y bajo esfuerzo de razonamiento; el rendimiento con muestreo o mayor esfuerzo de razonamiento no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/favmatteo/Inkling-2-Mini-Reasoning-1800-LoRA
- Modelo base PEFT (bitsandbytes 4-bit): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Informe final de benchmarks: `evaluation/rapporto_24h.md` (en el repositorio)
- Análisis suplementario: `evaluation/analisi_integrativa.md` (en el repositorio)
- Resultados estadísticos: `evaluation/statistica_conferma.csv` (en el repositorio)
- Configuración de inferencia: `evaluation/inference_config.json` (en el repositorio)
- Dataset matemático: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset de código: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
