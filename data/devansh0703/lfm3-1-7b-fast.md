# devansh0703/lfm3-1.7b-fast

## Resumen

LFM3-1.7B Fast es una conversión cuantizada del modelo LiquidAI/LFM3-1.7B, publicada por el usuario devansh0703, pensada para ejecutarse con un motor de inferencia CUDA propio. El repositorio no contiene un modelo nuevo, sino pesos preparados específicamente para ese motor: una versión en INT4 con zero-point y grupos de 64 para la fase de decodificación (W4A16) y otra en FP8 e4m3 para la fase de prefill aprovechando los tensor cores.

El objetivo es reducir el uso de VRAM y acelerar la inferencia en GPUs de consumo con soporte de FP8 (arquitectura sm_89 o superior, como las RTX 40 / Ada). Según las mediciones del autor en una RTX 4060 Laptop de 8 GB, el motor alcanza 209,7 tok/s en decodificación con contexto corto y 9978 tok/s en prefill de 512 tokens, frente a 58,6 tok/s y 4772 tok/s de vLLM en BF16.

El modelo base es un transformer de 1,7 mil millones de parámetros con una ventana de contexto de 8192 tokens en la configuración de ejemplo del motor. Los pesos se distribuyen en dos ficheros safetensors (0,933 GB en INT4 y 1,466 GB en FP8) y la licencia de los pesos es la LFM Open License v1.0, mientras que el código del motor es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM3, modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion `max_seq=8192` del motor; el modelo base soporta al menos 4096 segun la configuracion de vLLM indicada) |
| Tipos de cuantizacion | INT4 zero-point group-64 (W4A16) para decode; FP8 e4m3 con escala por matriz para prefill |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (pesos); MIT (codigo del motor) |
| Formato de pesos | safetensors (`lfm3_zp4g64.safetensors` y `lfm3_fp8.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un transformer decoder-only de 1,7B parámetros. Esta publicación no reentrena el modelo: los pesos se cuantizan directamente desde el checkpoint bf16 original de LiquidAI. El fichero INT4 empaqueta los pesos como tensores `Q_<name>` en uint8 con forma `[N, K/2]`, escalas `S_<name>` en fp16 con forma `[N, K/64]` y zero-points `Z_<name>` empaquetados en uint8; la dequantización sigue `w = (q - zp) * scale`. El fichero FP8 almacena `W8_<name>` en uint8 con forma `[N, K]` y una escala fp32 por matriz `SW_<name>`.

La innovación técnica está en el motor: decodificación con kernels CUDA personalizados en INT4 W4A16 y prefill con tensor cores FP8 e4m3, más una ruta de fallback `prefill="fp16"` para GPUs sin tensor cores FP8. El motor usa grafos CUDA (`use_graph=True`) para reducir overhead en decodificación. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas de opción múltiple, evaluado con MMLU zero-shot.
- Inferencia con contexto de hasta 8192 tokens en la configuración del motor.
- Decodificación rápida en GPUs de consumo mediante INT4 W4A16 y prefill acelerado con FP8.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en portátil con RTX 4060: el motor consume 2,57 GB de VRAM (pesos más caché) frente a 6,03 GB de vLLM en BF16, lo que permite ejecutar el modelo junto a otras aplicaciones en 8 GB.
- Generación de texto interactiva de baja latencia: 209,7 tok/s en decodificación con contexto corto y 203,6 tok/s con 1k de contexto hacen viable la respuesta en tiempo real en un portátil.
- Procesamiento de prompts largos: el prefill FP8 alcanza 9518 tok/s con 2048 tokens, adecuado para resumir documentos o clasificar entradas extensas.
- Prototipado de pipelines de NLP en local sin depender de la nube: el modelo cabe en GPUs de consumo y usa licencia de pesos abierta con condiciones.
- Evaluación comparativa de motores de inferencia: los scripts de benchmark del repositorio permiten reproducir las cifras frente a vLLM y Ollama en el mismo hardware.
- Integración en aplicaciones de escritorio o edge con CUDA: el motor se invoca desde Python con `Lfm3Engine`, lo que facilita incrustarlo en herramientas locales.
- Experimentación académica con cuantización INT4/FP8: los pesos y el código permiten estudiar el impacto de la cuantización en precisión (MMLU 26,12 % frente a 25,72 % en bf16).

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX 4060 Laptop de 8 GB, un solo stream:

| Metrica | HF bf16 | vLLM 0.34.0 BF16 | Ollama Q4_K_M | Este motor | vs vLLM | vs Ollama | vs HF |
|---|---|---|---|---|---|---|---|
| Decode, contexto corto | 49,1 tok/s | 58,6 tok/s | 146,1 tok/s | 209,7 tok/s | 3,58x | 1,44x | 4,27x |
| Decode, contexto 1k | - | 58,2 tok/s | 143,0 tok/s | 203,6 tok/s | 3,50x | 1,42x | - |
| Prefill en frio 512 | 4928 tok/s | 4772 tok/s | 6185 tok/s | 9978 tok/s | 2,09x | 1,61x | 2,02x |
| Prefill en frio 1024 | - | 8000 tok/s | 6862 tok/s | 9747 tok/s | 1,22x | 1,42x | - |
| Prefill en frio 2048 | - | 5923 tok/s | 7365 tok/s | 9518 tok/s | 1,61x | 1,29x | - |
| VRAM (pesos + cache) | 3,46 GB | 6,03 GB | 1,17 GB | 2,57 GB | | | |

Calidad en MMLU zero-shot (14.042 preguntas, puntuación por log-probabilidad de la letra de respuesta):

| Modelo | MMLU zero-shot |
|---|---|
| LFM3-1.7B original en bf16 | 25,72 % |
| Este motor (INT4 + FP8) | 26,12 % |

La diferencia de 0,40 puntos porcentuales (57 de 14.042 preguntas) está dentro del ruido entre ejecuciones, según el autor: no hay pérdida medible de precisión por la cuantización.

## Requisitos de hardware

- VRAM estimada: 2,57 GB con pesos y caché en el motor (0,933 GB INT4 + 1,466 GB FP8); 3,46 GB en HF bf16; 6,03 GB en vLLM BF16; 1,17 GB en Ollama Q4_K_M.
- GPU recomendadas: NVIDIA con tensor cores FP8 (sm_89 o superior, serie RTX 40 / Ada). El autor midió en una RTX 4060 Laptop de 8 GB. Existe fallback `prefill="fp16"` para GPUs sin tensor cores FP8.
- Cabe en GPU de consumo: sí, en RTX 4060 Laptop de 8 GB y superiores dentro de la arquitectura Ada o posterior.
- Despliegue: motor CUDA propio (`Lfm3Engine` del repositorio GitHub), con requisitos de PyTorch 2.14, CUDA 13.0, `safetensors`, `transformers`, `huggingface_hub` y `nvcc` para los kernels JIT. Los pesos no están en formato GGUF ni preparados para vLLM u Ollama; para esas rutas debe usarse el modelo base o una conversión propia.
- Latencia y throughput: 209,7 tok/s en decode con contexto corto, 203,6 tok/s con 1k, y prefill de 9518 a 9978 tok/s entre 512 y 2048 tokens en la RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| devansh0703/lfm3-1.7b-fast (este) | 1,7B (cuantizado INT4/FP8) | 8192 en el motor | 26,12 % | LFM Open License v1.0 (pesos), MIT (motor) | Hugging Face + GitHub |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 4096 en la config de vLLM indicada | 25,72 % | LFM Open License v1.0 | Hugging Face |
| Misma base en vLLM 0.34.0 BF16 | 1,7B | 4096 | no disponible | LFM Open License v1.0 | vLLM |
| Misma base en Ollama Q4_K_M | 1,7B | no disponible | no disponible | LFM Open License v1.0 | Ollama 0.40.14 |

No se dispone de datos de benchmarks de otros modelos de 1,7B en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Motor altamente específico: requiere CUDA 13.0, PyTorch 2.14 y GPU sm_89+ para aprovechar FP8; sin esos requisitos el rendimiento cae al fallback fp16.
- Dependencia de kernels JIT compilados con `nvcc`, lo que complica el despliegue en entornos gestionados o sin compilador.
- MMLU zero-shot de 26,12 %: calidad baja en conocimiento general, típica de un modelo de 1,7B; no es apto para tareas que exijan razonamiento factual fiable sin verificación.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de las cifras del autor.
- Los benchmarks son de un único equipo (RTX 4060 Laptop, 8 GB) y con `--max-num-seqs 1` en vLLM, por lo que no representan rendimiento con batching.
- No hay soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/devansh0703/lfm3-1.7b-fast
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Código del motor: https://github.com/devansh0703/lfm3-1.7b-fast
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
