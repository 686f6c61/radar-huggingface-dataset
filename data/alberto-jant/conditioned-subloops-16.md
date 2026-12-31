# alberto-jant/Conditioned-Subloops-16

## Resumen

Conditioned Subloops 16 es un modelo de lenguaje experimental de tipo mixture-of-experts derivado de la familia Sparse Subloops 16, publicado por el usuario alberto-jant dentro del proyecto Parametro Golfo. Su propuesta técnica es un mecanismo de enrutado condicionado entre visitas repetidas de un mismo bloque (esquema ABABCDCD): el segundo router penaliza la selección del mismo experto que eligió el primero en la misma posición, mediante un término de softmax modificado con una señal stopgrad. El objetivo es estudiar si forzar diversidad de expertos entre visitas mejora la compresión de lenguaje medida en bits por byte (BPB).

El modelo tiene 109.305.588 parámetros únicos y 93.579.948 parámetros ejecutados por token, con cuatro bloques (A, B, C, D) visitados dos veces y un experto activo por visita. Los entrenamientos parten desde cero sobre el dataset rubenfb23/parametro-golfo-train (500.000 filas, contexto de 1000 tokens, sin repeticiones) y se comparan contra un control sin condicionamiento con la misma semilla y orden de datos. La métrica principal de la semilla 101 es una mejora de 0,000652 BPB en el corte de 500 M de tokens, que el propio autor señala como no concluyente a falta de replicación con otras semillas.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto reproducible (código alineado con un commit concreto) para estudiar el enrutado en arquitecturas moe con bloques repetidos y su efecto sobre la perplejidad, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts con bloques repetidos (esquema ABABCDCD) |
| Parametros totales | 109.305.588 |
| Parametros activos | 93.579.948 por token |
| Longitud de contexto | 1000 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenamiento y exportacion en BF16) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | No disponible para los pesos; codigo Apache-2.0 |
| Formato de pesos | safetensors (con custom_code y transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos en el que los bloques A, B, C y D se recorren dos veces (ABABCDCD). En cada bloque hay dos routers. El primer router recibe el gradiente de su ruta original; el segundo calcula `softmax(W2 h2 − λ stopgrad(p1))`, donde `p1` contiene las probabilidades del primer router en el mismo bloque y la misma posición. La selección top-1 conserva la probabilidad del experto elegido como factor multiplicativo de la salida. Los cuatro escalares `λ` (uno por bloque) se inicializan a cero, se agrupan con la escala AdamW (pico 0,008, sin weight decay) y aprenden a penalizar la reutilización del mismo experto entre visitas. El modelo deriva de Sparse Subloops 16 y del trabajo Cauce Léxico del proyecto Parametro Golfo.

El entrenamiento se hace desde cero con el mismo orden de datos y semilla que el control: 500.000 filas en orden, contexto 1000, sin repeticiones, hasta 20.000 pasos con 5 micro-lotes, exportando la EMA al 10, 25, 50, 75 y 100 %. El diagnóstico descarga solo los pesos safetensors de la revisión fija del control para comparar, nunca para inicializar. El presupuesto de cálculo del control se respeta añadiendo una reserva extra para el ajuste de logits y los cuatro parámetros `λ`. El alcance de cómputo se estima en 2,844333 × 10¹⁷ FLOPs, incluyendo bloques repetidos, un experto activo por visita, el ajuste de routers y la actualización de todos los expertos. La autoevaluación se hace con transformers 4.57.6, datasets 4.4.2 y lm_eval[hf] 0.4.13.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 1000 tokens.
- Modelado de lenguaje en lenguas peninsulares: es, ca, gl y eu.
- Mezcla de expertos con un experto activo por visita y enrutado condicionado entre la primera y la segunda visita de cada bloque.
- Reproducción experimental con forks variantes (control sin penalización, condicionado con `λ` aprendido, y versión anterior de la ruta).
- Exportación de EMA en cinco cortes (10, 25, 50, 75 y 100 %) para comparar estados intermedios.
- No disponible: tool calling, function calling, capacidades multimodales, audio o modo de razonamiento explícito.
- No disponible: soporte de agentes o razonamiento multi-paso documentado.

## Casos de uso

- Investigación de enrutado moe: usar el modelo como banco de pruebas para medir cómo una penalización entre visitas repetidas afecta la coincidencia top-1 entre expertos y la pérdida final, replicando el experimento con otras semillas.
- Reproducción de resultados de investigación: gracias a que el código apunta a un commit fijo y se usan versiones concretas de transformers, datasets y lm_eval, se puede replicar exactamente la curva de BPB del corte de 500 M de tokens.
- Estudio de diversidad de expertos por bloque: analizar la coincidencia entre visitas (de 14,77 % y 26,85 % en el control a 25,50 % y 22,94 % en el condicionado en A y B) para entender cuándo la diversidad forzada mejora o empeora el modelado.
- Línea base para fine-tuning de bajo coste en lenguas iberorrománicas: al tener ~93 M de parámetros activos y pesos safetensors compatibles con transformers, sirve como plataforma para experimentos de adaptación en es, ca, gl y eu.
- Evaluación de la interacción entre enrutado y compresión: el modelo permite medir directamente BPB frente al control en los cinco cortes EMA exportados, lo que sirve como protocolo de evaluación en otros experimentos de la serie Subloops.
- Docencia y divulgación sobre mixture-of-experts: el código reproducible y las métricas explícitas (coincidencia top-1, divergencia JS en nats por bloque) facilitan ilustrar conceptos de routing y stop-gradiente.
- No disponible: uso en atención al cliente, generación de código en producción, RAG o agentes, dado que no hay documentación de esas capacidades ni benchmarks estándar publicados.

## Benchmarks y rendimiento

El único benchmark reportado es la pérdida en BPB a lo largo del entrenamiento, semilla 101, comparando control (variante sub #163) y condicionado:

| Tokens | Control sub (#163) | Condicionado |
|---|---:|---:|
| 50 M | 1,261115 | 1,261127 |
| 125 M | 1,170582 | 1,172085 |
| 250 M | 1,124019 | 1,123590 |
| 375 M | 1,083861 | 1,083294 |
| 500 M | 1,036643 | 1,035991 |

Coincidencia top-1 y divergencia Jensen-Shannon por bloque en el último corte EMA (128.000 posiciones de entrenamiento por bloque):

| Bloque | λ | Coincidencia control | Coincidencia condicionada | JS condicionada (nats) |
|---|---:|---:|---:|---:|
| A | 0,2535 | 14,77 % | 25,50 % | 0,13790 |
| B | 0,9174 | 26,85 % | 22,94 % | 0,21341 |
| C | 1,3549 | 14,10 % | 13,21 % | 0,31807 |
| D | 1,7746 | 11,52 % | 13,93 % | 0,38785 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Cómputo de referencia: NVIDIA L4, 6,375 h de entrenamiento, 21.787 tokens/s, 6,636 GB de VRAM máxima.

## Requisitos de hardware

- Entrenamiento de referencia: NVIDIA L4 con BF16 y CUDA; 6,636 GB de VRAM máxima medidos en la ejecución reportada.
- Inferencia: no disponible como medición; por tamaño (~109 M parámetros totales, ~93,6 M activos) y formato safetensors BF16, el modelo cabe con holgura en cualquier GPU de consumo contemporánea (por ejemplo, RTX 3050/3060, RTX 4060 o superiores), aunque no hay cifras publicadas de VRAM estimada para inferencia.
- GPU recomendadas: L4 (la usada en entrenamiento) o cualquier GPU con soporte CUDA y BF16; puede ejecutarse en CPU, aunque no se han publicado cifras de latencia en ese caso.
- Despliegue: transformers 4.57.6 con custom_code, accelerate, safetensors, datasets 4.4.2 y lm_eval[hf] 0.4.13. No hay publicación de plantillas de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: solo se ha medido el entrenamiento (21.787 tokens/s en L4); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Conditioned Subloops 16 | 109,3 M totales; 93,6 M activos | 1000 | es, ca, gl, eu | Pesos: no disponible; codigo Apache-2.0 | BPB 1,035991 a 500 M tokens (semilla 101) |
| Control sub (#163) del proyecto Parametro Golfo | No disponible en detalle | 1000 | es, ca, gl, eu | Codigo Apache-2.0 | BPB 1,036643 a 500 M tokens (misma semilla) |
| Sparse Subloops 16 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos de la serie Subloops (variantes sub/condicionadas) | No disponible | 1000 | es, ca, gl, eu | Pesos: no disponible; codigo Apache-2.0 | No disponible fuera de las variantes reportadas |

La comparación significativa es contra el control del mismo proyecto con el mismo presupuesto de cómputo: la diferencia en BPB final es de 0,000652 a favor del condicionado, dentro de la variabilidad de una sola semilla. No hay resultados disponibles frente a modelos de tamaño comparable de otros proyectos.

## Limitaciones y advertencias

- El resultado de 0,000652 BPB de mejora se ha obtenido con una única semilla (101); el propio autor indica que requiere replicación con otras semillas.
- La coincidencia top-1 no baja en los bloques A y D frente al control (sube a 25,50 % y 13,93 %), por lo que el efecto de la penalización no es uniforme y puede estar mediado por cambios aprendidos en los logits.
- La evaluación se hace sobre bloques del primer corte de entrenamiento, no sobre un conjunto de test independiente; el propio README reconoce que el diagnóstico queda fuera del entrenamiento pero no hay un examen externo descrito.
- La ventana de contexto es de solo 1000 tokens, limitada para tareas largas o conversacionales.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K); la utilidad práctica fuera del experimento de routing no está documentada.
- Licencia de pesos no especificada en la información disponible; antes de un uso comercial sería necesario confirmarla con el autor.
- Tamaño de repo de 2,2 GB para ~109 M de parámetros sugiere versiones EMA o pesos duplicados, no cuantizaciones publicadas; no se documentan procesos de cuantización.
- No se documentan sesgos conocidos ni mitigaciones (RLHF, DPO); el modelo se entrena desde cero con un único dataset comunitario (rubenfb23/parametro-golfo-train).
- Uso previsto: investigación; no se recomienda como sistema de producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alberto-jant/Conditioned-Subloops-16
- Código reproducible (commit fijo): https://github.com/alberto-guilabert/parametro-golfo/commit/4b697fcd9eae5dd44db5800d77be2de64a8b6b5d
- Sparse Subloops 16 (pull request de origen): https://github.com/cervanteslabs/parametro-golfo/pull/162
- Cauce Léxico: https://github.com/EduardGilM/parametro-golfo/tree/ab20aa9bd5613e848d2ba54f68bcc8bc413c8627/cauce
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
