# hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX de [hletrd/kanana-2-o-1.3b-Uncensored](https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored), un modelo derivado de kakaocorp/kanana-2-o-1.3b. Está empaquetada específicamente para Apple Silicon mediante la librería `mlx-lm >= 0.31.3`, con pesos de 4 bits (`group_size=64`) y `embed_tokens` y `lm_head` mantenidos en 8 bits, lo que produce un repositorio de 1,0 GB y una construcción de aproximadamente 0,98 GB.

El modelo es de texto, bilingüe coreano-inglés, y está pensado como un LLM pequeño de 1,3B de parámetros para despliegue local en entornos con memoria limitada (portátiles Mac, equipos sin GPU dedicada). Su valor diferencial es la variante "Uncensored" del checkpoint base, que según la model card mantiene prácticamente intacto el rendimiento del base en tareas de conocimiento (MMLU, HellaSwag) mientras mejora GSM8K y elimina filtros de rechazo.

Esta huella de cuantización es relevante ahora porque permite ejecutar en Apple Silicon un modelo de chat en coreano e inglés con 6/7 aciertos de respuesta, un tamaño menor a 1 GB y degradación medible frente a BF16 (KL medio 0,0448 frente a 0,0018 del 8-bit), lo que permite elegir el nivel de compresión con datos objetivos. La ficha describe la cuantización; los datos de arquitectura y entrenamiento del modelo base se indican como no disponibles cuando no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `step3p5`; familia kanana-2-o) |
| Parametros totales | 1.3B segun el nombre del checkpoint; recuento no verificado |
| Parametros activos | No disponible (sin indicios de MoE en la informacion) |
| Longitud de contexto | No disponible (la evaluacion se hizo con `max_len=8192`) |
| Tipos de cuantizacion | MLX 4-bit (`group_size=64`), con `embed_tokens` y `lm_head` en 8-bit |
| Idiomas soportados | Coreano (`ko`), ingles (`en`) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | safetensors / MLX; requisito `mlx-lm >= 0.31.3` |
| Tamano del repo | 1.0 GB (construccion de 0.98 GB) |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored (relacion: quantized) |
| Libreria / pipeline | mlx; text-generation |
| Descargas / likes | 144 / 0 |
| Region declarada | us |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo consta la etiqueta `step3p5`, los 1.3B de parametros inferidos del nombre y un requisito de ejecucion en `mlx-lm 0.31.3`. El modelo deriva de kakaocorp/kanana-2-o-1.3b y se ejecuta en la evaluacion del autor en formato BF16 por defecto, con decoding greedy, `max_len=8192` y la plantilla por defecto `no_think`; la model card solo menciona etiquetas think como parte de la plantilla del base. No se proporciona numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El procedimiento de esta ficha es la cuantizacion post-entrenamiento: pesos de 4 bits con `group_size=64` y `embed_tokens`/`lm_head` en 8 bits, calibrada frente a MLX BF16 y medida con KL media y top-1 agreement sobre WikiText-2 (80x512), un conjunto de chat (33x512) y un held-out bilingue (39x512). El autor reporta 6/7 aciertos de respuesta en el 4-bit y en el 8-bit, frente a 7/7 en el 3-bit, con degradacion creciente y medible al bajar de 4,5 bpw (3-bit "intended for memory-limited setups").

## Capacidades

- Generacion de texto en coreano e ingles (bilingue ko/en) con pipeline `text-generation`.
- Conversacion multi-turno y plantillas de chat con la plantilla por defecto `no_think` del modelo base.
- Razonamiento basico y resolucion de problemas matematicos: GSM8K 5-shot con 14,40% strict / 55,34% flex (frente a 9,02% / 51,48% del base).
- Conocimiento general en 5-shot: MMLU 54,03%, ARC-Challenge 47,27%, HellaSwag 54,38%.
- Seguimiento de instrucciones: IFEval 0-shot con 73,75% prompt / 81,29% instruccion strict.
- Variante "Uncensored": sin filtros de rechazo del checkpoint base, apta para escenarios con politicas de contenido relajadas.
- Ejecucion local en Apple Silicon mediante MLX; compatibilidad con agentes de codigo que invoquen `mlx_lm generate`.
- No hay soporte declarado de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Chat local en Mac para desarrolladores: el modelo se lanza con `python -m mlx_lm generate --model hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit --prompt "..."` y ofrece respuestas en coreano e ingles con menos de 1 GB de pesos, util para asistencia personal sin conexion.
- Pruebas de asistentes conversacionales en coreano: el modelo esta declarado para `ko` y `en`, por lo que sirve como banco de pruebas para respuestas, plantillas y cortafuegos antes de pasar a un modelo mayor en produccion.
- Generacion de texto a gran volumen en entornos con poca RAM: la construccion de 0,98 GB permite ejecutar procesos concurrentes o incrustar el modelo en pipelines donde cargar 1,5 GB (8-bit) no es posible.
- Evaluacion de impacto de cuantizacion: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y graficas de KL/top-1 por tamano, lo que lo convierte en una referencia para comparar 3-bit, 4-bit, 6-bit y 8-bit sobre el mismo modelo.
- Experimentos de filtrado de contenido: la variante "Uncensored" sirve para estudiar el comportamiento de un modelo pequeno sin filtros de rechazo, comparando metricas frente al base (delta de -0,06 pp en MMLU y +5,38 pp en GSM8K strict).
- Prototipado de agentes de codigo: el modelo se puede invocar desde un agente mediante la "Slowstart for humans" de la model card, con `mlx-lm>=0.31.3` como unica dependencia.
- Investigacion sobre cuantizacion por grupo en Apple Silicon: `group_size=64` con `embed_tokens`/`lm_head` en 8-bit es un caso reproducible para medir KL y top-1 antes de aplicar el esquema a modelos mayores.

