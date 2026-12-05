# FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF

## Resumen

Qwen3.8-27B-Sasori-2bit-GPU-GGUF es una cuantización extrema no oficial del modelo Qwen3.8-27B de Qwen, publicada por el usuario FardoX en Hugging Face. El modelo original, de unos 27.300 millones de parámetros y 54 GB en bf16, se comprime hasta 1,99 bits por peso, reduciendo su tamaño a 6,8 GB (una reducción de aproximadamente 8×). El repositorio está orientado específicamente a inferencia en GPU mediante llama.cpp, y existe una variante complementaria para CPU con kernels optimizados.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 27B en GPUs de consumo de 12–16 GB de VRAM (incluso 8 GB con contexto corto), manteniendo cerca del 98 % del rendimiento original en benchmarks de razonamiento matemático como GSM8K y MATH-500. El método de cuantización combina rotación block-Hadamard, GPTQ vectorial sobre la rejilla IQ2_XXS y destilación posterior sobre texto autogenerado, una técnica notable a niveles de bits tan bajos.

Se trata de un derivado no oficial bajo licencia Apache-2.0, con formato GGUF y soporte de un proyector de visión (archivo mmproj) incluido, aunque este último no fue probado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles no disponibles en la ficha |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,99 bits/peso (ECTV, variante principal); 2,08 bits (Qwen3.8-27B-rapido.gguf, mismos pesos); rejilla IQ2_XXS con rotación block-Hadamard y GPTQ vectorial |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6,8 GB para la variante de 1,99 bits) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de la familia Qwen3 de 27.320 millones de parámetros. La ficha original del modelo base no está incluida en la información disponible, por lo que detalles como el número de capas, cabezas de atención o composición MoE no constan. El repositorio incluye un archivo mmproj (proyector de visión multimodal en F16), lo que sugiere que el modelo base dispone de capacidades visuales, aunque el autor indica que el proyector de visión no fue probado.

El proceso de cuantización es la innovación técnica principal: primero se aplica una rotación block-Hadamard seguida de GPTQ vectorial sobre la rejilla IQ2_XXS, y después una destilación "scale-only" sobre texto autogenerado por el propio modelo, manteniendo el mismo número de bits. Además, el parche de llama.cpp introduce un nuevo tipo de peso llamado ECTV con kernels tanto para CPU como para CUDA. El resultado es una pérdida mínima: GSM8K cae de 0,889 a 0,870 (97,9 % del original) y MATH-500 de 0,694 a 0,674 (97,1 %), medidos con el mismo harness de llama.cpp y el original en bf16.

## Capacidades

- Generación de texto y razonamiento: conserva aproximadamente el 98 % de la capacidad de razonamiento del modelo original según GSM8K y MATH-500.
- Resolución de problemas matemáticos: 0,870 en GSM8K y 0,674 en MATH-500 tras la cuantización.
- Capacidades multimodales potenciales: el repositorio incluye un archivo mmproj en F16 (proyector de visión), aunque su funcionamiento no fue verificado por el autor.
- Etiquetado como "conversational" en Hugging Face, apto para diálogos.
- Soporte de tool calling, agentes y modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (heredadas presumiblemente del modelo base Qwen, pero sin confirmación en la ficha).

## Casos de uso

- Ejecución local en GPU de consumo: con 6,8 GB de pesos, el modelo cabe en GPUs de 12–16 GB de VRAM (e incluso 8 GB con contexto corto), lo que permite experimentar con un modelo de 27B sin hardware de datacenter.
- Servidor LLM local: mediante llama-server de llama.cpp se despliega un endpoint HTTP en el puerto 8080, útil para servir aplicaciones locales con OpenAI-compatible API.
- Razonamiento matemático y resolución de problemas: dado que el modelo retiene el 97,9 % de GSM8K del original, es adecuado para asistentes de matemáticas, verificación de cálculos y educación STEM.
- Prototipado de agentes de razonamiento: el bajo consumo de VRAM deja margen para contextos largos en GPUs de 16 GB, útil para pipelines de razonamiento multi-paso.
- Comparación de métodos de cuantización: al publicar benchmarks con el mismo harness que el original en bf16, sirve como referencia para investigar la degradación en cuantización de ultra-bajo bit (2 bits).
- Despliegue en estaciones de trabajo con una única GPU (por ejemplo, una RTX 4090 de 24 GB o una RTX 3060 de 12 GB): la variante de 1,99 bits con kernels ECTV CUDA ofrece generación un 34 % más rápida que Q4_0 en una A40.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con el harness de llama.cpp (original en bf16):

