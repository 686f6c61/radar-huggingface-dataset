# iblamemohit/nano-regex-42M

## Resumen

`nano-regex-42M` es un modelo de lenguaje de tipo decoder-only con arquitectura LLaMA, desarrollado por el usuario `iblamemohit` y afinado a partir de `karpathy/tinyllamas` (en concreto del checkpoint `stories42M.pt`). Su propósito es traducir descripciones en inglés a expresiones regulares de Python (tarea NL2Regex), un problema acotado pero útil para herramientas de desarrollo, validación de formularios y generación automática de parsers.

El modelo tiene aproximadamente 42 millones de parámetros, una dimensión de embedding de 512, 8 capas y 8 cabezas de atención, con una longitud máxima de secuencia de 256 tokens y un vocabulario de 32.000 tokens. Se ha entrenado mediante SFT con enmascarado de prompt sobre 4.722 pares verificados de descripción en inglés y regex ASCII, y está pensado para ejecutarse en local con el motor de inferencia propio `nano-inference` basado en caché KV.

Su relevancia radica en dos factores: por un lado, demuestra que un modelo de tamaño muy reducido puede abordar una tarea estructurada concreta con resultados parcialmente válidos (43,3 % de regex compilables en validación); por otro, sirve como ejemplo reproducible de entrenamiento e inferencia de bajo coste en hardware modesto (incluso CPU de Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only LLaMA (RMSNorm, RoPE, SwiGLU) |
| Parametros totales | ~42 M (dim=512, 8 capas, 8 cabezas, vocab=32.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len=256`) |
| Tipos de cuantizacion | no disponible (pesos en FP16 durante entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`regex42M.pt`) y `tokenizer.bin` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo LLaMA con `dim=512`, `n_layers=8`, `n_heads=8`, `n_kv_heads=8`, `vocab_size=32000`, `multiple_of=32`, `max_seq_len=256` y `rope_theta=10000.0`. Emplea RMSNorm, RoPE y SwiGLU como componentes estándar. El modelo base es `stories42M.pt` de `karpathy/tinyllamas`, un checkpoint preentrenado de TinyLLaMA.

El ajuste se realizó mediante SFT con enmascarado de prompt sobre 4.722 pares verificados de descripción en inglés y regex ASCII, divididos en 90 % de entrenamiento y 10 % de validación. Cada objetivo se validó con `re.compile()` y se filtró a una longitud máxima de 80 caracteres. El entrenamiento se ejecutó en una GPU T4 de Google Colab con precisión mixta FP16, `batch_size=32`, `peak_lr=1.5e-4` con 80 pasos de warmup lineal y decaimiento coseno hasta `1.5e-5`, `weight_decay=0.05`, `dropout=0.1`, y parada temprana según `val_loss`. Se usó un límite explícito de parada basado en `\n` y token `<eos>`. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto condicionada a un formato de prompt específico: `Description: ...` seguido de `Regex: `.
- Traducción de descripciones en inglés a expresiones regulares de Python (NL2Regex).
- Generación de regex ASCII de hasta 80 caracteres (límite impuesto durante el entrenamiento).
- Salida con delimitadores explícitos (`\n` y `<eos>`) para facilitar el parseo del resultado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Generación automática de regex en herramientas de desarrollo: el modelo puede recibir una descripción como "Match a 10 digit phone number" y devolver `^\d{10}$`, integrándose en asistentes de código o linters que sugieran patrones.
- Validación de formularios en pipelines de backend: dado un requisito textual de un campo (por ejemplo, "extract alphanumeric strings"), el modelo propone una regex inicial que un humano o un test unitario valida antes de desplegarla.
- Educación y prototipado: sirve para explicar a desarrolladores noveles cómo se traduce una descripción natural en un patrón, con la ventaja de ejecutarse en local sin coste de API.
- Generación de parsers para logs o ficheros de texto: el modelo puede producir regex candidatas para extraer campos concretos de líneas de log, que luego se filtran con `re.compile()`.
- Experimentación en investigación sobre modelos pequeños: permite reproducir el flujo completo de SFT y evaluación de NL2Regex con un presupuesto mínimo (un solo T4 o incluso CPU para inferencia).
- Inferencia en dispositivos con recursos limitados: al tener 42 M de parámetros y ejecutarse con `nano-inference` en CPU de Apple Silicon (hasta ~276 tok/s en los ejemplos publicados), es apto para entornos sin GPU.
- Benchmarking de motores de inferencia: el modelo se usa como caso de prueba para comparar decodificación con caché KV frente a decodificación ingenua (3,68× de aceleración reportada).

## Benchmarks y rendimiento

Resultados de validación y validez de regex (conjunto de validación retenido, 60 prompts no vistos):

| Ejecución | Modelo base | Mejor `val_loss` | Regex Python válida (`re.compile`) |
|---|---|---|---|
| Run 1 (baseline) | `stories15M.pt` (dim=288, 6L) | 2.7333 | 30,0 % (18/60) |
| Run 2 (`regex42M.pt`) | `stories42M.pt` (dim=512, 8L) | 2.3625 (desde 9.5881) | 43,3 % (26/60) |

Rendimiento de inferencia local con `nano-inference` (caché KV, CPU de Apple Silicon):

| Prompt | Salida generada | Válida | Throughput |
|---|---|---|---|
| "Match a 10 digit phone number" | `^\d{10}$` | Sí | 219,4 tok/s |
| "Extracts alphanumeric strings..." | `([a-zA-Z0-9]+` | No (falta `)`) | 276,4 tok/s |

En 150 tokens generados con la misma arquitectura de 8 capas (`dim=512`), la caché KV de `nano-inference` alcanza 263,4 tok/s (569,5 ms) frente a 71,6 tok/s (2.096,4 ms) con decodificación ingenua, lo que supone una aceleración de 3,68× con coincidencia exacta de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~42 M de parámetros en FP16, los pesos ocupan del orden de 80-90 MB, más el estado de la caché KV para 256 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el autor entrenó en una T4 de Colab. También funciona en CPU (se reportan 219-276 tok/s en Apple Silicon con `nano-inference`).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: `nano-inference` (motor propio en PyTorch con caché KV); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es `.pt`, no GGUF ni safetensors.
- Latencia y throughput estimados: ~219-276 tok/s en CPU de Apple Silicon con `nano-inference`; 263,4 tok/s de media en la prueba de 150 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nano-regex-42M` | ~42 M | 256 | NL2Regex (inglés) | MIT | Hugging Face |
| `karpathy/tinyllamas` (stories42M) | ~42 M | 256 | Generación de texto general | MIT (según repositorio base) | Hugging Face / GitHub |
| `stories15M` (TinyLLaMA) | ~15 M | 256 | Generación de texto general | MIT (según repositorio base) | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en NL2Regex en la información proporcionada.

## Limitaciones y advertencias

- Tasa de validez de regex del 43,3 % en validación: más de la mitad de las salidas no compilan con `re.compile()`, por lo que el modelo no es fiable sin validación posterior.
- Longitud de contexto muy limitada (256 tokens), suficiente para descripciones cortas pero no para prompts largos o conversaciones multi-turno.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Entrenado únicamente con regex ASCII de hasta 80 caracteres; no cubre patrones Unicode, flags avanzados ni expresiones de mayor longitud.
- Riesgo de alucinación alto en un modelo de 42 M de parámetros: puede producir patrones sintácticamente plausibles pero semánticamente incorrectos.
- Requiere un formato de prompt exacto (`Description: ...\nRegex: `); desviarse de él degrada la calidad de la salida.
- Licencia MIT: permite uso comercial, pero el modelo base (`karpathy/tinyllamas`) debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia estándar (vLLM, llama.cpp, Ollama); el despliegue está atado al motor `nano-inference`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblamemohit/nano-regex-42M
- Motor de inferencia `nano-inference`: https://github.com/Iblamemohit/nano-inference
- Modelo base `karpathy/tinyllamas`: https://huggingface.co/karpathy/tinyllamas
- Dataset `tanaymehta/labelled_regex`: https://huggingface.co/datasets/tanaymehta/labelled_regex
- Dataset `qgallouedec/guess-the-regex`: https://huggingface.co/datasets/qgallouedec/guess-the-regex
