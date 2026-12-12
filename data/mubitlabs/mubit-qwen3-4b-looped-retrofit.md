# MubitLabs/Mubit-Qwen3-4B-Looped-Retrofit

## Resumen

Mubit-Qwen3-4B-Looped-Retrofit es un modelo de lenguaje derivado de Qwen/Qwen3-4B (36 capas, denso, Apache-2.0) al que se le ha aplicado una técnica de "weight-space programming" mediante la herramienta Mubit. El resultado es un transformer con profundidad recurrente opcional: el modelo base se particiona en preludio (12 capas), núcleo con pesos compartidos (12 capas repetidas K veces) y coda (12 capas), de modo que con K=1 se reproduce bit a bit el modelo original y con K=2 o K=3 se obtienen virtualmente 48 o 60 capas sin añadir un transformer completo.

La innovación principal es el mecanismo de "Zero-Shock Gated Loop Bridge" junto con una compuerta de halting adaptativo que decide por prompt si conviene ejecutar 1, 2 o 3 pasadas por el núcleo. En la ablación controlada de 515 tareas held-out reportada por el autor, el modo adaptativo mejora MATH-500 de 62,0% a 70,0% y MultiPL-E Rust de 44,0% a 50,0% respecto al base, manteniendo GSM8K en 94,0% y con un coste medio de K_avg = 1,40.

Es relevante porque demuestra que se puede aumentar la capacidad de razonamiento por cómputo en inferencia (test-time compute vía profundidad recurrente) sobre un modelo denso de 4B sin reentrenar desde cero y sin degradar las salidas del modelo original cuando K=1. El repo ocupa 0,3 GB porque solo contiene los pesos del retrofit (bridges, adaptadores condicionados por pasada y halting gate), no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con retrofit de bucle recurrente (preludio 12L + núcleo con pesos compartidos 12L × K + coda 12L); profundidad virtual 36L/48L/60L según K ∈ {1,2,3} |
| Parametros totales | Base Qwen3-4B más 46.500.354 parámetros añadidos en el checkpoint adaptativo (28.583.936 en el checkpoint K=2 fijo) |
| Parametros activos | No es MoE; el cómputo varía por prompt según K seleccionado (K_avg reportado de 1,40 global, 1,62 en razonamiento/código, 1,05 en prompts generales) |
| Longitud de contexto | No disponible (hereda la de Qwen3-4B, no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en safetensors; la carga de ejemplo usa bfloat16) |
| Idiomas soportados | No disponible en la model card (heredados de Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoints en `checkpoints/`), runtime PyTorch standalone `modeling_looped_retrofit.py` con `trust_remote_code=False` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 36 capas, y lo reestructura en tres tramos de 12 capas: un preludio que se ejecuta una vez, un núcleo de 12 capas con pesos compartidos que se aplica K veces, y una coda final. Para K=1 todas las bridges y adaptadores condicionados por pasada se saltan, reproduciendo exactamente las logits del modelo base (max |Δlogits| = 0.0, KL = 0.000000). Para K≥2 se aplica la Zero-Shock Gated Loop Bridge, que combina la representación previa con una transformación RMSNorm + proyección escalada por tanh(alpha_k) y actualiza el estado con un residual escalado por tanh(beta_k), de forma que las puertas arrancan cerca de la identidad y no rompen el comportamiento del modelo original.

La compuerta de halting adaptativo es una cabeza ligera de enrutamiento a nivel de prefill que selecciona K ∈ {1,2,3} por prompt: las peticiones fáciles salen en K=1 con latencia de base y deriva KL nula, mientras que las de razonamiento o código pueden ejecutar pasadas adicionales. No se detalla en la información proporcionada el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el proceso descrito es de programación en el espacio de pesos (weight-space programming) sobre el modelo base, no un reentrenamiento completo.

## Capacidades

- Generación de texto y razonamiento multi-paso: la profundidad recurrente opcional (hasta 60 capas virtuales) está orientada a tareas de razonamiento matemático y simbólico.
- Generación y edición de código: evaluado en CanItEdit (Python), BigCodeBench y MultiPL-E Rust con verificación real por ejecución (`unittest`, `rustc`).
- Matemáticas: evaluado en MATH-500 y GSM8K con verificación simbólica mediante SymPy.
- Enrutamiento adaptativo de cómputo: selección automática de K por prompt, con salida inmediata en K=1 para peticiones simples.
- Generación batcheada con caché KV exacta para K ∈ {1,2,3} mediante el runtime incluido.
- Preservación de las capacidades del modelo base: con K=1 las salidas son bit-exactas respecto a Qwen3-4B.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada (no se mencionan; el pipeline es text-generation).

