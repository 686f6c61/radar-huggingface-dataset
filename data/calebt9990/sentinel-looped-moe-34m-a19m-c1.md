# calebt9990/sentinel-looped-moe-34m-a19m-c1

## Resumen

SentinelLooped-MoE-34M-A19M-C1 es un modelo de lenguaje causal de tipo Mixture-of-Experts con profundidad recurrente, desarrollado desde cero por el usuario calebt9990. Cuenta con 34,4 millones de parametros totales y 19,2 millones activos por token, y fue entrenado sobre 497,88 millones de tokens unicos del corpus curado v4-C1 con un esquema Warmup-Stable-Decay y optimizacion combinada de Muon NS-5 y AdamW en lotes 3D.

El modelo no esta pensado para generacion de texto real: su propia model card advierte de que la decodificacion voraz entra rapidamente en bucles de repeticion y alucinaciones. Su proposito es servir como checkpoint reproducible para estudios de escalado y ablaciones de arquitectura, asi como backbone preentrenado para el modelo derivado sentinel-curator-34m-a19m-c1, orientado a filtrado rapido de documentos.

Su relevancia actual reside en la exploracion de topologias MoE con profundidad recurrente (looping) a escala muy reducida, donde se puede medir el efecto del numero de bucles K sobre la perplejidad (BPB) y analizar el balanceo de expertos con coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con profundidad recurrente (2 capas densas de preludio + 4 capas MoE nucleo repetidas K=3 veces + 2 capas densas de coda) |
| Parametros totales | 34.422.496 (34,4M) |
| Parametros activos | 19,2M por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF ni similares) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con topologia de profundidad recurrente: 2 capas densas de preludio, un nucleo de 4 capas MoE que se ejecuta K=3 veces (16 capas efectivas) y 2 capas densas de coda. La dimension oculta es d=256 con 4 cabezas de atencion. Cada capa del nucleo MoE dispone de 32 expertos enrutados mas 1 experto compartido, con d_ff=256 y seleccion top-3. El modelo no implementa KV-cache en su implementacion de investigacion.

El entrenamiento se realizo desde cero sobre 497,88 millones de tokens unicos del corpus curado v4-C1, con un schedule Warmup-Stable-Decay (WSD) y optimizacion en lotes 3D combinando Muon NS-5 con AdamW. El balanceo de carga entre los 32×4 expertos se mantuvo en el rango 0,93–1,07× sin expertos muertos. La ganancia por bucle (K=1 a K=3) se midio en BPB, pasando de 1,1471 a 1,0907 (una mejora de -0,0564 BPB). El BPB macro en 4 dominios es de 1,29042 (v4_holdout 1,12505, pile_math 1,80991, pile_code 0,89209, pile_wiki 1,33462).

## Capacidades

- Generacion de texto causal a nivel de investigacion, sin instrucciones ni alineacion de seguridad.
- Razonamiento y codigo solo en forma muy limitada: el propio autor indica que no es utilizable para generacion coherente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: profundidad recurrente configurable mediante el parametro num_loops (K) en generate_text, util para ablaciones de arquitectura.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Ablaciones de arquitectura MoE con profundidad recurrente: el modelo permite comparar K=1 frente a K=3 y medir el impacto en BPB con un coste de entrenamiento e inferencia muy bajo, ideal para validar hipotesis antes de escalar.
- Analisis de enrutamiento de expertos: al tener 32 expertos enrutados mas 1 compartido por capa y un balanceo documentado de 0,93–1,07×, sirve para estudiar politicas de enrutamiento top-3 y detectar colapso de expertos.
- Backbone para fine-tuning de clasificacion o regresion: el modelo se publica como base preentrenada para el curator sentinel-curator-34m-a19m-c1, que si es practicamente usable para filtrado rapido de documentos.
- Evaluacion de BPB en dominios especificos: con BPB macro de 1,29042 y desglose por dominio (math, code, wiki, holdout), es util como referencia reproducible en experimentos de escalado.
- Investigacion academica sobre transformers recurrentes en profundidad: permite reproducir el efecto del loop gain (1,1471 a 1,0907 BPB) en un entorno controlado y de bajo coste.
- Benchmarking de velocidad de inferencia en GPU consumer: el modelo cabe en VRAM muy reducida y permite medir throughput de implementaciones MoE personalizadas con torch.compile.
- Prototipado de pipelines de curacion de datos: como backbone del curator, se emplea para puntuar documentos con criterios de calidad antes de entrenar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de BPB y una comparativa de velocidad y correlacion de ranking frente a QuRater-1.3B y FineWeb-Edu 109M en 10.000 documentos de Shard-0, en A100-SXM4-40GB con bf16 y max_length=512:

