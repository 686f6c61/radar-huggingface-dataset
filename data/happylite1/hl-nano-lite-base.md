# HappyLite1/HL-Nano-Lite-Base

## Resumen

HL-Nano-Lite-Base es el checkpoint base (pretrained) de la familia HL-Nano, una linea de modelos de lenguaje compactos desarrollada por HappyLite1 y publicada bajo licencia Apache-2.0. Se trata de un transformer de 63,98 millones de parametros entrenado completamente desde cero (sin distilacion) sobre aproximadamente 3.300 millones de tokens de texto web educativo, libros de texto sinteticos, codigo permisivo y matematicas.

El modelo esta pensado como punto de partida limpio para fine-tuning supervisado, RL, cuantizacion e investigacion en modelos pequenos, no como asistente listo para produccion. Su principal atractivo es el coste de despliegue: los pesos en Q4 ocupan unos 35 MB, lo que permite inferencia totalmente offline en hardware muy modesto. El tokenizador (32.768 tokens, orientado a codigo) se incluye en el propio repositorio.

Con una ventana de contexto de 2.048 tokens, 16 capas y atencion GQA con 4 cabezas KV, el modelo compite en la liga de los sub-100M (Pythia-70M, SmolLM2-135M), aunque entrenado con una fraccion muy pequena de los tokens de esos modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-RMSNorm, SwiGLU, GQA, RoPE) |
| Parametros totales | 63.982.080 (embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 (244 MB), FP16 (128 MB), Q4 (~35 MB) |
| Idiomas soportados | Ingles y Python |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tambien `config.json` y `hl_nano_model.py` en el repo) |

Detalle adicional de arquitectura: 16 capas, `d_model = 512`, FFN SwiGLU con dimension intermedia 1.408, 8 cabezas Q y 4 cabezas KV, QK-RMSNorm, RoPE con theta = 10000, vocabulario de 32.768 tokens (`HL-Code-Tokenizer-32K`). Tamano del repo en el Hub: 0,3 GB.

## Arquitectura y entrenamiento

Segun la model card, el modelo sigue una arquitectura transformer decoder-only propia (`hl_nano_model.py`), con normalizacion Pre-RMSNorm, activacion SwiGLU, atencion Grouped-Query Attention (8 cabezas de query y 4 de key/value) con QK-RMSNorm y codificacion posicional RoPE. Los embeddings de entrada y salida estan atados, lo que explica el conteo unico de 63.982.080 parametros.

El preentrenamiento se realizo integramente desde cero sobre aproximadamente 3.300 millones de tokens combinando cuatro datasets publicos: `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smollm-corpus`, `codeparrot/codeparrot-clean` y `HuggingFaceTB/finemath`. La model card declara ausencia de distilacion y no menciona fases de alineamiento (RLHF/DPO) en este checkpoint base; la version con razonamiento en etiquetas think y salida Python estructurada corresponde al modelo SFT separado (`HappyLite1/HL-Nano-Lite`). El tokenizador propietario de 32K esta orientado a codigo y se distribuye empaquetado en el repositorio para permitir inferencia completamente offline tras una unica descarga.

## Capacidades

- Generacion de texto autoregresiva en ingles, con foco declarado en codigo y matematicas.
- Continuacion y completado de texto/contexto (modelo base sin instrucciones).
- Soporte de vocabulario orientado a Python mediante el tokenizador de 32K.
- Contexto de 2.048 tokens para tareas de continuacion de codigo o texto moderadamente largas.
- Punto de partida para SFT, RL y cuantizacion (segun el autor, es su proposito principal).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso en este checkpoint base.
- No hay vision, audio ni modo think en este checkpoint (el SFT hermano incorpora etiquetas think).

## Casos de uso

