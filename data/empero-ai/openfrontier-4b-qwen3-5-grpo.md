# empero-ai/OpenFrontier-4B-Qwen3.5-GRPO

## Resumen

OpenFrontier-4B-Qwen3.5-GRPO es un ajuste fino completo de Qwen3.5-4B publicado por Empero (empero.ai/empero.org) el 26 de diciembre de 2026, entrenado sobre el dataset OpenFrontier-10K mediante SFT, DPO y GRPO offline. Se trata de la tercera iteracion de la familia OpenFrontier-4B-Qwen3.5 (SFT, DPO y GRPO), pensada como experimento de investigacion para medir que aporta un release muy mediatico cuando se evalua con rigor, no como un modelo listo para produccion.

El modelo parte de huihui-ai/Huihui-Qwen3.5-4B-abliterated (una version de Qwen3.5-4B con los rechazos eliminados) y conserva la arquitectura Qwen3.5 con 4.539.265.536 parametros en bf16. Se distribuye en formato Transformers (safetensors) y en una variante GGUF, con 262.144 tokens de contexto nativo, aunque Empero solo ha validado respuestas de hasta 32.768 tokens y exclusivamente en texto.

Su relevancia es doble: por un lado documenta de forma transparente resultados negativos (GRPO y DPO no mejoran la precision del checkpoint SFT en matematicas) y, por otro, sirve como caso de estudio sobre metodologia de evaluacion, dado que el rendimiento aparente del modelo base cambia drasticamente segun los parametros de muestreo empleados. Es un modelo solo para investigacion, sin entrenamiento de seguridad adicional, y con una licencia propia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model basado en Qwen3.5 (ruta de texto de un modelo vision-lenguaje) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; validado hasta 32.768 tokens en respuestas |
| Tipos de cuantizacion | bf16 (safetensors); versiones cuantizadas en la repo GGUF (OpenFrontier-4B-Qwen3.5-GRPO-GGUF); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | empero-research-license-1.0 (denominada "other" en Hub) |
| Formato de pesos | safetensors (bf16) y GGUF (repo separada) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 4B parametros derivado de Qwen3.5-4B, en concreto de la variante abliterated de huihui-ai (revision `5581467dfd52`). Se trata de la ruta de texto de un modelo vision-lenguaje original; la torre de vision se congelo durante el entrenamiento, por lo que la entrada de imagen deberia comportarse igual que en el modelo origen, aunque Empero solo ha evaluado texto. El ajuste fue completo (full fine-tune, sin adaptadores) y el resultado son pesos bf16 en safetensors.

El entrenamiento siguio la receta recomendada por el dataset OpenFrontier-10K: SFT seguido de DPO y de GRPO offline, aplicado unicamente a los ejemplos del dataset que muestran el razonamiento completo (la mayoria del dataset original contiene razonamientos incompletos). El paso de filtrado de ejemplos llevo al checkpoint SFT de 49/128 a 81/128 en MATH-500 (p < 0,001) respecto a entrenar con el dataset completo; sin embargo, una ejecucion de control con ejemplos aleatorios en el mismo numero de pasos obtuvo 298/500 frente a 311/500 de los seleccionados (p = 0,26), por lo que el beneficio de la seleccion no queda demostrado de forma concluyente. No se aplico entrenamiento de seguridad adicional y el modelo hereda la eliminacion de rechazos (abliteration) de su modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo razonamiento (etiquetas think) propio de Qwen3.5.
- Razonamiento matematico y resolucion de problemas tipo MATH-500, aunque con precision inferior al modelo origen (79/128 frente a 56/128 con los parametros recomendados por Empero, o 449/500 frente a 333/500 del SFT con los mejores parametros probados para cada modelo).
- Capacidad de entrada de imagen (image-text-to-text) heredada del modelo base; la torre de vision esta congelada y no ha sido evaluada por el autor.
- Generacion de codigo y uso de herramientas: no documentada explicitamente en la informacion disponible.
- Soporte multilingue: limitado al ingles segun la model card.
- Capacidades especiales: modelo abliterated (sin mecanismos de rechazo entrenados) destinado a investigacion.

