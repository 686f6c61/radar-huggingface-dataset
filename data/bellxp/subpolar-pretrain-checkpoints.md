# BellXP/SubPolar-Pretrain-Checkpoints

## Resumen

SubPolar-Pretrain-Checkpoints es una coleccion de 39 checkpoints de preentrenamiento en dominio de texto (FineWeb-Edu) sobre tres escalas de Qwen3: 150M, 400M y 1.3B de parametros. La publica el usuario BellXP y acompana al trabajo "SubPolar: Moving-Subspace Polar Optimization Across Language Model Training", centrado en reducir el estado del optimizador mediante optimizacion en subespacios de rango reducido combinada con descomposicion polar. El objetivo es estudiar hasta que punto se puede reducir la memoria del estado del optimizador sin degradar la perdida de validacion frente a AdamW, Muon, FIRA, APOLLO o GaLore2.

El repositorio no es un modelo listo para produccion, sino un catalogo de checkpoints experimentales que permite reproducir y comparar regimenes de optimizacion (rango completo frente a medio rango d/2 y cuarto de rango d/4). Todos los checkpoints son ficheros `safetensors` en `bfloat16` con configuracion y tokenizer de Qwen3, lo que facilita su carga con `transformers` y `vLLM`.

Es relevante ahora porque la escalabilidad del estado del optimizador se ha convertido en un cuello de botella real del preentrenamiento: en el checkpoint mayor, SubPolar r=1024 declara 1.586,55 MiB de estado total frente a 13.004,81 MiB de AdamW fp32, con una perdida de validacion de 2,5086 frente a 2,4886. Los 39 checkpoints se distribuyen en 273 ficheros que suman 38,27 GB (35,64 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (causal LM) |
| Parametros totales | Tres escalas: 150M, 400M y 1.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el preentrenamiento (secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible en los checkpoints publicados (pesos en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bfloat16 |

Detalles adicionales por escala, segun la model card:

| Escala | Dimension oculta (d) | Embeddings | Pasos | Tokens de entrenamiento | Tamano por subcarpeta |
|---|---|---|---|---|---|
| Qwen3-150M | 768 | atados (tied) | 6.000 | 3,15B | 395,9 MB |
| Qwen3-400M | 1024 | atados (tied) | 16.000 | 8,39B | 863,9 MB |
| Qwen3-1.3B | 2048 | no atados (untied) | 40.000 | 20,97B | 3,42 GB |

Protocolo de entrenamiento comun: FineWeb-Edu tokenizado con el tokenizer de Qwen3, longitud de secuencia L=1024 y batch global de 512 (524.288 tokens por paso).

## Arquitectura y entrenamiento

Los checkpoints emplean la arquitectura Qwen3 en su variante decoder-only causal, con dimension oculta d=768 (150M), d=1024 (400M) y d=2048 (1.3B). Los modelos de 150M y 400M usan embeddings atados; el de 1.3B usa embeddings no atados. Se entrenaron sobre FineWeb-Edu con el tokenizer de Qwen3, secuencia fija de 1024 tokens y batch global de 512, alcanzando 3,15B, 8,39B y 20,97B tokens respectivamente.

La innovacion tecnica principal es el optimizador SubPolar: mantiene el estado del optimizador en un subespacio de rango r (d/2 o d/4) y emplea descomposicion polar con transporte de base ortonormal, Q_t = P_t^T P_{t-1}, para seguir el subespacio entre pasos. El repositorio incluye ablaciones y baselines de rango completo (Muon, Muon-8bit, AdamW fp32, AdamW-8bit) y de rango reducido (FIRA, APOLLO, GaLore2, SCALE) para comparar perdida de validacion, ZS-6 y coste de estado. La model card reporta un efecto de interaccion 2x2 de signo invertido de -0,2870 nats en Qwen3-150M al activar el transporte Q_t (3,0893 con Q_t frente a 3,3774 sin Q_t con gap=1), y senala que los gradientes en regimen estacionario abarcan un rango efectivo del 55,2%-62,6%.

No se mencionan en la informacion disponible fases de ajuste fino supervisado, RLHF o DPO para estos checkpoints de preentrenamiento; el repositorio enlaza colecciones separadas de SFT y RLVR.

## Capacidades

- Generacion de texto autoregresiva en ingles, en el dominio de FineWeb-Edu.
- Modelo base de preentrenamiento: util como punto de partida para fine-tuning, no como modelo de instrucciones.
- Capacidades multilingues limitadas al ingles (etiqueta `en`).
- No se documentan tool calling, function calling ni capacidades de agente.
- No se documentan modos de razonamiento, vision ni audio.
- Compatible con `transformers` (AutoModelForCausalLM, AutoTokenizer) y con despliegue via `vLLM` desde una subcarpeta descargada con `snapshot_download`.
- Etiquetas del repositorio orientadas a investigacion: `subpolar`, `qwen3`, `pretraining`, `fineweb-edu`, `subspace-optimization`, `polar-decomposition`.

## Casos de uso

- Investigacion comparativa de optimizadores: cargar las subcarpetas de una misma escala y reproducir las metricas de perdida de validacion y ZS-6 para validar el efecto del rango y del transporte de subespacio.
- Estudio de eficiencia de memoria del estado del optimizador: comparar el estado total de SubPolar r=d/2 frente a AdamW fp32, Muon y FIRA en las tres escalas para estimar ahorros en campanas de preentrenamiento.
- Analisis de rango efectivo de gradientes: usar los checkpoints de Muon de rango completo junto a los de SubPolar para medir el ancho de banda de captura por paso.
- Punto de partida para fine-tuning en dominio: los checkpoints de 400M y 1.3B, con 8,39B y 20,97B tokens de FineWeb-Edu, sirven como inicializacion para tareas posteriores en ingles.
- Experimentos de bajo presupuesto en GPU unica: los checkpoints de 150M (395,9 MB por subcarpeta) permiten ejecutar ciclos completos de evaluacion y comparacion en hardware modesto.
- Docencia y replicacion metodologica: la disponibilidad de 23 checkpoints de 150M, 10 de 400M y 6 de 1.3B facilita disenar practicas de comparacion de optimizadores con semilla controlada.
- Despliegue de referencia para validacion de pipelines: usar `vLLM` sobre una subcarpeta concreta para comprobar que el flujo de `snapshot_download` + inferencia funciona antes de escalar.

## Benchmarks y rendimiento

Los datos disponibles son perdida de validacion y ZS-6 (porcentaje) del catalogo de la model card. Se resumen los checkpoints destacados:

| Subcarpeta | Optimizador | Rango | LR | Perdida de validacion | ZS-6 (%) | Estado total (MiB) |
|---|---|---|---:|---:|---:|---:|
| `qwen3-1.3b/subpolar/r1024` | SubPolar | 1024 (d/2) | 1,5e-3 | 2,5086 | 60,51 | 1.586,55 |
| `qwen3-1.3b/subpolar/r512` | SubPolar | 512 (d/4) | 3e-3 | 2,5933 | 57,38 | 854,32 |
| `qwen3-1.3b/muon/8bit` | Muon-8bit | Completo | 1,5e-3 | 2,4710 | 61,44 | 5.782,50 |
| `qwen3-1.3b/adamw/fp32` | AdamW (beta2=0,999) | Completo | 1,5e-3 | 2,4886 | 61,55 | 13.004,81 |
| `qwen3-1.3b/adamw/8bit` | AdamW-8bit (beta2=0,95) | Completo | 1,5e-3 | 2,4950 | 61,12 | 3.302,00 |
| `qwen3-1.3b/fira/r512` | FIRA | 512 (d/4) | 6e-3 | 2,6045 | 58,12 | 7.628,81 |
| `qwen3-400m/subpolar/r512` | SubPolar | 512 (d/2) | 2e-3 | 2,7847 | 52,49 | 397,27 |
| `qwen3-400m/subpolar/r256` | SubPolar | 256 (d/4) | 4e-3 | 2,8760 | 50,72 | 214,15 |
| `qwen3-400m/muon/bf16` | Muon | Completo | 2e-3 | 2,7316 | 53,29 | 1.703,41 |
| `qwen3-400m/muon/8bit` | Muon-8bit | Completo | 2e-3 | 2,7340 | 53,34 | 1.446,25 |
| `qwen3-400m/adamw/8bit` | AdamW-8bit (beta2=0,95) | Completo | 2e-3 | 2,7617 | 52,66 | 825,55 |
| `qwen3-400m/adamw/fp32` | AdamW (beta2=0,999) | Completo | 2e-3 | 2,7629 | 52,63 | 3.251,41 |
| `qwen3-400m/scale` | SCALE | Completo | 2e-3 | 2,8656 | 49,67 | 1.187,41 |
| `qwen3-400m/fira/r256` | FIRA | 256 (d/4) | 1e-2 | 2,8699 | 51,02 | 1.907,41 |
| `qwen3-400m/apollo/r256` | APOLLO | 256 (d/4) | 2e-3 | 2,9113 | 49,67 | 1.907,41 |
| `qwen3-400m/galore2/r256` | GaLore2 | 256 (d/4) | 1e-2 | 3,0496 | 47,73 | 1.907,41 |
| `qwen3-150m/subpolar/r384-lr6e-3` | SubPolar | 384 (d/2) | 6e-3 | 3,0897 | 46,99 | 114,10 |

Datos estadisticos y comparativas declaradas en la model card:

- Resumen de 3 semillas en Qwen3-150M: SubPolar r=384 puro alcanza 3,0889 +/- 0,0023 de perdida de validacion y 47,35 +/- 0,35% en ZS-6.
- SubPolar de medio rango supera a FIRA r=d/4 en 0,085-0,096 nats en 150M, 400M y 1.3B (41,5 desviaciones estandar en 150M) con un estado oculto 1,8 veces menor, y se acerca a AdamW con un estado total de 4 a 12 veces menor.
- La ablacion de transporte ortogonal reporta un efecto de interaccion 2x2 de -0,2870 nats en Qwen3-150M (3,0893 con Q_t frente a 3,3774 sin Q_t, gap=1).
- La subcarpeta `qwen3-150m/subpolar/r384-lr6e-3` guarda el checkpoint inicial de semilla 1337 (3,0897 de perdida, 46,99% ZS-6), mientras que la repeticion cronometrada con transporte registra 3,0893 y 47,74%.

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: el checkpoint de 1.3B ocupa 3,42 GB por subcarpeta; el de 400M, 863,9 MB; el de 150M, 395,9 MB. La VRAM minima de inferencia ronda esos pesos mas el cache KV, no cuantificado en la informacion disponible.
- Cabe en GPU de consumo: los tres tamanos son compatibles con GPUs consumer de 8-24 GB (por ejemplo, RTX 3060, RTX 4070, RTX 4090) en bfloat16, sin datos de latencia concretos.
- Entrenamiento experimental: las cifras de estado del optimizador de la model card (por ejemplo, 1.586,55 MiB para SubPolar r=1024 frente a 13.004,81 MiB para AdamW fp32 en 1.3B) permiten dimensionar la memoria de optimizacion en GPUs de 24-80 GB, aunque no se indican GPU concretas.
- Despliegue recomendado: `transformers` con `device_map="auto"` y `torch_dtype=torch.bfloat16`; `vLLM` requiere descargar la subcarpeta con `snapshot_download` y apuntar a la ruta local, porque el repositorio no tiene `config.json` en la raiz.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No se documentan GGUF ni cuantizaciones para llama.cpp u Ollama.

## Comparativa con modelos similares

Comparativa interna entre los propios checkpoints de la misma escala, con perdida de validacion y estado total, que es la referencia disponible en el repositorio:

| Modelo / variante | Escala | Contexto | Perdida de validacion | ZS-6 (%) | Estado total (MiB) | Licencia |
|---|---|---:|---:|---:|---:|---|
| SubPolar r=1024 (d/2) | 1.3B | 1024 | 2,5086 | 60,51 | 1.586,55 | Apache 2.0 |
| Muon-8bit | 1.3B | 1024 | 2,4710 | 61,44 | 5.782,50 | Apache 2.0 (repositorio) |
| AdamW fp32 | 1.3B | 1024 | 2,4886 | 61,55 | 13.004,81 | Apache 2.0 (repositorio) |
| FIRA r=512 (d/4) | 1.3B | 1024 | 2,6045 | 58,12 | 7.628,81 | Apache 2.0 (repositorio) |
| SubPolar r=512 (d/2) | 400M | 1024 | 2,7847 | 52,49 | 397,27 | Apache 2.0 |
| Muon bf16 | 400M | 1024 | 2,7316 | 53,29 | 1.703,41 | Apache 2.0 (repositorio) |
| GaLore2 r=256 (d/4) | 400M | 1024 | 3,0496 | 47,73 | 1.907,41 | Apache 2.0 (repositorio) |

No se proporcionan comparaciones con modelos externos de terceros; para modelos Qwen3 publicados oficialmente no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Son checkpoints de preentrenamiento bruto, no modelos instruidos: no cabe esperar seguimiento de instrucciones ni formato conversacional.
- La ventana efectiva de entrenamiento es de 1024 tokens; la informacion disponible no indica extension de contexto posterior.
- Solo ingles: cualquier uso en castellano u otros idiomas carece de validacion.
- Riesgo de alucinacion y de texto incoherente propio de modelos de 150M-1.3B entrenados con 3,15B-20,97B tokens y sin alineacion.
- El repositorio no tiene `config.json` en la raiz: es necesario cargar por subcarpeta o descargarla con `snapshot_download`, lo que complica pipelines de despliegue automatizados.
- ZS-6 y perdida de validacion no son benchmarks estandar de calidad de tarea; no hay MMLU ni HumanEval para basar evaluaciones comparativas con modelos externos.
- Parte del catalogo son registros de una sola semilla e incluyen baselines de otros optimizadores, por lo que no deben interpretarse como variantes mejoradas del modelo.
- La subcarpeta `qwen3-150m/subpolar/r384-lr6e-3` difiere ligeramente de la repeticion con transporte (3,0897 frente a 3,0893 de perdida), por lo que hay que fijar la referencia estadistica correcta en cada evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de ajuste de instrucciones y de datos fuera de FineWeb-Edu limita su utilidad directa en produccion.
- Las cifras de estado del optimizador y de rango efectivo provienen del propio autor y no se han reproducido de forma independiente en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Coleccion SubPolar: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Paper preimpreso (PDF): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Logs de la campana: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints SFT: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Checkpoints RLVR: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