## Casos de uso

- Razonamiento matemático en producción con control de coste: usar `generate_adaptive` para que problemas simples se resuelvan en K=1 y solo los complejos consuman K=2 o K=3, aprovechando la mejora reportada en MATH-500 (62,0% a 70,0%) sin pagar el coste de profundidad fija en todas las peticiones.
- Asistentes de código con verificación por ejecución: integrar el modelo en pipelines que generen parches o funciones y los validen con tests, dado el rendimiento medido en MultiPL-E Rust (50,0% con adaptativo) y CanItEdit.
- Investigación sobre test-time compute: el repo incluye tres checkpoints (control paramétricamente emparejado, K=2 fijo y adaptativo K=1/2/3) que permiten reproducir la ablación de 515 tareas y estudiar el equilibrio entre profundidad recurrente y calidad.
- Despliegue con requisitos estrictos de compatibilidad: al ser bit-exacto con Qwen3-4B en K=1, se puede sustituir el modelo base por este wrapper sin cambiar las respuestas en los casos que enrutan a K=1 (KL = 0.000000).
- Servicio de inferencia con presupuesto de latencia variable: la compuerta de halting permite ofrecer un modo "rápido" (K=1, 16,33 tok/s a b=1 según la tabla del autor) y un modo "profundo" para consultas que lo justifiquen.
- Evaluación comparativa de técnicas de weight-space programming: los manifiestos `benchmark_summary.json` y `sha256_manifest.json` permiten auditar resultados y checksums de los artefactos en un contexto de investigación reproducible.
- Prototipado en una sola GPU de consumo: con un pico de VRAM de 8,29-8,92 GB según la tabla del autor, cabe en GPUs consumer de 12-16 GB en bfloat16 para los escenarios medidos.

## Benchmarks y rendimiento

Resultados de la ablación held-out de 515 tareas reportados por el autor (verificadores simbólicos y de ejecución reales):

| Metrica | Base (36L, K=1) | Ctrl emparejado (36L, K=1) | Looped (48L, K=2) | K=3 fijo (60L) | Adaptativo (K=1/2/3) |
|---|---|---|---|---|---|
| Parametros añadidos | 0 | 28.583.936 | 28.583.936 | 46.500.354 | 46.500.354 |
| MATH-500 (n=100, SymPy) | 62,0% | 65,0% | 64,0% | 68,0% | 70,0% |
| MATH-500 Hard L4-L5 (n=40) | 35,0% | 40,0% | 45,0% | 45,0% | 40,0% |
| CanItEdit (n=105, Python) | 42,9% | 36,2% | 37,1% | 40,0% | 38,1% |
| BigCodeBench (n=60, unittest) | 36,7% | 35,0% | 33,3% | 33,3% | 35,0% |
| MultiPL-E Rust (n=50, rustc) | 44,0% | 40,0% | 48,0% | 46,0% | 50,0% |
| Macro razonamiento + código (315) | 46,4% | 44,0% | 45,6% | 46,8% | 48,3% |
| GSM8K (n=100) | 94,0% | 83,0% | 85,0% | 89,0% | 94,0% |
| MMLU (n=100) | 73,0% | 71,0% | 77,0% | 74,0% | 70,0% |
| Macro preservación general (200) | 83,5% | 77,0% | 81,0% | 81,5% | 82,0% |
| KL exacta vs. base en K=1 | 0.000000 | 1.223063 | 0.000000 | 0.000000 | 0.000000 (en salidas K=1) |
| K_avg (total / raz.+cód. / gen.) | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 2,00 / 2,00 / 2,00 | 3,00 / 3,00 / 3,00 | 1,40 / 1,62 / 1,05 |
| Throughput (b=1 / b=16 tok/s) | 20,57 / 350,91 | 12,74 / 209,91 | 12,42 / 195,74 | 9,82 / 155,37 | 16,33 / 267,13 |
| VRAM pico (b=1 / b=16 GB) | 8,29 / 8,64 | 8,30 / 8,66 | 8,31 / 8,74 | 8,39 / 8,92 | 8,39 / 8,92 |

