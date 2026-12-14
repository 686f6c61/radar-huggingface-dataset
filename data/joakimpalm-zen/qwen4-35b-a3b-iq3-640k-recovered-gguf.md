# Joakimpalm-Zen/Qwen4-35B-A3B-IQ3-640K-recovered-GGUF

## Resumen

Qwen4-35B-A3B-IQ3-640K-recovered-GGUF es una cuantizacion GGUF experimental del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) de aproximadamente 55.500 millones de parametros totales del que se activan unos 3.000 millones por token. Lo publica el usuario Joakimpalm-Zen dentro de su linea de investigacion "Model Surgery and Scale Recovery", orientada a comprimir modelos grandes para ejecutarlos en GPUs de consumo.

El artefacto concreto es la variante v9A, que combina precision selectiva por subconjuntos de tensores (selective-precision), recuperacion de escalas tras la cuantizacion y destilacion a partir de los pesos BF16 originales. Todos los tensores de expertos enrutados (120 en total) usan formatos IQ3 (IQ3_XXS e IQ3_S), lo que permite cargar las 40 capas del modelo en una GPU CUDA de 16 GB con una cache KV paginada en FP4 y una tabla de embeddings alojada en memoria del host.

Su relevancia practica es acotada pero clara: demuestra que un MoE de ~35B activos puede servirse en hardware de gama media con 640.000 posiciones de contexto configuradas, a costa de una degradacion medible respecto al modelo padre. No es un modelo generalista recomendado para produccion, sino un artefacto de investigacion reproducible con mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tabla de embeddings por capa (Engram) |
| Parametros totales | 55.518.065.792 (~55,5B) segun metadatos del Hub |
| Parametros activos | ~3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | 640.000 posiciones en la configuracion probada con FP4; 1.048.576 posiciones en la variante v7U |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados en IQ3_XXS e IQ3_S, tabla de embeddings en Q8_0, cache KV en FP4, resto en formatos variados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos partes (00001-of-00002 y 00002-of-00002), 37,08 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 40 capas, 35B de parametros totales y 3B activos por token, del que esta cuantizacion conserva unicamente el backbone de texto: vision y MTP (multi-token prediction) estan ausentes. La innovacion principal de este build es la combinacion de cuantizacion selectiva por tipo de tensor con recuperacion de escalas: los 120 tensores de expertos enrutados se cuantizan a IQ3, mientras que el resto de componentes usa formatos mixtos. La tabla de embeddings por capa (Engram) se almacena en Q8_0 y se lee desde memoria del host, lo que libera VRAM.

El proceso de recuperacion parte de los pesos BF16 originales de Qwen y utiliza predicciones y estados ocultos del profesor para ajustar escalas tras la cuantizacion. La ultima pasada de entrenamiento simulo el redondeo de la cache FP4 en tres de cada cuatro ventanas, con ajustes recíprocos de normalizacion en query y key para preservar el producto escalar sin redondeo. El resultado es una destilacion que modifica el modelo: el autor indica explicitamente que "la destilacion cambio el modelo".

## Capacidades

- Generacion de texto conversacional en el backbone de texto heredado de Qwen4.
- Razonamiento y generacion de codigo, con evaluacion publicada sobre entradas de codigo de 32K tokens.
- Capacidad de contexto largo: hasta 640.000 posiciones configuradas y probadas con cache KV en FP4.
- Ejecucion en GPU de 16 GB con todas las capas en dispositivo (40/40) y cache paginada.
- Compatibilidad con el motor Xyntetik Runner 1.25.0 en Linux x86-64 con CUDA.
- Soporte de tool calling, agentes, vision y audio: no disponible en la informacion proporcionada (vision y MTP ausentes por diseno en este build).

## Casos de uso

