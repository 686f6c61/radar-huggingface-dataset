# lef7/Ternary-Bonsai-2-2B-Looped

## Resumen

Ternary Bonsai 2 2B Looped es una variante experimental, no oficial, del modelo Ternary Bonsai 2 2B de Prism ML, publicada por el usuario lef7 en Hugging Face. No es un modelo nuevo ni contiene pesos propios: es un adaptador de configuracion para MLX que ejecuta dos veces seguidas el bloque de capas 4 a 15 del modelo base para cada token generado, sin ningun tipo de entrenamiento (training-free).

El mecanismo es un transformer con profundidad recurrente: las capas 0 a 3 se ejecutan una vez, las capas 4 a 15 se ejecutan dos veces sobre su propia salida con un amortiguamiento de 0.25 (`h = h + 0.25 × (layers_4_to_15(h) − h)`), y las capas 16 a 23 se ejecutan una vez sobre el resultado. El repositorio anade un fichero `loop_config.json` y unas 100 lineas de codigo MLX, mientras que los pesos (empaquetado de 1.2 GB en cuantizacion ternaria de 2 bits) se descargan sin cambios desde el repositorio de Prism ML.

Su relevancia es metodologica mas que practica: sirve como prueba publica y reproducible de si el aumento de profundidad efectiva mediante bucles en inferencia mejora a un modelo ternario pequeno sin reentrenar. El propio autor documenta que la ganancia media es de +0.75 puntos sobre cuatro benchmarks (55.50 frente a 54.75), con p = 0.53, por lo que el efecto podria ser azar, a cambio de aproximadamente un 50% mas de trabajo de capas por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer); capas 4-15 ejecutadas dos veces en inferencia |
| Parametros totales | 2B (heredados del modelo base; el repositorio no anade pesos) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria de 2 bits (pesos del modelo base, empaquetado de 1.2 GB); no se documentan otras |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (modelo base `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`); sin safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer ternario de 2.000 millones de parametros con 24 capas (0-23) y mecanismos de atencion junto con atencion lineal, segun se deduce del propio codigo descrito en la model card (cada pasada mantiene su propia cache de atencion y su estado de atencion lineal). El adaptador no modifica pesos ni entrena nada: la unica innovacion es la ejecucion en bucle de las capas 4 a 15 con amortiguamiento del cambio (damping 0.25), manteniendo memorias separadas por pasada para las capas repetidas. Con una sola pasada (`--passes 1`) el modelo es exactamente el Bonsai original.

No hubo RLHF, DPO ni ajuste de ningun tipo. El autor probo ademas variantes con add-ons entrenados (LoRA de unos 9M de pesos, destilados de las probabilidades de siguiente token de Qwen3.8-27B sobre 0.54M de tokens de datos abiertos de instrucciones), pero ninguna supero al Bonsai simple y no se publicaron. En el barrido de configuraciones se exploraron 12 ajustes de doble pasada, rangos de capas distintos (4-11, 4-15, 8-15, 8-19, 12-19), factores de amortiguamiento (0, 0.125, 0.25, 0.5) y hasta tres pasadas; las pasadas adicionales y los bucles que llegan a capa 19 empeoran el resultado. El ajuste elegido fue el mejor en un cribado que incluia 30 prompts privados de aplicacion no publicados.

## Capacidades