## Requisitos de hardware

- VRAM estimada: 8,29 GB a b=1 y 8,64-8,92 GB a b=16 en bfloat16 según la tabla del autor, incluyendo el modelo base Qwen3-4B más los pesos del retrofit.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para bfloat16 a batch pequeño; A100/H100 para throughput alto o lotes mayores; RTX 4090 y GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, etc.) son suficientes para los escenarios medidos.
- Cabe en GPU consumer: sí, según los picos de VRAM reportados (8,3-8,9 GB).
- Opciones de despliegue: el runtime incluido `modeling_looped_retrofit.py` (PyTorch standalone, `trust_remote_code=False`) con `LoopedQwen3Wrapper.from_hub` y `generate_adaptive` / `generate_batch`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: 20,57 tok/s (b=1) y 350,91 tok/s (b=16) para el base; 16,33 tok/s (b=1) y 267,13 tok/s (b=16) en modo adaptativo; 12,42 tok/s (b=1) en K=2 fijo. El modo adaptativo recupera aproximadamente el 80% del throughput del base a b=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3-4B-Looped-Retrofit | ~4B base + 46,5M retrofit | No disponible | Profundidad recurrente adaptativa sobre Qwen3-4B | Apache-2.0 | Hugging Face (repo de 0,3 GB, requiere el base) |
| Qwen/Qwen3-4B | ~4B | No disponible en la información proporcionada | Transformer denso estándar (36L) | Apache-2.0 | Hugging Face |
| Control emparejado del propio repo (arm1_ctrl) | ~4B + 28,58M | No disponible | Mismos parámetros añadidos sin bucle (K=1) | Apache-2.0 | Incluido en el repo |
| K=2 fijo (arm2_looped_k2) | ~4B + 28,58M | No disponible | Bucle fijo de 2 pasadas (48L virtuales) | Apache-2.0 | Incluido en el repo |

La comparación con otros modelos de razonamiento de tamaño similar (por ejemplo, variantes de 4B con decodificación extendida o modelos con modo thinking) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es autónomo: requiere descargar y cargar Qwen/Qwen3-4B como base; el repo solo contiene los pesos del retrofit.
- El soporte de despliegue está limitado al runtime PyTorch incluido; no se documenta integración con vLLM, TGI, llama.cpp u Ollama, lo que complica el despliegue en producción a gran escala.
- El modo K=2 fijo y K=3 fijo reducen el throughput de forma notable (12,42 y 9,82 tok/s a b=1 frente a 20,57 del base) y empeoran algunas métricas de código (BigCodeBench baja de 36,7% a 33,3% en K=2 y K=3).
- El adaptativo también degrada ligeramente algunas métricas respecto al base: CanItEdit (42,9% a 38,1%), BigCodeBench (36,7% a 35,0%) y MMLU (73,0% a 70,0%), y en MATH-500 Hard L4-L5 el K=2 fijo supera al adaptativo (45,0% vs 40,0%).
- Los benchmarks tienen tamaños de muestra pequeños (n entre 40 y 105 por benchmark, 515 en total), lo que implica intervalos de confianza amplios; las diferencias de 1-2 pp deben interpretarse con cautela.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo, toxicidad o robustez en la información proporcionada; al heredar el comportamiento de Qwen3-4B, arrastra sus sesgos y limitaciones idiomáticas.
- Idiomas soportados no especificados en la model card; no hay garantía de comportamiento multilingüe más allá del base.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card de Qwen3-4B antes de usarlo con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene verificar las condiciones de atribución del modelo base.
- Proyecto de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-4B-Looped-Retrofit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Plataforma Mubit: https://beta.mubit.ai
- Runtime de inferencia: `modeling_looped_retrofit.py` (incluido en el repo)
- Resultados estructurados: `benchmark_summary.json` (incluido en el repo)
- Checksums criptográficos: `sha256_manifest.json` (incluido en el repo)
- Checkpoints: `checkpoints/arm3_adaptive_k123.safetensors`, `checkpoints/arm2_looped_k2.safetensors`, `checkpoints/arm1_ctrl.safetensors`
- Licencia: `LICENSE` (Apache-2.0, incluida en el repo)