| Benchmark | Cuantizado (1,99 bits) | Original (bf16) | Retención |
|---|---|---|---|
| GSM8K (N=1319) | 0,870 | 0,889 | 97,9 % |
| MATH-500 (N=500) | 0,674 | 0,694 | 97,1 % |

Rendimiento de inferencia:

| Métrica | Valor |
|---|---|
| Generación en NVIDIA A40, batch 1 | 44,9 tok/s (1,34× Q4_0) |
| Procesamiento de prompt en A40 | 1322 tok/s (0,86× Q4_0) |
| Generación en CPU AVX2 | ~0,8–0,9× Q4_0 |
| Procesamiento de prompt en CPU AVX2 | ~1,2× Q4_0 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,8 GB solo de pesos; cabe en una GPU de 12–16 GB con contexto razonable, y en una de 8 GB con contexto corto.
- GPUs recomendadas: cualquier GPU NVIDIA compatible con CUDA para la variante principal (el autor reporta mediciones en una A40); con kernels ECTV CUDA del parche se obtiene 1,34× de throughput de generación frente a Q4_0.
- Consumer GPUs: sí, es el objetivo explícito del repositorio; GPUs de 12 GB (RTX 3060, RTX 4070) o 16 GB (RTX 4060 Ti 16GB, RTX 4080, T4) son adecuadas; con 8 GB (RTX 3070, RTX 4060) solo con contexto corto.
- CPU: posible con la variante hermana Qwen3.8-27B-Sasori-2bit-CPU-GGUF (2,05 bits/peso), optimizada para CPUs de 4 núcleos; también funciona la variante Qwen3.8-27B-rapido.gguf (2,08 bits) con llama.cpp b12490+ sin parches.
- Despliegue: llama.cpp es el único runtime documentado. Requiere compilar desde el commit ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e aplicando el parche incluido (ectv-cuda-mmq-cpu3-llamacpp.patch), con git, cmake, compilador de C++ y CUDA toolkit para la variante GPU. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: 44,9 tok/s de generación y 1322 tok/s de prompt en A40 a batch 1 (únicos datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Sasori-2bit-GPU-GGUF | 27.320 M (27,3 B) | 1,99 bits (ECTV/IQ2_XXS) | 6,8 GB | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.8-27B-Sasori-2bit-CPU-GGUF (variante hermana) | 27.320 M (27,3 B) | 2,05 bits | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27.320 M (27,3 B) | bf16 | 54 GB | no disponible | no disponible | Hugging Face |

La variante CPU mantiene ligeramente más calidad (GSM8K 0,876, 98,6 % del original) y genera más rápido en CPUs de 4 núcleos, mientras que esta variante GPU es más rápida en GPU que Q4_0. No se dispone de comparativas con otros modelos de la categoría 27B más allá del original.

## Limitaciones y advertencias

- Derivado no oficial: no es un modelo publicado por Qwen, sino una cuantización de terceros (FardoX); la calidad depende del método del autor y no ha sido validada por el equipo original.
- El proyector de visión (mmproj) no fue probado: las capacidades multimodales no están garantizadas.
- Ventana de contexto no documentada en la ficha; con 8 GB de VRAM solo es viable un contexto corto.
- Degradación medible aunque pequeña: pérdida del 2,1 % en GSM8K y 2,9 % en MATH-500 respecto al original en bf16; en tareas fuera de las matemáticas no hay datos de degradación publicados.
- Compilación requerida: la variante principal con kernels ECTV exige compilar llama.cpp desde un commit concreto y aplicar un parche; el uso de versiones estándar de llama.cpp solo es posible con el archivo Qwen3.8-27B-rapido.gguf (2,08 bits).
- Procesamiento de prompt un 14 % más lento que Q4_0 en GPU, lo que puede afectar a cargas con prompts muy largos.
- Sesgos conocidos, riesgo de alucinación, soporte de idiomas y restricciones adicionales de licencia: no disponibles en la información proporcionada (la licencia Apache-2.0 sí permite uso comercial).
- Compatibilidad de runtime limitada: no hay soporte documentado para vLLM, TGI ni Ollama.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF
- Variante para CPU: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de llama.cpp (parche ECTV): https://github.com/ggml-org/llama.cpp
- Paper, blog y demos: no disponibles