- Generacion de texto autoregresiva en ingles (los prompts de evaluacion estan en ingles).
- Razonamiento aritmetico basico de varios pasos (evaluado con GSM8K).
- Seguimiento de instrucciones formativas (evaluado con IFEval).
- Conocimiento general y de nivel universitario (evaluado con MMLU-Pro y ARC-Challenge).
- Modo de razonamiento previo opcional mediante el flag `--thinking` (desactivado por defecto, como en los benchmarks).
- Decodificacion voraz (greedy) o muestreo recomendado por Prism ML (`--sample`).
- Inferencia exclusivamente local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion sobre profundidad recurrente en inferencia: el repositorio permite reproducir la comparacion entre 1, 2 y 3 pasadas de las capas 4-15 sobre un modelo ternario de 2B sin coste de entrenamiento; ideal para validar hipotesis de "looped transformers" en entornos academicos.
- Prototipado rapido en Mac con Apple silicon: al requerir solo `mlx-lm==0.32.2` y un empaquetado de 1.2 GB, sirve para probar generacion de texto en local en un M4 Pro sin GPU dedicada.
- Evaluacion de tecnicas training-free: el codigo (~100 lineas de MLX) es un ejemplo practico de como anadir bucles, damping y caches separadas por pasada a un modelo MLX existente.
- Estudio de robustez de evaluaciones: la model card detalla limites de tokens (384 para GSM8K), criterios de correccion y rangos de confianza, lo que lo hace util como caso de estudio de metodologia de benchmarks en modelos pequenos.
- Demostracion de cuantizacion ternaria: permite observar el comportamiento real de un modelo de 2B cuantizado a 2 bits ternarios en tareas de matematicas elementales (GSM8K ~65%) e instrucciones (IFEval ~76%).
- Comparacion de coste/beneficio en produccion: util para decidir si merece la pena un 50% mas de trabajo de capas por token a cambio de mejoras de fracciones de punto en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, con las mismas preguntas para ambos modelos, decodificacion greedy y thinking desactivado.

| Benchmark (preguntas) | Bonsai 2B simple | Looped | Diferencia [rango 95%] | Aciertos nuevos / perdidos | p |
|---|---|---|---|---|---|
| GSM8K (200) | 65.0 | 65.5 | +0.5 [-5.6, +6.6] | 20 / 19 | 1.0 |
| IFEval (100 prompts) | 76.0 | 76.0 | 0.0 [-5.5, +5.5] | 4 / 4 | 1.0 |
| MMLU-Pro (200) | 21.0 | 21.5 | +0.5 [-1.7, +2.7] | 3 / 2 | 1.0 |
| ARC-Challenge (200) | 57.0 | 59.0 | +2.0 [-1.1, +5.1] | 7 / 3 | 0.34 |
| **Media de los cuatro** | **54.75** | **55.50** | **+0.75** | 34 / 28 | 0.53 |

Otras configuraciones probadas por el autor sobre la misma media (referencia Bonsai simple: 54.75):

| Configuracion | Media | Nuevos / perdidos | p |
|---|---|---|---|
| Capas 4-11, damping 0.5, 2 pasadas | 55.62 | 57 / 43 | 0.19 |
| Capas 4-15, damping 0.25, 2 pasadas (este repo) | 55.50 | 34 / 28 | 0.53 |
| Capas 4-15, damping 0.25, 3 pasadas | 55.00 | 49 / 46 | 0.84 |
| Capas 8-15, damping 0.5, 2 pasadas | 54.62 | 46 / 43 | 0.83 |
| Capas 4-15, damping 0.125, 2 pasadas | 53.62 | 22 / 28 | 0.48 |
| Capas 8-15, sin damping, 2 pasadas | 52.50 | 50 / 64 | 0.22 |
| Capas 8-19, damping 0.25, 2 pasadas | 52.12 | 21 / 40 | 0.02 (peor) |
| Capas 12-19, damping 0.5, 2 pasadas | 50.50 | 21 / 48 | 0.002 (peor) |
| Este ajuste con memoria "ultima pasada" por capa | 37.00 | 33 / 139 | 1e-16 (peor) |
| Igual, con tokens faciles en una sola pasada | 49.00 | 45 / 66 | 0.06 |
| Add-on entrenado sin bucle (LoRA ~9M) | 54.62 | 88 / 76 | 0.39 |
| Add-on entrenado con bucle (2 pasadas) | 53.25 | 81 / 73 | 0.57 |
| Add-on con un LoRA por pasada (2 pasadas) | 51.25 | 82 / 92 | 0.50 |

