# Franjarjar/Qwen4-35B-A3B-EQ6H

## Resumen

Qwen4-35B-A3B-EQ6H es una cuantización del modelo Qwen4-35B-A3B (familia Qwen, desarrollada por Alibaba) realizada por el usuario Franjarjar con la herramienta Espetero, un motor de inferencia nativo para Metal en Apple silicon. El formato de cuantización es EQ (LaneQuant), propietario de Espetero, que almacena códigos de 3 a 8 bits con una escala de 8 bits con signo por cada 16 entradas y una escala fp16 por cada 256, diseñado para que cada lane de los kernels matriciales del GPU de Apple necesite una única escala por paso.

El modelo base es un transformer con arquitectura mixture-of-experts (MoE) de 35B de parámetros nominales y 3B activos por token (A3B), lo que lo sitúa en la categoría de modelos grandes con coste de inferencia contenido. La cuantización EQ6H aplica 6 bits a los expertos enrutados y 8 bits al resto de matrices (atención, atención lineal, experto compartido, hiperconexiones), con un pase GPTQ independiente por experto, y conserva la cabeza MTP (multi-token prediction) pero no la torre de visión, por lo que el resultado es exclusivamente de texto.

Es relevante porque demuestra una vía de despliegue de un MoE de 35B en un Mac Studio con 128 GB a 90 tokens/s en decodificación (117 con MTP), con una divergencia KL media de 0,0135 frente al modelo BF16 de referencia y un 96,2 % de coincidencia Top-1. El repositorio ocupa 53,2 GB en disco, de los cuales 30,2 GB se retienen en memoria de GPU, y requiere Espetero 0.3.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atención lineal, experto compartido, hiperconexiones y cabeza MTP |
| Parametros totales | 30.485.899.427 (dato real de safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (se miden rendimientos a 128, 2048 y 32768 tokens, sin declarar el máximo) |
| Tipos de cuantizacion | EQ (LaneQuant) de 3 a 8 bits; esta variante EQ6H: expertos enrutados a 6 bits, resto de matrices a 8 bits, embeddings y LM head MLX affine 8-bit, routers y norms BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantización EQ propietaria de Espetero (no compatible con llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención lineal, experto compartido e hiperconexiones, e incluye una cabeza MTP para decodificación especulativa. La cuantización EQ6H conserva esa topología: los expertos enrutados se codifican a 6 bits con un pase GPTQ por experto, mientras que atención, atención lineal, experto compartido e hiperconexiones se codifican a 8 bits. Los routers y las normas quedan en BF16, y la tabla de embeddings n-gram por capa se cuantiza en MLX affine 8-bit mediante `--ple-bits 8`.

El proceso de cuantización parte del checkpoint BF16 `Qwen/Qwen4-35B-A3B` (snapshot `849378c8db0d4537b7c6731738147378729d8920`). Se genera primero una copia de 8 bits (`q8`) cuya pasada forward captura estadísticas de calibración sobre `calibration_v5.txt` de mlx-lm (112.860 tokens, 55 ventanas de 2048). Las estadísticas incluyen E[x x^T] por entrada, E[x x^T] por experto enrutado para su proyección down y el recuento de filas enrutadas a cada experto. El GPTQ por experto usa la E[x x^T] propia del experto para las proyecciones down (encogida hacia su diagonal en expertos con pocas filas) y la E[x x^T] de la entrada del router escalada por experto para gate/up. Frente al mismo layout sin GPTQ (no publicado), la KLD de este archivo es un 1,0 % menor, dentro del ruido (intervalo del 95 %: -2,4 % a +0,5 %). Los archivos se escribieron con el commit `b50214c` aplicando las reglas del preset `eq6h` de `f8409b4` como `--fmt`, por lo que sus metadatos nombran el preset como `custom`.

## Capacidades

- Generación de texto en modo chat y completado, servida mediante API compatible con OpenAI, Anthropic y Ollama a través de `espetero serve`.
- Razonamiento multi-paso y decodificación especulativa gracias a la cabeza MTP incluida (aceptación de borradores de 0,45 en este archivo).
- Procesamiento de contextos largos: se han medido prefills de 2048 tokens a 1891 tokens/s y de 32K tokens en 21,6 s, con decodificación de 79 tokens/s a esa longitud.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles en la información proporcionada.
- Visión: no incluida; la torre de visión se omitió deliberadamente, por lo que el archivo es solo texto.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local en Apple silicon: el modelo se sirve con `espetero serve` y atiende clientes OpenAI, Anthropic u Ollama, lo que permite integrarlo en interfaces de chat existentes sin adaptadores. Es adecuado porque el archivo retiene 30,2 GB en GPU y decodifica a 90-117 tokens/s en un M4 Max de 128 GB.
- Procesamiento de documentos largos: con un prefill de 32K tokens en 21,6 s y decodificación a 79 tokens/s en ese contexto, resulta viable resumir o extraer información de contratos, informes o expedientes que no caben en ventanas pequeñas.
- Generación de código asistida en local: el modelo base pertenece a la familia Qwen, con tradición en tareas de código, y la cuantización preserva el 96,2 % de coincidencia Top-1, lo que permite usarlo como autocompletado o revisor en entornos sin conexión.
- Despliegue en estación de trabajo con memoria unificada: al requerir solo 48 GB de memoria del sistema, cabe en Mac con chip M-series de gama alta, lo que facilita prototipos y demos sin GPU dedicada.
- Evaluación de cuantizaciones y pipelines de compresión: las métricas publicadas (KLD media, mediana y p99, Top-1, tok/s) permiten comparar esta variante con EQ5DH, EQ4DHB y EQ3DHB para elegir el equilibrio calidad/memoria adecuado.
- Servicio por lotes con MTP: `espetero batch` con 16 prompts de chat alcanza 117 tokens/s en este archivo, útil para tareas de generación masiva en local (etiquetado, resumen, traducción) donde el coste por token importa.
- Investigación sobre formatos de cuantización: el formato EQ documentado en el repositorio de Espetero y las estadísticas de calibración publicadas permiten reproducir o auditar el proceso de compresión.

## Benchmarks y rendimiento

Los datos publicados comparan las cuatro variantes de cuantización de la misma familia, medidas contra el modelo BF16 con activaciones fp32 sobre 258.048 tokens (64 ventanas de 4096: 16 de WikiText-2 test, 16 de prosa inglesa y 32 de dos conjuntos de código, sin puntuar los primeros 64 tokens de cada ventana).

| Archivo | Disco | Memoria GPU | KLD media | KLD mediana | KLD p99 | Top-1 | Decode (tok/s) | Con MTP (tok/s) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| EQ6H (este) | 53,2 GB | 30,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % | 90 | 117 |
| EQ5DH | 50,5 GB | 27,4 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % | 90 | 119 |
| EQ4DHB | 46,5 GB | 23,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % | 92 | 120 |
| EQ3DHB | 42,8 GB | 19,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % | 93 | 117 |

Medido en un Mac Studio M4 Max (128 GB) con Espetero `f8409b4`, una ejecución exclusiva por archivo. "Decode" es una secuencia a contexto de 128 tokens con `bench_native`; "Con MTP" es `espetero batch` con 16 prompts de chat enviados de uno en uno y los valores por defecto del servidor. Este archivo hace prefill de 2048 tokens a 1891 tokens/s, tarda 21,6 s en un prompt de 32K y decodifica a 79 tokens/s en ese contexto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: mínimo 48 GB de memoria del sistema en un Mac; este archivo retiene 30,2 GB en GPU y deja la tabla n-gram de 23,0 GB en disco, leída por mmap.
- GPU: Apple silicon con Metal; las mediciones publicadas usan un Mac Studio M4 Max de 128 GB. No se contemplan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 48 GB o más; no aplica a RTX 4090 ni similares por el formato y el motor.
- Despliegue: exclusivamente Espetero 0.3.1 o posterior (`brew install JarJarFran/espetero/espetero` y `espetero serve --model ...`). No es compatible con vLLM, llama.cpp, Ollama nativo ni transformers.
- Latencia y throughput: 90 tokens/s en decodificación a contexto corto, 117 tokens/s con MTP en lote de 16 prompts, 1891 tokens/s de prefill a 2048 tokens, 21,6 s para un prefill de 32K y 79 tokens/s de decodificación a 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|:--|:--|:--|:--|:--|:--|
| Qwen4-35B-A3B-EQ6H (este) | 30,5B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face, solo Espetero | Cuantización 6/8 bits, 30,2 GB en GPU |
| Qwen4-35B-A3B-EQ4DHB | 30,5B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face, solo Espetero | 23,5 GB en GPU, KLD media 0,0253, recomendado por `espetero recommend` |
| Qwen4-35B-A3B (BF16) | 30,5B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face | Referencia de calidad; requiere bastante más memoria |
| Otros MoE de 30-35B | No disponible | No disponible | No disponible | No disponible | Sin datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas de otros fabricantes en la información proporcionada, por lo que la comparación se limita a las variantes de cuantización de la misma familia.

## Limitaciones y advertencias

- Formato propietario: los archivos EQ solo los carga Espetero; llama.cpp, MLX y transformers no pueden leerlos, lo que limita la portabilidad y obliga a usar macOS con Apple silicon.
- Sin visión: la torre de visión se omitió, así que no admite entrada de imágenes.
- Idiomas no declarados: la model card no especifica la cobertura lingüística, por lo que el rendimiento fuera del inglés y el chino (idiomas habituales de la familia Qwen) no está garantizado.
- Pérdida de calidad por cuantización: KLD media de 0,0135 y p99 de 0,170 frente al BF16; en colas de distribución la divergencia es mayor y puede afectar a tareas sensibles a tokens de baja probabilidad.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización puede amplificarlo en casos límite, y no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el motor Espetero es MIT y el formato EQ está atado a él; conviene revisar las condiciones de Espetero para despliegues en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador del modelo base; la reproducibilidad depende de los commits citados (`f8409b4`, `b50214c`).
- Metadatos inconsistentes: el preset se registra como `custom` aunque se aplicaron las reglas de `eq6h`, lo que puede confundir auditorías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Variante EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Variante EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- Repositorio de Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
