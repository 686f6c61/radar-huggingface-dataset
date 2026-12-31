# hypermnesic/Qwen3-8B-TS2-K9728-NF4

## Resumen
Qwen3-8B-TS2-K9728-NF4 es una variante podada y cuantizada del modelo Qwen/Qwen3-8B, publicada por el usuario hypermnesic en Hugging Face. Se combina una poda estructurada de anchura MLP guiada por uso (TS2) con cuantización de 4 bits NF4 con doble cuantización, reduciendo el ancho intermedio de las capas MLP de 12.288 a 9.728 unidades en las 36 capas. El objetivo es encajar el modelo en GPUs de 8 GB con margen para la caché KV y pasajes recuperados, sin bajar a cuantizaciones de 3 bits.

La poda se aplica antes de cuantizar y se alinea el ancho intermedio K a un múltiplo de 128, lo que evita kernels GEMM de 4 bits degradados. El autor mide latencias de proyección dense en bfloat16 frente a anchos no alineados, con una mejora de 2,03x (2,9810 ms frente a 6,0377 ms).

El modelo está pensado para uso local, con licencia Apache 2.0 y pesos en formato safetensors para transformers y bitsandbytes. Está etiquetado en francés e inglés, y la model card indica que proviene del checkpoint base de Qwen3, no de una versión ajustada para diálogo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3-8B, con GEMM de MLP comprimidas por poda TS2 y capas cuantizadas en 4 bits |
| Parámetros totales | 9.728/12.288 unidades MLP por capa en 36 capas, tras poda del 20,8% según la model card. Total de parámetros no disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NF4 de 4 bits con doble cuantización; `nb_4bit_compute_dtype=bfloat16` |
| Idiomas soportados | Francés, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B y aplica una poda de anchura estructurada en las proyecciones MLP llamada TS2, con un 20,8% de unidades eliminadas: se conservan 9.728 de 12.288 unidades en cada una de las 36 capas. El ancho resultante se elige como múltiplo de 128 (y de 256), para alinearlo con los bloques de cuantización NF4 (64/128) y con los superbloques de 256 de los cuantizados K de GGUF. Después de la poda se aplica cuantización de 4 bits NF4 con doble cuantización y precisión de cómputo en bfloat16.

Según la model card, el autor calibró con 72 secuencias y validó con 48. La medición de referencia para NF4 directo sobre Qwen3-8B indica 6,08 GB reservados, con NLL 3,0957 y KL 0,1273; una prueba previa con K=9.830 sin alinear reservaba 5,54 GB, con NLL 3,1384 y KL 0,2939. El autor indica que para esta exportación con K=9.728 no se volvieron a medir NLL ni VRAM. El checkpoint se declara derivado de los pesos de Qwen3-8B, sin evaluación obvia de ajuste para conversación.

## Capacidades
- Generación de texto, razonamiento y código por herencia de la arquitectura Qwen3-8B.
- Soporte multilingüe limitado a los idiomas declarados: francés e inglés.
- Pipeline de `text-generation` compatible con transformers y con `text-generation-inference` (etiqueta de endpoints).
- Uso local en hardware de consumo, con cuantización de 4 bits y poda para ajustar el consumo de memoria.
- Compatible con cuantización NF4 mediante bitsandbytes.
- No se indica soporte de tool calling, agentes, modo de razonamiento con etiquetas think, visión ni audio en la información disponible.
- Las capacidades de conversación no están confirmadas: el autor indica que el modelo proviene del checkpoint base y no de una versión ajustada para diálogo.

## Casos de uso
- Prototipado local en GPU de 8 GB: el modelo cabe en el hueco de VRAM disponible gracias a la poda y cuantización de 4 bits, con la ventaja de no necesitar descargar un modelo más grande ni un servidor en la nube.
- Generación de texto en francés e inglés: es útil para tareas de redacción asistida, resumen y transformación de texto en ambos idiomas.
- Evaluación de técnicas de compresión: es un caso de estudio para probar la interacción entre poda de anchura MLP y cuantización NF4 antes de aplicar la receta a otros modelos.
- Extracción de información en local: el modelo puede ejecutarse sobre documentos privados sin salida de datos, usando transformers y cuantización de 4 bits.
- Experimentación con pipelines de cuantización GGUF o NF4: la alineación de K a 9.728 está pensada para encajar con bloques de cuantización, lo que facilita la conversión posterior.
- Inferencia en escritorio con transformers: sirve como base para preparar aplicaciones de texto en equipos de consumo con GPUs modesta.
- Comparación de latencia con otros cuantizados de Qwen3-8B: los datos de GEMM y throughput del autor permiten contrastar el impacto de anchos alineados.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni compara con modelos similares.