## Casos de uso

- Investigacion sobre post-entrenamiento (SFT/DPO/GRPO): sirve como punto de comparacion reproducible para medir el efecto de cada etapa sobre un dataset de razonamiento, con checkpoints intermedios disponibles (SFT, DPO y GRPO) en la misma familia.
- Estudios de robustez y sesgos: al ser una version abliterated sin entrenamiento de seguridad, es util para investigar comportamientos de modelos sin refuerzo de rechazo en entornos controlados de laboratorio.
- Evaluacion de estilos de decodificacion: el caso de MATH-500 de la model card demuestra que los parametros de muestreo (temperature, top_p, top_k, presence_penalty) pueden cambiar la precision del modelo base de forma drastica (56/128 frente a 478/500 completados), lo que lo convierte en un caso de estudio metodologico.
- Analisis de eficiencia en tokens de razonamiento: el checkpoint SFT y el GRPO generan medianas de 1.205-1.276 tokens por problema frente a 6.116 del modelo origen con parametros recomendados, un regimen relevante para estudiar razonamiento corto frente a razonamiento largo.
- Entorno de prototipado local: con 4B parametros y una repo GGUF, cabe en GPUs de consumo para experimentos de evaluacion en un solo nodo o un ordenador personal.
- Ablacion del efecto del filtrado de datos: comparando los checkpoints OpenFrontier (entrenados sobre ejemplos completos) con las ejecuciones de dataset completo no publicadas en la model card, se puede estudiar cuantitativamente el impacto del filtrado de razonamiento incompleto.

No se recomienda para matemáticas en producción: la model card indica explicitamente que para eso se use el modelo origen.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los problemas de MATH-500, una muestra por problema, limite de 32.768 tokens, ejecutados en vLLM por Empero el 26 de diciembre de 2026.

Tabla 1: 500 problemas de MATH-500, configuraciones probadas por el autor.

| Checkpoint | Configuracion | Aciertos | Terminados | Aciertos si termina | Mediana tokens |
|---|---|---:|---:|---:|---:|
| Modelo origen (Qwen3.5-4B abliterated) | Recomendada por Qwen | 449 | 478 | 94% | 6.116 |
| Modelo origen | De Empero | 287 | 295 | 97% | 12.004 |
| OpenFrontier-4B-Qwen3.5-SFT | De Empero | 333 | 399 | 83% | 1.205 |
| OpenFrontier-4B-Qwen3.5-SFT | Recomendada por Qwen | 239 | 496 | 48% | 1.661 |

Parametros Qwen: temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5. Parametros Empero: temperature=0.6, top_p=0.95, top_k=50.

Tabla 2: 128 problemas de MATH-500, una muestra por problema, limite de 8.192 tokens, temperature=0.6, top_p=0.95, top_k=50 (parametros de Empero).

| Checkpoint | Aciertos | Terminados | Aciertos si termina | Mediana tokens |
|---|---:|---:|---:|---:|
| Modelo origen | 56 | 56 | 100% | 8.192 |
| OpenFrontier-4B-Qwen3.5-SFT | 81 | 99 | 82% | 1.251 |
| OpenFrontier-4B-Qwen3.5-DPO | 79 | 100 | 79% | 1.177 |
| OpenFrontier-4B-Qwen3.5-GRPO (este) | 79 | 103 | 77% | 1.276 |
| Dataset completo tras SFT (no publicado) | 49 | 114 | 43% | 337 |
| Dataset completo tras DPO (no publicado) | 54 | 121 | 45% | 322 |
| Dataset completo tras GRPO (no publicado) | 47 | 118 | 40% | 348 |

