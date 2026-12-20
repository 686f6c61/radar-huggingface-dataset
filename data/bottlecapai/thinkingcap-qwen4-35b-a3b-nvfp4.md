# bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es la cuantizacion en NVFP4 del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un ajuste fino del Qwen4-35B-A3B del equipo Qwen (2026). Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE y un cabezal MTP (multi-token prediction), disenado para reducir el numero de tokens de salida manteniendo la precision.

Segun la model card, el ajuste ThinkingCap reduce los tokens de salida un 29 % de media y mantiene una precision media del 76,7 % frente al 77,9 % del modelo base (ambas medidas en el modelo bf16). Esta variante cuantizada emplea cuantizacion solo de pesos en 4 bits (W4A16) en formato `nvfp4-pack-quantized` de compressed-tensors, lo que reduce el peso total de 113,7 GB (bf16) a 45,7 GB, con el objetivo de habilitar el despliegue en GPU Blackwell con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, hiper-conexiones, torre de vision y cabezal MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) para expertos enrutados; FP8 (E4M3) para la tabla de embeddings de n-gramas; bf16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 35B parametros totales y aproximadamente 3B activos, que combina atencion estandar y atencion lineal, hiper-conexiones, expertos compartidos con router, una torre de vision y un cabezal MTP (multi-token prediction). Incluye ademas una tabla de embeddings de n-gramas de gran tamano (41,0 GB en bf16), orientada a la eficiencia en tokens.

La cuantizacion NVFP4 aplica valores de 4 bits E2M1 con una escala FP8 por cada 16 pesos y una escala FP32 por proyeccion de experto a los expertos enrutados de las 40 capas principales y al cabezal MTP. Las activaciones permanecen en bf16. En las capas principales los valores de 4 bits se calibraron (no redondeo al vecino mas cercano); en el cabezal MTP se redondeo al vecino mas cercano. La tabla de n-gramas se cuantiza a FP8 con una escala por tensor y por shard, y el resto de componentes (atencion, atencion lineal, expertos compartidos, router, hiper-conexiones, torre de vision, embeddings y `lm_head`) se mantiene en bf16. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con una reduccion declarada del 29 % en tokens de salida.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision.
- Razonamiento multi-paso y tareas de codigo y matematicas (capacidades heredadas del modelo base Qwen4-35B-A3B; sin benchmarks publicados en esta ficha).
- Decodificacion con cabezal MTP para acelerar la generacion.
- Soporte de despliegue en vLLM con el formato compressed-tensors.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, al reducir un 29 % los tokens de salida, abarata el coste por respuesta en despliegues con alto volumen.
- Asistentes con entrada de imagen: al incluir torre de vision, permite responder preguntas sobre capturas, documentos escaneados o imagenes en flujos de soporte.
- Generacion de codigo asistida: el ajuste hereda las capacidades de Qwen4-35B-A3B y el modo de pensamiento eficiente reduce la latencia en pipelines de autocompletado o revision.
- Despliegue en GPU Blackwell: el formato NVFP4 esta pensado para vLLM en NVIDIA B300 y RTX PRO 6000, lo que permite servir el modelo con 45,7 GB de pesos en lugar de 113,7 GB.
- Razonamiento con presupuesto de tokens: la eficiencia en tokens resulta adecuada para agentes que encadenan muchas llamadas y necesitan contener el coste.
- Evaluacion e investigacion: al ser un ajuste con licencia Apache 2.0 y variantes bf16, FP8, GGUF y MLX, facilita reproducir experimentos de cuantizacion y comparar precision frente al modelo base.

## Benchmarks y rendimiento

La model card solo aporta dos cifras agregadas, medidas en el modelo bf16:

| Metrica | ThinkingCap (bf16) | Modelo base |
|---|---|---|
| Precision media | 76,7 % | 77,9 % |
| Tokens de salida | -29 % de media | referencia |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso total del repositorio en NVFP4: 45,7 GB (frente a 113,7 GB en bf16); solo el modelo de lenguaje, sin tabla de n-gramas, torre de vision ni cabezal MTP, ocupa 23,8 GB.
- La tabla de n-gramas cuantizada ocupa 20,5 GB y la torre de vision 0,9 GB.
- Probado con vLLM en NVIDIA B300 y RTX PRO 6000 (Blackwell), segun la model card.
- No se indica si cabe en GPU de consumo; el formato NVFP4 requiere soporte Blackwell para rendimiento nativo.
- Opciones de despliegue: vLLM (formato compressed-tensors). Existen variantes GGUF, RCO GGUF y MLX para otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | no disponible | 76,7 % precision media (bf16) | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B totales / ~3B activos | no disponible | 76,7 % precision media | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 77,9 % precision media | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de precision frente al bf16; la model card no publica la evaluacion del modelo cuantizado, solo la del bf16.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- No se detallan sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- El formato NVFP4 esta optimizado para GPU Blackwell; en hardware anterior el rendimiento puede degradarse o no ser compatible.
- La calibracion de los expertos se realizo con un texto distinto al de evaluacion, lo que introduce incertidumbre sobre la generalizacion de la precision.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base bf16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Variante RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Variante MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Variante Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de BottleCap AI: https://www.bottlecapai.com/
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Blog de NVIDIA sobre NVFP4: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