- Fine-tuning supervisado para dominio especifico: al ser un base checkpoint limpio con licencia Apache-2.0, se puede adaptar con SFT a tareas concretas (clasificacion de texto, QA extractiva, generacion de recetas de codigo) con coste de entrenamiento muy bajo.
- Investigacion academica en scaling laws y dinamica de entrenamiento: 3.300 millones de tokens y 64M de parametros ofrecen un punto de datos reproducible desde cero para estudiar curvas de loss y transferencia.
- Clasificacion y puntuacion de texto offline: las probabilidades del modelo permiten construir clasificadores y filtros de calidad de datos ejecutandose en CPU o GPU de gama baja sin conexion.
- Generacion de codigo asistida en entornos sin red: el tokenizador orientado a Python y los 35 MB en Q4 permiten desplegar autocompletado o snippets de boilerplate en portatiles y dispositivos perifericos.
- Prototipado de razonamiento matematico: entrenado con FineMath y con un GSM8K (0-shot) documentado, sirve como base para experimentos de fine-tuning en aritmetica y problemas de prueba.
- Aprendizaje y docencia sobre LLMs: la simplicidad (16 capas, 512 de dimension) y la inclusion de `hl_nano_model.py` facilitan inspeccionar mecanismos internos, attention maps y cuantizacion sin dependencias externas.
- Pruebas de cuantizacion y estudio de degradacion: los tres formatos documentados (FP32, FP16, Q4) permiten medir el impacto de la cuantizacion en perplejidad sobre un modelo pequeno controlado.
- Evaluacion offline reproducible con `lm-evaluation-harness`: la model card detalla la configuracion exacta (0.4.13, 0-shot, FP32, `max_length=1024`), lo que facilita replicar y comparar resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, decontaminados, 0-shot salvo indicacion):

| Benchmark | HL-Nano Lite Base (este repo) | HL-Nano Lite SFT | Pythia-70M | SmolLM2-135M |
|---|---:|---:|---:|---:|
| WikiText-2 test PPL (token-level, menor mejor) | 45,82 | 67,54 | no disponible | no disponible |
| HumanEval pass@1 (164) | 0,61% | 4,88% | no disponible | no disponible |
| GSM8K 0-shot (250) | 0,80% | 2,40% | no disponible | no disponible |
| MBPP-sanitized pass@1 (257) | 0,00% | 0,00% | no disponible | no disponible |

Resultados de `lm-evaluation-harness` 0.4.13 (0-shot, FP32, `max_length=1024`, `add_bos_token=False`):

| Benchmark (0-shot) | HL-Nano Lite Base (64M, 3,3B tok) | HL-Nano Lite SFT | Pythia-70M (70M, 300B tok) | SmolLM2-135M (135M, 2T tok) |
|---|---:|---:|---:|---:|
| LAMBADA (OpenAI) acc | 24,39% | 22,71% | 18,5% | 43,0% |
| HellaSwag acc_norm | 29,70% | 29,55% | no disponible (10-shot: 27,3%) | 43,1% |
| PIQA acc / acc_norm | 60,66% / 58,71% | 61,15% / 59,74% | 59,5% / 59,1% | no disponible / 68,1% |
| ARC-Easy acc / acc_norm | 49,54% / 43,77% | 45,33% / 41,16% | no disponible / 35,0% | no disponible / 64,2% |
| ARC-Challenge acc_norm | 25,00% | 26,11% | 22,1% | 29,7% |
| WinoGrande acc | 50,20% | 51,22% | no disponible | 52,7% |
| SciQ acc / acc_norm | 73,40% / 65,70% | 72,00% / 64,60% | no disponible | 84,0% / no disponible |
| OpenBookQA acc_norm | 29,00% | 28,80% | no disponible | 33,2% |
| BLiMP (media 67 subtareas) | 73,59% | 71,91% | no disponible | 80,1% |
| Media 9 tareas canonicas | 45,31% | 44,80% | no disponible | 55,34% |
| WikiText-2 word PPL / bpb | 70,14 / 1,147 | 103,28 / 1,251 | no disponible | 23,13 / 0,847 |

	La model card senala que Pythia-70M vio 92 veces mas tokens y SmolLM2-135M 610 veces mas tokens que este modelo.

## Requisitos de hardware