Notas de medicion: GSM8K con limite de 384 tokens (51 de 200 respuestas del Bonsai simple y 49 del looped se quedaron sin espacio, por lo que las puntuaciones son inferiores a las sin limite); IFEval con 100 prompts y verificacion propia, excluyendo los que piden idioma; MMLU-Pro con 200 preguntas repartidas entre sus 14 materias; ARC-Challenge con 200. El autor advierte que los numeros no son comparables con leaderboards oficiales por muestras, prompts y criterios de puntuacion distintos. Entorno: MLX sobre un Mac M4 Pro con mlx-lm 0.32.2, diciembre de 2026.

## Requisitos de hardware

- Plataforma: exclusivamente Apple silicon Mac (requiere MLX); probado con Python 3.12.
- Descarga: empaquetado de 1.2 GB de pesos ternarios de 2 bits desde el repositorio de Prism ML (revision `1c6cbae2`).
- VRAM/unified memory: no disponible de forma explicita; el modelo base es de 2B en 2 bits, por lo que cabe holgadamente en memoria unificada de un Mac moderno.
- GPU compatibles: Apple silicon (M1/M2/M3/M4 y variantes Pro/Max). No hay soporte documentado para GPU NVIDIA (A100, H100, RTX 4090) ni para otros backends.
- Coste de inferencia: aproximadamente un 50% mas de trabajo de capas por token que el Bonsai simple.
- Latencia y throughput: no se publican cifras concretas.
- Despliegue: MLX con `mlx-lm==0.32.2` y el script `run_looped.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la comparativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 2B Looped (este repo) | 2B (sin pesos propios) | No disponible | Media 55.50 en 4 benchmarks | Apache 2.0 | Hugging Face (adaptador MLX) |
| Ternary Bonsai 2 2B (base) | 2B, 2 bits ternarios | No disponible | Media 54.75 en los mismos 4 benchmarks | Apache 2.0 (segun este repo) | Hugging Face (`prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`) |
| Ternary Bonsai 2 4B Looped (companero) | 4B | No disponible | "El mismo bucle ayuda al 4B de forma mas clara" (sin cifras) | No disponible | Hugging Face (repo companero citado) |
| Looped Qwen3.8-27B | 27B | No disponible | Solo se cita como referencia del bucle | No disponible | No disponible en esta ficha |

## Limitaciones y advertencias

- Repositorio no oficial: no esta hecho por ni afiliado a Prism ML; emplea la marca y el modelo con aviso explicito.
- La mejora es pequena y estadisticamente no significativa: +0.75 puntos de media con p = 0.53, compatible con azar.
- El ajuste se selecciono como mejor de 12 configuraciones sobre un cribado que incluia 30 prompts privados no publicados; existe riesgo de sobreajuste al conjunto de seleccion.
- Coste: aproximadamente un 50% mas de trabajo de capas por token, sin garantia de mejora equivalente.
- Solo funciona en Apple silicon con MLX (`mlx-lm==0.32.2`); no hay soporte para CUDA ni otros runtimes documentados.
- MMLU-Pro con 21.0-21.5 sobre 200 preguntas indica un conocimiento general bajo; no es apto como asistente generalista.
- GSM8K se midio con limite de 384 tokens y un cuarto de las respuestas se trunco antes de la linea final, lo que infravalora la puntuacion real.
- Evaluacion con muestras pequenas (200 o 100 preguntas) e intervalos de confianza amplios.
- Los benchmarks usan prompts y criterios propios no comparables con leaderboards oficiales.
- La memoria "ultima pasada" por capa degrada el rendimiento de forma severa (37.00 de media), una trampa de implementacion a evitar.
- Idiomas soportados no disponibles; toda la evaluacion es en ingles.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 2B en 2 bits, es esperable un razonamiento fragil.
- Licencia Apache 2.0 declarada en el repositorio; no se especifican terminos adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lef7/Ternary-Bonsai-2-2B-Looped
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Repositorio companero citado: `Ternary-Bonsai-2-4B-Looped` (ruta completa no disponible)
- Paper, blog, demo o repositorio de codigo adicionales: no disponible