## Benchmarks y rendimiento

Los datos disponibles comparan la cuantizacion MLX frente a MLX BF16 (KL media y top-1), evaluados en `mlx-lm 0.31.3`, y comparan el modelo Uncensored frente al base en BF16.

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Resp. |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| **MLX 4-bit** | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54.09% | 54.03% | -0.06 pp |
| GSM8K (5-shot) | Strict / Flex | 9.02% / 51.48% | 14.40% / 55.34% | +5.38 / +3.87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48.29% | 47.27% | -1.02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54.36% | 54.38% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.08% / 83.09% | 73.75% / 81.29% | -3.33 / -1.80 pp |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMMLU, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 0.98 GB de pesos en 4-bit (1.27 GB en 6-bit, 0.84 GB en 3-bit); el requisito efectivo es la memoria unificada del chip Apple, no una GPU dedicada.
- Plataforma: Apple Silicon con MLX (`mlx-lm >= 0.31.3`); no esta pensado para CUDA ni para ejecucion nativa con llama.cpp, Ollama o TGI, que no se mencionan en la informacion disponible.
- GPUs recomendadas: no disponibles; el formato MLX no se ejecuta en A100, H100 ni RTX 4090 sin conversion.
- Encaje en GPU de consumo: si cabe en cualquier Mac con Apple Silicon, dado el tamano inferior a 1 GB y 1,3B de parametros.
- Despliegue: `python -m mlx_lm generate` o la API de `mlx_lm`; la model card ofrece una instruccion para agentes de codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de contexto: la evaluacion se ejecuto con `max_len=8192`, dato que sirve como referencia practica aunque la longitud de contexto oficial no se declara.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Idiomas | Licencia | Rendimiento citado |
|---|---:|---|---|---|---|
| kanana-2-o-1.3b-Uncensored MLX 4-bit (este) | 1.3B | MLX 4-bit, 0.98 GB | ko, en | kanana-open-license | MMLU 54.03%, GSM8K strict 14.40%, IFEval 73.75% |
| kanana-2-o-1.3b-Uncensored MLX 8-bit | 1.3B | MLX 8-bit, 1.55 GB | ko, en | kanana-open-license | Mismo modelo base; KL medio 0.001771 y top-1 97.51-98.17% |
| kakaocorp/kanana-2-o-1.3b | 1.3B | BF16 | ko, en | kanana-open-license | MMLU 54.09%, GSM8K strict 9.02%, IFEval 77.08% |
| hletrd/kanana-2-o-1.3b-Uncensored (padre) | 1.3B | BF16 | ko, en | kanana-open-license | Base de esta cuantizacion; mismas metricas del checkpoint en BF16 |

No se han proporcionado comparativas con modelos de otras familias (Llama, Qwen, Gemma) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no hay documentacion sobre sesgos en la informacion proporcionada; un modelo pequeno (1,3B) entrenado en coreano e ingles puede estar desequilibrado hacia esas lenguas y culturas.
- Alucinaciones: con MMLU 54% y GSM8K strict 14,4%, la fiabilidad factica y matematica es baja; no debe usarse para decisiones de alta precision sin supervision.
- Degradacion por cuantizacion: en 4-bit el KL medio frente a BF16 es 0,0448 y el top-1 baja a 88-91%; la cuantizacion de 3 bits cae a 74-77% de top-1 y la propia model card la restringe a entornos con memoria limitada.
- Idioma: solo ko y en; no hay soporte declarado de castellano ni de otras lenguas.
- Contexto: la longitud de contexto oficial no se documenta; la evaluacion usa `max_len=8192` como limite practico.
- Licencia: `kanana-open-license` (licencia "other") con documentos LICENSE, AIHUB_DATASETS.md y NOTICE; puede incluir condiciones de atribucion o restricciones comerciales, que conviene leer antes de desplegar.
- "Uncensored": el sufijo indica ausencia de filtros de rechazo, lo que traslada al operador la responsabilidad de moderar el contenido; perdida de -1,80 a -3,33 pp en IFEval frente al base.
- Dependencia forzosa de macOS/Apple Silicon: no es usable en servidores NVIDIA/Linux con el stack MLX.
- Descargas bajas (144) y nulo respaldo comunitario (0 likes): conviene validar el checkpoint antes de incorporarlo a un flujo estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo base (padre): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original: kakaocorp/kanana-2-o-1.3b (referenciado en la model card; enlace directo no disponible en la informacion proporcionada)
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Grafica KL media: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/NOTICE