Mediciones propias de la model card en NVIDIA GeForce RTX 5080, con `bfloat16`, M=2.048 tokens y H=4.096, sobre un sondeo aislado de GEMM de dos proyecciones:

| Ancho intermedio K | K mod 128 | K mod 256 | Latencia mediana (ms) |
|---|---:|---:|---:|
| 9.721 (odd width) | 121 | 249 | 6,0377 |
| 9.720 (múltiplo de 8) | 120 | 248 | 2,9823 |
| 9.728 (ancho TS2 alineado) | 0 | 0 | 2,9810 |

Throughput extremo a extremo sobre este modelo, en RTX 5080, transformers 5.27.1, `use_kernels=False`, prompt de 512 tokens y 128 tokens generados con `do_sample=False`:

| Prefill (tok/s) | Decode (tok/s) | VRAM pico (GiB) |
|---:|---:|---:|
| 4.274,31 | 22,23 | 9,86 |

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 5,5 GB y la model card indica 6,08 GB reservados para NF4 directo sobre Qwen3-8B; un sondeo previo con K=9.830 reservaba 5,54 GB.
- GPU recomendadas según la model card: NVIDIA GeForce RTX 5080 (16 GB) para las mediciones; el objetivo declarado es un hueco de VRAM de 6,2 a 6,8 GB en una GPU de 8 GB.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB con margen para KV cache y pasajes recuperados, según el autor.
- Opciones de despliegue: transformers con bitsandbytes y NF4; text-generation-inference por la etiqueta `endpoints_compatible`; no se documenta soporte de vLLM, llama.cpp, Ollama ni GGUF en la información disponible.
- Latencia y throughput: prefill 4.274,31 tok/s, decode 22,23 tok/s y VRAM pico de 9,86 GiB en RTX 5080 con la configuración de medición citada.
- La auditoría de la información recuerda que el recuento de parámetros no está verificado y que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-TS2-K9728-NF4 | Qwen3-8B podado TS2 + NF4 | no disponible | Apache 2.0 | Hugging Face, 34 descargas | VRAM reservada reportada en 6,08 GB para NF4 directo |
| Qwen/Qwen3-8B | Base original denso | no disponible | Apache 2.0 | Hugging Face | Checkpoint de referencia; sin poda TS2 ni cuantización NF4 |
| NF4 directo sobre Qwen3-8B | Qwen3-8B + NF4 | no disponible | Apache 2.0 | No disponible como publicación | Según la model card: 6,08 GB reservados, NLL 3,0957, KL 0,1273 |
| Sondeo K=9.830 sin alinear | Qwen3-8B podado + NF4 | no disponible | Apache 2.0 | No disponible como publicación | Según la model card: 5,54 GB reservados, NLL 3,1384, KL 0,2939 |

No se han publicado comparativas con modelos de 8B de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: es un modelo derivado del checkpoint base de Qwen3 y la model card indica que no está ajustado para diálogo, por lo que en usos conversacionales puede ser menos fiable.
- Hereda los sesgos y limitaciones del modelo original Qwen/Qwen3-8B, no documentados en la model card.
- La model card no declara resultados de NLL/VRAM para K=9.728: los datos sobre esa variante específica quedan sin remeasurar.
- Contexto y longitud máxima: no disponibles, lo que obliga a comprobar la configuración de transformers antes de desplegar.
- Idiomas: solo se declaran francés e inglés; no se garantiza calidad en otros idiomas.
- Licencia Apache 2.0 con pesos modificados; debe mantenerse la atribución a Qwen/Qwen3-8B y al autor de la receta.
- Compatibilidad: los tags incluyen transformers y bitsandbytes; la alineación de K sugiere compatibilidad con GGUF K-quants, pero no se documenta un export GGUF en la información disponible.
- Las cifras de latencia y throughput provienen de un único entorno (RTX 5080, transformers 5.27.1, `use_kernels=False`); no son extrapolables sin validación.
- El recuento de descargas (34) y likes (1) indica una publicación poco validada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-8B-TS2-K9728-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://hypermnesic.ai
