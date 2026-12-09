# Bhoidy/ony-v1-base

## Resumen

Ony-v1-base es un modelo de lenguaje de 84,17 millones de parámetros publicado por el desarrollador independiente Bhoidy bajo licencia MIT. Se presenta explícitamente como un experimento fallido, fruto de un proyecto de cumpleaños, y su model card documenta con detalle los errores de diseño y entrenamiento que lo llevaron a rendir por debajo de modelos más pequeños como Pythia-70M en tareas de razonamiento de sentido común. A pesar de su escaso interés práctico, resulta un caso de estudio instructivo sobre arquitecturas personalizadas, gestión de embeddings y planificación de pipelines de entrenamiento.

El modelo emplea una arquitectura propietaria denominada HGTransformer, con disposición en reloj de arena (hourglass): 4 capas de entrada, 12 capas de tronco con mecanismo de bucle (`loop_emb` y `tanh(loop_gate)`) y 4 capas de salida, además de atención GQA con ratio 8/4, RoPE, SwiGLU y embeddings no atados de vocabulario 24.576. Al no ajustarse a la arquitectura estándar de Llama, no es compatible con llama.cpp, Ollama ni transformers, y requiere el motor de inferencia propio ony-edge, escrito en Rust con Candle.

El entrenamiento consumió aproximadamente 2.140 millones de tokens (1.678B en preentrenamiento, más SFT y DPO posteriores) sobre un A10G de 23 GB, y el autor documenta que alrededor del 30% de los parámetros se desperdició en las tablas de vocabulario, que el bucle de capas nunca recibió gradiente en la primera fase y que el cambio de `loops=1` a `loops=4` disparó la pérdida de validación. El resultado es un modelo que alucina entidades y números y que solo funciona de forma aceptable en etiquetas de herramientas para temas comunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGTransformer (hourglass): 4 capas de entrada + 12 de tronco con bucle + 4 de salida; GQA 8/4, RoPE, SwiGLU, embeddings no atados |
| Parametros totales | 84,17 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (46 MB), hibrida Q8_0/Q4_0 (58 MB), BF16 (161 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), formato propietario `.ony` (Q4_0 e hibrido) |

## Arquitectura y entrenamiento

La arquitectura HGTransformer organiza las capas en tres bloques: 4 capas de entrada, 12 capas de tronco que se ejecutan en bucle con un embedding de iteracion (`loop_emb`) modulado por una compuerta `tanh(loop_gate)` inicializada a cero, y 4 capas de salida. Emplea atención con cabeceras agrupadas (GQA) en proporcion 8/4, RoPE para posiciones, activacion SwiGLU y un vocabulario BPE de 24.576 tokens. Los embeddings de entrada y la cabeza de salida no estan atados, lo que supone 25,17 M de parametros (casi el 30% del total) dedicados a tablas de vocabulario, dejando solo unos 59 M en los bloques transformer.

El preentrenamiento uso 1.678B tokens de `fineweb-edu-dedup`, `cosmopedia-v2` y Wikipedia en ingles sin curar, sin trazas de razonamiento paso a paso. La fase 1 se entreno durante 402.000 pasos con `--loops 1`, lo que dejo las filas 1-3 de `loop_emb` sin gradiente. Al pasar a `--loops 4` en la fase 2, la perdida de validacion subio de 3,5092 a 4,3945 (meseta en 3,700); anadir una `tanh(loop_gate)` con inicializacion a cero contuvo la explosion, pero `loops=3/4` provocaba OOM con `batch=2` en la A10G y `loops=2` derivaba al alza (3,5066 a 3,5438). El pipeline continuo con mid-training (458,81 M tokens), SFT (43.458 filas mas 4.230 de pulido) y DPO on-policy (1.680 pares).

## Capacidades

- Generacion de texto basica en ingles, con calidad limitada y tendencia documentada a alucinar entidades y numeros.
- Razonamiento de sentido comun debil: 32,80% en ARC-Easy y 31,20% en HellaSwag, apenas por encima del azar en tareas de cuatro opciones.
- Soporte de etiquetas de herramienta (`[tl]`, `[at]`) funcional en temas comunes tras el SFT y el DPO.
- Sin capacidades de codigo, matematicas, vision ni audio documentadas.
- Sin modo de razonamiento explicito ni trazas de pensamiento en el entrenamiento.
- Multilingue: no disponible; solo ingles.
- No soporta tool calling estandar ni function calling en el sentido de APIs de transformers; las etiquetas de herramienta son un formato propio.

## Casos de uso