| Clasificador (bf16, len=512, A100-40GB) | Modo / Batch | Docs/s | VRAM pico | Speedup vs QuRater | Axis-Scores/s vs QuRater |
|---|---|---:|---:|---:|---:|
| Sentinel-34M (K=1, 5 ejes) | eager bs=256 | 2.808,1 ± 13,9 | 2.458 MiB | 17,44× | 21,79× |
| Sentinel-34M (torch.compile, 5 ejes) | compiled bs=256 | 7.182,5 ± 18,3 | 1.181 MiB | 33,90× | 42,37× |
| FineWeb-Edu 109M (torch.compile, 1 eje) | compiled bs=256 | 2.028,0 ± 3,5 | 2.033 MiB | 9,57× | 2,39× |
| QuRater-1.3B (eager / compiled, 4 ejes) | bs=64 / bs=128 | 161,1 / 211,9 | 4.031 / 5.159 MiB | 1,00× | 1,00× |

En correlacion de ranking por eje (Spearman ρ y solapamiento top-30% sobre N=10.000 documentos), sentinel_knowledge (19,35M activos) supera a FineWeb-Edu 109M en QuRater:Required Expertise (ρ=+0,766 / 70,1% frente a +0,686 / 62,3%), mientras que FineWeb-Edu 109M lidera en Educational Value (+0,712 frente a +0,620) y Facts and Trivia (+0,615 frente a +0,584). Los 4 ejes de QuRater-1.3B son mas ortogonales entre si (ρ=0,425–0,735) que los de Sentinel-34M (ρ=0,723–0,972).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2–2,5 GiB en bf16 segun modo (compiled o eager) y batch, segun los datos del autor en A100.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; en A100-SXM4-40GB el modelo usa 1.181 MiB con torch.compile y bs=256.
- Cabe holgadamente en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con trust_remote_code=True (implementacion PreTrainedModel de investigacion, sin KV-cache); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 7.182,5 docs/s con torch.compile y bs=256 en A100-40GB (medido en tarea de clasificacion, no generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SentinelLooped-MoE-34M-A19M-C1 | 34,4M total / 19,2M activos | 1024 | Apache-2.0 | Hugging Face | Checkpoint de investigacion, no usable para generacion |
| FineWeb-Edu 109M | 109M densos | no disponible | no disponible en la informacion | Hugging Face | Clasificador de calidad; lidera en Educational Value y Facts and Trivia |
| QuRater-1.3B (princeton-nlp) | 1.280M densos | no disponible | no disponible en la informacion | Hugging Face | 37,0× total / 66,1× activo frente a Sentinel-34M; 4 ejes mas ortogonales |

## Limitaciones y advertencias

- No es utilizable para generacion de texto real: con 34M totales / 19M activos y 498M tokens, la decodificacion voraz repite frases de inmediato y alucina.
- Sin instruction tuning ni alineacion de seguridad: no debe desplegarse en produccion orientada a usuarios.
- Ventana de contexto muy limitada (1024 tokens) y sin KV-cache en la implementacion publicada.
- Solo ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion y de bucles de repeticion en generacion libre.
- El modelo depende de codigo personalizado (trust_remote_code=True), lo que implica revisar el codigo antes de ejecutarlo.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero el modelo no es funcionalmente apto para tareas generativas en produccion.
- Los ejes de Sentinel-34M estan mas correlacionados entre si (ρ=0,723–0,972) que los de QuRater-1.3B, lo que reduce su independencia como clasificador multi-eje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Repositorio de codigo y bitacora de investigacion: https://github.com/calebtt/sentinel-looped-moe
- Modelo derivado (curator): https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Dataset de puntuaciones FineWeb-10BT: https://huggingface.co/datasets/calebt9990/sentinel-fineweb10bt-scores
- Resultados de fase 2: https://github.com/calebtt/sentinel-looped-moe/blob/main/docs/PHASE2_RESULTS.md
- Modelo comparable QuRater-1.3B: https://huggingface.co/princeton-nlp/QuRater-1.3B
