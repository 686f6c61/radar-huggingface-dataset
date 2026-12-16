# bench-labs/tinctura-v1

## Resumen

tinctura-v1 es un modelo de lenguaje causal de 96,2 millones de parámetros desarrollado por bench-labs y entrenado desde cero sobre 75.000 millones de tokens. Se trata de la receta de cagliostro-v3 (mismo autor) escalada a dos tercios del tamaño: misma arquitectura, mismos datos, mismo calendario de entrenamiento y mismo número de tokens, pero con 18 capas en lugar de 30. Es un modelo base (no instruido) orientado a generación de texto en inglés.

Su relevancia radica en que compite en la categoría de modelos por debajo de 100 millones de parámetros, un segmento donde el coste de inferencia es mínimo y resulta viable ejecutar el modelo en CPU o en GPU de gama baja. En el Open SLM Leaderboard obtuvo un índice de 20,81 en el momento de su publicación (segundo en su categoría, a 0,26 puntos de Rose-1.5-Medium) y un Intelligence Index actual de 18,76, por delante de Rose-1.5-Medium (17,76). La model card documenta con inusual detalle el proceso de entrenamiento, incluyendo una comparación paso a paso con cagliostro-v3 y un incidente en el data loader durante la fase de cooldown que obligó a repetirla.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y código personalizado (`custom_code`), lo que facilita su uso comercial y su integración en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (18 capas) |
| Parametros totales | 96.200.064 (96,2 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; la model card menciona evaluaciones en float32 y bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

tinctura-v1 es un transformer decoder-only denso de 18 capas y 96,2 millones de parámetros, entrenado desde cero (pretrained-from-scratch) sobre 75.000 millones de tokens en 762.939 pasos, con la tasa de aprendizaje decaída hasta cero. La arquitectura y el calendario son idénticos a los de cagliostro-v3, del mismo autor, salvo por el número de capas (18 frente a 30). No se han publicado en la información disponible detalles adicionales sobre dimensiones de atención, número de cabezas, normalización o activaciones.

El entrenamiento utiliza una mezcla de datasets públicos: HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/finemath, nvidia/OpenMathInstruct-2 y HuggingFaceTB/smoltalk. La model card indica que el cambio de mezcla de datos se produce a los 63,75B tokens, lo que se refleja en una caída brusca de la pérdida de entrenamiento (atribuida al cambio de datos, no a una mejora del modelo). La fase de cooldown (último 15 % del entrenamiento) se ejecutó dos veces: el primer intento sufrió un bug en el data loader que mezclaba lotes de la mezcla antigua con la nueva (se detectó una fuga del 20-44 % de lotes tras el cambio en 9 de 10 pruebas), y se corrigió reiniciando las colas de carga de datos por proceso. No se menciona el uso de RLHF, DPO ni instrucción posterior: el modelo es un base model.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base (sin ajuste de instrucciones).
- Razonamiento aritmético y matemático básico, evaluado mediante ArithMark-3 (38,40) y ArithMark-4 (31,00).
- Comprensión lectora y sentido común evaluados con HellaSwag (37,96), ARC-Easy (47,98), ARC-Challenge (25,77) y PIQA (65,61).
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- Soporte de tool calling / function calling: no disponible (modelo base, sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad ajustada; sus resultados en tareas de razonamiento se limitan a los benchmarks citados.
- Modo thinking, visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre escalado de modelos pequeños: tinctura-v1 sirve como punto de comparación controlado frente a cagliostro-v3, ya que ambos comparten receta y datos con distinto número de capas. Es útil para estudiar cómo afecta el tamaño al rendimiento en la fase de cooldown, donde el modelo pequeño ganó 1,4 puntos de índice frente a 4,6 del grande.
- Evaluación de técnicas de entrenamiento desde cero: al publicar el calendario completo (762.939 pasos, 75B tokens, LR decaída a cero) y los checkpoints intermedios comparados, permite reproducir experimentos de curriculum y mezcla de datos con un coste de cómputo reducido.
- Generación de texto en entornos con recursos limitados: con 96,2M de parámetros, el modelo cabe en CPU y en GPU de gama baja, lo que lo hace adecuado para prototipos de generación de texto en local sin infraestructura dedicada.
- Benchmarking de herramientas de evaluación: la model card documenta las comandos exactos de lm-evaluation-harness (backend `hf`) y el script oficial de ArithMark-3 en float32, por lo que el modelo puede usarse como caso de prueba para validar pipelines de evaluación reproducibles.
- Educación y demostraciones de LLM: su tamaño permite ejecutar el modelo en portátiles y explicar el ciclo completo de preentrenamiento (datos, pérdida, cooldown) con un modelo real y de licencia permisiva.
- Base para ajuste fino (fine-tuning) en tareas concretas de inglés: al ser un base model Apache 2.0, puede adaptarse con SFT a tareas específicas de clasificación, resumen o generación, partiendo de un modelo ya entrenado sobre 75B tokens.

## Benchmarks y rendimiento

Resultados zero-shot medidos sobre los pesos públicos con el backend `hf` de lm-evaluation-harness y el script oficial de ArithMark-3, ambos en float32:

| Benchmark | Metrica | Puntuacion |
|---|---|---:|
| HellaSwag | acc_norm | 37,96 |
| ARC-Easy | acc_norm | 47,98 |
| ARC-Challenge | acc_norm | 25,77 |
| PIQA | acc_norm | 65,61 |
| ArithMark-3 | acc_norm | 38,40 |
| Open SLM Index (en publicacion) | indice | 20,81 |
| ArithMark-4 (equipo del leaderboard) | acc_norm | 31,00 |
| Intelligence Index (tabla actual) | indice | 18,76 |

La model card advierte de que el harness de evaluación usado durante el entrenamiento tokeniza cada respuesta por separado de la pregunta y ejecutó ArithMark-3 en bfloat16, lo que produce diferencias de hasta 0,7 puntos respecto a la tabla anterior (20,77 de índice para el checkpoint final). Los números de la tabla son los comparables con el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 96,2M de parámetros, los pesos en float32 ocupan aproximadamente 385 MB y en bfloat16 unos 192 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo es ejecutable en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: la model card cita transformers con backend `hf` de lm-evaluation-harness y requiere `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con modelos del mismo segmento (<100M parámetros) según las cifras publicadas por el Open SLM Leaderboard:

| Modelo | Parametros | Index en publicacion | Intelligence Index actual | Licencia |
|---|---:|---:|---:|---|
| Rose-1.5-Medium | 98,2M | 21,07 | 17,76 | no disponible |
| tinctura-v1 | 96,2M | 20,81 | 18,76 | Apache 2.0 |
| Surjo-100m | 97,7M | 18,86 | 16,43 | no disponible |
| cRia-LM-75M | 75,7M | 18,06 | 16,35 | no disponible |
| Rose-Medium | 97,8M | 17,73 | 15,20 | no disponible |
| Surjo-50M | 53,8M | 16,40 | 13,86 | no disponible |

Frente a Rose-1.5-Medium (el líder en publicación), tinctura-v1 está por delante en ARC-Easy y PIQA, empatado en HellaSwag y por detrás en ARC-Challenge y ArithMark-3; la diferencia en ArithMark-3 (2,3 puntos) explica aproximadamente 0,55 puntos de índice con su peso de 0,65. Rose-1.5-Medium fue entrenado con unos 100B tokens según su model card, frente a 75B de tinctura-v1.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene formatos de conversación; requiere fine-tuning o prompting específico para tareas aplicadas.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación elevado por su tamaño y por ser un modelo base entrenado sin RLHF ni DPO; no debe usarse en producción para tareas factuales sin verificación.
- Los resultados en razonamiento matemático (ArithMark-3: 38,40; ArithMark-4: 31,00) y en ARC-Challenge (25,77) son bajos en términos absolutos, lo que limita su uso en tareas que exijan razonamiento complejo.
- La longitud de contexto no está documentada en la información disponible, por lo que no se puede garantizar el rendimiento en secuencias largas.
- La model card documenta un incidente en el data loader durante la primera ejecución del cooldown (fuga de lotes de la mezcla antigua), corregido en la segunda ejecución; los pesos publicados corresponden a la ejecución corregida, pero conviene tenerlo en cuenta al reproducir el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el código personalizado (`custom_code`) debe revisarse antes de integrarlo en producción.
- El tamaño del repositorio (54,7 GB) es desproporcionado para los 96,2M de parámetros del modelo, probablemente por los checkpoints y artefactos de entrenamiento incluidos; conviene seleccionar solo los archivos de pesos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/tinctura-v1
- cagliostro-v3 (modelo de referencia del mismo autor): https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Video de la model card: https://huggingface.co/bench-labs/tinctura-v1/resolve/main/tinctura-v1.mp4
