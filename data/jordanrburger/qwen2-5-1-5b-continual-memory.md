# jordanrburger/qwen2.5-1.5b-continual-memory

## Resumen

Qwen2.5-1.5B continual memory es un checkpoint experimental publicado por jordanrburger que parte de Qwen/Qwen2.5-1.5B-Instruct y le acopla un sistema de memoria asociativa externa denominado OnlineSlotDAM, con una variante de cuantización ternaria con umbralización tipo spiking (Ternary-Spike). El objetivo no es mejorar las capacidades base del modelo, sino permitir la edición y actualización de hechos almacenados en una memoria lateral sin reentrenar los pesos del transformer, siguiendo la estela de trabajos como GRACE, Larimar, SERAC, WISE, MEMOIR, ROME o Transformer-Patcher.

El propio autor presenta el resultado principal como negativo: en comparaciones preregistradas de 1k y 5k hechos, un recuperador basado en embeddings con deduplicación por valor más reciente supera a OnlineSlotDAM en correcciones (74,4 % frente a 67,9 % a 1k; 68,7 % frente a 62,8 % a 5k), ganando en 9 de 10 semillas. El checkpoint mantiene ventajas estrechas en escenarios sin tokens de prompt ni índice en tiempo de consulta, y en métricas sintéticas de primer token, pero falla en respuestas multitoken sin decodificación de seguimiento.

Es, por tanto, un artefacto de investigación sobre memorias externas y edición de modelos, no un modelo listo para producción. Su interés radica en la documentación rigurosa de límites, ablaciones y condiciones de frontera, más que en el rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con memoria asociativa externa OnlineSlotDAM y cuantización ternaria con umbralización tipo spiking |
| Parametros totales | 1.500 millones (modelo base); parametros de la memoria externa: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Ternaria con signo sobre el 30 % superior de las claves (K_s=96/320, K_r=460/1536, K_v=460/1536); índices de 2 bits para claves cuantizadas; el resto de componentes de slot en float |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros, y le añade una memoria asociativa externa por slots (OnlineSlotDAM) que almacena pares clave-valor fuera de los pesos. La escritura en memoria se realiza mediante un módulo KeyNet entrenado durante 1.500 pasos sobre 9 relaciones sintéticas disjuntas (600 personas sintéticas generadas a partir de aproximadamente 1,36 × 10^13 pares de sílabas), usando contraste InfoNCE sobre el último token más un margen de prosa, sin etiquetas de span de sujeto en entrenamiento ni inferencia. Los umbrales se ajustaron en VAL_SEED=200 (relaciones vehicle, drink, teacher) y se congelaron para las semillas de test 0 a 4 (city, job, pet).

