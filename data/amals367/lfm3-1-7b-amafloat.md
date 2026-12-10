# AmaLS367/LFM3-1.7B-AmaFloat

## Resumen

LFM3-1.7B-AmaFloat es un artefacto de pesos derivado de LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.700 millones de parámetros desarrollado originalmente por Liquid AI. El autor del repositorio (AmaLS367) no reentrena ni modifica el modelo: aplica una compresión sin pérdida sobre los pesos BF16 originales mediante un formato propietario denominado AmaFloat, que combina codificación Huffman canónica sobre el byte alto de cada valor BF16 con almacenamiento en crudo del byte bajo. El resultado es un contenedor `.amaf` de 2,325 GB frente a los 3,458 GB del checkpoint BF16, es decir, un 67,2 % del tamaño original, con verificación SHA-256 de que los 286 tensores se reconstruyen bit a bit idénticos.

La relevancia de esta ficha no está en el modelo base sino en el formato: AmaFloat demuestra que se puede reducir la huella de memoria de un transformer sin cuantización, sin pérdida de perplejidad y sin calibración, lo que permite ejecutar las 24 capas de un modelo de 1,7B íntegramente en una GPU de 4 GB (RTX 3050 Laptop) en lugar de descargar 6 capas a CPU. Según los datos del autor, esto eleva el decode de 3,1 a 51,7 tok/s y reduce el TTFT de 506,95 ms a 82,16 ms para 64 tokens.

El modelo base LFM3-1.7B es un transformer denso de Liquid AI con soporte multilingüe declarado para 16 idiomas. El formato AmaFloat no es cargable por `transformers`; requiere el runtime propio en Rust y su integración con `mistral.rs`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base LFM3 de Liquid AI); el artefacto es un contenedor de pesos comprimido sin pérdida |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan 512 tokens de contexto) |
| Tipos de cuantizacion | Ninguna: compresión sin pérdida BF16 bit-exacta (formato AmaFloat `.amaf`) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open v1.0 (`lfm1.0`, heredada del modelo base) |
| Formato de pesos | `.amaf` (contenedor AmaFloat, block size 4096); reconstruible a `model.safetensors` BF16 con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer denso de Liquid AI. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. El artefacto AmaFloat no introduce ningún entrenamiento adicional: es una transformación reversible de los pesos.

La innovación técnica reside en el códec de compresión. Cada peso BF16 se descompone en dos bytes: el byte alto (signo, exponente y bit superior de mantisa), cuya distribución en redes entrenadas presenta una entropía de aproximadamente 2,6 bits y se codifica con un código Huffman canónico limitado en longitud y decodificado mediante LUT; el byte bajo (cola de mantisa), de distribución casi uniforme, se almacena en crudo y en orden natural. La decodificación se realiza en registros de la GPU con el mismo orden de evaluación FMA que el kernel BF16 estándar, de modo que la salida numérica es idéntica. El comando `amafloat verify` comprueba el roundtrip SHA-256 de los 286 tensores. La integración se realiza como `QuantMethod` / `IsqType::AmaFloat` en `mistral.rs`, con fallback seguro a `UnquantLinear` para formas o dtypes incompatibles. El formato requiere CUDA sm_86 o superior.

## Capacidades

