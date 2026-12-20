# namuax/Xster-Loop-1.7B-15B-R1-cm

## Resumen
Xster-Loop-1.7B-15B-R1-cm es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por el usuario namuax como **control de investigación** del modelo Xster-Loop-1.7B-10B. Se trata de un retrofit del modelo base Qwen/Qwen3-1.7B-Base en el que un bloque contiguo de capas decoder intermedias (capas 7 a 20, 14 capas) se sustituye por un único bloque compartido que puede ejecutarse repetidamente `r` veces, junto con conexiones hiper-conexiones multi-flujo (mHC) en el límite del bucle.

La diferencia clave con el modelo looped original es que este control se entrenó exclusivamente con `r=1`, pero consumiendo el mismo presupuesto de cómputo de entrenamiento que el modelo con bucle (58.948 pasos, 15.500 millones de tokens de FineWeb-Edu). Su propósito es separar el efecto de la recurrencia en profundidad del efecto del cómputo de entrenamiento adicional en comparaciones experimentales.

Es relevante ahora porque permite a investigadores aislar variables en arquitecturas de transformer recurrente sin necesidad de entrenar desde cero, aprovechando pesos preentrenados de Qwen3-1.7B-Base y manteniendo compatibilidad con la librería `transformers` (requiere `trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con bloque compartido recurrente (looped-transformer) y mHC (multi-stream hyper-connections) |
| Parametros totales | 1.720.575.000 (1,72B) + 24 escalares mHC |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; parámetros mHC en FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo reemplaza las capas decoder 7 a 20 del Qwen3-1.7B-Base por un único bloque compartido que se ejecuta `r` veces. En el límite del bucle se añaden conexiones mHC: el estado oculto se copia en 4 flujos, cada pasada lee una mezcla ponderada de flujos y escribe su incremento mediante una matriz de mezcla normalizada con Sinkhorn. Con `r=1` y los valores iniciales de mHC, el bloque equivale exactamente al modelo original, de modo que el entrenamiento parte de los pesos preentrenados de Qwen3 (retrofit, no entrenamiento desde cero). Cada pasada del bucle usa sus propias ranuras de KV-cache. Los parámetros mHC (`res`, `pre`, `post`) se mantienen en FP32; el resto en BF16.

El entrenamiento se realizó sobre la primera parte de FineWeb-Edu 100BT (misma distribución que `sample-10BT`), 15.500 millones de tokens con secuencia de 2.048 y 262.144 tokens por paso. Se ejecutaron 58.948 pasos (37.769 × 1,561, el ratio de FLOPs de entrenamiento del currículum 1·2·4 del modelo looped, incluyendo atención), siempre con `r=1`. Optimizador AdamW con lr 3e-5 (1e-2 para parámetros mHC), 500 pasos de warm-up y precisión mixta BF16 con FSDP2 sobre NVIDIA B300.

## Capacidades
- Generación de texto autoregresiva en inglés (modelo base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general evaluados con benchmarks tipo ARC, PIQA, WinoGrande, HellaSwag y MMLU.
- Resolución de problemas matemáticos básicos (GSM8K con exact match estricto).
- Capacidad de ejecutar el bloque recurrente con distinto número de pasadas mediante `model.set_loops(r)`, aunque solo se entrenó con `r=1`.
- Compatibilidad con generación greedy con y sin KV-cache (resultados idénticos según el autor).
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente entrenadas específicamente.
- Capacidad multilingüe limitada: solo inglés en entrenamiento; se reportan métricas en coreano (KMMLU, HAE-RAE) como referencia comparativa.

## Casos de uso
- **Investigación sobre transformers recurrentes**: sirve como línea base de control para medir cuánto del rendimiento del modelo looped proviene de la recurrencia frente al cómputo extra de entrenamiento, ejecutando ambos con el mismo presupuesto de FLOPs.
- **Estudios de retrofit de modelos preentrenados**: permite analizar cómo se comporta un modelo Qwen3-1.7B-Base cuando se le sustituye un bloque de capas por uno compartido con mHC, partiendo de pesos preentrenados y sin entrenar desde cero.
- **Evaluación de arquitecturas con hyper-connections**: los parámetros mHC en FP32 y la matriz Sinkhorn hacen del modelo un banco de pruebas para estudiar flujos de estado oculto y su efecto en tareas de razonamiento.
- **Generación de texto en inglés para experimentos de laboratorio**: con 2.048 tokens de contexto, es adecuado para completar prompts cortos y medias de evaluación controladas (arc_easy, piqa, hellaswag) en pipelines de lm-evaluation-harness.
- **Comparación de currículums de entrenamiento**: al haberse entrenado con 15.500 millones de tokens y 58.948 pasos, permite contrastar el efecto de distintos regímenes de cómputo sobre el mismo modelo base.
- **Validación de implementaciones de KV-cache en bloques recurrentes**: el autor confirma que la generación greedy con y sin KV-cache produce tokens idénticos, lo que lo convierte en un caso de prueba para implementaciones propias de atención con ranuras de caché por pasada.
- **Reproducción de experimentos académicos**: licencia Apache-2.0 y pesos safetensors de 3,4 GB facilitan la réplica en entornos de investigación con una sola GPU.

## Benchmarks y rendimiento

| Modelo | r | arc_easy | arc_challenge | piqa | winogrande | hellaswag | mmlu | gsm8k | kmmlu | haerae | EN avg | KO avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Xster-Loop-1.7B-15B-R1-cm (este modelo) | 1 | 75,0 | 48,3 | 74,9 | 64,9 | 65,9 | 56,8 | 53,5 | 30,4 | 32,8 | 62,7 | 31,6 |
| Qwen3-1.7B-Base | 1 | 68,6 | 44,9 | 75,5 | 64,4 | 66,4 | 60,4 | 67,6 | 35,5 | 46,7 | 64,0 | 41,1 |
| Xster-Loop-1.7B-10B (modelo looped) | 4 | 75,6 | 50,1 | 76,2 | 66,5 | 67,5 | 58,7 | 60,3 | 22,4 | 35,7 | 65,0 | 29,0 |

Métricas: acc_norm para ARC/PIQA/HellaSwag/HAE-RAE, acc para WinoGrande/MMLU/KMMLU, exact match estricto para GSM8K (en %). EN avg = media de las siete primeras tareas; KO avg = media de KMMLU y HAE-RAE. Evaluado con lm-evaluation-harness (prompts y shots por defecto, batch 32, longitud máxima 4.096, BF16, conjuntos de test completos).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,4 GB en BF16 para los pesos (tamaño del repo); con cuantización a 8 bits o 4 bits podría reducirse, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 en contexto corto; el entrenamiento se realizó en NVIDIA B300 con FSDP2.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores en BF16; en GPUs de 8 GB puede requerir cuantización o carga en FP16/8 bits.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con transformers 5.25). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI; el bloque recurrente está definido en `modeling_loop_qwen3.py` del repositorio, por lo que la integración en otros motores requeriría portar dicho código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Xster-Loop-1.7B-15B-R1-cm | 1,72B | 2.048 | Apache-2.0 | en | Control con `r=1`; EN avg 62,7; KO avg 31,6 |
| Qwen3-1.7B-Base | 1,72B | no disponible en la ficha | Apache-2.0 (modelo base) | multilingüe (según Qwen3) | Referencia base; EN avg 64,0; KO avg 41,1 |
| Xster-Loop-1.7B-10B | 1,72B | 2.048 | Apache-2.0 (según ficha) | en | Modelo looped con `r=4`; EN avg 65,0; KO avg 29,0 |

El modelo de control rinde por debajo del Qwen3-1.7B-Base en MMLU (56,8 frente a 60,4) y GSM8K (53,5 frente a 67,6), pero por encima en arc_easy (75,0 frente a 68,6) y arc_challenge (48,3 frente a 44,9). Frente al modelo looped Xster-Loop-1.7B-10B, el control queda ligeramente por debajo en la mayoría de tareas inglesas, lo que permite atribuir parte de la mejora del looped a la recurrencia y no solo al cómputo adicional.

## Limitaciones y advertencias
- Diseñado exclusivamente para comparaciones de investigación; debe usarse con `r=1` porque nunca se entrenó con otros valores de bucle.
- Entrenamiento solo en inglés y con contexto de 2.048 tokens; no es adecuado para tareas multilingües ni para contextos largos.
- Es un modelo base preentrenado sin ajuste de instrucciones ni alineación de seguridad; puede generar contenido inapropiado o incorrecto.
- Riesgo de alucinación propio de un modelo de 1,7B sin RLHF; no debe usarse en producción sin salvaguardas.
- Requiere `trust_remote_code=True` para cargar el bloque recurrente definido en `modeling_loop_qwen3.py`; conviene revisar dicho código antes de ejecutarlo en entornos sensibles.
- Licencia Apache-2.0 heredada del modelo base, con obligaciones de atribución y aviso de cambios.
- No se han publicado versiones cuantizadas ni benchmarks de latencia/throughput.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/namuax/Xster-Loop-1.7B-15B-R1-cm
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo looped de referencia (Xster-Loop-1.7B-10B): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
