# hommy25/loop-transformer-qwen3-0.6B-repro-sft

## Resumen

`loop-transformer-qwen3-0.6B-repro-sft` es un ajuste fino supervisado (SFT) del modelo base Qwen3-0.6B-Base, publicado por el usuario hommy25 como línea base no recurrente (sin bucles) para una reproducción del método LoopRes a escala 0.6B. No es un modelo oficial de Alibaba ni del laboratorio que firma el paper; se distribuye como material de comparación para que el checkpoint con bucles del mismo autor tenga un punto de referencia entrenado con los mismos datos, el mismo presupuesto de pasos y el mismo protocolo de evaluación.

El modelo conserva la arquitectura estándar `Qwen3ForCausalLM` (28 capas, dimensión oculta 1024, 16 cabezas de atención y 8 de clave/valor), con 596.049.920 parámetros reales según los pesos en safetensors. Se ha entrenado durante 12.000 pasos sobre un subconjunto de 572.442 preguntas de matemáticas y código respondidas por Qwen3-235B-A22B, con muestras empaquetadas de 16.384 tokens y batch global de 16.

Su relevancia es metodológica más que de producto: sirve para medir cuánto aporta realmente el mecanismo de bucles de LoopRes frente a un fine-tuning convencional a la misma escala. Los resultados publicados muestran que la variante con bucles supera a esta línea base en 7,71 puntos de media en siete benchmarks, aunque los valores absolutos de ambos siguen siendo bajos para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 28 capas, hidden 1024, 16 cabezas de atención / 8 KV |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa muestras empaquetadas de 16.384 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-0.6B-Base) |
| Formato de pesos | safetensors (librería transformers; repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning directo, sin bucles, de Qwen3-0.6B-Base. Mantiene la pila de 28 capas transformer con atención multi-cabeza agrupada (16 cabezas de consulta y 8 de clave/valor) y se carga con `transformers` estándar sin modificaciones de código. No incorpora decodificación especulativa, atención lineal ni mecanismos híbridos SSM; su interés radica precisamente en ser el control experimental limpio frente a la variante LoopRes.

El entrenamiento consistió en 12.000 pasos con muestras empaquetadas de 16.384 tokens, batch global de 16, tasa de aprendizaje 3e-5 con warmup del 3 % y decaimiento coseno hasta un mínimo del 10 %, optimizador AdamW (betas 0,9/0,95), weight decay 0,01, clipping de gradiente 1,0 y semilla 42. Se ejecutó sobre 8 GPUs con pesos maestros en fp32 y cómputo en bf16. Los datos provienen del subconjunto `Qwen3-235B-A22B/train.jsonl` del dataset `oahzxl/LoopRes-Qwen3-SFT`: 572.442 preguntas de matemáticas y código con respuestas generadas por Qwen3-235B-A22B, preprocesadas con los scripts oficiales del repositorio de LoopRes. No se documenta una fase de RLHF ni de DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3 y modo de razonamiento activable mediante el parámetro `enable_thinking` del tokenizador (etiquetas think).
- Razonamiento matemático: resolución de problemas de competición (AIME, AMC, OlympiadBench) y aritmética de nivel escolar y universitario, aunque con tasas de acierto bajas.
- Generación de código: funciones Python evaluables con EvalPlus (HumanEval+ y MBPP+).
- Razonamiento multi-paso dentro de una misma respuesta, favorecido por el modo thinking y por el límite de 32.768 tokens nuevos usado en evaluación.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, visión, audio ni otras modalidades.

## Casos de uso

- Línea base de investigación en eficiencia de arquitecturas: sirve para cuantificar la ganancia de métodos como LoopRes frente a un SFT convencional con idénticos datos, pasos y protocolo de evaluación, evitando comparaciones contaminadas por diferencias de presupuesto.
- Reproducibilidad de experimentos académicos: al publicarse el checkpoint y describirse el dataset y los hiperparámetros, un tercero puede reentrenar o reevaluar y contrastar los números publicados.
- Evaluación de protocolos de benchmark: útil para validar pipelines de evaluación matemática (`math_verify`) y de código (EvalPlus) antes de aplicarlos a modelos mayores, dado su bajo coste de inferencia.
- Generación de código asistida en entornos de pruebas: con 29,12 % en HumanEval+ puede emplearse para autocompletar funciones sencillas en prototipos y tests internos, nunca en producción sin revisión.
- Experimentos educativos y de docencia: su tamaño (0,6B) permite ejecutarlo en una sola GPU de consumo y estudiar el efecto del SFT y del modo thinking en un modelo pequeño.
- Filtrado y anotación preliminar de problemas matemáticos: puede generar soluciones candidatas que luego se validan con un verificador simbólico, aprovechando su entrenamiento específico en matemáticas.
- Ablación de datos de entrenamiento: al conocerse la composición exacta del dataset (preguntas de AM-Qwen3-Distilled y UltraData-SFT-2605 con respuestas de Qwen3-235B-A22B), sirve para estudiar el impacto de la destilación de modelos grandes en modelos pequeños.

## Benchmarks y rendimiento

Protocolo de evaluación según `configs/eval.yaml`: 32.768 tokens nuevos, temperatura 0,6, top-p 0,95, top-k 20; 16 muestras para AIME/AMC, 1 para OlympiadBench y MATH-500, 4 para HumanEval+ y 2 para MBPP+.

| Benchmark | SFT (este modelo) | LoopRes 0.6B | Delta |
|---|---|---|---|
| AIME 2025 | 1,46 | 3,96 | +2,50 |
| AIME 2026 | 0,42 | 2,71 | +2,29 |
| AMC 2023 | 21,72 | 30,78 | +9,06 |
| OlympiadBench | 16,30 | 26,22 | +9,93 |
| MATH-500 | 46,00 | 58,40 | +12,40 |
| HumanEval+ | 29,12 | 38,41 | +9,30 |
| MBPP+ | 32,80 | 41,27 | +8,47 |
| Media de 7 benchmarks | 21,12 | 28,82 | +7,71 |

Los intervalos de confianza al 95 % por bootstrap emparejado están por encima de cero para AMC 2023, OlympiadBench, MATH-500 y ambas métricas de código; los dos intervalos de AIME tocan el cero. La model card incluye un aviso de corrección: una ejecución interna anterior reportó 54,73 para esta línea base porque el servidor de evaluación se lanzó sin especificar el checkpoint y sirvió por error el release oficial de LoopRes de 1.7B; la tabla anterior proviene de una repetición con verificación de identidad por servidor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 1,2-1,5 GB para los pesos, más caché KV; con contexto largo (32.768 tokens) la caché puede dominar el consumo y acercarse a varios GB.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF o AWQ, no publicados por el autor) cabría holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) es suficiente; para lotes grandes o contexto máximo, A100 o H100 aportan margen.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 8 GB o más en bf16, y en menos con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles; llama.cpp/Ollama requerirían convertir los pesos a GGUF, conversión no publicada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja en una sola GPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SFT 0.6B) | 596 M | no disponible | Media 21,12 en 7 benchmarks | Apache-2.0 | Hugging Face |
| LoopRes 0.6B (`hommy25/loop-transformer-qwen3-0.6B-repro`) | ~596 M | no disponible | Media 28,82 en 7 benchmarks | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base | ~596 M | no disponible | No evaluado con este protocolo | Apache-2.0 | Hugging Face |
| Qwen3-1.7B (release oficial LoopRes de referencia) | ~1,7 B | no disponible | No comparable directamente (mayor escala) | Apache-2.0 | Hugging Face |

