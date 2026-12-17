# lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB

## Resumen

`lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB` es una cuantizacion GPTQ de 3 bits en formato MLX del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario lazzyfair bajo el proyecto COTW (Code of the West). El objetivo es permitir la ejecucion del modelo base completo (56,8B parametros totales, arquitectura MoE con 3B activos, pesos BF16 originales de 113,7 GB) en Macs con Apple Silicon y 24 GB de memoria unificada, sin degradar el rendimiento de macOS.

La version actual de los pesos, denominada `B2-C6`, se calibro con GPTQ sobre 1.048.576 tokens disjuntos y sin division de expertos, y ocupa 14,15 GB de VRAM en carga (16,17 GB de pico con un prompt de 12,5K tokens) y 25 GB en disco. Incluye vision y OCR, tool calling nativo, control de modo thinking y un servidor compatible con la API de OpenAI, con decodificacion especulativa adaptativa basada en un head MTP.

Es relevante porque demuestra que un modelo MoE multimodal de casi 57B parametros puede ejecutarse de forma local en hardware de consumo Apple con velocidades superiores a 100 tok/s en generacion de codigo, algo tradicionalmente reservado a GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56,8B (modelo base); 35B-A3B segun el identificador del repo |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; el autor reporta pruebas con prompts de 12,5K tokens |
| Tipos de cuantizacion | 3 bits GPTQ calibrado (B2-C6); pesos en MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 38,2 GB; 25 GB en disco tras carga) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` (revision `c93e56b`) es un transformer de mezcla de expertos (MoE) multimodal con 40 capas y 10.240 expertos, con 56,8B parametros totales y 3B activos por token. Esta cuantizacion `B2-C6` aplica GPTQ de 3 bits calibrado sobre 1.048.576 tokens disjuntos sin division de expertos, manteniendo los controles internos de enrutamiento a precision completa. Incluye el head de borrador rapido MTP (multi-token prediction) actualizado de Qwen para decodificacion especulativa.

El runtime v2.1 anade mejoras de inferencia especificas para MLX: drafting adaptativo con compuerta de confianza (K en [1..4], tau = 0,72), ordenacion de expertos `SwitchGLU` para L >= 2 (de 64 a 16), kernel Metal de verificacion `gated_delta` de un solo dispatch, muestreo/entropia por lotes tras la verificacion y warmup del shader de verificacion. Elimina el particionado hot/cold de kernels MoE (de 210 a 105 lanzamientos por token). Una tabla de lookup de 10,88 GB se transmite desde el SSD con `F_NOCACHE` para no consumir RAM en cache de ficheros. El servidor duerme a 0,00 GB en reposo y despierta en 5,31 s.

## Capacidades

- Generacion de texto conversacional en ingles con modo thinking controlable (etiquetas think).
- Vision y OCR (image-text-to-text), con 4/4 pruebas PASS reportadas por el autor.
- Tool calling nativo tipado y decodificacion XML booleana para herramientas.
- Razonamiento multi-paso y soporte para agentes.
- Generacion de codigo (Python) con velocidades de hasta 109,8 tok/s en modo greedy.
- Decodificacion especulativa adaptativa con head MTP.
- Servidor compatible con la API de OpenAI para integracion local.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera Python a 109,8 tok/s en frio y 110,9 tok/s en caliente, adecuado para autocompletado y generacion en editores sobre Apple Silicon de 24 GB.
- Procesamiento de documentos con OCR: la capacidad image-text-to-text permite extraer texto de imagenes y PDFs escaneados en local, sin enviar datos a la nube.
- Agentes autonomos con tool calling: el soporte nativo de function calling tipado y el razonamiento multi-paso permiten construir agentes que invocan APIs y herramientas externas desde un servidor OpenAI-compatible.
- Chat conversacional con contexto largo: el prefill de 632 tok/s a 12,5K tokens (0,23 s en cache caliente) lo hace viable para conversaciones multi-turno con historial extenso.
- Prototipado de aplicaciones multimodales en local: ideal para desarrolladores que necesitan iterar sobre pipelines de vision-lenguaje sin coste de API ni dependencia de red.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repo incluye informes de cuantizacion y logs de verificacion que sirven como referencia tecnica reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad en codigo (vs. BF16 2,788) | 2,779 |
| Recuperacion de brecha de perplejidad combinada | 47,2% |
| Recuperacion de brecha en prosa | 61,6% |
| Trivia no vista | 24/24 |
| Prefill a 12,5K tokens (frio) | 632 tok/s (0,23 s en cache caliente) |
| Generacion greedy Python (frio/caliente) | 109,8 / 110,9 tok/s |
| Generacion temp=0,7 con LRUCache | 76,8 tok/s |
| Chat muestreado (repetition_penalty=1,12) | 58,2 tok/s |
| Vision y OCR | 4/4 PASS |
| KL teacher-forced en etiquetas think vs. v1 | 0,0665 vs. 0,0593 (+12,2%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 14,15 GB en carga, 16,17 GB de pico con prompt de 12,5K tokens (1,00 GB por debajo del limite wired de 17,16 GB de macOS).
- Disco: aproximadamente 25 GB libres (repo de 38,2 GB).
- Hardware: Apple Silicon M1/M2/M3/M4 con 24 GB o mas de memoria unificada y macOS arm64.
- No esta pensado para GPUs NVIDIA; el formato MLX es exclusivo de Apple Silicon.
- Despliegue: libreria MLX, servidor compatible con OpenAI incluido en el repo.
- Latencia: despertar desde reposo en 5,31 s; prefill caliente de 12,5K tokens en 0,23 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-COTW-MLX-24GB (B2-C6) | 56,8B totales / 3B activos, 3 bits | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | No disponible | Apache 2.0 | Requiere 113,7 GB de memoria |
| Qwen4-35B-A3B-COTW-MLX-24GB (v1 B1_Hot64) | 56,8B totales / 3B activos, 3 bits | No disponible | Apache 2.0 | Version anterior, tag `v1-b1-hot64` |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay evidencia de capacidades multilingues.
- La cuantizacion de 3 bits introduce perdida de calidad: recupera el 47,2% de la brecha de perplejidad combinada frente a BF16, con un KL en etiquetas think un 12,2% superior a la version v1.
- El modelo base es multimodal pero el pipeline declarado es image-text-to-text; no se documentan capacidades de audio.
- Riesgo de alulcinacion inherente a modelos de este tamano y a la cuantizacion agresiva; no se reportan evaluaciones de seguridad.
- Restriccion de hardware: exclusivo para Apple Silicon con MLX; no ejecutable en GPUs NVIDIA ni en CPU x86.
- El recuento de parametros del repo (35B-A3B) no coincide con el del modelo base citado en la model card (56,8B); el autor indica que el recuento no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales no detalladas aqui.
- El modelo requiere 24 GB de memoria unificada; en Macs de 16 GB no es viable.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datasheet PDF: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/assets/COTW-Qwen4-35B-A3B-B2-C6-Datasheet.pdf
- Informe de cuantizacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/b2-c6-quantization-report.md
- Logs de verificacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/standalone-verification-log.md
- Tag backup v1: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/tree/v1-b1-hot64
- Dispatch 01: https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Dispatch 02: https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Dispatch 03: https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Foro mlx-lm: https://github.com/ml-explore/mlx-lm/discussions/2151
- Web del autor: https://thecodeofthewest.us