- Generación de texto en 16 idiomas declarados (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Inferencia bit-exacta respecto al modelo BF16 original: no hay degradación de perplejidad ni de calidad de generación por la compresión.
- Ejecución completa en GPU de 4 GB sin offload a CPU, lo que habilita decodificación en tiempo interactivo en hardware de gama baja.
- Compatibilidad con el runtime `mistral.rs`, incluido su modo de benchmark y la compresión de pesos en VRAM en tiempo de carga.
- Reconstrucción byte a byte del checkpoint original para su uso con `transformers` u otros runners.
- Capacidades específicas del modelo base (tool calling, razonamiento, código, visión, modo thinking) no documentadas en la información proporcionada.

## Casos de uso

- Inferencia en portátiles con GPU de 4 GB: cargar las 24 capas en una RTX 3050 Laptop permite pasar de 3,1 a 51,7 tok/s, haciendo viable un asistente local interactivo donde antes el offload a CPU lo impedía.
- Despliegue en edge devices con VRAM limitada: el contenedor de 2,325 GB deja 1.345 MiB libres para caché KV con 512 tokens de contexto, suficiente para tareas de generación corta en entornos con memoria restringida.
- Prototipado y evaluación de modelos: la reconstrucción bit-exacta permite auditar que la compresión no altera ninguna salida, útil en pipelines de validación de técnicas de compresión de pesos.
- Servicios de generación de texto multilingüe de bajo coste: los 16 idiomas declarados cubren la mayoría de mercados europeos y asiáticos para tareas de resumen, clasificación o respuesta a preguntas.
- Investigación en compresión de pesos: el repositorio sirve como referencia reproducible de compresión sin pérdida basada en entropía del byte alto, con métricas de ratio, latencia y VRAM publicadas.
- Integración en `mistral.rs` como backend de inferencia: el soporte nativo de `IsqType::AmaFloat` permite desplegar el modelo en aplicaciones Rust sin dependencia de Python.
- Benchmarking de hardware: el modo `bench` con `--prompt-len 64,256` y `--gen-len 128` permite medir TTFT y throughput de forma estandarizada en GPUs consumer.

## Benchmarks y rendimiento

Datos publicados por el autor en una NVIDIA GeForce RTX 3050 Laptop (4 GB, sm_86, ~172 GB/s, límite de 40 W), ejecutando en `mistral.rs` con `--dtype bf16 --isq amaf -n 0:24`:

| Metrica | BF16 puro | AmaFloat | Delta |
|---|---|---|---|
| Capas en GPU | 18 GPU + 6 CPU | 24 GPU + 0 CPU | Sin offload |
| VRAM ocupada (24 capas) | 3439 MiB | 2415 MiB | −1024 MiB |
| VRAM libre tras arranque | 0 MiB | 1345 MiB (KV 16 MiB, ctx 512) | +1345 MiB |
| Decode (64 tok, 2 iteraciones) | 3,1 ± 0,0 tok/s | 51,7 ± 0,1 tok/s | ×16,7 |
| Prefill / TTFT (64 tok) | 506,95 ms | 82,16 ms | ×6,2 |
| Prefill / TTFT (256 tok) | 1052,17 ms | 140,03 ms | ×7,5 |
| Tamano en disco | 3,458 GB | 2,325 GB (67,2 %) | Roundtrip SHA-256 identico, 286 tensores |

El propio autor advierte que la mejora de ×16,7 se debe principalmente a eliminar el offload a CPU y el tráfico PCIe por token. En una GPU donde el modelo ya cabe completo, la ganancia esperada es del 6-7 % en decode limitado por memoria, medida según el autor en Qwen3.5-0.8B. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2415 MiB para las 24 capas en BF16 comprimido; 3439 MiB en BF16 sin comprimir.
- VRAM libre necesaria para caché KV: 16 MiB para 512 tokens de contexto según la configuración de ejemplo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA sm_86 o superior; el autor valida en RTX 3050 Laptop de 4 GB.
- Cabe en GPU consumer: sí, en tarjetas de 4 GB o más (RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: runtime AmaFloat en Rust (`amafloat decompress`, `mistralrs bench`) con integración en `mistral.rs`; no compatible con `transformers`, vLLM, llama.cpp ni Ollama de forma directa. Para esos runners hay que reconstruir el `model.safetensors` original.
- Latencia y throughput: 51,7 tok/s de decode y TTFT de 82,16 ms (64 tokens) en RTX 3050 Laptop; 140,03 ms de TTFT para 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-AmaFloat | 1,7B | No disponible | `.amaf` (comprimido sin pérdida) | LFM Open v1.0 | Hugging Face, runtime propio |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | safetensors BF16 | LFM Open v1.0 | Hugging Face, `transformers` |
| Qwen3.5-0.8B (referencia del autor) | 0,8B | No disponible | safetensors | No disponible | Hugging Face |

La comparación con otros modelos de 1,7B no puede completarse con los datos disponibles. La única referencia cuantitativa del autor es Qwen3.5-0.8B, usada para medir la ganancia del 6-7 % en decode cuando el modelo ya cabe en GPU. No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El formato `.amaf` no es cargable por `transformers` ni por runners convencionales; requiere compilar el runtime AmaFloat en Rust y usar `mistral.rs`.
- Requiere CUDA sm_86 o superior; no hay soporte documentado para ROCm, Metal ni CPU pura.
- El modelo base puede presentar sesgos y alucinaciones habituales en transformers de 1,7B; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia LFM Open v1.0 puede imponer restricciones al uso comercial; debe revisarse el enlace de licencia del modelo base antes de desplegar en producción.
- El rendimiento medido corresponde a una única GPU de gama baja (RTX 3050 Laptop, 40 W); las cifras de throughput no son extrapolables a otros hardware.
- La ventana de contexto utilizada en los benchmarks es de 512 tokens; no se especifica la longitud máxima soportada por el modelo base.
- El repositorio no incluye `model.safetensors`; es necesario ejecutar `amafloat decompress` para obtener el checkpoint original.
- La model card está truncada en la información proporcionada; pueden existir advertencias adicionales no recogidas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/LFM3-1.7B-AmaFloat
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