La comparación relevante es interna: frente a la variante con bucles del mismo autor, esta línea base pierde 7,71 puntos de media, con la mayor brecha en MATH-500 (+12,40 para LoopRes). Frente a Qwen3-0.6B-Base no hay cifras con el mismo protocolo, por lo que no puede cuantificarse la ganancia del SFT aislado.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 1,46 % en AIME 2025, 0,42 % en AIME 2026 y 46 % en MATH-500 lo inhabilitan para tareas matemáticas de producción sin verificación externa.
- Es un modelo no oficial y de investigación, con 0 descargas y 0 likes en el momento de la consulta; no ha pasado por un proceso de validación externa.
- Riesgo elevado de alucinación en razonamiento largo y en código, dado el tamaño y la naturaleza destilada de los datos de entrenamiento.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Longitud de contexto efectiva no documentada; aunque el entrenamiento usa muestras de 16.384 tokens, no se garantiza un comportamiento correcto más allá de esa longitud.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-0.6B-Base conviene revisar las condiciones del modelo base y del dataset de entrenamiento (`oahzxl/LoopRes-Qwen3-SFT`), cuyos términos de redistribución no se detallan.
- La model card contiene una corrección de una evaluación previa errónea; cualquier cifra de terceros que cite 54,73 para este modelo debe considerarse contaminada.
- El ejemplo de código de la model card referencia un ID de repositorio distinto (`...-repro-repro-sft`), lo que puede provocar fallos al copiarlo literalmente; debe sustituirse por el ID correcto.
- No se documenta soporte de tool calling, agentes ni modalidades adicionales, lo que limita su integración en pipelines modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy25/loop-transformer-qwen3-0.6B-repro-sft
- Checkpoint con bucles (LoopRes 0.6B): https://huggingface.co/hommy25/loop-transformer-qwen3-0.6B-repro
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Paper de LoopRes: https://arxiv.org/abs/2611.31094
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Dataset de preguntas AM-Qwen3-Distilled: https://huggingface.co/datasets/a-m-team/AM-Qwen3-Distilled
- Dataset de preguntas UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