Segun el autor, GRPO y DPO no producen ninguna mejora medible en matematicas sobre el checkpoint SFT (81 frente a 79 en 128 problemas), y el modelo origen, bien configurado, supera ampliamente a este checkpoint (449 frente a 333 en 500 problemas, p < 0,001). No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9 GB solo para pesos (4.539.265.536 parametros a 2 bytes), mas cache KV para contexto largo; la repo completa ocupa 9,1 GB.
- VRAM estimada con GGUF cuantizado: reducible a rangos de 3-5 GB en cuantizaciones de 4-8 bits, aunque las cuantizaciones concretas disponibles no estan detalladas en la informacion proporcionada.
- GPU recomendadas: apta para GPUs de consumo como RTX 4090 (24 GB) e incluso menores con cuantizacion; para contexto completo de 262.144 tokens se requiere mucha cache KV y cabe mejor en A100 40/80 GB o H100.
- Cabe en consumer GPU: si, en bf16 en GPUs de 16 GB o superiores, y con cuantizacion en GPUs de 8 GB o menos.
- Opciones de despliegue: vLLM (usado por el autor para los benchmarks), Hugging Face Transformers con soporte de arquitectura Qwen3.5, llama.cpp y Ollama mediante la repo GGUF.
- Latencia y throughput estimados: no disponibles como cifras de throughput; la model card solo informa de medianas de tokens por respuesta (1.276 en el caso GRPO) y de la ejecucion en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128, config autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Qwen3.5-GRPO (este) | 4B | 262.144 | 79/128 | empero-research-license-1.0 | HF (safetensors y GGUF) |
| OpenFrontier-4B-Qwen3.5-SFT | 4B | 262.144 | 81/128 | empero-research-license-1.0 | HF (safetensors y GGUF) |
| OpenFrontier-4B-Qwen3.5-DPO | 4B | 262.144 | 79/128 | empero-research-license-1.0 | HF (safetensors y GGUF) |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated (modelo origen) | 4B | 262.144 | 56/128 (config Empero); 449/500 con config Qwen | no disponible | HF |
| Qwen/Qwen3.5-4B (modelo original) | 4B | 262.144 | no disponible en la informacion proporcionada | no disponible | HF |

La diferencia clave frente a los checkpoints hermanos es que el GRPO tiene un mayor numero de respuestas completadas (103 frente a 99 del SFT y 100 del DPO), pero una precision muy similar. Frente al modelo origen, la advertencia principal es que su rendimiento depende mucho de los parametros de muestreo: con los recomendados por Qwen alcanza 449/500, mientras que con los de Empero cae a 56/128.

## Limitaciones y advertencias

- Modelo de investigacion sin entrenamiento de seguridad: es una version abliterated y no se ha aplicado RLHF/DPO de seguridad; no debe desplegarse sin evaluacion y salvaguardas propias.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; la model card solo mide matematicas.
- Peor en matematicas que el modelo origen: 333/500 del SFT frente a 449/500 del modelo origen con sus parametros recomendados; el propio autor recomienda usar el modelo origen para matemáticas.
- DPO y GRPO no aportan mejoria medible sobre SFT en la tarea evaluada (79 frente a 81 de 128), por lo que este checkpoint no es la opcion natural de partida.
- Sensibilidad alta a los parametros de decodificacion: con configuraciones suboptimas el modelo origen y los checkpoints pierden decenas de puntos de precision.
- Idioma: solo ingles documentado; no hay evaluacion multilingue.
- Contexto: 262.144 tokens nativos, pero solo validado hasta 32.768 en respuestas.
- Vision: torre congelada y no evaluada; el comportamiento con imagen es una extrapolacion del modelo origen.
- Licencia: empero-research-license-1.0, orientada a investigacion; revisar restricciones de uso comercial antes de cualquier despliegue.
- Dataset y metadatos disponibles con un volumen de descargas y likes muy bajo al publicarse; no hay evidencia externa independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO
- Repo GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT
- Checkpoint SFT GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO
- Checkpoint DPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Web del desarrollador: https://empero.org