- Estudio de arquitecturas personalizadas: el codigo del entrenador y del motor de inferencia sirve para analizar como se implementa un transformer en reloj de arena con bucles, GQA y RoPE en Rust, y por que la atencion estandar no se traslada directamente.
- Analisis postmortem de pipelines de entrenamiento: la model card documenta con cifras concretas el impacto de embeddings no atados, el cambio de numero de bucles y la falta de curacion de datos, lo que lo convierte en material didactico para planificar experimentos.
- Prueba de motores de inferencia en Rust: ony-edge permite ejecutar los pesos `.ony` cuantizados en CPU y Android, util para validar integraciones de Candle y comparar latencias de Q4_0 frente a Q8_0 hibrido.
- Referencia de cuantizacion extrema en modelos pequenos: con 46 MB en Q4_0, sirve para medir el coste de calidad de la cuantizacion pura frente a la hibrida en un modelo de menos de 100 M de parametros.
- Docencia sobre evaluacion de modelos: sus resultados en ARC-Easy y HellaSwag frente a Pythia-70M y SmolLM2-135M ilustran la diferencia entre un modelo infraentrenado y uno correctamente sobrentrenado.
- Reproduccion de experimentos fallidos: el repositorio del entrenador permite repetir las fases con `--loops` distintos y verificar la meseta de perdida descrita por el autor.

## Benchmarks y rendimiento

| Modelo | Parametros | Tokens de entrenamiento | ARC-Easy | HellaSwag | Notas |
|---|---|---|---|---|---|
| Baseline aleatorio (4 opciones) | - | - | 25,0% | 25,0% | Adivinacion pura |
| Ony-v1 (este repo) | 84,17 M | ~2,14B | 32,80% (164/500) | 31,20% (156/500) | Alucina entidades y numeros |
| Pythia-70M | 70 M | 300B | ~36,9% | ~26,6% | Modelo menor, supera a Ony en ARC-Easy |
| SmolLM2-135M | 135 M | no disponible | 43,9% (media ARC) | 42,1% | Modelo pequeno correctamente sobrentrenado |

Nota del autor: Ony-v1 se evaluo sobre subconjuntos de 500 muestras (`eval_mcq` en `src/train.rs`); Pythia-70M (lm-eval) y SmolLM2-135M (lighteval) son cifras publicadas sobre el benchmark completo. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0 (46 MB de pesos), alrededor de 1 GB en Q8_0 hibrido (58 MB) y menos de 2 GB en BF16 (161 MB), incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una A10G de 23 GB, pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas (GTX 1050, RTX 3050, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: exclusivamente ony-edge (Rust + Candle) para los formatos `.ony`; el safetensors BF16 se ejecuta mediante el repositorio del entrenador. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Easy | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ony-v1-base | 84,17 M | no disponible | 32,80% | 31,20% | MIT | Hugging Face, formato propietario |
| Pythia-70M | 70 M | 2.048 tokens | ~36,9% | ~26,6% | Apache 2.0 | Hugging Face, transformers, GGUF |
| SmolLM2-135M | 135 M | 8.192 tokens | 43,9% (media ARC) | 42,1% | Apache 2.0 | Hugging Face, transformers, GGUF, llama.cpp |

Ony-v1-base compite mal en su propia categoria: un modelo mas pequeno (Pythia-70M) lo supera en ARC-Easy y un modelo de 135 M lo supera con claridad en ambas tareas. La principal desventaja practica es la incompatibilidad con el ecosistema estandar de inferencia, que obliga a usar un motor propio.

## Limitaciones y advertencias

- Modelo declarado fallido por su propio autor: no debe usarse en produccion ni como base para fine-tuning serio.
- Alucinacion documentada de entidades y numeros, consecuencia de un preentrenamiento corto (~1,678B tokens) y sin curar.
- Razonamiento de sentido comun apenas por encima del azar en ARC-Easy y HellaSwag.
- Arquitectura propietaria incompatible con llama.cpp, Ollama y transformers; sin soporte GGUF.
- Solo ingles; sin capacidades multilingues.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- El bucle de capas no recibio gradiente en la fase 1 y provoco inestabilidad en fases posteriores; el comportamiento con `loops` mayores que 2 no esta validado.
- Licencia MIT permite uso comercial, pero la calidad del modelo y la falta de soporte de herramientas estandar lo hacen desaconsejable.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; el proyecto se presenta como postmortem.

## Enlaces

- Hugging Face: https://huggingface.co/Bhoidy/ony-v1-base
- Codigo fuente y entrenador: https://github.com/CoderBhoid/ony
- Motor de inferencia ony-edge: https://github.com/CoderBhoid/ony-edge