La innovación técnica central es la cuantización ternaria con signo sobre el 30 % superior de las activaciones residuales H[27], que elimina la cola de interferencia entre relaciones observada en la variante float (REL c_cross pasa de +0,1449 a −0,0106) y eleva el recall restringido en +4,4 puntos (71,4 % frente a 66,9 %). Se emplea además error feedback con umbralización (Spike-PESP) y un guard_mode por evaluación que actúa como cuantización de signo por coordenada. La memoria se sitúa en la línea de memorias laterales externas tipo GRACE, Larimar, SERAC, MEMOIR, WISE, kNN-LM, Fast Weight Programmers, Titans, Modern Hopfield, Transformer-Patcher y ROME.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-1.5B-Instruct (capacidades base del modelo original).
- Almacenamiento y recuperación de hechos en memoria externa con actualización de valores por slot, sin modificar los pesos del transformer.
- Corrección de hechos almacenados: la memoria puede sobrescribir valores previos para un par (persona, relación) dado.
- Recall de paráfrasis no vistas en métricas sintéticas de primer token (73,9 % con Ternary-Spike por defecto, frente a 73,5 % de Float-Delta).
- Retención tras streaming: 72,4 % de recall tras 16k tokens en streaming (97,9 % de retención) en el ámbito sintético evaluado.
- Neutralidad sobre prosa no relacionada antes del stream T3 (KL = 0,00000 en 5 de 5 semillas).
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (se heredaría, en su caso, del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: memoria asociativa externa, edición de hechos, cuantización ternaria con umbralización tipo spiking; no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre memorias laterales externas: el checkpoint sirve como banco de pruebas reproducible para comparar OnlineSlotDAM frente a recuperadores por embeddings con deduplicación, en escenarios de 1k y 5k hechos y con semillas preregistradas.
- Edición de hechos sin reentrenamiento: actualizar el valor asociado a un par (persona, relación) escribiendo en el slot correspondiente, útil en prototipos donde no se quiere tocar los pesos del transformer.
- Evaluación de cuantización ternaria en memorias asociativas: comparar Ternary-Spike frente a Float-Delta en recall restringido y en interferencia entre relaciones, con métricas de cola cruzada (REL c_cross).
- Escenarios sin tokens de prompt ni índice en consulta: cuando el coste de añadir 12–56 tokens de contexto de recuperación es prohibitivo, la memoria añade 0 tokens y supera al prompting de recencia sin deduplicar en +23–41 puntos en correcciones.
- Estudio de fugas de información y localidad: analizar cómo el gate se abre sobre prosa no relacionada tras streaming de 16k tokens y cómo afecta a sondas de relaciones no almacenadas.
- Reproducción de resultados negativos: usar el repositorio y el Space interactivo para replicar las baselines y entender en qué condiciones la memoria externa pierde frente a recuperación clásica.
- Docencia y formación: ilustrar las diferencias entre memorias externas, edición de modelos y recuperación por embeddings con un caso documentado con métricas y condiciones de frontera.

## Benchmarks y rendimiento

| Metrica | Ternary-Spike | Float-Delta | Recuperador embeddings (dedup) | Notas |
|---|---|---|---|---|
| Exact match en correcciones, 1k hechos | 67,9 % | no disponible | 74,4 % | −6,5 pts frente a recuperador |
| Exact match en correcciones, 5k hechos | 62,8 % | no disponible | 68,7 % | −5,9 pts frente a recuperador |
| Paráfrasis difíciles, 1k (memoria) | 43,5 % | no disponible | 57,2 % (sin gate) / 31,1 % (con gate) | −13,6 pts frente a recuperador sin gate |
| Recall de paráfrasis no vistas (primer token, seeds 0-4) | 73,9 % | 73,5 % | no disponible | Métrica sintética de primer token |
| Recall tras 16k tokens en streaming | 72,4 % (retención 97,9 %) | no disponible | no disponible | Métrica sintética de primer token |
| KL sobre TinyStories antes de T3 | 0,00000 | no disponible | no disponible | 5 de 5 semillas |
| KL sobre prosa no relacionada tras T3 | 0,11 | 0,37 | no disponible | Neutralidad rota tras streaming |
| Recall restringido (ranking) | 71,4 % | 66,9 % | 87,2 % (BM25 gated top-3) | +4,4 pts de Ternary sobre Float |
| Exact match multitoken (nombres de perro inventados) | 16–18 % | no disponible | 76–85 % (primer token) | Falla sin decodificación de seguimiento |
| Exact match multitoken con chain_bias (F8) | 67,4 % | no disponible | no disponible | Aumenta fugas (57,3 % closed / 81,1 % name) |
| Fugas en sondas de relación no almacenada (solo sujeto) | 32 % (closed) / 75 % (name) | no disponible | no disponible | Tras streaming de prosa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en fp16 requiere aproximadamente 3 GB de pesos; en cuantización de 4 bits, alrededor de 1 GB. La memoria externa añade overhead no cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles con el modelo base.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 en adelante con cuantización, y en RTX 4090 sin problemas en fp16.
- Opciones de despliegue: el checkpoint se distribuye en safetensors con librería pytorch; para servir el modelo base se puede usar vLLM, TGI, llama.cpp u Ollama, pero la integración de OnlineSlotDAM requiere el código del repositorio del autor, no disponible como plugin estándar.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B continual memory | 1.500 M | no disponible | Memoria externa OnlineSlotDAM + cuantización ternaria | MIT | Hugging Face (128 descargas) |
| Qwen2.5-1.5B-Instruct | 1.500 M | no disponible | Transformer decoder-only estándar | Apache 2.0 (modelo base original) | Hugging Face |
| Recuperador por embeddings con dedup (baseline del autor) | no aplica | no aplica | Recuperación externa + deduplicación por valor reciente | no disponible | Implementación del autor en el repositorio |
| GRACE / Larimar / SERAC (línea de memorias laterales) | variable | no disponible | Memorias externas y edición de modelos | variable | Papers y repositorios académicos |

La comparativa directa con modelos de la misma categoría (memorias laterales) no está disponible con métricas homogéneas en la información proporcionada; el propio autor reporta que el recuperador por embeddings con dedup supera a la memoria en la mayoría de escenarios evaluados.

## Limitaciones y advertencias

- Resultado principal negativo: en correcciones, el recuperador por embeddings con deduplicación supera a OnlineSlotDAM en 1k y 5k hechos, con ventaja en 9 de 10 semillas.
- Fallo en respuestas multitoken: el exact match en texto generado cae a 16–18 % en nombres de perro inventados (frente a 76–85 % en primer token), porque la inyección de lectura se repite en múltiples posiciones; las respuestas de un solo token no se ven afectadas.
- Neutralidad y localidad rotas tras streaming: el KL = 0,00000 solo se mantiene antes del stream T3 de 16k tokens; después, la prosa no relacionada muestra KL de 0,37 (float) y 0,11 (ternaria), el gate se abre hasta en un 18 % de tokens de prosa y las sondas de relación no almacenada filtran valores en un 32 % (closed) y un 75 % (name) para personas almacenadas.
- Fugas en seguimiento: fijar la cadena de tokens almacenada (F8 chain_bias) eleva el exact match de nombres de perro de 12,6 % a 67,4 %, pero amplifica las fugas (57,3 % closed / 81,1 % name); añadir una clave de relación entrenada (F9 cb_rk) reduce las fugas closed al 6,8 %, pero deja las de name en 68,3 % y el KL post-T3 en 0,184.
- Ámbito sintético: el recall se evalúa en mundos sintéticos de 240 personas y 3 relaciones, almacenando solo el primer token de la respuesta; no cubre spans multitoken ni benchmarks abiertos.
- Compresión matizada: la afirmación de "16× más pequeño" (índices de 2 bits) se aplica solo a las claves de slot cuantizadas; cada slot sigue almacenando Kr0, V y Res en float.
- Idiomas: solo inglés según la model card.
- Licencia MIT: permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan su uso en producción sin validación adicional.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base Qwen2.5-1.5B-Instruct presenta los sesgos y riesgos habituales de los modelos de su tamaño.
- Sesgos conocidos: no documentados específicamente en la información proporcionada; se heredan los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- Repositorio GitHub: https://github.com/jordanrburger/onlineslotdam
- Informe técnico: https://github.com/jordanrburger/onlineslotdam/blob/main/docs/technical-report.md
- Space interactivo: https://huggingface.co/spaces/jordanrburger/onlineslotdam-report
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GRACE (paper): https://arxiv.org/abs/2211.11031
- Larimar (paper): https://arxiv.org/abs/2403.11901
- MEMOIR (paper): https://arxiv.org/abs/2506.07899
- SERAC (paper): https://arxiv.org/abs/2206.06520
- WISE (paper): https://arxiv.org/abs/2405.14768
- kNN-LM (paper): https://arxiv.org/abs/1911.00172
- Fast Weight Programmers (paper): https://arxiv.org/abs/2102.11174
- Titans (paper): https://arxiv.org/abs/2501.00663
- Modern Hopfield (paper): https://arxiv.org/abs/2008.02217
- Transformer-Patcher (paper): https://arxiv.org/abs/2301.09785
- ROME (paper): https://arxiv.org/abs/2202.05262