- VRAM estimada: ~244 MB en FP32, ~128 MB en FP16 y ~35 MB en Q4; el overhead de activaciones y KV cache es minimo para 2.048 tokens.
- GPU recomendadas: cualquiera con >= 2 GB de VRAM sirve en FP32; no requiere GPU de datacenter. A100, H100 o RTX 4090 estan sobredimensionadas y solo tendrian sentido para entrenamiento o batched inference masivo.
- Cabe en GPU consumer: si, en cualquier GPU RTX/GTX con al menos 1-2 GB libres; tambien es viable en CPU y en Apple Silicon.
- Opciones de despliegue: la model card proporciona un script PyTorch con `safetensors` y `hl_nano_model.py`; vLLM, TGI u Ollama no se mencionan y requieren una receta de cuantizacion/integracion propia (solo se indica Q4 como tamano estimado).
- Latencia y throughput estimados: no disponibles (la model card no publica cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HL-Nano Lite Base (este recurso) | 63,98M | 2.048 | ~3,3B | Apache-2.0 | Hugging Face y Kaggle |
| HL-Nano Lite SFT | 63,98M | 2.048 | ~3,3B | Apache-2.0 | Hugging Face |
| Pythia-70M | 70M | 2.048 | 300B | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | 2.048 | 2T | Apache-2.0 | Hugging Face |

En calidad media de 9 tareas canonicas el modelo queda por debajo de SmolLM2-135M (45,31% frente a 55,34%), diferencia explicable en parte por los 610x mas tokens de entrenamiento del segundo. Frente a Pythia-70M supera en LAMBADA (24,39% vs 18,5%), ARC-Challenge (25,00% vs 22,1%) y PIQA (60,66% vs 59,5%), con una ventaja de eficiencia de datos muy grande (3,3B vs 300B tokens). Los datos de Pythia-70M para HellaSwag, ARC-Easy, WinoGrande, SciQ, OpenBookQA y BLiMP no se detallan en la ficha.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre FineWeb-Edu y corpus derivados, cabe esperar sesgos propios del texto web en ingles; el autor no publica analisis de sesgo.
- Riesgo de alucinacion: modelo base sin alineamiento (no consta RLHF/DPO), por lo que la generacion libre no es fiable y la continuacion de hechos puede producir contenido inventado.
- Capacidad muy limitada: con 64M de parametros las puntuaciones en HumanEval (0,61%), GSM8K (0,80%) y MBPP (0%) son practicamente nulas; no es apto como asistente de codigo o matematicas sin fine-tuning especifico.
- Idioma: solo ingles y Python; no se declara soporte de castellano ni multilingue.
- Contexto corto: 2.048 tokens limita tareas de documentos largos y dialogo multi-turno extenso.
- Licencia: Apache-2.0 permite uso comercial, pero la calidad del modelo acota cualquier uso en produccion sin adaptacion previa.
- Reputacion del repositorio: 262 descargas y 3 likes; no hay evaluaciones independientes que respalden las cifras de la model card, por lo que conviene validar los resultados antes de confiar en ellos.
- Entrenamiento con linea de datos educada: la combinacion de FineWeb-Edu y FineMath favorece estilo academico y puede perjudicar alineacion con estilos conversacionales.

## Enlaces

- Modelo base en Hugging Face: https://huggingface.co/HappyLite1/HL-Nano-Lite-Base
- Modelo SFT recomendado: https://huggingface.co/HappyLite1/HL-Nano-Lite
- Tokenizador: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
- Modelo en Kaggle: https://www.kaggle.com/models/happylite/hl-nano-lite
- Notebook quickstart en Kaggle: https://www.kaggle.com/code/happylite/hl-nano-lite-quickstart
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/HuggingFaceTB/finemath
- Referencias de benchmarks citadas en la model card: https://zread.ai/EleutherAI/pythia/19-benchmark-scores-overview, https://friendli.ai/models/DedeProGames/Wisp-5M, https://empero.org/writing/quark, https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Paper o blog tecnico propio: no disponible