- Investigacion sobre cuantizacion de MoE: el artefacto permite reproducir los experimentos de precision selectiva y recuperacion de escalas comparando el modelo cuantizado con el padre BF16 mediante las metricas de KL y acuerdo top-1 publicadas.
- Servicio de inferencia en GPU de consumo: con una RTX 5060 Ti de 16 GB y el Runner, se pueden servir las 40 capas con contexto de 640K, util para entornos de desarrollo donde no hay acceso a A100/H100.
- Evaluacion de degradacion por cuantizacion: los archivos `RECOVERY.json`, `plan.json` y `positions.csv.gz` permiten analizar por posicion la divergencia respecto al modelo original en tareas de codigo.
- Prototipado de pipelines de contexto largo: la configuracion FP4 a 640K sirve para probar tecnicas de recuperacion de informacion y resumen sobre documentos extensos en hardware modesto.
- Benchmarking de motores de inferencia: el par de GGUF es un caso de prueba para medir colocacion de capas, gestion de cache paginada y rendimiento de decodificacion en CUDA.
- Estudio de destilacion con profesor: la metodologia descrita (uso de estados ocultos y predicciones del BF16) es replicable sobre otros MoE de la familia Qwen.
- Base para requantizacion y poda de expertos: el propio autor ofrece herramientas de requantizacion, poda de expertos y eliminacion de subcapas en el Runner, por lo que este modelo puede servir como punto de partida para variantes mas agresivas.

## Benchmarks y rendimiento

| Metrica | Resultado v9A | Objetivo | Estado |
|---|---|---|---|
| KL medio (codigo 32K, KV F16) | 0,04844 | no disponible | Cumplido |
| Acuerdo top-1 con margen | 97,46% | no disponible | Cumplido |
| Otras cinco comparaciones | no disponible | no disponible | No cumplido en una o ambas metricas |

El autor indica que v9A cumplio ambos objetivos en codigo de 32K con KV en F16, pero quedo por debajo de uno o ambos objetivos en las otras cinco comparaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB es suficiente para las 40 capas con cache KV FP4 y contexto de 640.000 posiciones; el Runner reporto 73,58 MiB libres en su presupuesto tras la colocacion.
- GPU recomendadas: GeForce RTX 5060 Ti 16 GB (configuracion probada, driver 595.112.07, Linux x86-64). No hay datos para A100, H100 u otras GPUs.
- RAM del host: necesaria para la tabla de embeddings Q8_0, la cache paginada y los buffers del runtime; el autor no especifica cantidad minima.
- Almacenamiento: 37,08 GB para los dos archivos GGUF.
- Opciones de despliegue: Xyntetik Runner 1.25.0 con el comando `./runner -m "$MODEL" --gpu auto -b 64 -t 16 -c 640000 --kv fp4 --serve`. Otros motores (llama.cpp, vLLM, Ollama, TGI) no han sido probados con este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| v9A (este repositorio) | 55,5B totales / ~3B activos | 640.000 (FP4) | Apache 2.0 | GGUF en dos partes, 37,08 GB |
| v7U (IQ2_S + IQ3 mix) | 55,5B totales / ~3B activos | 1.048.576 (FP4) | Apache 2.0 | GGUF en dos partes, 36,58 GB |
| Qwen/Qwen4-35B-A3B (padre) | 35B totales / ~3B activos | no disponible | no disponible | pesos BF16 originales, commit `e45bb95` |

La diferencia entre v9A y v7U es de 480 MiB en GPU: v9A dedica ese espacio a subir 30 tensores de expertos de IQ2_S a IQ3_XXS, a cambio de reducir el contexto configurado de 1.048.576 a 640.000 posiciones. El padre BF16 incluye vision y MTP, ausentes en ambos GGUFs.

## Limitaciones y advertencias

- La destilacion modifico el modelo: las metricas de fidelidad solo cumplen en una de seis comparaciones.
- Vision y MTP estan ausentes; no es un modelo multimodal.
- Solo se ha probado en CUDA con Linux x86-64 y el Runner 1.25.0; CPU, Metal y otros motores no estan validados.
- El archivo no tiene entrada individual en el roster de soporte del Runner.
- Requiere descargar ambas partes y mantenerlas juntas; el segundo archivo contiene la tabla de embeddings que se lee desde el host.
- La cuantizacion IQ3 en expertos enrutados implica perdida de precision frente a BF16; el riesgo de alucinacion y de degradacion en tareas fuera del dominio de codigo no esta cuantificado.
- Licencia Apache 2.0 en el artefacto, pero la licencia y condiciones del modelo padre Qwen4 no se detallan en la informacion disponible; conviene verificar antes de uso comercial.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- El contexto de 640.000 posiciones se midio con una entrada puntuada de 32K como maximo; el comportamiento mas alla de esa longitud no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ3-640K-recovered-GGUF
- Modelo padre: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Variante v7U: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF
- Coleccion del experimento: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Release del Runner 1.25.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.25.0
- Roster de soporte: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Evidencias del repositorio: `RECOVERY.json`, `plan.json`, `positions.csv.gz`, `SHA256SUMS` (en la raiz del repo de Hugging Face)
