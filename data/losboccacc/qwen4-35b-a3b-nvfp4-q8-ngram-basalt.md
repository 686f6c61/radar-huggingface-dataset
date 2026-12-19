# LoSboccacc/Qwen4-35B-A3B-NVFP4-Q8-NGRAM-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Q8-NGRAM-Basalt es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B (Qwen team) preparado por LoSboccacc para el motor de inferencia Basalt. Se trata de una variante del pack NVFP4 publicado por jesdga en la que únicamente se ha sustituido la tabla n-gram (PLE, `per_layer_token_embd.weight`) por una versión cuantizada en Q8_0 en lugar de IQ4_NL, manteniendo el resto de componentes byte a byte: expertos enrutados en NVFP4, proyecciones densas en int8, hiperconexiones en FP8, cabeza en int8, capa MTP, drafter DFlash 2 de RadixArk, torre de visión y tokenizador.

El modelo base es un MoE de 35B parámetros totales con 3B activos (según la nomenclatura A3B), con capacidad image-text-to-text. El cambio introduce una mejora medida por Basalt de aproximadamente 0,004 KLD frente a IQ4_NL a cambio de unos 10 GB adicionales en disco. Como el motor lee la tabla desde SSD bajo demanda (`--ple-io direct`), el sobrecoste es de almacenamiento y no de VRAM.

Es relevante porque ilustra el ecosistema emergente de empaquetados específicos para motores de inferencia (Basalt) con cuantizaciones mixtas por componente (NVFP4, int8, FP8, Q8_0) y decodificación especulativa integrada, orientado a GPUs NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, hiperconexiones y capa MTP) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), Q8_0 (tabla n-gram/PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (44.624.659.673 bytes, 41,56 GiB) |

## Arquitectura y entrenamiento

El paquete deriva de Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales y 3B activos. La cuantización es heterogénea por tipo de tensor: los expertos enrutados se almacenan en NVFP4 (formato de punto flotante de 4 bits para Blackwell), las proyecciones densas y la cabeza en int8, las hiperconexiones en FP8 y la tabla n-gram (PLE) en Q8_0. El pack incluye además una capa MTP (multi-token prediction) y un drafter DFlash 2 de RadixArk para decodificación especulativa, así como torre de visión para entrada image-text-to-text.

La única modificación respecto al pack base `jesdga/Qwen4-35B-A3B-Basalt` (revisión `fde27ca96fb02865c677d689a453ae23e826ddfb`) es la tabla `per_layer_token_embd.weight`, con forma `[128, 160003584]` y 21.760.487.424 bytes, redondeada una sola vez con el redondeo de referencia de ggml a partir de los valores BF16 de Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B).
- Procesamiento image-text-to-text: el pipeline declarado es image-text-to-text e incluye torre de visión.
- Decodificación especulativa mediante drafter DFlash 2 integrado en el pack.
- Predicción multi-token (capa MTP) para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPU Blackwell: el pack está diseñado para ejecutarse en tarjetas NVIDIA Blackwell con soporte NVFP4, aprovechando la cuantización de 4 bits para reducir el uso de VRAM en los expertos enrutados.
- Despliegue con decodificación especulativa: el drafter DFlash 2 incluido permite acelerar la generación de tokens en el motor Basalt sin necesidad de configurar un modelo borrador externo.
- Evaluación de precisión de cuantización: el paquete permite comparar directamente el efecto de la tabla PLE en Q8_0 frente a IQ4_NL (0,004 KLD de mejora reportada) en tareas de generación y visión-lenguaje.
- Servicio de chat multimodal con memoria en disco: al leer la tabla n-gram desde SSD (`--ple-io direct`), se puede servir el modelo con menor huella de VRAM a costa de almacenamiento local.
- Investigación sobre cuantización mixta por componente: sirve como referencia reproducible de un pipeline de cuantización heterogénea (NVFP4 + int8 + FP8 + Q8_0) con conversor documentado (`tools/convert/convert.py`).
- Prototipado en entornos con una sola GPU Blackwell: el formato `.basalt` empaqueta todos los componentes (visión, drafter, MTP, tokenizador) en un único archivo de 41,56 GiB, simplificando el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la diferencia de calidad de la tabla PLE: aproximadamente 0,004 KLD mejor con Q8_0 frente a IQ4_NL, según las mediciones del motor Basalt.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el pack usa NVFP4 para los expertos enrutados).
- Tamaño en disco: 44.624.659.673 bytes (41,56 GiB) para el archivo `.basalt`; la tabla n-gram Q8_0 añade unos 10 GB respecto al pack base IQ4_NL.
- VRAM estimada: no disponible de forma explícita; el autor indica que la tabla PLE se lee desde SSD bajo demanda, por lo que su tamaño no consume VRAM.
- Opciones de despliegue: motor Basalt (librería `basalt`), con opción `--ple-io direct` para lectura directa desde SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoSboccacc/Qwen4-35B-A3B-NVFP4-Q8-NGRAM-Basalt | 35B totales / 3B activos | no disponible | NVFP4 + int8 + FP8 + Q8_0 (`.basalt`) | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | NVFP4 + int8 + FP8 + IQ4_NL (`.basalt`) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

La diferencia principal frente al pack de jesdga es la cuantización de la tabla PLE (Q8_0 frente a IQ4_NL), con una mejora de ~0,004 KLD y ~10 GB más de disco. Frente al modelo original, ambos packs reducen el tamaño y habilitan ejecución en Blackwell con cuantización de 4 bits.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell: no es ejecutable en GPUs sin soporte NVFP4 (Ampere, Ada, etc.).
- Depende del motor Basalt y del formato `.basalt`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- La model card no documenta idiomas soportados, longitud de contexto ni resultados de benchmarks del modelo base.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben evaluarse según el modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones de los tres proyectos fuente (Qwen, jesdga y RadixArk).
- El tamaño de 41,56 GiB exige almacenamiento local suficiente y, si se usa `--ple-io direct`, un SSD con buen rendimiento de lectura aleatoria.

## Enlaces

- Hugging Face: https://huggingface.co/LoSboccacc/Qwen4-35B-A3B-NVFP4-Q8-NGRAM-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
